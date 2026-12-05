# Chemical identity reconciliation

## Purpose

Data S1 contains 980 observations and 88 distinct IUPAC-name strings, while the paper reports 86 promoter molecules. The difference cannot be resolved by punctuation or case normalisation alone. This register begins the structure-level reconciliation needed before promoter-held-out evaluation.

## Register and current status

The promoter identity register preserves every original name string and its observation count. Structure fields are populated only where a PubChem record provides a matching name/structure reference.

- 88 distinct source name strings.
- 28 PubChem-supported structure records across 28 distinct InChIKeys.
- 3 additional spelling/capitalisation aliases marked as provisional candidates.
- 57 name strings unresolved.
- 638 observations covered by populated verified or provisional entries; 342 observations remain unresolved.

The 603 observations are not 603 independent molecules. Repeated measurements are why structure-based grouping is required.

## Initial structure matches

| Source name | PubChem CID | Canonical SMILES | InChIKey | Status |
|---|---:|---|---|---|
| 1-Propanol | 1031 | CCCO | BDERNNFJNOPAEC-UHFFFAOYSA-N | PubChem name match |
| 2-Propanol | 3776 | CC(C)O | KFZMGEQAYNKOFK-UHFFFAOYSA-N | PubChem name match |
| 1,4-Dioxane | 31275 | C1COCCO1 | RYHBNJHYFVUHQT-UHFFFAOYSA-N | PubChem name match |
| 1,3-Dioxolane | 12586 | C1COCO1 | WNXJIVFYUVYPPR-UHFFFAOYSA-N | PubChem name match |
| Cyclopentanone | 8452 | C1CCC(=O)C1 | BGTOWKSIORTVQH-UHFFFAOYSA-N | PubChem name match |
| 1,3,5-Trioxane | 8081 | C1OCOCO1 | BGJSXRVXTHVRSN-UHFFFAOYSA-N | PubChem name match |
| Methacrolein | 6562 | CC(=C)C=O | STNJBCKSHOAVAJ-UHFFFAOYSA-N | PubChem name match |
| Pyrrolidine | 31268 | C1CCNC1 | RWRDLPDLKQPQOW-UHFFFAOYSA-N | PubChem name match |
| Tetrahydropyran | 8894 | C1CCOCC1 | DHXVGJBLRPWPCS-UHFFFAOYSA-N | PubChem synonym match |
| 2-Methyl-2-propanol | 6386 | CC(C)(C)O | DKGAVHZHDRPRBM-UHFFFAOYSA-N | PubChem synonym match |
| Tetrahydrofuran | 8028 | C1CCOC1 | WYURNTSHIVDZCO-UHFFFAOYSA-N | PubChem synonym match |
| 4-Hydroxy-4-methyl-2-pentanone | 31256 | CC(=O)CC(C)(C)O | SWXVUIWOUIDPGS-UHFFFAOYSA-N | PubChem synonym match |
| Oxolan-2-ylmethanol | 7360 | C1CC(OC1)CO | BSYVTEYKTMYBMK-UHFFFAOYSA-N | PubChem IUPAC name match |
| Cyclohexylamine | 7965 | C1CCC(CC1)N | PAFZNILMFXTMIY-UHFFFAOYSA-N | PubChem synonym match |
| Cyclooctane | 9266 | C1CCCCCCC1 | WJTCGQSWYFHTAC-UHFFFAOYSA-N | PubChem name match |
| Cyclopentylamine | 2906 | C1CCC(C1)N | NISGSNTVMOOSJQ-UHFFFAOYSA-N | PubChem synonym match |
| 1,3-Dioxane | 10450 | C1COCOC1 | VDFVNEFVBPFDSB-UHFFFAOYSA-N | PubChem name match |
| Cyclopentanol | 7298 | C1CCC(C1)O | XCIXKGXIYUWCLL-UHFFFAOYSA-N | PubChem name match |
| Diethylamine | 8021 | CCNCC | HPNMFZURTQLUMO-UHFFFAOYSA-N | PubChem name match |
| Diisopropylamine | 7912 | CC(C)NC(C)C | UAOMVDZJSHZZME-UHFFFAOYSA-N | PubChem name match |
| Methylcyclohexane | 7962 | CC1CCCCC1 | UAEPNZWRGJTJPN-UHFFFAOYSA-N | PubChem name match |
| Propylene oxide | 6378 | CC1CO1 | GOOHAUXETOMSMM-UHFFFAOYSA-N | PubChem synonym match |
| Tetrahydrothiophene | 1127 | C1CCSC1 | RAOIDOHSFRTOEL-UHFFFAOYSA-N | PubChem synonym match |
| Cyclobutanone | 14496 | C1CC(=O)C1 | SHQSVMDWKBRBGB-UHFFFAOYSA-N | PubChem name match |
| Cyclohexane | 8078 | C1CCCCC1 | XDTMQSROBMDMFD-UHFFFAOYSA-N | PubChem name match |
| Cyclopentane | 9253 | C1CCCC1 | RGSFGYAAUTVSQA-UHFFFAOYSA-N | PubChem name match |
| Methylcyclopentane | 7296 | CC1CCCC1 | GDOPTJXRTPNYNR-UHFFFAOYSA-N | PubChem name match |
| Methyl cyclopentane | 7296 | CC1CCCC1 | GDOPTJXRTPNYNR-UHFFFAOYSA-N | Provisional PubChem synonym alias |
| 1,2-Epoxy-isobutane | 11208 | CC1(CO1)C | GELKGHVAFRCJNA-UHFFFAOYSA-N | PubChem synonym; NIST corroborated |

