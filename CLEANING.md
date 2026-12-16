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
| Missing pH | 0392–0438 `ESSENTIAL_METADATA_FEATURES_UNAVAILABLE` (removed again where the pH could be estimated, see [Eluent pH](#eluent-ph)) |

Deleted IDs are not reassigned. The kept dataset notes the removed copies in its
`comment`. In total, 49 datasets are excluded from training and evaluation (41
before); 108 lack essential metadata (95 before). New column `sibling_datasets`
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

## Eluent pH

Missing pH values (empty or 0) of RP eluents with additives were estimated: 67
datasets, eluent A in 65, eluent B in 48. Eluents without additives (pure
organic solvent) were left empty. The comment in `<id>_info.tsv` notes "pH of
eluent … added during cleaning (estimated)". Where the pH was the only missing
essential metadata (0392–0438 with HSM and Tanaka parameters),
`ESSENTIAL_METADATA_FEATURES_UNAVAILABLE` was removed (31 datasets; 0398,
0424, 0425, 0426 and 0436 keep it because HSM or Tanaka parameters are missing).
Remaining missing pH values are stored as empty instead of 0 (also the default
of the preprocessing for missing pH columns).

Source: the most frequent value reported for the same eluent composition in
RepoRT, Metabolomics Workbench and MetaboLights; otherwise calculated.

| pH A / B | Additive | Source |
|---|---|---|
| 3 / 3 | 0.1 % formic acid | consensus |
| = A | B with the same additive as A (A given) | same dataset |
| 3 / 2.9 | A 0.1 % formic acid; B + 4 mM ammonium formate | A consensus, B calculated |
| 3.2 | 0.01 % formic acid | calculated |
| 2.5 | 0.2 % formic acid | calculated |
| 2.4 | 0.3 % formic acid | calculated |
| 2.3 | 0.5 % formic acid | calculated |
| 2.2 | 0.9 % formic acid | calculated |
| 1.8 | 5 % formic acid | calculated |
| 3 | 0.1 % formic acid + 10 mM ammonium formate | consensus |
| 3.5 | 0.1 % formic acid + 20 mM ammonium formate | consensus (1 report; calculated 3.6) |
| 3.61 | 0.01 % formic acid + 5 mM ammonium formate | measured value of the same system (0382) |
| 3.9 | 0.01 % formic acid + 4 mM ammonium formate | calculated |
| 3 | 0.1 % acetic acid | consensus (calculated 3.3) |
| 3.0 | 0.3 % acetic acid | calculated |
| 4.5 | acetic acid + ammonium acetate | calculated |
| 6.2 | 5 mM ammonium acetate (10 % MeOH) | measured value of the same system (0383) |
| 7 | 5 mM ammonium acetate | calculated (reports split between 9 and 6) |
| 6 | 10 mM ammonium acetate | consensus (8 of 16 reports) |
| 6.5 | 5 mM ammonium formate | calculated (reports split between 5 and 8) |
| 2.2 | 0.05 % TFA | calculated |
| 3.1 | 0.01 % HFBA | calculated |
| 5.1 | 10 mM tributylamine + 15 mM acetic acid | calculated |
| 6.2 | 1 mM ammonium fluoride | calculated |
| 7.8 | 10 mM ammonium bicarbonate | calculated |

Calculation: concentration from % (v/v), density and molar mass; weak acid:
exact equilibrium; acid + ammonium salt: Henderson–Hasselbalch; ammonium salt of
a weak acid: (pKa + 9.25)/2; strong acid: −log c. Activity and organic solvent
effects are neglected; B gets the value of A.

## Not done

- HILIC and other non-RP datasets (including missing pH).
- pH of 0402/0403 (6.5 mM ammonium hydroxide; unit questionable).
- 70 entries where PubChem gives another structure for the name but no
  retention time comparison is possible (mostly salts, charge forms,
  ambiguous names).
- Raw `pubchem.inchikey` does not match `pubchem.inchi` in 161 entries
  (mainly 0030, 0038); processing uses SMILES, so processed data is not
  affected.
- Open questions on standard datasets (maintainers).
