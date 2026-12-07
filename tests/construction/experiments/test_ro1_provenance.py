"""Focused checks for the reconciled RO1 provenance and COVID price assumption."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MANIFEST = ROOT / "data/metadata/RO1_data_provenance.json"
PRICE_CSV = ROOT / "data/raw/ConstructionMaterialMarketPricesMonthly.csv"


def _manifest() -> dict:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def _price_rows() -> dict[str, dict[str, str]]:
    with PRICE_CSV.open(newline="", encoding="utf-8-sig") as handle:
        return {row["DataSeries"]: row for row in csv.DictReader(handle)}


def test_official_source_fields_are_populated() -> None:
    data = _manifest()
    assert data["status"] == "RECONCILED_TO_OFFICIAL_SOURCE"
    expected = {
        "RO1_PRICE": ("TS/M211251", "Construction Material Market Prices, Monthly"),
        "RO1_DEMAND": ("TS/M400901", "Demand For Construction Materials, Monthly"),
    }
    for dataset in data["datasets"]:
        provenance = dataset["provenance"]
        table_id, title = expected[dataset["dataset_id"]]
        assert provenance["table_identifier"] == table_id
        assert provenance["dataset_title"] == title
        assert provenance["publisher"] == "Singapore Department of Statistics (SingStat)"
        assert provenance["source_agency"] == "Building and Construction Authority (BCA)"
        assert provenance["table_url"].endswith(table_id)
        assert provenance["dataset_page_url"].startswith("https://data.gov.sg/datasets/")
        assert "Open Data Licence" in provenance["license_or_reuse_terms"]
        assert provenance["extraction_date"] is None
        assert dataset["provenance"]["identity_verification"] == "VERIFIED_AGAINST_OFFICIAL_SOURCE"


def test_raw_file_hashes_match_manifest() -> None:
    for dataset in _manifest()["datasets"]:
        raw = dataset["raw_file"]
        digest = hashlib.sha256((ROOT / raw["path"]).read_bytes()).hexdigest()
        assert digest == raw["sha256"], dataset["dataset_id"]


def test_per_series_units_are_official() -> None:
    price = _manifest()["datasets"][0]["units"]
    demand = _manifest()["datasets"][1]["units"]
    price_units = {item["series"]: item["unit"] for item in price["per_series"]}
    demand_units = {item["series"]: item["unit"] for item in demand["per_series"]}
    assert price["currency"] == "SGD"
    assert price_units["Ready Mixed Concrete"] == "dollar per cubic metre"
    assert price_units["Cement In Bulk (Ordinary Portland Cement)"] == "dollar per tonne"
    assert demand_units["Ready-Mixed Concrete"] == "thousand cubic metres"
    assert demand_units["Steel Reinforcement Bars"] == "thousand tonnes"


def test_covid_assumption_matches_the_thirteen_cells() -> None:
    covid = _manifest()["datasets"][0]["covid_flags"]
    assert covid["source_assumption_documented"] is True
    assert covid["assumed_cell_count"] == 13
    assert covid["model_or_analysis_consumption"] == "none"
    rows = _price_rows()
    checked = 0
    for entry in covid["assumed_unchanged_cells"]:
        row = rows[entry["series"]]
        for month in entry["months"]:
            column = month.replace("-", "")[:4] + {
                "01": "Jan", "02": "Feb", "03": "Mar", "04": "Apr",
                "05": "May", "06": "Jun", "07": "Jul", "08": "Aug",
                "09": "Sep", "10": "Oct", "11": "Nov", "12": "Dec",
            }[month[-2:]]
            assert row[column] == row["2020Apr"], (entry["series"], month)
            checked += 1
    assert checked == 13
    steel = rows["Steel Reinforcement Bars (16-32mm High Tensile)"]
    assert steel["2020Jun"] != steel["2020May"]
    assert steel["2020Jul"] != steel["2020Jun"]


def test_covid_requirement_is_resolved_without_a_model_flag() -> None:
    data = _manifest()
    requirement = data["covid_requirement"]
    assert requirement["resolution"] == "RESOLVED_BY_SOURCE_DEFINED_ANOMALY_DOCUMENTATION"
    assert requirement["model_level_flag_required_by_specification"] is False
    assert requirement["model_level_flag_added"] is False
    assert requirement["affected_cells_recorded"] == 13
