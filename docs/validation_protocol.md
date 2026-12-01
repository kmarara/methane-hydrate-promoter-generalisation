# Validation protocol (pre-analysis specification)

## Objective

Test whether pressure-stratified row-wise cross-validation provides an optimistic estimate of predictive performance relative to evaluation on unseen promoter molecules and unseen literature sources. The comparison is about the scope of generalisation being measured, not an assumption that the published evaluation is erroneous.

## Prediction target

Methane-hydrate equilibrium pressure in MPa. If the published target transformation is reproduced, train in log-pressure space and report predictions and errors after inverse transformation in MPa. Identify the metric space explicitly.

## Evaluation tracks

### A. Paper-aligned row-wise baseline

Implement pressure-quantile-stratified seven-fold cross-validation as described in the supplementary information, matching known details and documenting unspecified implementation choices. This is a paper-aligned reimplementation unless the authors' code and complete settings are obtained.

Audit molecule and measurement-cluster overlap across folds. In addition to the literal row-wise baseline, consider a duplicate-cluster-constrained sensitivity baseline if primary-source checking identifies repeated representations of the same measurement.

### B. Promoter-held-out validation

Assign all observations for a verified molecular identity to the same fold. No observation for a held-out molecule may occur in training. Chemical identity must be structure-verified; IUPAC-name string normalisation is not sufficient. Report molecule and observation counts, pressure distributions, and group-size imbalance per fold.

### C. Source-held-out validation

Assign all observations from a DOI to the same fold. Where primary-source checking confirms the same underlying measurement has been reproduced across multiple DOI records, link those source groups so the measurement cannot cross train/test boundaries. A DOI-held-out result tests unseen-publication transfer, not necessarily unseen-laboratory or unseen-protocol transfer.

### D. Optional joint holdout

Only after A-C are stable, consider a split that holds out both molecular identities and publication sources. Define the grouping graph and assignment algorithm before looking at performance. If connected components make a balanced seven-fold split infeasible, report that limitation and use a predeclared alternative rather than breaking groups.

The full split design, identifiers, leakage checks, and release gate are specified in [split_design.md](split_design.md).

## Provenance and leakage controls

Maintain distinct identifiers for observation, verified molecular identity, DOI source, and confirmed measurement lineage. Preserve original source fields unchanged.

- Fit imputation, scaling, feature selection, and learned transformations on each training fold only.
- Keep confirmed duplicate representations of the same measurement in the same fold.
- Do not use row-level random splitting for molecule- or source-held-out tracks.
- Ensure the target is not inadvertently included among input features.
- Report overlap diagnostics for molecule IDs, DOI values, and measurement clusters.
- Tune hyperparameters within the training portion of outer evaluation, or freeze them before evaluation.
- Use identical outer folds for all model comparisons.

## Metrics and uncertainty

At minimum report MAE and RMSE in MPa, with R-squared and its limitations stated for small or narrow-range test folds. If training in log space, also report log-space metrics. Preserve out-of-fold predictions and calculate pooled metrics from all held-out predictions; do not treat the arithmetic mean of fold R-squared values as pooled R-squared.

Report fold-level, per-molecule, and per-source error distributions. Examine whether results are dominated by a few heavily represented molecules or publications. If group assignment is stochastic, predeclare seeds and report variability across repeated assignments.

## Interpretation

Compare the row-wise, molecule-held-out, and source-held-out results. Investigate whether any performance gap is associated with chemical similarity, source concentration, repeated measurements, experimental-condition coverage, or pressure-range shift. A gap alone does not prove that the published model is invalid or identify a specific leakage mechanism.

Do not claim promoter/non-promoter classification: the supplied dataset consists of promoter observations and does not provide a labelled negative screening set. Do not extend conclusions to hydrate kinetics, gas uptake, cage occupancy, storage capacity, or other guest gases.

## Status

Protocol specified; implementation and results pending. No model has yet been trained in this repository.
