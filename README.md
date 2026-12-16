# RepoRT

[![DOI](https://zenodo.org/badge/1023557814.svg)](https://doi.org/10.5281/zenodo.16267767)

> [!NOTE]
> In December 2026, RepoRT was cleaned thoroughly: duplicate datasets were removed,
> wrong structures and formulas were corrected, and suspicious datasets and
> entries were flagged. See [CLEANING.md](CLEANING.md) for details.


*RepoRT* is a repository of retention times of small molecules, collected
as training data for retention time and retention order prediction. It is
part of a collaborative project between Prof. Dr. Sebastian Böcker
(Friedrich-Schiller-Universität Jena) and Dr. Michael Witting (Helmholtz
Zentrum München), funded by the DFG (Project Number 425789784, [DFG
GEPRIS](https://gepris.dfg.de/gepris/projekt/425789784?language=en)).

For each dataset, RepoRT contains retention times and structures of the
measured small molecules, and metadata on the chromatographic separation,
e.g. column, column dimensions, flow rate, gradient, eluents and their exact
composition. All separation modes of liquid chromatography (LC) are covered,
such as reversed-phase (RP), hydrophilic interaction liquid chromatography
(HILIC) and others.

Submitted data is stored in `raw_data`. Upon submission, structures are
standardized via PubChem, molecular descriptors and fingerprints are computed
using rcdk, and compounds are classified using ClassyFire; the results are
stored in `processed_data`. The exact format is explained
[here](DataDescription.md).

> [!IMPORTANT]
> Some datasets and entries are flagged as unsuitable for training or
> evaluation (column `model.flags` in `*_info.tsv`, `studies.tsv` and the
> rtdata files). Please check these flags before training or evaluating
> models, see [Flags](DataDescription.md#flags).

> [!NOTE]
> In December 2026, RepoRT was cleaned: duplicate datasets were removed,
> wrong structures and formulas were corrected, and suspicious datasets and
> entries were flagged. See [CLEANING.md](CLEANING.md) for details.

## Citation

F. Kretschmer, E.-M. Harrieder, M.  A. Hoffmann, S. Böcker, and M. Witting. 
[RepoRT: a comprehensive repository for small molecule retention times](https://doi.org/10.1038/s41592-023-02143-z). 
*Nat Methods* 21(2):153-155, 2024.

# Contributing data

We welcome data submissions. Please submit using the web app at <https://rrt.boeckerlab.uni-jena.de/>.
For large datasets, a fork and pull request is possible as well, see [here](DataDescription.md#submitting-data).

# Contributors

The following people and resources contributed training data for this
repository.

## Collections:

-   [PredRet](http://predret.org/)
-   [Phenome Centre](https://github.com/phenomecentre/npc-open-lcms)

## Publications:

-   [J. Folberth et al.](https://doi.org/10.1016/j.jchromb.2020.122105)
-   [J. Pezzatti et al.](https://doi.org/10.1016/j.chroma.2019.01.023)
-   [X. Domingo-Almenara et al.](https://doi.org/10.1038/s41467-019-13680-7)
-   [R. Stoffel et al.](https://doi.org/10.1007/s00216-021-03828-0)

## People:

-   Serge Rudaz, University of Geneva
-   Eva-Maria Harrieder, Helmholtz Munich
-   Carolin Huber, UFZ
-   Maria Eugenia Monge, CIBION-CONICET
-   Jörg Büscher, Max Planck Institute of Immunobiology and Epigenetics
-   Aneli Kruve, Stockholm University

# Notes on usage

On October 24, 2023 Git LFS was disabled for the majority of the contents of RepoRT for better traceability of changes.
If you still have a version of RepoRT from before that date, it might be necessary to ["force-pull" the repository](https://stackoverflow.com/a/8888015).
Alternatively, simply clone/download the repository again, if experiencing difficulties.
A mapping from old to new commit hashes is available [here](https://github.com/michaelwitting/RepoRT/blob/master/resources/migration_commit_mapping.tsv).
