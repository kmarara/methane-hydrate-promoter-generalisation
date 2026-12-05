"""Validate a promoter-name to chemical-structure register using RDKit."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import pandas as pd
from rdkit import Chem
from rdkit.Chem import inchi

REQUIRED = {"original_name", "observations", "molecule_id", "pubchem_cid",
            "canonical_smiles", "inchikey", "mapping_status", "evidence_url"}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("register", type=Path)
    parser.add_argument("--out", type=Path, default=Path("outputs/identity_register_audit.json"))
    args = parser.parse_args()
    frame = pd.read_csv(args.register, keep_default_na=False)
    missing = sorted(REQUIRED - set(frame.columns))
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    if frame["original_name"].duplicated().any():
        dupes = frame.loc[frame["original_name"].duplicated(), "original_name"].tolist()
        raise ValueError(f"Duplicate original_name values: {dupes}")
    mapped = frame[frame["mapping_status"].ne("")].copy()
    invalid_smiles, inchikey_mismatches = [], []
    for row in mapped.itertuples(index=False):
        mol = Chem.MolFromSmiles(row.canonical_smiles)
        if mol is None:
            invalid_smiles.append(row.original_name)
            continue
        calculated = inchi.MolToInchiKey(mol)
        if calculated != row.inchikey:
            inchikey_mismatches.append({"original_name": row.original_name,
                                        "provided": row.inchikey,
                                        "calculated": calculated})
    id_to_keys = mapped.groupby("molecule_id")["inchikey"].nunique()
    key_to_ids = mapped.groupby("inchikey")["molecule_id"].nunique()
    inconsistent_ids = id_to_keys[id_to_keys > 1].index.tolist()
    duplicate_structure_ids = key_to_ids[key_to_ids > 1].index.tolist()
    unresolved = frame[frame["mapping_status"].eq("")]
    summary = {
        "register_rows": int(len(frame)),
        "mapped_name_rows": int(len(mapped)),
        "unresolved_name_rows": int(len(unresolved)),
        "observations_with_candidate_or_verified_mapping": int(mapped["observations"].astype(int).sum()),
        "unresolved_observations": int(unresolved["observations"].astype(int).sum()),
        "distinct_molecule_ids": int(mapped["molecule_id"].nunique()),
        "invalid_smiles": invalid_smiles,
        "inchikey_mismatches": inchikey_mismatches,
        "molecule_ids_with_multiple_inchikeys": inconsistent_ids,
        "inchikeys_assigned_multiple_molecule_ids": duplicate_structure_ids,
        "status_counts": frame["mapping_status"].value_counts().to_dict(),
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    if invalid_smiles or inchikey_mismatches or inconsistent_ids or duplicate_structure_ids:
        raise SystemExit("Identity register validation failed; inspect the report.")

if __name__ == "__main__":
    main()
