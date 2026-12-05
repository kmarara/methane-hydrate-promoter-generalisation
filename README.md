# Methane Hydrate Promoter Model: Reproducibility and Generalisation

This project examines how well machine-learning models predict methane-hydrate equilibrium pressure from promoter molecular structure and experimental conditions, especially when predictions are required for molecules or literature sources absent from training data.

**Starting study:** Ok, Y. & Park, Y. (2026). [Data-driven discovery of methane hydrate promoters](https://doi.org/10.1038/s41524-026-01978-2). *npj Computational Materials*, 12, Article 99.

The paper reports 980 pressure-temperature observations from 86 promoter molecules.

## Research question

How do predictive-performance estimates change when evaluation moves from the paper's pressure-stratified seven-fold cross-validation to tests that hold out entire promoter molecules or literature sources?

This is an extension of the published evaluation, not an assumption that the original study is flawed.

## What has been completed

- Structural audit of the supplied Data S1 CSV, including missingness, source coverage, name-string variation, and repeated measurement-key candidates.
- A written protocol for paper-aligned, promoter-held-out, and DOI-source-held-out evaluation.
- A documented reconstruction of the model components and the implementation details that remain unavailable from the paper and Supplementary Information.

**No model has been trained and no predictive performance has been measured.** The current work is a data audit and research-protocol stage.

## Start here

1. [Data S1 audit results](docs/data_audit_results.md): descriptive findings from the supplied 980-row CSV.
2. [Validation protocol](docs/validation_protocol.md): the planned evaluation tracks and controls.
3. [Split design](docs/split_design.md): molecule, source, and measurement-lineage grouping rules.
4. [Critical reading memo](docs/critical_reading_ok_park_2026.md): what the paper establishes and the questions this project will test.
5. [Paper-aligned reconstruction](docs/paper_aligned_reconstruction.md): known model details and unresolved implementation settings.
6. [Audit script](scripts/audit_data.py): reproducible structural checks.
7. [Chemical identity reconciliation](docs/chemical_identity_reconciliation.md): initial PubChem-backed promoter identity register and validation procedure.
8. [Promoter identity register](data/metadata/promoter_identity_register.csv): source names, observation counts, structure identifiers, and mapping status.
9. [Identity register validator](scripts/validate_identity_register.py): RDKit checks for SMILES and InChIKey consistency.
10. [Measurement-lineage review](docs/measurement_lineage_review.md): row-level assessment of seven repeated-key candidate groups.
11. [Measurement-lineage candidate register](data/metadata/measurement_lineage_candidates.csv): the 14 source rows and their paired metadata.

## Evaluation plan

1. Verify the input dataset and preserve source provenance.
2. Reconcile promoter names to verified chemical structures and investigate repeated-record lineage.
3. Implement the reported pressure-stratified seven-fold procedure as a paper-aligned baseline, documenting unspecified choices.
4. Evaluate promoter-held-out generalisation, keeping all observations for each verified molecular identity in one fold.
5. Evaluate DOI-source-held-out generalisation, keeping all observations from a source together and linking confirmed repeated measurements across sources.
6. Compare errors, fold composition, and overlap diagnostics without presuming which evaluation will perform worse.

## Scope and boundaries

- **Target:** methane-hydrate equilibrium pressure in MPa.
- **Not in scope:** hydrate formation kinetics, gas uptake, cage occupancy, storage capacity, or promoter/non-promoter classification.
- The supplied dataset contains promoter observations and does not provide a labelled non-promoter set.
- The paper states that code is available from the corresponding author on reasonable request. Until the original implementation and complete settings are obtained, any implementation here will be called a **paper-aligned reimplementation**, not an exact reproduction.
- The 23 base tabular descriptors and adjusted-concentration definition are unresolved in the supplied Supplementary Information. They will not be guessed.

## Reproducibility and data handling

- Preserve the source dataset unchanged and record its checksum.
- Do not commit the raw Data S1 CSV until redistribution terms are confirmed. See [data handling](data/README.md).
- Keep observation, verified molecule, DOI source, and confirmed measurement-lineage identifiers separate.
- Verify chemical identities before molecule-level splitting.
- Fit preprocessing only on each training fold.
- Fix and record random seeds and software versions.
- Report molecule and source overlap for every split.
- Keep confirmed repeated representations of the same underlying experiment together.

## Current limitations

The repository contains documentation and exploratory audit code, not a trained model. Chemical identities and repeated-record provenance still require primary-source verification. The full multimodal model cannot be faithfully reconstructed without missing descriptor definitions and configuration details. A simpler baseline may be implemented separately once its inputs and scope are clearly specified.
