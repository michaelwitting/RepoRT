# Data cleaning (December 2026)

RepoRT was checked for wrong entries, duplicates and unsuitable datasets. This
file summarizes what was found and how it was handled. Flags are explained in
[DataDescription.md](DataDescription.md#flags).

Scope: reversed-phase (RP) datasets. HILIC and other separation modes were not
checked. The benchmark/standard datasets (0002, 0003, 0009, 0018, 0019, 0054,
0055) were only changed where confirmed by the maintainers.

Principles:
- Flag rather than delete. Only clear copies were deleted.
- Corrections of structures, names and formulas get no flag; the raw data is
  corrected and reprocessed.
- For wrong structures, the compound name is the reference (supported by the
  retention time, the formula column, or the correct structure being present
  under the same name elsewhere in the dataset). Stereochemistry is left out
  where unknown.

## How problems were found

- **Model-based:** TabPFN predictions (compound-disjoint cross-validation, RP
  datasets with HSM or Tanaka column parameters). Entries deviating by more
  than 20 percentage points (PP) of the gradient length were triaged manually,
  e.g. against other datasets.
- **Model-free:** retention order compared with partner datasets (nearly
  identical column chemistry, same organic modifier and additive class,
  similar pH).
- **Per dataset:** rank correlation of measured vs. predicted retention times
  (scrambled datasets), gradient coverage, number of compounds.
- **Structure checks:** compound name vs. structure via PubChem, formula
  column vs. structure, duplicate structures within datasets, copies and
  near-copies of datasets.

## Datasets

| Action | Datasets |
|---|---|
| Deleted: subsets/variants of 0211 (SNU) | 0212–0217, 0220, 0221, 0223 (615 entries) |
| Deleted: subset of 0186 (SMRT) | 0209 (247 entries) |
| Deleted: copy of 0228 | 0225 (999 entries) |
| Flagged near-copies `DUPLICATE_DATASET` | 0416 (~0219), 0425 (~0383), 0436 (~0382) |
| Flagged scrambled/suspicious retention times | 0432, 0435 (`RT_ORDER_SCRAMBLED`); 0206, 0395, 0420, 0431 (`RT_PATTERN_SUSPICIOUS`) |
| Flagged with reason (paper criteria) | `FEW_COMPOUNDS` 13, `LOW_GRADIENT_COVERAGE` 23, `RT_ORDER_CONFLICTS` 2, `STEP_GRADIENT` 1 |
| Missing pH | 0392–0438 `ESSENTIAL_METADATA_FEATURES_UNAVAILABLE` |

Deleted IDs are not reassigned. The kept dataset notes the removed copies in its
`comment`. In total, 49 datasets are excluded from training and evaluation (41
before); 139 lack essential metadata (95 before). New column `sibling_datasets`
in `studies.tsv`: datasets measured on the same system (e.g. ESI+/ESI−).

## Entries

| Action | Entries |
|---|---|
| Flagged `MODEL_DEVIATION` (> 25 PP: excluded from training and evaluation; 20–25 PP or possible model error: excluded from evaluation) | 561 |
| Flagged `PARTNER_CONFLICT` (excluded from evaluation) | 166 |
| Flagged `STRUCTURE_MISMATCH`: retention time fits neither name nor structure (MEVALONATE, BGC series) | 7 |
| Flagged `OUTSIDE_ACQUISITION_WINDOW` (0009, confirmed by the maintainers) | 4 |
| Deleted duplicates with wrong structure (10× MEVALONATE in BGC, 0045_00010) | 11 |
| Marked as `doublet` (0403, 0417) | 8 |

718 entries carry flags in total. Datasets flagged `RT_ORDER_SCRAMBLED` or
`RT_PATTERN_SUSPICIOUS` and 0186 have no entry flags.

## Corrections

| Correction | Entries |
|---|---|
| Formula column did not match the structure | 760 |
| 0266–0295: 10 compounds entered in hydrogenated form (triazines, metsulfuron, trimethoprim, atrazine) | 239 |
| Wrong structures (by name) and swapped structures, 37 datasets | 45 |
| 0262: structure of 5'-MTA; shifted InChI/InChIKey/formula block 01667–01675 | 10 |
| 0001_00043–00048: structures shifted against names; 0051_00035 salicylglycine | 6 |
| Names: 4× BETA-ALANINE (BGC) | 4 |
| 0228 entries (from the deleted copy 0225) | 2 |
| 0005: column ID typo | – |

LYXOSE (BGC) has no PubChem CID, so that no stereochemistry is added.
172 formula entries that differ from the structure only by charge (salts,
ions) were left as they are.

## Not done

- HILIC and other non-RP datasets.
- 70 entries where PubChem gives another structure for the name but no
  retention time comparison is possible (mostly salts, charge forms,
  ambiguous names).
- Raw `pubchem.inchikey` does not match `pubchem.inchi` in 161 entries
  (mainly 0030, 0038); processing uses SMILES, so processed data is not
  affected.
- Open questions on standard datasets (maintainers).
