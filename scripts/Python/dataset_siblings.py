"""Find sibling datasets, i.e., datasets measured with the same chromatographic setup (typically by
the same lab, e.g., positive and negative mode of the same run), and write them as comma-separated
list of dataset IDs to the column "sibling_datasets" of all `processed_data/*/*_info.tsv` files
and `processed_data/studies.tsv`.

Two datasets are siblings if they have the same column name, the same eluent composition and the
same gradient (including flow rates), and if column length, inner diameter, particle size,
temperature and flow rate are equal. When both datasets have the same authors, these
parameters may also be missing in both. Siblings of siblings are siblings.

Run from the repository root: python3 scripts/Python/dataset_siblings.py
"""
from glob import glob
from itertools import combinations
import numpy as np
import pandas as pd

COLUMN = 'sibling_datasets'
TOLERANT_PARAMS = ['column.length', 'column.id', 'column.particle.size', 'column.temperature', 'column.flowrate']
GRADIENT_COLUMNS = ['t [min]', 'A [%]', 'B [%]', 'C [%]', 'D [%]', 'flow rate [ml/min]']


def read_gradient(f):
    # column order differs between datasets; missing C/D columns mean 0 %
    df = pd.read_csv(f, sep='\t').reindex(columns=GRADIENT_COLUMNS)
    df[['C [%]', 'D [%]']] = df[['C [%]', 'D [%]']].fillna(0)
    return df.to_numpy(dtype=float)


def same_value(a, b, tolerate_missing):
    if pd.isna(a) and pd.isna(b):
        return tolerate_missing
    return a == b


def get_sibling_groups(metadata, authors, gradients):
    eluents = metadata[[c for c in metadata.columns if c.startswith('eluent.') and not c.endswith('.unit')]
                       ].replace(0, np.nan)
    neighbors = {}
    for ds1, ds2 in combinations(sorted(metadata.index), 2):
        if (pd.isna(metadata.at[ds1, 'column.name'])
            or metadata.at[ds1, 'column.name'] != metadata.at[ds2, 'column.name']
            or not eluents.loc[ds1].equals(eluents.loc[ds2])
            or ds1 not in gradients or ds2 not in gradients
            or not np.array_equal(gradients[ds1], gradients[ds2], equal_nan=True)):
            continue
        same_authors = authors.get(ds1) == authors.get(ds2)
        if all(same_value(metadata.at[ds1, p], metadata.at[ds2, p], same_authors) for p in TOLERANT_PARAMS):
            neighbors.setdefault(ds1, set()).add(ds2)
            neighbors.setdefault(ds2, set()).add(ds1)
    # connected components
    groups = {}
    for ds in neighbors:
        if ds in groups:
            continue
        group, todo = {ds}, [ds]
        while todo:
            for n in neighbors[todo.pop()] - group:
                group.add(n)
                todo.append(n)
        for member in group:
            groups[member] = group
    return groups


def set_column(path, values, id_column='id'):
    """set/add `COLUMN` in TSV file without touching the other fields; `values`: dataset ID -> str"""
    with open(path, newline='') as f:
        lines = f.read().splitlines()
    header = lines[0].split('\t')
    if COLUMN not in header:
        header.append(COLUMN)
    col, id_col = header.index(COLUMN), header.index(id_column)
    out = ['\t'.join(header)]
    for line in lines[1:]:
        fields = line.split('\t')
        fields += [''] * (len(header) - len(fields))
        fields[col] = values.get(fields[id_col], '')
        out.append('\t'.join(fields))
    with open(path, 'w', newline='') as f:
        f.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    metadata = pd.concat([pd.read_csv(f, sep='\t', dtype={'id': str}, index_col=0)
                          for f in glob('processed_data/*/*_metadata.tsv')])
    authors = pd.read_csv('processed_data/studies.tsv', sep='\t', dtype={'id': str}, index_col=0)['authors'].to_dict()
    gradients = {}
    for f in glob('processed_data/*/*_gradient.tsv'):
        try:
            gradients[f.split('/')[-2]] = read_gradient(f)
        except Exception as e:
            print(f'WARNING: could not read gradient file {f}:', e)
    groups = get_sibling_groups(metadata, authors, gradients)
    siblings = {ds: ','.join(sorted(group - {ds})) for ds, group in groups.items()}
    for f in sorted(glob('processed_data/*/*_info.tsv')):
        set_column(f, siblings)
    set_column('processed_data/studies.tsv', siblings)
    print(f'INFO: {len(siblings)} datasets in {len({frozenset(g) for g in groups.values()})} sibling groups')
    for group in sorted({tuple(sorted(g)) for g in groups.values()}):
        print(' '.join(group))
