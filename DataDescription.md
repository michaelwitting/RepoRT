# Introduction

Metabolite identification is the current bottleneck in non-targeted metabolomics.
While tandem MS data allows metabolites to be identified to a certain degree,
orthogonal information such as retention time is required to achieve higher
confidence. <i>In silico</i> analysis of tandem MS data is fairly advanced,
whereas retention time prediction has long lagged behind. One reason is the
lack of comprehensive training data.

This repository contains training data for retention time prediction. Data was
collected from different sources, such as PredRet, MetaboLights, primary
literature, own datasets and user submissions.

# Submitting data

Data is preferably submitted via the web app at
<https://rrt.boeckerlab.uni-jena.de/>.  Alternatively, e.g. for large datasets, data
can be submitted via a fork and pull request on GitHub. In this case, please first
request an ID for your data via eMail to Dr. Michael Witting
[eMail](michael.witting@helmholtz-muenchen.de).  An example dataset can be found
[here](example).  Upon pull request a GitHub action workflow is triggered for
automatic checks and processing.

# Retention time data

The retention time data (<id>_rtdata.tsv) contains the following columns

- id
- name
- formula
- rt
- pubchem.cid
- pubchem.smiles.isomeric
- pubchem.smiles.canonical
- pubchem.inchi
- pubchem.inchikey
- id.chebi
- id.hmdb
- id.lipidmaps
- id.kegg
- comment

