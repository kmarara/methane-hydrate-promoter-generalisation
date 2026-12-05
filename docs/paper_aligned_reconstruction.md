# Paper-aligned reconstruction: features, architecture, and unresolved settings

**Reference:** Ok, Y. & Park, Y. (2026), “Data-driven discovery of methane hydrate promoters,” *npj Computational Materials* 12, 99. DOI: https://doi.org/10.1038/s41524-026-01978-2

**Primary technical source:** Supplementary Information, Section 1.1–1.12, especially Sections 1.2–1.9.

**Status:** documentary reconstruction from the article and supplied Supplementary Information. This is not an implementation and not an exact reproduction.

## 1. Data objects and prediction target

The paper describes three synchronized inputs per experimental observation:

| Input | Published description | Reconstruction status |
|---|---|---|
| Fingerprint | Binary vector of length 2,215: Morgan circular fingerprint (2,048 bits, radius 2) concatenated with MACCS keys (167 bits) | Representation and dimensions specified; software version and fingerprint options need confirmation |
| Molecular graph | Directed graph; 36 atom features and 12 bond features; each undirected bond duplicated as antiparallel directed edges | Broad feature families specified; exact one-hot category vocabularies and feature ordering not fully enumerated |
| Tabular vector | 27 features: 23 base descriptors plus four thermodynamic composites | Total dimension and four composites specified; 23 base descriptors and adjusted-concentration definition unresolved |
| Target | Equilibrium pressure in MPa, transformed to natural log and standardized | Formula specified; training-fold mean and standard deviation are fitted separately |

The target is methane-hydrate equilibrium pressure. The project must not silently add pressure as an input feature: pressure is the prediction target. Temperature and concentration are experimental inputs.

## 2. Fingerprint tower

The stated molecular fingerprint is:

- Morgan circular fingerprint: 2,048 bits, radius 2.
- MACCS structural keys: 167 bits.
- Concatenated length: 2,215 bits.

The Supplementary Information calls the representation a binary SMILES fingerprint. The exact toolkit, toolkit version, chirality setting, bond-type settings, and treatment of salts/tautomers are not specified in the extracted protocol. These choices can change bits and must be logged in our implementation.

**Reconstruction decision:** use RDKit only as a documented implementation choice if the authors' code cannot be obtained. Do not describe it as byte-for-byte identical to the authors' fingerprint pipeline without confirmation.

## 3. Molecular graph tower

### Atom attributes

The Supplementary Information specifies 36 atom features covering:

- atom type;
- degree;
- hybridization;
- aromaticity;
- ring membership;
- formal charge (one-hot encoded);
- number of hydrogens;
- valence;
- Pauling electronegativity;
- Gasteiger partial charge;
- scaled atomic mass.

Three-dimensional coordinates are generated using ETKDG distance geometry followed by UFF minimization.

### Bond attributes

Each directed bond has 12 features covering bond type, conjugation, ring membership, and stereochemical configuration. Each undirected bond is represented by two directed edges.

### Unresolved graph details

The SI does not fully enumerate the one-hot category vocabularies, feature ordering, unknown-category handling, coordinate use in the neural network, conformer count/selection, ETKDG seed, UFF convergence settings, or how failed conformer generation is handled.

**Important distinction:** coordinates are stated to be generated, but the written TransformerConv equations describe node and edge features. We must inspect the actual code or ask the authors whether coordinates are used downstream or only generated as part of preprocessing.

## 4. Tabular tower: the critical unresolved area

The 27-dimensional vector is described as 23 base descriptors plus four composites:

| Feature | Published definition | Status |
|---|---|---|
| invT | 1 / T | Defined |
| T2 | T * T | Defined |
| TxAdjC | T * Cadj | Formula defined; Cadj unresolved |
| invTxAdjC | Cadj / T | Formula defined; Cadj unresolved |

The SI does **not** enumerate the 23 base descriptors in the supplied version, nor does it define the calculation of adjusted concentration (Cadj). The main article and SI identify temperature, concentration, and physicochemical descriptors in general, but this is insufficient to reconstruct all 27 columns.

This is not a minor documentation gap. If Cadj is calculated using a phase-dependent correction, concentration-bias annotation, or other rule, a guessed formula would alter the physical meaning of the model input. We must not substitute raw concentration for adjusted concentration without evidence.

### Required author clarification

Request:

1. The complete ordered list of 23 base tabular descriptors, including units and source.
2. The exact formula and units for adjusted concentration Cadj, including treatment of different hydrate phases or concentration-bias annotations.
3. Whether any descriptor is calculated from pressure or other target-derived information.
4. The exact order of all 27 columns and the handling of missing/invalid values.

