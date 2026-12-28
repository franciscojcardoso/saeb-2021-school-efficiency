# SAEB 2021 School Efficiency

[Versão em português](#versão-em-português)

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/franciscojcardoso/saeb-2021-school-efficiency/blob/main/notebooks/01_saeb_2021_full_pipeline.ipynb)

Analysis of public school efficiency in Ceará, Brazil, using SAEB 2021 microdata from Inep. The pipeline combines teacher questionnaire processing, dimensionality reduction with PCA, school clustering with K-Means, and Data Envelopment Analysis (DEA, CCR model, input oriented).

The data needed to run the notebooks is included in this repository as a reduced Ceará extract, so the project runs without depending on the Inep website. Click the Colab badge above, run the setup cell, then run the notebook cells in order.

## What the pipeline does

1. Loads the SAEB 2021 school table (`TS_ESCOLA`) and teacher table (`TS_PROFESSOR`) from `data/2021/`.
2. Recodes teacher questionnaire answers into numeric scales, one-hot encodes question Q008, and aggregates teacher responses by school.
3. Standardizes the school level variables and applies PCA, keeping the components that reach 90 percent of accumulated variance.
4. Evaluates the number of clusters with the elbow method, silhouette and Calinski-Harabasz index, then clusters schools with K-Means.
5. Merges the result with the Ceará public school table, builds the DEA decision making units, and computes CCR input oriented efficiency scores with PuLP.

DEA inputs are the percentage of teachers with a higher education degree in the subject area (`PC_FORMACAO_DOCENTE_MEDIO`), the socioeconomic level (`NIVEL_SOCIO_ECONOMICO`, mapped to 1 to 7), and a school type indicator (`TIPO_ESCOLA`). DEA outputs are built from the mathematics proficiency level distribution: `NIVEL_FINAL` is the share of students in levels 5 to 10, and `NIVEL_INICIAL` is the inverse of the share in levels 0 to 4, so that a lower share of students at the initial levels counts as a better output.

## Results from the original run

These numbers come from the saved outputs of the original notebooks and from the result tables in `results/`.

- Teacher table: 565,640 rows nationally, aggregated to 71,016 schools after recoding and grouping by school.
- Ceará filter on the teacher table (public schools, high school grades, filled questionnaire): 2,583 rows covering 662 schools.
- PCA: 51 components reach 90 percent of accumulated variance in the article notebook run.
- K-Means: 7 clusters, selected after elbow, silhouette and Calinski-Harabasz evaluation for k from 2 to 20. The Calinski-Harabasz tables are in `results/`.
- DEA: 635 Ceará public schools with complete data. Mean CCR efficiency 0.230, median 0.169, minimum 0.103, and 3 schools on the efficiency frontier with score 1.000. The full ranking is in `results/dea_ccr_efficiency.csv`.

The figures in `figures/` were generated in the original national run of the clustering stage: correlation matrix, PCA cumulative variance, elbow curve, cluster scatter plots, Calinski-Harabasz comparison, silhouette plot and cluster distribution.

## Data included in this repository

`data/2021/` contains a Ceará extract of the two SAEB 2021 tables, filtered with `ID_UF == 23`, keeping every original column, stored as zstd compressed parquet:

- `TS_ESCOLA.parquet`: 3,628 schools, 137 columns, about 0.5 MB. The national table has 70,897 rows.
- `TS_PROFESSOR.parquet`: 25,375 teacher rows from 3,812 schools, 135 columns, about 1.1 MB. The national table has 565,640 rows.

With this extract, the exploratory cells and the PCA and K-Means stage describe Ceará schools instead of the national set, so cluster counts differ from the original national run. The DEA stage is unchanged: it uses only Ceará school variables, and rerunning it on the extract reproduces the same 635 schools and the same efficiency ranking. The script `scripts/reduce_saeb_data.py` rebuilds the extract from the national tables.

Official source: Inep SAEB microdata, https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/saeb

## Repository structure

