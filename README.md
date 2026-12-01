# Methane Hydrate Promoter Model: Reproducibility and Generalisation

This project investigates how reliably machine-learning models predict methane-hydrate equilibrium pressure from promoter molecular structure and experimental conditions.

Starting study: Ok, Y. & Park, Y. (2026). "Data-driven discovery of methane hydrate promoters." *npj Computational Materials*, 12, 99. https://doi.org/10.1038/s41524-026-01978-2

The paper reports 980 pressure-temperature observations from 86 promoter molecules.

## Research question

**Does pressure-stratified random cross-validation overestimate predictive performance compared with validation that holds out entire promoter molecules or literature sources?**

A random row split can place observations for the same molecule, or measurements from the same publication, in both training and test sets. Promoter-held-out and source-held-out evaluation test more demanding forms of transfer.

## Evaluation plan

1. Audit the Data S1 table, chemical identities, and source provenance.
2. Reimplement the paper's stated pressure-quantile-stratified seven-fold validation as a paper-aligned baseline.
3. Evaluate promoter-held-out generalisation, grouping all observations for a verified molecular identity.
4. Evaluate source-held-out generalisation, grouping all observations from a DOI.
5. Compare errors and document fold composition and overlap diagnostics.

## Scope

- Target: methane-hydrate equilibrium pressure.
- Not in scope: hydrate formation kinetics, gas uptake, cage occupancy, storage capacity, or promoter/non-promoter classification.
- The dataset consists of reported promoter observations and does not provide a labelled non-promoter set.
- The paper states that code is available from the corresponding author on reasonable request. Until the original implementation and complete settings are obtained, our baseline will be described as a reimplementation, not an exact reproduction.

## Current status

**Data audit and protocol specification.** The preliminary audit is documented in [docs/preliminary_data_audit.md](docs/preliminary_data_audit.md), the validation plan is in [docs/validation_protocol.md](docs/validation_protocol.md), the detailed grouping and leakage design is in [docs/split_design.md](docs/split_design.md), and the paper-specific research questions are in [docs/critical_reading_ok_park_2026.md](docs/critical_reading_ok_park_2026.md), and the feature/architecture reconstruction with unresolved settings is in [docs/paper_aligned_reconstruction.md](docs/paper_aligned_reconstruction.md). The exploratory audit script is [scripts/audit_data.py](scripts/audit_data.py).

No model has been trained and no predictive performance has been measured yet.

## Data

Do not commit the raw Data S1 file until its redistribution terms have been checked. See [data/README.md](data/README.md) for handling instructions.

## Reproducibility principles

- Preserve source data unchanged and record checksums.
- Keep observation-to-source provenance.
- Verify chemical identities before molecule-level splitting.
- Fit preprocessing only on each training fold.
- Fix and record random seeds and software versions.
- Report molecule and source overlap for every split.
- Keep repeated representations of the same underlying experiment together.