Until these are known, the full tabular tower cannot be faithfully reconstructed.

## 5. Target transformation and scaling

The SI defines:

- y = ln(max(P, 10^-9))
- y_scaled = (y - mean_train) / std_train
- inverse transform: P_pred = exp(std_train * y_pred_scaled + mean_train)

The mean and standard deviation are estimated on the training partition only.

The 27 tabular descriptors are min-max scaled using parameters fitted on the training partition only. Validation/test data are transformed with those fitted parameters.

For every fold, persist the fitted target and tabular scaler parameters. Do not fit any scaler globally before splitting.

## 6. Neural architecture

The described model has three parallel representations:

1. Fingerprint projection: 2,215-bit vector mapped to a latent vector.
2. Graph encoder: stack of TransformerConv layers with edge-aware attention, followed by global mean pooling.
3. Tabular projection: 27-dimensional scaled vector mapped to a latent vector.

The three embeddings are concatenated and passed to a residual MLP prediction head with layer normalization and dropout. The output is one scalar in standardized log-pressure space.

Activation details in the SI:
- GELU is the default activation for fingerprint and tabular projections and the prediction head, unless otherwise noted.
- ReLU is specified after graph TransformerConv layers.
- Final regression layer is linear.

### Architecture parameters not numerically disclosed in the SI text

The mathematical description uses configuration symbols but does not provide their numerical values in the supplied SI:

- number of TransformerConv layers (L);
- number of graph attention heads (H);
- graph hidden/output dimensions;
- projection dimension (PROJECTION_DIM);
- number and widths of residual MLP layers;
- dropout probabilities;
- residual-connection configuration where dimensions differ.

These are required for faithful architecture reconstruction. Do not choose arbitrary values and label the result an exact reproduction.

## 7. Loss, optimizer, and training protocol

| Setting | Stated in SI | Missing or unclear |
|---|---|---|
| Loss | Huber loss; threshold delta = 1 | Confirm reduction and implementation details |
| Optimizer | AdamW | Learning rate, weight decay, betas, epsilon not numerically listed |
| Schedule | One-Cycle; linear warmup and cosine annealing | Maximum LR, warmup fraction, total step calculation not listed |
| Gradient clipping | L2 norm capped at 5 | Clipping implementation otherwise unspecified |
| Epochs | Loss-curve panels span 0–200 epochs | Whether every fold ran exactly 200 epochs, early stopping, checkpoint selection |
| Batch size | Not specified | Required |
| Randomness | Seeds fixed for numerical libraries | Actual seed values and deterministic settings not listed |
| Validation | Stratified 7-fold by empirical pressure quantiles | Number/edges of quantile bins and exact fold randomisation not specified |
| Metrics | Standardized-space validation MSE; physical-unit MAE, RMSE, R-squared | Exact aggregation and checkpoint-selection details need confirmation |

The final model is described as retrained on the full dataset after cross-validation, with weights and fitted scalers stored.

## 8. Reproduction boundary

The code availability statement says the code is not publicly available and is available from the corresponding author on reasonable request. The dataset is likewise described as available from the corresponding author on reasonable request, although Data S1 was supplied with the Supplementary Information in our working materials.

Therefore:

- Our work should be called a **paper-aligned reimplementation** unless the original code and complete configuration are obtained.
- We can implement the clearly specified transformations and architecture components.
- We must not invent the 23 tabular descriptors, Cadj, hidden dimensions, dropout, batch size, or learning-rate settings.
- Any alternative choices must be labelled as our implementation decisions and assessed separately.

## 9. Prioritised author questions

The highest-value clarification request is not a broad request for “the code” alone. Ask for the minimal information that blocks faithful reconstruction:

1. The ordered 23 base tabular features and exact adjusted-concentration formula.
2. The configuration file or numerical values for graph layers/heads, projection dimension, MLP widths, dropout, batch size, learning rate, weight decay, and One-Cycle parameters.
3. The exact atom/bond feature vocabularies and fingerprint-generation settings.
4. The fold construction details: pressure quantile bin count/edges, seed values, and checkpoint selection.
5. Whether generated 3D coordinates enter the model or are only part of preprocessing.

## 10. Implementation gates

Do not start the full multimodal reproduction until:

- the 23 base features and Cadj have been clarified or explicitly replaced by a clearly labelled alternative feature set;
- chemical identities are reconciled and canonical structures are recorded;
- graph and fingerprint generation settings are versioned and tested;
- the model configuration is either obtained or its deviations are declared;
- split manifests and train-only preprocessing tests pass.

A simpler baseline using only verified molecular fingerprints and explicitly available experimental conditions can be developed earlier, but it must be presented as a separate baseline, not as the published model.
