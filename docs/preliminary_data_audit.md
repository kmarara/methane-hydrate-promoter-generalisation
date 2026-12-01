# Preliminary Data S1 Audit

**Audit status:** exploratory, not yet chemically reconciled.  
**Input file:** `Park csv(1).csv`, supplied for this project.  
**SHA-256:** `f78f3755c3b607f41cac0eea8b1bb51700a052a0829ab2532c45294da0a915c5`

## Basic structure

- 980 observations and 43 columns in the CSV export.
- The first 10 columns contain data; columns 11-43 are entirely empty and should be dropped only in a derived working table.
- 980 unique row indices (1-980).
- 47 distinct DOI strings, 35 author strings, 10 distinct source/table labels, and 24 distinct publication years.
- Publication years span 1994-2025.
- Pressure spans 0.11-14.96 MPa.
- Temperature spans 271.85-305.80 K.
- Concentration spans 0.48-19.56, with 60 distinct recorded values. The concentration unit/definition must be confirmed from the paper and source records before feature engineering.
- 836/980 rows have no value in `Conc. Bias`. The 144 populated values use inconsistent capitalisation; case-normalisation gives 112 `insoluble (sH)` and 32 `insoluble (sII)` labels.

## Molecular identity warning

The CSV contains 88 distinct IUPAC-name strings. A simple punctuation/whitespace/case normalisation reduces this to 85 distinct strings. The supplementary information reports 86 unique canonical SMILES.

These counts are not yet reconciled. Name-string normalisation is not a chemical identity procedure: different names may refer to the same structure, and similar names can conceal distinct structures. Before group splitting, map every name to a verified molecular structure and canonical isomeric SMILES, retain the mapping evidence, and manually review unresolved cases. Do not force the CSV count to 86.

## Provenance and repeated records

The dataset spans 47 DOI strings. Some molecules occur in multiple publications, so molecule-held-out and source-held-out evaluation are different tests.

A preliminary key check found repeated Pyrrolidine records at the same concentration, pressure, and temperature under the same DOI, but with different table labels (`Table 1` and `Table 4.1`). Six matching P-T points are affected. This may be a repeated transcription of the same underlying measurements, not six independent experiments. Preserve all rows in the raw data and resolve their provenance before modelling.

A separate repeated Tetrahydropyran point appears at 5.56 concentration, 4.20 MPa, and 295.10 K under two DOI strings (`10.1016/j.jct.2015.08.034` and `10.1016/j.jct.2015.08.037`). This requires primary-source checking to determine whether the same measurement has been reused or independently reproduced.

## Immediate implications for validation

1. Do not split rows until molecular identities and repeated-record provenance are reviewed.
2. Keep all rows for a verified molecular identity together in promoter-held-out folds.
3. Keep all observations from a DOI together in source-held-out folds, after normalising DOI strings.
4. For records identified as the same underlying experiment, keep them together in every split and report a sensitivity analysis with and without duplicate representations.
5. Do not interpret the `Conc. Bias` missingness as a negative label. It is mostly unrecorded, not evidence of absence.

## What this audit does not establish

This is a structural and consistency audit only. It does not establish that every reported value matches its original publication, that all 86 reported structures are represented correctly, or that the source dataset is scientifically independent. No model was trained and no performance metric was calculated.
