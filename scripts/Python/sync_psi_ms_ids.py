#!/usr/bin/env python3
"""Fill the psi_ms_id column of the column database from the PSI-MS CV mapping table.

The PSI-MS CV mints one term per (company, column) model of this catalog and publishes
the ids in .github/repo-rt/psi-ms-column-ids.tsv of HUPO-PSI/psi-ms-CV. This script
copies them into the psi_ms_id column (added as the last column if absent), touching
nothing else in the file.

    blank cell, model in the mapping       filled
    blank cell, model not in the mapping   left blank: the CV mints an id at its next sync
    cell set, model not in the mapping     kept: a renamed model keeps its id, and the
                                           kept id is how the CV recognises the rename
    cell set, differs from the mapping     error, nothing is written

Usage:
    sync_psi_ms_ids.py MAPPING_TSV [COLUMN_DATABASE_TSV]
    sync_psi_ms_ids.py --self-test
"""

import re
import sys
import unicodedata

DATABASE_DEFAULT = "resources/column_database/column_database.tsv"
ID_COLUMN = "psi_ms_id"
NO_ID = {"", "na", "n/a"}  # cells the CV reads as "no id"


def clean(text):
    """Normalise a key the way the CV generator does: drop control and format
    characters, collapse whitespace."""
    text = "".join(ch for ch in text if unicodedata.category(ch) not in ("Cc", "Cf"))
    return re.sub(r"\s+", " ", text).strip()


def read_mapping(text):
    """{(company, column): id} for the model rows; vendor rows have no column."""
    lines = [line.split("\t") for line in text.split("\n") if line.strip()]
    if lines[0] != ["company", "column", ID_COLUMN]:
        raise ValueError(f"unexpected mapping header: {lines[0]}")
    return {(clean(c), clean(m)): i.strip() for c, m, i in lines[1:] if clean(m)}


def sync(text, ids):
    """Return (new catalog text, Markdown report). ValueError if the catalog is
    malformed or one of its ids contradicts the mapping."""
    lines = text.split("\n")
    header = lines[0].rstrip("\r").split("\t")
    add_column = ID_COLUMN not in header
    width = len(header)
    company_at, column_at = header.index("company"), header.index("column")
    id_at = width if add_column else header.index(ID_COLUMN)

    models, filled, awaiting, kept, conflicts = set(), {}, set(), {}, {}
    for n, line in enumerate(lines):
        end = "\r" if line.endswith("\r") else ""
        fields = line.removesuffix("\r").split("\t")
        if fields == [""]:
            continue
        if len(fields) != width:
            raise ValueError(f"line {n + 1} has {len(fields)} fields, expected {width}")
        if add_column:
            fields.append(ID_COLUMN if n == 0 else "")
        if n > 0:
            key = clean(fields[company_at]), clean(fields[column_at])
            current, wanted = fields[id_at].strip(), ids.get(key)
            models.add(key)
            if current.casefold() in NO_ID:
                if wanted:
                    fields[id_at] = wanted
                    filled[key] = wanted
                else:
                    awaiting.add(key)
            elif wanted is None:
                kept[key] = current
            elif current != wanted:
                conflicts[key] = (current, wanted)
        lines[n] = "\t".join(fields) + end

    if conflicts:
        raise ValueError(
            f"{ID_COLUMN} contradicts the PSI-MS mapping for {len(conflicts)} model(s); "
            "ids are never reassigned, so correct the catalog by hand:\n"
            + "\n".join(
                f"  {c} / {m}: catalog={have} mapping={want}"
                for (c, m), (have, want) in sorted(conflicts.items())
            )
        )

    report = [
        f"- models in the catalog: {len(models)}",
        f"- models given an id: {len(filled)}",
        f"- models awaiting an id from the CV: {len(awaiting)}",
        f"- models keeping an id the mapping does not list for them: {len(kept)}",
    ]
    for title, items in (
        ("Given an id", [f"`{c} / {m}` → {i}" for (c, m), i in sorted(filled.items())]),
        ("Awaiting an id", [f"`{c} / {m}`" for c, m in sorted(awaiting)]),
        ("Kept (rename pending)", [f"`{c} / {m}` ({i})" for (c, m), i in sorted(kept.items())]),
    ):
        if items:
            shown = items[:50] + ([f"… and {len(items) - 50} more"] if len(items) > 50 else [])
            report += ["", f"### {title}", *(f"- {item}" for item in shown)]
    return "\n".join(lines), "\n".join(report) + "\n"


def self_test():
    ids = read_mapping(
        "company\tcolumn\tpsi_ms_id\nAcme\t\tMS:5000000\nAcme\tC18\tMS:5001000\n"
        "Acme\tOld name\tMS:5001001\n"
    )
    assert ids == {("Acme", "C18"): "MS:5001000", ("Acme", "Old name"): "MS:5001001"}
    # column added; key matched despite stray whitespace; unknown model left blank
    out, report = sync("company\tcolumn\tusp\nAcme\tC18 \tL1\nAcme\tNew\t\n", ids)
    assert out == "company\tcolumn\tusp\tpsi_ms_id\nAcme\tC18 \tL1\tMS:5001000\nAcme\tNew\t\t\n"
    assert "awaiting an id from the CV: 1" in report
    assert sync(out, ids)[0] == out  # idempotent
    # a renamed model keeps its id; CRLF survives
    renamed = "company\tcolumn\tpsi_ms_id\r\nAcme\tNew name\tMS:5001001\r\n"
    assert sync(renamed, ids)[0] == renamed
    for bad in (
        "company\tcolumn\tpsi_ms_id\nAcme\tC18\tMS:5001001\n",  # contradicts the mapping
        "company\tcolumn\tusp\nAcme\tC18\n",  # ragged row
    ):
        try:
            sync(bad, ids)
        except ValueError:
            continue
        raise AssertionError(f"accepted {bad!r}")
    print("self-test passed")


def main(argv):
    if argv == ["--self-test"]:
        return self_test()
    if not 1 <= len(argv) <= 2:
        sys.exit(__doc__.strip())
    database = argv[1] if len(argv) == 2 else DATABASE_DEFAULT
    # Bytes in, bytes out: no newline translation, so untouched lines stay identical.
    with open(argv[0], "rb") as fh:
        ids = read_mapping(fh.read().decode("utf-8"))
    with open(database, "rb") as fh:
        text = fh.read().decode("utf-8")
    new_text, report = sync(text, ids)
    if new_text != text:
        with open(database, "wb") as fh:
            fh.write(new_text.encode("utf-8"))
    print(report, end="")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except ValueError as exc:
        sys.exit(f"error: {exc}")
