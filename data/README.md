# Data handling

## Source dataset

The starting dataset is Data S1 associated with Ok and Park (2026):

Ok, Y. & Park, Y. (2026). Data-driven discovery of methane hydrate promoters. *npj Computational Materials*, 12, 99. https://doi.org/10.1038/s41524-026-01978-2

The authors state that the curated data and code are available from the corresponding author on reasonable request. The supplementary information describes the processing and training protocol.

## Local placement

Place an obtained copy of Data S1 in `data/raw/`. Do not commit the source file until its redistribution terms and provenance have been checked. Keep the original file unchanged and record its SHA-256 checksum, acquisition date, and source.

## Derived data

All cleaned tables must be reproducible from scripts. Store derived, non-sensitive tables in `data/processed/` and document every transformation. Never silently overwrite the raw data.

## Audit items

- Verify row count, column names, units, and missingness.
- Reconcile chemical names to canonical molecular identities.
- Check repeated molecule/concentration/pressure/temperature records across DOI values.
- Investigate thesis/journal overlap and source provenance.
- Preserve the original row index as a source-record identifier.
