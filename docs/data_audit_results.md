# Data S1 audit: reproducible snapshot

**Audit type:** structural and provenance triage  
**Dataset:** Data S1 supplied with the Ok and Park (2026) supplementary materials  
**Local input filename:** `Park csv(1).csv`  
**SHA-256:** `f78f3755c3b607f41cac0eea8b1bb51700a052a0829ab2532c45294da0a915c5`

This snapshot records descriptive checks on the supplied CSV. It is not a chemical-identity reconciliation, source-by-source verification, or model evaluation.

## Dataset structure

| Check | Result |
|---|---:|
| Observation rows | 980 |
| Export columns | 43 |
| Non-empty columns | 10 |
| Unique row indices | 980 |
| Distinct DOI strings | 47 |
| Distinct DOI groups after URL normalisation | 47 |
| Distinct author strings | 35 |
| Distinct source/table labels | 10 |
| Publication years | 24 (1994–2025) |
| Distinct IUPAC-name strings | 88 |
| Conservative text-normalised name keys | 85 |
| Distinct concentration values | 60 |

The 33 trailing `Unnamed` columns are entirely empty in this export. The 85 text keys are only a formatting triage result. They are **not** verified molecular identities and must not be used as final molecule-group identifiers.

## Measurement ranges and annotation coverage

| Variable | Minimum | Maximum |
|---|---:|---:|
| Pressure | 0.11 MPa | 14.96 MPa |
| Temperature | 271.85 K | 305.80 K |
| Concentration | 0.48 | 19.56 |

The concentration unit/definition must be interpreted using the paper and source records before feature engineering.

The `Conc. Bias` field is missing in 836 of 980 rows (85.3%). The populated entries comprise 112 `insoluble (sH)` and 32 `insoluble (sII)` annotations. Missing values must not be treated as negative labels.

## Uneven representation across sources and promoters

The five largest DOI groups are:

| DOI | Observations |
|---|---:|
| `10.1016/j.fluid.2008.02.006` | 164 |
| `10.1016/j.fluid.2014.11.018` | 42 |
| `10.1021/je200396x` | 42 |
| `10.1021/acs.jced.1c00388` | 40 |
| `10.1021/je00016a056` | 40 |

The five most represented IUPAC-name strings are:

| IUPAC name as supplied | Observations |
|---|---:|
| 2-Propanol | 69 |
| 1-Propanol | 68 |
| 1,4-Dioxane | 39 |
| 1,3-Dioxolane | 36 |
| 2-Methyl-2-propanol | 35 |

The largest DOI group contributes 16.7% of all observations. The most represented promoter name contributes 7.0%. These imbalances matter when interpreting grouped validation and per-source/per-molecule errors. They do not, by themselves, demonstrate leakage or invalidity.

## Repeated measurement-key candidates

A key based on text-normalised name, concentration, pressure, and temperature identifies **7 repeated-key groups involving 14 rows**:

- Six Pyrrolidine P–T points appear twice, with different source/table labels (`Table 1` and `Table 4.1`). Within each repeated pair the DOI strings match, but the first three pairs carry the 2021 journal-article DOI and the last three carry the 2020 Chulalongkorn thesis DOI. The paired rows also differ in year and author formatting.
- One Tetrahydropyran point appears twice at 5.56 mol%, 4.20 MPa, and 295.1 K, under `10.1016/j.jct.2015.08.034` and `10.1016/j.jct.2015.08.037`. The former is the relevant hydrate-equilibrium paper; the latter resolves to an unrelated paper on enthalpies of solution of C-alkylresorcin[4]arenes, making a DOI metadata error plausible.

These remain **candidate lineage/provenance issues**, not confirmed duplicates or approved metadata corrections. Matching conditions alone are insufficient to establish shared experimental lineage. See the [row-level review](measurement_lineage_review.md) and [candidate register](../data/metadata/measurement_lineage_candidates.csv). Primary-source comparison is required before assigning a shared `measurement_cluster_id`, correcting a DOI, or excluding any record.

## Reproducibility

The audit was run with the repository script:

```bash
python scripts/audit_data.py "data/raw/Park csv(1).csv" --out outputs/data_audit
```

The raw CSV is not committed to this repository. Place an authorised, unchanged copy in `data/raw/`, verify its checksum against the value above, and run the command to regenerate `summary.json`, repeated-key candidates, and the source/promoter frequency tables.

The audit script's name normalisation is deliberately conservative and must not be interpreted as structure resolution. Before molecule-held-out evaluation, resolve names to verified structures (preferably canonical isomeric SMILES), retain mapping evidence, and manually review ambiguous cases.

## What this result establishes

This audit establishes the table's structure, descriptive coverage, representation imbalance, and repeated-key candidates for the supplied CSV version. It does **not** establish:

- that all 86 structures reported in the Supplementary Information have been correctly reconciled to the 88 name strings;
- that repeated-key candidates are duplicate experiments;
- that every value matches its original publication;
- that pressure-stratified cross-validation is invalid;
- or any model accuracy, generalisation performance, or physical mechanism.

No model has been trained in this project at this stage.
