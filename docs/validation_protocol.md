# Validation protocol (pre-analysis specification)

## Objective

Test whether pressure-stratified random cross-validation provides an optimistic estimate of predictive performance relative to validation on unseen promoter molecules and unseen literature sources.

## Prediction target

Methane-hydrate equilibrium pressure in MPa. If the published target transformation is reproduced, model in log-pressure space and report predictions and errors after inverse transformation in MPa. Metrics must be computed in clearly identified spaces.

## Evaluation tracks

### A. Paper-aligned row-wise baseline

Implement stratified seven-fold cross-validation using empirical quantile bins of raw pressure, matching the supplementary information as closely as possible. Record exact binning, fold construction, random seed, and all preprocessing. This is a paper-aligned reimplementation unless the authors' code and complete settings are obtained.

### B. Promoter-held-out validation

Assign all observations belonging to one canonical molecular identity to the same fold. No observation for a held-out molecule may occur in training. Report molecule counts and observation counts per fold.

### C. Source-held-out validation

Assign all observations from a given source DOI to the same fold. No observation from a held-out DOI may occur in training. Report DOI counts and observation counts per fold.

### D. Optional joint holdout

Only after A-C are stable, consider a stricter split that holds out both molecular identities and sources. Define the assignment algorithm before evaluating model performance.

## Leakage controls

- Fit all data-dependent transformations on each training fold only.
- Keep duplicate/overlapping observations in the same fold where their provenance indicates shared underlying measurements.
- Do not use row-level random splitting for the promoter/source holdout tracks.
- Ensure the target is not inadvertently included among input features.
- Report overlap diagnostics for molecule IDs, DOI values, and exact/near-duplicate measurement keys.

## Metrics

At minimum report MAE, RMSE, and R-squared in MPa on held-out observations, alongside log-pressure metrics if the model is trained in log space. Aggregate out-of-fold predictions before calculating overall metrics. Also report per-molecule and per-source error distributions so large groups do not conceal poor transfer to smaller groups.

## Reproducibility and interpretation

Fix and record seeds, software versions, fold assignments, and model configuration. Distinguish the reproduced baseline from an approximate reimplementation. Do not interpret better row-wise performance as evidence of generalisation to unseen molecules or sources. Do not claim promoter/non-promoter classification because the supplied data are promoter observations, not a labelled positive/negative screening set.

## Status

Protocol specified; implementation and results pending. No model has yet been trained in this repository.
