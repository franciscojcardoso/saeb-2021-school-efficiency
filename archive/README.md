# Source repositories

This repository unifies three earlier repositories that held stages of the same SAEB 2021 analysis. The originals are kept archived for reference and are no longer updated.

- `Saeb_Bracis` (public): first version, notebook in Portuguese with extensive commentary and the national `TS_ESCOLA` and `TS_PROFESSOR` parquet tables. Superseded by `notebooks/01_saeb_2021_full_pipeline.ipynb` and the Ceará extract in `data/2021/`.
- `saeb-2021-pca-kmeans-dea` (private at unification time): intermediate stage with three notebooks, exported spreadsheets and figures. The school table notebook became `notebooks/02_saeb_2021_school_table.ipynb`, the curated figures went to `figures/`, and the Calinski-Harabasz checkpoint tables went to `results/`. The checkpoint notebook that depended on national intermediate spreadsheets was not carried over, because the full pipeline notebook covers the same steps.
- `codigo_saeb_artigo` (private at unification time): lean article pipeline notebook and the national parquet tables. It is the basis of `notebooks/01_saeb_2021_full_pipeline.ipynb`, with comments removed, outputs cleared and data paths pointed to `data/2021/`.

National tables, duplicate spreadsheets, intermediate checkpoints and IDE files were intentionally left out. The data included here is the Ceará extract described in the main README, with credit to Inep as the official source.