```text
notebooks/
  01_saeb_2021_full_pipeline.ipynb   full pipeline, teacher processing to DEA
  02_saeb_2021_school_table.ipynb    school table exploration and filters
data/2021/
  TS_ESCOLA.parquet                  Ceará extract of the school table
  TS_PROFESSOR.parquet               Ceará extract of the teacher table
results/
  dea_ccr_efficiency.csv             DEA CCR scores for the 635 schools
  calinski_harabasz_by_k.xlsx        cluster evaluation table
  calinski_harabasz_by_k_normalized.xlsx
figures/                             figures from the original run
scripts/
  reduce_saeb_data.py                rebuilds the Ceará extract
archive/
  README.md                          mapping of the three source repositories
```

## How to run

In Colab, open the badge link at the top and run all cells. The first cell clones this repository and installs the missing packages.

Locally:

```bash
git clone https://github.com/franciscojcardoso/saeb-2021-school-efficiency.git
cd saeb-2021-school-efficiency
pip install -r requirements.txt
jupyter notebook notebooks/01_saeb_2021_full_pipeline.ipynb
```

The clustering evaluation loops over k from 2 to 20 and the DEA stage solves one linear program per school, so a full run takes some minutes.

## License and data credit

The code in this repository is licensed under the MIT License, see [LICENSE](LICENSE). The microdata belongs to Inep and comes from SAEB 2021, credited here with the official link above. The MIT License covers the code only and does not apply to the Inep data.

## Versão em português

Análise da eficiência de escolas públicas do Ceará com os microdados do SAEB 2021, do Inep. O pipeline combina o tratamento do questionário do professor, redução de dimensionalidade com PCA, agrupamento de escolas com K-Means e Análise por Envoltória de Dados (DEA, modelo CCR, orientação a insumos).

Os dados necessários para rodar os notebooks estão neste repositório, em um extrato reduzido do Ceará, então o projeto roda sem depender do site do Inep. Clique no selo do Colab no topo, rode a célula inicial e depois as células do notebook em ordem.

Etapas do pipeline: carga das tabelas `TS_ESCOLA` e `TS_PROFESSOR` de `data/2021/`, recodificação das respostas do questionário do professor, one-hot encoding da questão Q008, agregação por escola, padronização, PCA com 90 por cento da variância acumulada, avaliação do número de clusters pelo método do cotovelo, silhueta e índice Calinski-Harabasz, K-Means, junção com a tabela de escolas públicas do Ceará e cálculo da eficiência DEA CCR com PuLP.

Resultados da execução original: tabela do professor com 565.640 linhas no Brasil, agregada em 71.016 escolas; filtro do Ceará com escolas públicas, Ensino Médio e questionário preenchido com 2.583 linhas e 662 escolas; PCA com 51 componentes para 90 por cento da variância; K-Means com 7 clusters; DEA com 635 escolas públicas do Ceará, eficiência média de 0,230, mediana de 0,169 e 3 escolas na fronteira com escore 1,000. O ranking completo está em `results/dea_ccr_efficiency.csv` e as figuras da execução original estão em `figures/`.

Os dados em `data/2021/` são o extrato do Ceará, filtro `ID_UF == 23`, com todas as colunas originais em parquet comprimido com zstd: `TS_ESCOLA.parquet` com 3.628 escolas e cerca de 0,5 MB, e `TS_PROFESSOR.parquet` com 25.375 linhas de 3.812 escolas e cerca de 1,1 MB. Com esse extrato, as células exploratórias e a etapa de PCA e K-Means descrevem as escolas do Ceará, então as contagens de clusters diferem da execução nacional original. A etapa DEA não muda, porque usa só variáveis das escolas do Ceará, e reproduz as mesmas 635 escolas e o mesmo ranking de eficiência. O script `scripts/reduce_saeb_data.py` reconstrói o extrato a partir das tabelas nacionais.

Fonte oficial dos dados: microdados do SAEB no Inep, https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/saeb

Para rodar localmente, clone o repositório, instale as dependências com `pip install -r requirements.txt` e abra `notebooks/01_saeb_2021_full_pipeline.ipynb`. A avaliação de clusters percorre k de 2 a 20 e o DEA resolve um programa linear por escola, então a execução completa leva alguns minutos.

O código deste repositório está sob a licença MIT, veja [LICENSE](LICENSE). Os microdados são do Inep, do SAEB 2021, creditados com o link oficial acima. A licença MIT cobre só o código e não se aplica aos dados do Inep.
