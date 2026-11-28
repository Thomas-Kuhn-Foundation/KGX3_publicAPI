# Benchmark guide and reproducibility

## Scope

The two public benchmark notebooks are historical 2025 studies, not a new run of the current endpoint. Their source and stored numerical outputs are preserved except for credential configuration. Neither original input corpus CSV nor original result CSV nor a checksum manifest was present at the baseline commit. Consequently, exact historical replication cannot be guaranteed from this repository alone.

## Pipeline

1. Build a candidate corpus using OpenAlex work metadata, thematic queries, selected publication windows, English-language filtering and relevance/sampling rules in the relevant notebook.
2. Submit title and abstract to the KGX3 META0 API. Retain field, DOI, title, publication year, stage, framing, highlights and citation count in the result file. The original notebook code retains failures as null stages.
3. Analyse valid records using the notebook's statistical and plotting cells, keeping 2025 as the historical citation-age reference year.

For a fresh run, save the raw retrieved corpus, query parameters, retrieval timestamp, environment versions, endpoint/key mode, raw responses where permitted, a stable input identifier per record, result files and a SHA-256 manifest. Never store the key. OpenAlex results and citation counts can change; the historical queries may need current API authentication or pagination adjustments. Do not call a new retrieval a reproduction of the original dataset.

## STEM benchmark

Notebook: [KGX3_publicBench.ipynb](../notebooks/KGX3_publicBench.ipynb).

Five fields: physics, biology, computer science, medicine and astronomy. The corpus builder targets 100 relevance-ranked papers per field from topic-specific publication windows. Missing abstracts were permitted in the corpus builder. It writes `kgx3_corpus_openalex_v4.csv`; ingestion writes `kgx3_results_v3_1.csv`.

The saved enhanced statistical analysis loads 500 rows and analyses 453 valid classifications (90.6%). Recorded statistics include:

| Measure | Saved result |
| --- | ---: |
| ANOVA on log1p citations | F(4,448) = 6.251779 |
| ANOVA p-value | 0.000067 |
| Kruskal–Wallis H | 17.943 |
| Kruskal–Wallis p-value | 0.0013 |
| Eta squared | 0.0529 |
| Epsilon squared (notebook convention) | 0.0308 |
| Spearman stage–citation rho | 0.068 (p = 0.1488) |
| Field-stage mean–SD Pearson r (Stage X) | 0.970 |
| Field-stage mean–SD Spearman rho (Stage X) | 0.954 |

Stage X computes annualised citation means and standard deviations, field-stage profiles, PCA and clustering. The notebook explicitly reports insufficient bootstrap data for MANOVA/PERMANOVA. These exploratory profiles are not a measure of API determinism. Saved Tukey output indicates Model Revolution has higher mean log citations than Model Drift and Normal Science (the mean-difference direction is group2 minus group1); the manuscript paragraph claiming the opposite needs reconciliation. Some earlier cells treat both fifth-stage labels separately; later cells merge them. Use the saved results above with their originating analysis, not as evidence that all notebook variants agree.

## Humanities and social sciences (HSS)

Notebook: [KGX3_Benchmark_Humanities&SocialSciences.ipynb](../notebooks/KGX3_Benchmark_Humanities%26SocialSciences.ipynb).

Five fields: linguistics, economics, sociology, psychology and philosophy of science. The builder targets 100 records per field, randomly sampled from retrieved candidate pools (not a simple random sample of the entire discipline). Output: `hss_paradigm_shift_corpus_random.csv`; results: `kgx3_HSS_results_v3_1.csv`.

The manuscript reports 284 valid classifications out of 500 (56.8%) and global eta squared 0.136. However, the saved per-field correlation outputs sum to 261 records (78 psychology, 34 philosophy of science, 51 sociology, 40 linguistics, 58 economics) and the saved master-chart global eta squared is 0.087. Its philosophy-of-science eta squared is 0.548434 rather than the manuscript's approximate 0.60. The robust OLS output reports a stage coefficient of 0.2489 (p = 0.009), conditional on field and years since publication.

These figures refer to recorded notebook states that cannot be reconciled without the original datasets and exact analysis versions. Do not cite the manuscript's coverage as accuracy, nor select the stronger effect size as definitive. Field-level correlations are individually non-significant at 0.05 in the saved annualised analysis.

## Re-running safely

Read the [notebook guide](../notebooks/README.md). Use an authorised META0 key, a small initial sample and the service's current quota. Save each output before moving to the next cell. The HSS ingestion cell historically sets FORCE_REPROCESS=True, which deletes the previous output; set it to False to reuse an existing result file after checking its provenance. The STEM ingestion cells reuse an existing result file without validating its identity: check the source and version before reuse. The new CLI batch mode offers input fingerprinting and per-row checkpointing for new ingestion, not an exact replacement of historical benchmark CSV generation.

For exact replication the maintainers need the original corpus snapshots, result files, retrieval dates, dependency versions, checksums and the server version or archived inference outputs. Do not redistribute abstracts, full texts or API responses unless permitted by applicable terms and rights.

## Statistical cautions

The sample design selects particular periods and topics; the studies cannot establish population-wide generalisation. Retention differs substantially by field and missingness can bias comparisons. Publication age, venue and discipline can confound raw citation counts; annualised counts only partly account for this. Small or empty stage groups weaken inference, and categorical stages should not be assumed equally spaced merely because ordinal codes are used. Zero citations are excluded or obscured in some log-scale plots, and the HSS spline fits recompute a prediction basis rather than reuse fitted knots; these exploratory plots warrant a methodological review before reuse in formal claims. A new benchmark should explicitly predefine exclusions, normalise labels and report sensitivity analyses, including failures and multiple comparisons.

Historical results are reported rather than altered or regenerated without the underlying data.