The substance id consists of the data id (e.g. 0001) concatenated to a running
number for each metabolite by an underscore. An example would be 0001_00001.
This allows to identify each individual substance throughout the entire dataset.
Minimum one chemical identifier is required to obtain the substance structure.
Pubchem CIDs are preferred. If the substance is not found in a database yet,
please add the SMILES of the substance in the field pubchem.smiles.isomeric.
Standardization of SMILES and generation of InChI and InChIKey is performed
automatically and data is transferred to a corresponding subfolder in the
processed_data folder. The column comment is optional and may contain free text
and flags (see [Flags](#flags)). The column model.flags is not part of a
submission, it is added by the maintainers (see [Flags](#flags)).

# Metadata

## Chromatographic column

The following information helps to classify and describe the employed chromatographic
system. Please use standardized names as found in resources/column_database.

|name                |information                                                            |
|--------------------|-----------------------------------------------------------------------|
|column.name         |Standardized name according to list in resources/column_database       |
|column.usp.code     |USP code of column according to list in resources/column_database      |
|column.length       |Length of column in mm                                                 |
|column.id           |Inner diameter of column in mm                                         |
|column.particle.size|Particle size in um                                                    |
|column.temperature  |Temperature of column in °C                                            |
|column.flowrate     |Flowrate in mL/min                                                     |


## Eluent composition

Beside the chromatographic column data on eluents is encoded in the metadata 
table. This contains information on solvents and additives used.

### Base solvents

At the current stage only up to 4 solvent channels are available. Practically,
all common cases are covered with this. If additional solvents are required, they
can be added at any time. Base composition of solvents is recorded in volume-%.
Values for all solvents for one eluent should add up to 100%.

The following table summarizes all currently used solvents, their abbreviation
used, as well as the naming of the variable for the eluents A-D.

|name           |abbrev |unit|A               |B               |C               |D               |
|---------------|-------|----|----------------|----------------|----------------|----------------|
|water          |h2o    |%   |eluent.A.h2o    |eluent.B.h2o    |eluent.C.h2o    |eluent.D.h2o    |
|methanol       |meoh   |%   |eluent.A.meoh   |eluent.B.meoh   |eluent.C.meoh   |eluent.D.meoh   |
|acetonitrile   |acn    |%   |eluent.A.acn    |eluent.B.acn    |eluent.C.acn    |eluent.D.acn    |
|2-propanol     |iproh  |%   |eluent.A.iproh  |eluent.B.iproh  |eluent.C.iproh  |eluent.D.iproh  |
|hexane	        |hex    |%	 |eluent.A.hex	  |eluent.B.hex    |eluent.C.hex	  |eluent.D.hex    |
|chloroform	    |chcl3  |%	 |eluent.A.chcl3  |eluent.B.chcl3  |eluent.C.chcl3  |eluent.D.chcl3  |
|dichloromethane|ch2cl2 |%	 |eluent.A.ch2cl2 |eluent.B.ch2cl2 |eluent.C.ch2cl2 |eluent.D.ch2cl2 |
|heptane        |hept   |%	 |eluent.A.hept   |eluent.B.hept	 |eluent.C.hept	  |eluent.D.hept   |
|acetone        |acetone|%	 |eluent.A.acetone|eluent.B.acetone|eluent.C.acetone|eluent.D.acetone|


### Additives

The unit of each additive is stored in an additional column (e.g.
eluent.A.formic.unit). The table gives the usual unit.

|additive              |abbrev         |unit|A                       |B                       |C                       |D                       |
|----------------------|---------------|----|------------------------|------------------------|------------------------|------------------------|
|formic acid           |formic	       |%	  |eluent.A.formic         |eluent.B.formic       	|eluent.C.formic	       |eluent.D.formic         |
|acetic acid           |acetic	       |%	  |eluent.A.acetic         |eluent.B.acetic	        |eluent.C.acetic	       |eluent.D.acetic         |
|trifluoroacetic acid  |trifluoroacetic|%	  |eluent.A.trifluoroacetic|eluent.B.trifluoroacetic|eluent.C.trifluoroacetic|eluent.D.trifluoroacetic|
|phosphoric acid       |phosphor       |%  	|eluent.A.phosphor	     |eluent.B.phosphor	      |eluent.C.phosphor	     |eluent.D.phosphor       |
|ammonium acetate      |nh4ac          |mM  |eluent.A.nh4ac	         |eluent.B.nh4ac	        |eluent.C.nh4ac	         |eluent.D.nh4ac          |
|ammonium formate      |nh4form        |mM	|eluent.A.nh4form	       |eluent.B.nh4form	      |eluent.C.nh4form	       |eluent.D.nh4form        |
|ammonium carbonate    |nh4carb        |mM	|eluent.A.nh4carb	       |eluent.B.nh4carb	      |eluent.C.nh4carb	       |eluent.D.nh4carb        |
|ammonium bicarbonate  |nh4bicarb      |mM	|eluent.A.nh4bicarb      |eluent.B.nh4bicarb	    |eluent.C.nh4bicarb	     |eluent.D.nh4bicarb      |
|ammonium fluoride	   |nh4f           |mM	|eluent.A.nh4f	         |eluent.B.nh4f	          |eluent.C.nh4f	         |eluent.D.nh4f           |
|ammonium hydroxide	   |nh4oh          |mM	|eluent.A.nh4oh	         |eluent.B.nh4oh	        |eluent.C.nh4oh	         |eluent.D.nh4oh          |
|triethylamine	       |trieth         |mM	|eluent.A.trieth	       |eluent.B.trieth	        |eluent.C.trieth	       |eluent.D.trieth         |
|tripropylamine	       |triprop	       |mM	|eluent.A.triprop	       |eluent.B.triprop	      |eluent.C.triprop	       |eluent.D.triprop        |
|tributylamine	       |tribut	       |mM	|eluent.A.tribut	       |eluent.B.tribut	        |eluent.C.tribut	       |eluent.D.tribut         |
|N,N-dimethylhexylamine|nndimethylhex  |mM	|eluent.A.nndimethylhex	 |eluent.B.nndimethylhex	|eluent.C.nndimethylhex	 |eluent.D.nndimethylhex  |
|heptafluorobutyric acid|heptafluorobutyric|%|eluent.A.heptafluorobutyric|eluent.B.heptafluorobutyric|eluent.C.heptafluorobutyric|eluent.D.heptafluorobutyric|
|medronic acid         |medronic       |µM  |eluent.A.medronic       |eluent.B.medronic       |eluent.C.medronic       |eluent.D.medronic       |

### pH

The pH of each eluent is stored in eluent.A.pH to eluent.D.pH. Values may be
measured or estimated. Missing values are empty. Where the pH was added by
the maintainers (estimated from the eluent composition), the comment in
<id>_info.tsv says so; see [CLEANING.md](CLEANING.md#eluent-ph).

### Gradient

The gradient program is stored in <id>_gradient.tsv with the columns
t [min], A [%], B [%], C [%], D [%] and flow rate [ml/min], one row per time
point at which the gradient changes.

Additionally, please indicate the starting and end conditions of the gradient
by specifying the proportion of each eluent in %.

gradient.start.A
gradient.start.B
gradient.start.C
gradient.start.D
gradient.end.A
gradient.end.B
gradient.end.C
gradient.end.D

#### Starting and end conditions

Different ways to prepare solvent and gradients are used. For example eluents 
can be premixed or mixed via the solvent delivery system. A simple example shall
illustrate this:

<i>System 1:</i>

Eluent A: 100% H2O + 0.1% formic acid

Eluent B: 100% ACN + 0.1% formic acid

The gradient starts from 95% A and 5% B and is increased linear to 5% A and 95%
B in 10 minutes

<i>System 2:</i>

Eluent A: 95% H2O / 5% ACN + 0.1% formic acid

Eluent B: 5% H2O / 95% ACN + 0.1% formic acid

The gradient starts from 100% A and 0% B and is increased linear to 0% A and 100%
B in 10 minutes.

The difference between the two systems is that the second system uses premixed 
eluents, while the first system uses the solvent delivery system to mimic the
same mixing. However, nominally the two systems deliver the same gradient.

Using the metadata notation so far would flag them as two different systems for
prediction of retention times. To overcome this issue the "true" gradient starting
and ending conditions are calculated based on the solvent composition of the
different eluents and the gradient conditions. (Not implemented yet, these
columns are currently not contained in the data.)

|solvent        |abbrev |unit|gradient start        |gradient end          |
|---------------|-------|----|----------------------|----------------------|
|water          |h2o    |%   |gradient.start.h2o    |gradient.end.h2o      |
|methanol       |meoh   |%   |gradient.start.meoh   |gradient.end.meoh     |
|acetonitrile   |acn    |%   |gradient.start.acn    |gradient.end.acn      |
|2-propanol     |iproh  |%   |gradient.start.iproh  |gradient.end.iproh    |
|hexane	        |hex    |%   |gradient.start.hex    |gradient.end.hex      |
|chloroform	    |chcl3  |%   |gradient.start.chcl3  |gradient.end.chcl3    |
|dichloromethane|ch2cl2 |%   |gradient.start.ch2cl2 |gradient.end.ch2cl2   |
|heptane        |hept   |%   |gradient.start.hept   |gradient.end.hept     |
|acetone        |acetone|%   |gradient.start.acetone|gradient.end.acetone  |


|additive              |abbrev         |unit|gradient start          |gradient end            |
|----------------------|---------------|----|------------------------|------------------------|
|formic acid           |formic	       |%	  |gradient.start.formic   |gradient.end.formic       	|
|acetic acid           |acetic	       |%	  |gradient.start.acetic         |gradient.end.acetic	        |
|trifluoroacetic acid  |trifluoroacetic|%	  |gradient.start.trifluoroacetic|gradient.end.trifluoroacetic|
|phosphoric acid       |phosphor       |%  	|gradient.start.phosphor	     |gradient.end.phosphor	      |
|ammonium acetate      |nh4ac          |mM  |gradient.start.nh4ac	         |gradient.end.nh4ac	        |
|ammonium formate      |nh4form        |mM	|gradient.start.nh4form	       |gradient.end.nh4form	      |
|ammonium carbonate    |nh4carb        |mM	|gradient.start.nh4carb	       |gradient.end.nh4carb	      |
|ammonium bicarbonate  |nh4bicarb      |mM	|gradient.start.nh4bicarb      |gradient.end.nh4bicarb	    |
|ammonium fluoride	   |nh4f           |mM	|gradient.start.nh4f	         |gradient.end.nh4f	          |
|ammonium hydroxide	   |nh4oh          |mM	|gradient.start.nh4oh	         |gradient.end.nh4oh	        |
|triethylamine	       |trieth         |mM	|gradient.start.trieth	       |gradient.end.trieth	        |
|tripropylamine	       |triprop	       |mM	|gradient.start.triprop	       |gradient.end.triprop	      |
|tributylamine	       |tribut	       |mM	|gradient.start.tribut	       |gradient.end.tribut	        |
|N,N-dimethylhexylamine|nndimethylhex  |mM	|gradient.start.nndimethylhex	 |gradient.end.nndimethylhex	|

# Dataset information

General information on each dataset is stored in <id>_info.tsv (and collected
for all datasets in studies.tsv).

|name               |information                                                            |
|-------------------|-----------------------------------------------------------------------|
|id                 |Dataset ID                                                             |
|name               |Short label of the dataset                                             |
|method.type        |Separation mode: RP, HILIC or Other                                    |
|source             |Source of the data, e.g. publication, PredRet or own dataset           |
|url                |DOI or URL of the associated publication or data source                |
|pmid               |PubMed ID of the associated publication                                |
|authors            |Authors or submitters                                                  |
|missing information|Metadata known to be missing                                           |
|comment            |Peculiarities of the dataset                                           |
|model.flags        |Dataset flags, see [Flags](#flags)                                     |
|sibling_datasets   |Datasets measured with the same chromatographic setup (processed only) |

Sibling datasets have the same column, eluents and gradient (including flow
rates), and equal column dimensions, temperature and flow rate (these may also
be missing in both if the authors are the same), e.g. positive and negative mode
of the same run. Siblings of siblings are siblings.

# Processed data

processed_data/<id>/ contains the standardized data:

|file                                         |content                                                        |
|---------------------------------------------|---------------------------------------------------------------|
|rtdata_canonical_success.tsv                 |Standardized structures without stereochemistry and ClassyFire classes |
|rtdata_isomeric_success.tsv                  |The same with stereochemistry, only for entries with stereochemical information |
|rtdata_*_failed.tsv                          |Entries for which standardization failed or no isomeric structure is available |
|descriptors_*_success.tsv                    |Molecular descriptors (rcdk)                                   |
|fingerprints_{ecfp6,maccs,pubchem}_*_success.tsv|Molecular fingerprints (rcdk)                               |
|metadata.tsv, metadata.yaml, gradient.tsv    |Standardized metadata                                          |
|info.tsv                                     |Dataset information, see above                                 |
|report_*.pdf                                 |Overview plots                                                 |
|validation_*.tsv                             |Automatic checks, see below                                    |

metadata.tsv additionally contains column.t0, the estimated void time in min
(0.5 * column.length * column.id^2 / 1000 / column.flowrate, 0 if unknown).

## Validation files

These files are generated automatically and only list hints, not confirmed
errors.

- validation_qspr_outliers.tsv: entries with a large error of a QSPR model
  trained on this dataset only (gradient boosting on molecular descriptors,
  10-fold cross-validation, absolute error above Q3 + 1.5 IQR; void entries are
  ignored). Columns: id, error (min).
- validation_same_condition.tsv: compound pairs with conflicting retention order
  between sibling datasets. Columns: smiles1, smiles2 and one column per dataset
  (<, > or ? if not comparable).
- validation_systematic_<parameter>.tsv (currently column_temperature and
  column_flowrate): compound pairs whose retention order flips back and forth
  in a series of datasets differing only in this parameter. Columns: smiles1,
  smiles2, order per parameter value.

# Flags

No flag does not mean that a dataset or entry was checked.

## Dataset flags

Column model.flags in <id>_info.tsv and studies.tsv, comma-separated. The flags
are described in [Kretschmer et al., Nat Methods 2026](https://doi.org/10.1038/s41592-026-03243-2).

|flag                                   |meaning                                                     |
|---------------------------------------|------------------------------------------------------------|
|EXCLUDE_FROM_TRAINING                  |Do not use for training                                     |
|EXCLUDE_FROM_EVALUATION                |Do not use for evaluation. Excluded datasets carry both EXCLUDE flags; the reason is given by one of the following flags. 0186 (SMRT) has no reason flag: it differs substantially from all other datasets and dominates statistics due to its size |
|FEW_COMPOUNDS                          |No more than 20 compounds                                   |
|LOW_GRADIENT_COVERAGE                  |Retention times only recorded for a small section of the gradient |
|RT_ORDER_CONFLICTS                     |Suspiciously many retention order conflicts with datasets measured under nominally identical setup (0056, 0057) |
|STEP_GRADIENT                          |Step-wise instead of ramp gradient (0024)                   |
|RT_ORDER_SCRAMBLED                     |Retention order neither matches predictions nor another dataset of the same study on the same column (0432, 0435) |
|RT_PATTERN_SUSPICIOUS                  |Retention times barely correlate with predictions and other datasets, e.g. few distinct values or no early eluting compounds (0206, 0395, 0420, 0431) |
|DUPLICATE_DATASET                      |Near-copy of another dataset, given in the column comment (0416, 0425, 0436); exact copies are removed |
|ESSENTIAL_METADATA_FEATURES_UNAVAILABLE|pH, HSM or Tanaka parameters missing; only usable for models that do not need them |

EXCLUDE_FROM_TRAINING, RT_ORDER_SCRAMBLED, RT_PATTERN_SUSPICIOUS and DUPLICATE_DATASET were added after the paper; there, EXCLUDE_FROM_EVALUATION alone meant excluded from training and evaluation.

## Entry flags

Column model.flags in the rtdata files, comma-separated like the dataset flags:
what to do (EXCLUDE_FROM_TRAINING, EXCLUDE_FROM_EVALUATION, as for datasets) and why.

|flag            |meaning                                                                     |
|---------------|-----------------------------------------------------------------------------|
|MODEL_DEVIATION|The measured retention time deviates from a TabPFN prediction by more than 20 PP of the gradient length; the compound was not in the context (training data). Candidates were triaged manually, e.g. by comparing with other datasets |
|PARTNER_CONFLICT|Model-free check: the retention time contradicts the majority of partner datasets (nearly identical column chemistry, same organic modifier and additive class, similar pH), after mapping the partner retention times monotonically onto this dataset (deviation > 5 PP of the gradient length). Partners from another lab series vote once per series. If this happens within a lab series for the same compound in at least three datasets, the series contradicts itself and all entries of the compound in the series are flagged |
|OUTSIDE_ACQUISITION_WINDOW|Retention time outside the time window in which data were recorded according to the original publication (0009: 0-2.1 min) |
|STRUCTURE_MISMATCH|The retention time fits neither the named compound nor the recorded structure (the named compound elutes much earlier in the same lab series); what was measured is unknown |

|flags                                                     |assigned to                                                  |
|----------------------------------------------------------|-------------------------------------------------------------|
|EXCLUDE_FROM_TRAINING, EXCLUDE_FROM_EVALUATION, MODEL_DEVIATION|Deviation > 25 PP, triage gives no indication of a model error |
|EXCLUDE_FROM_EVALUATION, MODEL_DEVIATION                  |Deviation 20-25 PP, or > 25 PP where the deviation might be a model error (e.g. other datasets support the measured value); for training, use with caution |
|EXCLUDE_FROM_EVALUATION, PARTNER_CONFLICT                 |Model-free check; for training, use with caution |
|EXCLUDE_FROM_TRAINING, EXCLUDE_FROM_EVALUATION, OUTSIDE_ACQUISITION_WINDOW|Always |
|EXCLUDE_FROM_TRAINING, EXCLUDE_FROM_EVALUATION, STRUCTURE_MISMATCH|Always |

Only RP datasets with HSM or Tanaka parameters were checked (not HILIC, 0186,
0425). Entries in datasets flagged RT_ORDER_SCRAMBLED or RT_PATTERN_SUSPICIOUS
have no entry flags.

## Comment flags

The column comment of the rtdata files contains flags from duplicate handling.
Duplicates (same structure and retention time) are removed if they are clear,
otherwise flagged. Doublets (same structure, different retention time) can be
resolved or kept.

|flag                                        |meaning                                                     |
|--------------------------------------------|------------------------------------------------------------|
|doublet                                     |Same structure as another entry, but different retention time |
|potential duplicate                         |Same structure and retention time as another entry, but otherwise not identical (e.g. name) |
|removed another duplicate entry             |An identical entry was removed                              |
|removed other duplicate with synonymous name|An entry with the same structure, retention time and a synonymous name was removed |
