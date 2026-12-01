"""Exploratory structural audit of the supplied Data S1 CSV.

This script does not resolve chemical identity. Its name normalisation is only
for finding candidate formatting aliases; use verified structures/SMILES for
molecule-level model splits.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

import pandas as pd


REQUIRED = [
    "Index", "DOI", "Year", "Author", "Source", "IUPAC Name",
    "Concentration", "Pressure (MPa)", "Temperature (K)", "Conc. Bias",
]


def normalise_doi(value: object) -> str:
    value = str(value).strip().lower()
    value = re.sub(r"^https?://(dx\.)?doi\.org/", "", value)
    return value.rstrip("/")


def normalise_name_for_triage(value: object) -> str:
    """Conservative text key; not a chemical-identity resolver."""
    return re.sub(r"[\s,().-]+", "", str(value).strip().lower())


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path, help="Path to the original Data S1 CSV")
    parser.add_argument("--out", type=Path, default=Path("outputs/data_audit"))
    args = parser.parse_args()

    raw_bytes = args.csv.read_bytes()
    frame = pd.read_csv(args.csv)
    missing_columns = [column for column in REQUIRED if column not in frame.columns]
    if missing_columns:
        raise ValueError(f"Missing expected columns: {missing_columns}")

    data = frame[REQUIRED].copy()
    data["doi_normalised"] = data["DOI"].map(normalise_doi)
    data["name_text_key"] = data["IUPAC Name"].map(normalise_name_for_triage)

    key_columns = [
        "name_text_key", "Concentration", "Pressure (MPa)", "Temperature (K)"
    ]
    repeated = (
        data.groupby(key_columns, dropna=False)
        .agg(
            row_count=("Index", "size"),
            doi_count=("doi_normalised", "nunique"),
            row_indices=("Index", lambda values: ";".join(map(str, values))),
            dois=("doi_normalised", lambda values: ";".join(sorted(set(values)))),
            names=("IUPAC Name", lambda values: ";".join(sorted(set(map(str, values))))),
            table_labels=("Source", lambda values: ";".join(sorted(set(map(str, values))))),
        )
        .query("row_count > 1")
        .reset_index()
    )

    bias = (
        data["Conc. Bias"].fillna("<missing>").astype(str).str.strip().str.lower()
        .value_counts(dropna=False).to_dict()
    )
    summary = {
        "input_file": args.csv.name,
        "sha256": hashlib.sha256(raw_bytes).hexdigest(),
        "rows": int(len(frame)),
        "columns_in_export": int(len(frame.columns)),
        "nonempty_columns": [
            column for column in frame.columns if frame[column].notna().any()
        ],
        "unique_indices": int(data["Index"].nunique()),
        "unique_doi_strings": int(data["DOI"].nunique()),
        "unique_normalised_dois": int(data["doi_normalised"].nunique()),
        "unique_authors": int(data["Author"].nunique()),
        "unique_source_labels": int(data["Source"].nunique()),
        "unique_years": int(data["Year"].nunique()),
        "year_min": int(data["Year"].min()),
        "year_max": int(data["Year"].max()),
        "unique_iupac_strings": int(data["IUPAC Name"].nunique()),
        "unique_name_triage_keys_not_chemical_ids": int(data["name_text_key"].nunique()),
        "pressure_mpa_min": float(data["Pressure (MPa)"].min()),
        "pressure_mpa_max": float(data["Pressure (MPa)"].max()),
        "temperature_k_min": float(data["Temperature (K)"].min()),
        "temperature_k_max": float(data["Temperature (K)"].max()),
        "concentration_min": float(data["Concentration"].min()),
        "concentration_max": float(data["Concentration"].max()),
        "concentration_unique_values": int(data["Concentration"].nunique()),
        "conc_bias_counts_normalised": {str(k): int(v) for k, v in bias.items()},
        "repeated_measurement_key_groups": int(len(repeated)),
    }

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    repeated.to_csv(args.out / "repeated_measurement_keys.csv", index=False)
    data.groupby("doi_normalised").size().rename("row_count").sort_values(
        ascending=False
    ).to_csv(args.out / "rows_per_source_doi.csv")
    data.groupby("IUPAC Name").size().rename("row_count").sort_values(
        ascending=False
    ).to_csv(args.out / "rows_per_iupac_name.csv")

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
