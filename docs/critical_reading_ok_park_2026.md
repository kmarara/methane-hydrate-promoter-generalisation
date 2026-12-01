# Critical reading memo: Ok and Park (2026)

**Paper:** Yusung Ok and Youngjune Park, “Data-driven discovery of methane hydrate promoters,” *npj Computational Materials* 12, 99 (2026). https://doi.org/10.1038/s41524-026-01978-2

**Purpose of this memo:** define what the paper establishes, what its reported validation does and does not establish, and the specific questions this repository will test. This is a methodological reading, not a claim that the published results are incorrect.

## What the study contributes

The authors assemble 980 methane-hydrate pressure–temperature observations for 86 promoter molecules and build a multimodal model using molecular fingerprints, molecular graphs, and tabular physicochemical/thermodynamic descriptors. Pressure is log-transformed and standardized. The tabular inputs include temperature, adjusted concentration, and composite temperature–concentration terms. The graph pathway uses atom and bond features; the model fuses the molecular and tabular representations for regression.

The paper reports pressure-stratified seven-fold cross-validation, R-squared values above 0.985, and RMSE within experimental uncertainty. It also reports a prospective ethylene sulfite test, with predicted and measured equilibrium pressures agreeing within approximately 1 MPa over the investigated temperature range, and structural evidence for structure-II hydrate formation.

These are important results: the work moves beyond fitting a single historical dataset and includes an experimental prospective test.

## What the reported validation establishes

The paper's stated cross-validation procedure is stratified seven-fold validation based on pressure. This is useful for distributing pressure regimes across folds and evaluating prediction on held-out observations drawn from the compiled dataset.

However, pressure stratification alone does not tell the reader whether all observations for a given promoter molecule were kept in one fold, or whether all observations from a publication were kept together. Those are different split constraints and answer different questions.

The accessible methods describe pressure-stratified seven-fold cross-validation and training-split fitting of the pressure transformation/scaling. They do not, in the description available to this project, specify promoter-grouped or DOI-grouped fold assignment. We should check the full Supplementary Information and author-provided code before making a definitive statement about the exact grouping implementation.

Therefore, our careful question is not “Did the authors leak data?” It is: **How does the reported pressure-stratified evaluation compare with explicitly molecule-held-out and source-held-out evaluation, once chemical identity and measurement provenance have been verified?**

## Important limits acknowledged by the authors

The paper itself identifies important scope limits:

- The training data comprise molecules that form true hydrates, so the model is not a classifier for deciding whether an arbitrary molecule is a promoter or non-promoter.
- The dataset is limited to methane hydrate; transfer to other guest gases or gas mixtures has not been demonstrated.
- The authors note sparse observations above 10 MPa and increased scatter in that region.

Our conclusions must remain within this scope. We are evaluating prediction of methane-hydrate equilibrium pressure, not hydrate kinetics, gas uptake, cage occupancy, storage capacity, or general promoter classification.

## Questions this project will answer

1. **Observation-level versus molecule-level transfer:** how much does performance change when every observation for a verified molecular structure is held out together?
2. **Publication transfer:** how does performance change when an entire DOI source is held out, with confirmed repeated measurements linked across sources?
3. **Chemical-space dependence:** are errors associated with structural dissimilarity from the training molecules, low promoter representation, or particular chemical families?
4. **Experimental-domain dependence:** do errors increase in sparsely represented pressure, temperature, or concentration regions?
5. **Data lineage:** do repeated representations of the same measurement materially affect the apparent performance?
6. **Practical applicability:** which molecule/condition regions are supported by the data, and where should predictions be treated as extrapolations?

These are questions, not assumed outcomes. The analysis plan and split rules must be fixed before comparing model scores.

## Proposed hypotheses and interpretation discipline

The primary hypothesis is that a row-wise split may produce more optimistic performance estimates than molecule-held-out evaluation when repeated observations of the same promoter are distributed across train and test folds. This is plausible but must be measured rather than presumed.

A source-held-out score could be better or worse than a molecule-held-out score. It depends on how chemical identities, measurement conditions, and publication sources overlap. Do not predict the direction in advance.

A lower score under grouped evaluation would show that the stricter task is harder for this dataset/model combination. It would not by itself prove intentional or accidental leakage in the original study. A similar score would support stronger transfer within the sampled chemical and experimental domain, but would not establish universal transfer to new chemical families, laboratories, guest gases, or operating conditions.

## Reproduction boundary

The original code is not publicly available in the paper's code-availability statement and is described as available from the corresponding author on reasonable request. Unless we obtain that implementation and its complete configuration, our work must be called a **paper-aligned reimplementation**, not an exact reproduction.

Record each implementation choice that cannot be confirmed from the paper or Supplementary Information. Keep the published architecture and reported hyperparameters distinct from any simplified baseline or alternative model we introduce.

## Primary source

Ok, Y. & Park, Y. (2026). Data-driven discovery of methane hydrate promoters. *npj Computational Materials*, 12, 99. https://doi.org/10.1038/s41524-026-01978-2
