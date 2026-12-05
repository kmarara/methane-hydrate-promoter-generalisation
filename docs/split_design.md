# Split design and leakage analysis

## Why three identifiers are required

The table contains observations, but an observation is not necessarily an independent piece of evidence. A defensible evaluation must distinguish:

1. **Molecular identity**: the verified chemical structure associated with a promoter name.
2. **Publication source**: the DOI and source record from which the row was transcribed.
3. **Measurement lineage**: whether two rows refer to the same underlying experimental result, including a result repeated in a thesis, article, review, or supplementary table.

These identifiers answer different questions. Grouping by molecule tests transfer to an unseen promoter structure. Grouping by DOI tests transfer to an unseen publication. Grouping known duplicate representations by measurement lineage prevents the same reported result appearing on both sides of a split.

A DOI is not proof of experimental independence. Conversely, two papers reporting the same molecule do not automatically report the same experiment. Lineage links must be supported by source inspection, not inferred from matching numbers alone.

## Analysis unit and immutable identifiers

Retain the original row index as `observation_id`. Never overwrite the raw name, DOI, concentration, pressure, temperature, or source label.

Create separate reviewed fields in a derived table:

- `molecule_id`: stable identifier assigned from a verified structure, not from a name string.
- `source_id`: normalised DOI, with unresolved or missing DOI values explicitly flagged.
- `measurement_cluster_id`: identifier linking rows confirmed to represent the same underlying measurement.
- `identity_status` and `lineage_status`: reviewed states such as verified, probable, unresolved, or rejected.

Do not silently convert unresolved values into unique independent groups. Report how many rows and groups remain unresolved and exclude them from the corresponding grouped evaluation until resolved.

## Evaluation tracks

### Track A: paper-aligned row-wise baseline

Reconstruct the reported pressure-quantile-stratified seven-fold procedure as closely as the available methods allow. Preserve the exact implementation details that are known, and label any unspecified choices as implementation decisions. This is a comparison baseline, not evidence of chemical generalisation.

Before fitting, audit whether the same `molecule_id` or `measurement_cluster_id` occurs across folds. The baseline may intentionally allow molecule overlap to reflect row-wise validation, but duplicate representations of the same measurement should not be allowed to cross folds in the primary leakage-controlled baseline. If this constraint changes the split materially, report both the literal paper-aligned split and the duplicate-cluster-constrained sensitivity result.

### Track B: promoter-held-out

All observations for a verified `molecule_id` must be assigned to one fold. No observation for a test-fold molecule may appear in training.

Use a group-aware splitter. Pressure balance is secondary to the group boundary: never break a molecule group merely to improve pressure-bin balance. Report per-fold molecule counts, row counts, pressure distributions, and the largest group sizes. Repeat group assignment over predeclared seeds if the splitter is stochastic, retaining identical folds for all model comparisons.

This evaluates generalisation to molecular structures absent from training. It does not establish transfer to new chemical families unless structural similarity and scaffold-level separation are separately examined.

### Track C: source-held-out

All rows from a source DOI must be assigned to one fold. Where primary-source checking confirms that multiple DOI records reproduce the same underlying measurement, link those source groups for this evaluation so that the measurement cluster cannot cross train/test boundaries.

A DOI-held-out result estimates transfer to an unseen publication in this dataset. It does not automatically establish transfer to a new laboratory, research group, apparatus, or experimental protocol. Those require additional provenance labels and enough independent groups to test.

### Track D: optional joint holdout

Consider a joint molecule-and-source holdout only after Tracks A-C are implemented and audited. The assignment must prevent both test molecules and test sources from appearing in training. Because molecule-source relationships can form a connected graph, the resulting indivisible components may be large and folds may become imbalanced. If a valid seven-fold partition is not feasible, do not force one. Report the component structure and use a clearly defined alternative, such as repeated group holdouts or leave-one-component-out evaluation.

## Pressure stratification without breaking groups

Pressure bins are useful for diagnosing distribution shift, but they do not override grouping constraints. For group-held-out tracks:

- use group-aware stratification where feasible;
- inspect pressure distributions after assignment;
- report per-fold minimum, median, maximum, and quantiles;
- report the number of groups and rows in each fold;
- do not move individual rows between folds to improve balance.

If one group dominates the dataset or occupies a narrow pressure range, disclose the limitation rather than creating leakage to make folds look balanced.

## Duplicate and lineage sensitivity analysis

For every proposed duplicate cluster, preserve the evidence and decision. At minimum distinguish:

- confirmed same measurement;
- probable same measurement, pending source confirmation;
- similar conditions but independent experiment;
- unresolved.

The primary analysis should keep confirmed duplicate representations together. Run a sensitivity analysis excluding duplicate representations while retaining one traceable representative, and compare the conclusions. Do not deduplicate solely because rounded pressure and temperature values match.

## Model and metric controls

- Keep the prediction target out of the feature matrix.
- Fit imputation, scaling, feature selection, and any learned transformations on training data only within each fold.
- Do not calculate global target-derived bins or statistics using held-out labels in a way that affects model fitting. Split construction may use the target only for the predeclared stratification procedure; it must not leak test targets into preprocessing or tuning.
- Tune hyperparameters only inside the training portion of each outer split, or freeze them before outer evaluation.
- Use the same outer folds for all model variants.
- Preserve out-of-fold predictions with observation, molecule, source, and measurement-cluster identifiers.

Report MAE and RMSE in MPa, and R-squared with clear caveats for small or narrow-range test folds. If training on log-pressure, also report log-space metrics and calculate physical-unit metrics after inverse transformation. Calculate pooled metrics from all out-of-fold predictions, then report fold-level and group-level distributions. Do not average fold R-squared values as though they were equivalent to pooled R-squared.

## Interpretation questions

The analysis should answer more than whether one score is larger:

1. How much does performance change from row-wise to molecule-held-out evaluation?
2. Is the change consistent across folds and random group assignments?
3. Are errors concentrated in particular molecules, structural families, sources, concentration ranges, or pressure regions?
4. Does source-held-out performance differ from molecule-held-out performance, and what does that imply about publication-specific information?
5. Are any apparent gains explained by duplicate measurement representations or a small number of heavily represented promoters?
6. Which regions of chemical and experimental space are unsupported by the dataset?

A performance gap is evidence about the limits of the validation design and dataset coverage. It is not, by itself, proof that the published model is invalid or that any particular feature caused leakage.

## Release gate before model evaluation

Do not run the promoter-held-out or source-held-out benchmark until:

- molecular identities used for grouping have been structure-verified;
- DOI strings have been normalised and unresolved sources flagged;
- candidate repeated measurements have been checked against primary sources;
- fold assignment code has tests for group non-overlap and deterministic reproducibility;
- the split manifest can be regenerated and audited independently.
