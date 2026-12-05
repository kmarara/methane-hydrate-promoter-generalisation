# Measurement-lineage candidate review

## Purpose

The Data S1 audit identified seven repeated-key groups involving 14 rows. This review inspects the row-level metadata and available publication records. It does not yet confirm that any pair is the same underlying experiment, and it does not authorize dropping rows.

## Pyrrolidine: six exact repeated-key groups

All six pairs have the same promoter, concentration (5.56 mol%), pressure, and temperature. Each pair contains one row labelled \`Table 1\`, attributed to Siravich Junthong et al. (2021), and one row labelled \`Table 4.1\`, attributed to Siravich Junthong (2020).

| Candidate | Pressure (MPa) | Temperature (K) | Table 1 / Table 4.1 |
|---|---:|---:|---|
| PYR-01 | 1.86 | 282.8 | source rows 844 / 845 |
| PYR-02 | 3.17 | 287.3 | source rows 846 / 847 |
| PYR-03 | 4.35 | 289.9 | source rows 848 / 849 |
| PYR-04 | 5.90 | 292.6 | source rows 850 / 851 |
| PYR-05 | 7.09 | 293.8 | source rows 852 / 853 |
| PYR-06 | 8.48 | 295.2 | source rows 854 / 855 |

The DOI metadata is inconsistent across the series: the first three pairs carry the journal-article DOI (10.1016/j.jngse.2021.104322), while the last three pairs carry the thesis DOI (10.58837/CHULA.THE.2020.360). In every pair, the two rows nevertheless share the same DOI string despite having different source-table labels and publication years.

The [official Chulalongkorn ETD record](https://digital.car.chula.ac.th/chulaetd/272/) confirms that Siravich Junthong's 2020 master's thesis has the title *Pyrrolidine as a Promoter for Methane Hydrate Formation: Comparative Study on the Thermodynamics, Kinetics, and Morphology with Tetrahydrofuran*, and lists DOI 10.58837/CHULA.THE.2020.360. The [2021 journal article](https://doi.org/10.1016/j.jngse.2021.104322) by Junthong and co-authors has the closely corresponding title *Effects of pyrrolidine on methane hydrate formation: Thermodynamic, kinetic, and morphology perspectives* and DOI 10.1016/j.jngse.2021.104322.

These facts make thesis/article reuse a plausible explanation, but they do not prove that the two tables contain the same source data. The original thesis PDF and journal article table must be compared before the six pairs are assigned a shared measurement-lineage identifier.

## Tetrahydropyran: one DOI-metadata candidate

Two rows match exactly at 5.56 mol%, 4.20 MPa, and 295.1 K. Both are attributed to Hassan Pahlavanzadeh and Table 2:

- Source row 923: DOI 10.1016/j.jct.2015.08.034.
- Source row 924: DOI 10.1016/j.jct.2015.08.037.

DOI [10.1016/j.jct.2015.08.034](https://doi.org/10.1016/j.jct.2015.08.034) is the 2016 *Journal of Chemical Thermodynamics* paper *Clathrate hydrate formation in (methane, carbon dioxide or nitrogen + tetrahydropyran or furan + water) system: Thermodynamic and kinetic study*. It reports hydrate dissociation data for methane/CO2/N2 with tetrahydropyran or furan.

DOI [10.1016/j.jct.2015.08.037](https://doi.org/10.1016/j.jct.2015.08.037) is a different 2016 *Journal of Chemical Thermodynamics* paper on enthalpies of solution of C-alkylresorcin[4]arenes in alcohols. It is not a methane-hydrate paper. This makes the second DOI a strong candidate for a transcription or metadata error, rather than evidence of a second independent experiment.

The exact row match and same author/table label strengthen that interpretation, but the source table must still be checked. Do not silently replace the DOI or delete either row.

## Recommended treatment

1. Preserve all 14 rows in the raw data.
2. Keep these seven groups in a candidate-lineage register, separate from the raw observations.
3. Do not treat repeated candidates as independent observations in any final split until primary-source comparison is complete.
4. If a pair is confirmed to represent the same underlying measurement, assign a shared \`measurement_cluster_id\` and keep the cluster in one fold. Do not automatically discard one representation.
5. If a DOI is confirmed erroneous, record the correction in a separate provenance-correction field with the original DOI preserved.

## Current conclusion

The six pyrrolidine pairs are strong candidate duplicates or cross-document repetitions, with DOI attribution inconsistencies that need resolution. The tetrahydropyran pair is a strong candidate DOI transcription error because one DOI resolves to an unrelated paper. None of the seven groups is yet marked as a confirmed duplicate or corrected source record.