PubChem records: https://pubchem.ncbi.nlm.nih.gov/compound/1031, https://pubchem.ncbi.nlm.nih.gov/compound/3776, https://pubchem.ncbi.nlm.nih.gov/compound/31275, https://pubchem.ncbi.nlm.nih.gov/compound/12586, https://pubchem.ncbi.nlm.nih.gov/compound/8452, https://pubchem.ncbi.nlm.nih.gov/compound/8081, https://pubchem.ncbi.nlm.nih.gov/compound/6562, https://pubchem.ncbi.nlm.nih.gov/compound/31268, and https://pubchem.ncbi.nlm.nih.gov/compound/8894, https://pubchem.ncbi.nlm.nih.gov/compound/6386, https://pubchem.ncbi.nlm.nih.gov/compound/8028, https://pubchem.ncbi.nlm.nih.gov/compound/31256, https://pubchem.ncbi.nlm.nih.gov/compound/7360, https://pubchem.ncbi.nlm.nih.gov/compound/7965, https://pubchem.ncbi.nlm.nih.gov/compound/9266, and https://pubchem.ncbi.nlm.nih.gov/compound/2906, https://pubchem.ncbi.nlm.nih.gov/compound/10450, https://pubchem.ncbi.nlm.nih.gov/compound/7298, https://pubchem.ncbi.nlm.nih.gov/compound/8021, https://pubchem.ncbi.nlm.nih.gov/compound/7912, https://pubchem.ncbi.nlm.nih.gov/compound/7962, https://pubchem.ncbi.nlm.nih.gov/compound/6378, https://pubchem.ncbi.nlm.nih.gov/compound/1127, https://pubchem.ncbi.nlm.nih.gov/compound/14496, https://pubchem.ncbi.nlm.nih.gov/compound/8078, and https://pubchem.ncbi.nlm.nih.gov/compound/9253, and https://pubchem.ncbi.nlm.nih.gov/compound/7296, and https://pubchem.ncbi.nlm.nih.gov/compound/11208. The 1,2-epoxy-isobutane identity is independently corroborated by the NIST Chemistry WebBook: https://webbook.nist.gov/cgi/cbook.cgi?ID=558-30-5.

The 1.4-dioxane and lowercase tetrahydropyran rows are marked verified_alias_candidate. Their proposed structures match the corresponding PubChem records, but source spellings should be checked against the original literature before they are treated as final aliases.

## Validation

Run the following command from the repository root:

    python scripts/validate_identity_register.py data/metadata/promoter_identity_register.csv

The script uses RDKit to parse populated SMILES strings, recalculate InChIKeys, and check molecule-ID/structure consistency. A successful software check establishes internal structure-string consistency only. It does not establish that a PubChem record is the chemical intended by the experimental source.

## Rules before modelling

1. Preserve every source name exactly as supplied.
2. Do not use name-normalised strings as molecule IDs.
3. Assign final molecule IDs from structure-verified InChIKeys, retaining stereochemistry where relevant.
4. Keep unresolved and provisional mappings out of the primary molecule-held-out benchmark.
5. Review stereochemistry, mixtures, salts, and ambiguous names against original source papers.
6. Record evidence and reviewer decisions for every alias merge.

This is an initial reconciliation pass, not a completed identity audit. The next work is to resolve the remaining names, prioritising methylcyclopentane spelling variants, the ambiguous 1,2-epoxy-isobutane label, and stereochemically specified compounds, then investigate less frequent entries.
