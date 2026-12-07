"""RO1 26C.3-F deterministic bootstrap-seed regression tests.

The paired bootstrap previously derived its per-cell seed from Python's
built-in ``hash()`` of ``(dataset, series)``. String hashing is salted by
``PYTHONHASHSEED``, so identical runs produced different resample streams.
These tests pin the correction: a stable CRC32 over the complete
``dataset|series`` key that is identical across separate processes and
distinguishes the two datasets for series that share a name.
"""

from __future__ import annotations

import importlib.util
import json
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
SCRIPT = (
    ROOT
    / "experiments"
    / "RO1_forecasting"
    / "22_cqr_paired_statistical_evaluation.py"
)


def _load_module():
    spec = importlib.util.spec_from_file_location("ro1_step26c3f", SCRIPT)
    assert spec and spec.loader, "could not load 26C.3-F module"
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_script_exists() -> None:
    assert SCRIPT.is_file(), f"missing script: {SCRIPT}"


def test_seed_offset_distinguishes_datasets_for_same_series() -> None:
    module = _load_module()
    price = module.cell_seed_offset("RO1_PRICE", "Cement")
    demand = module.cell_seed_offset("RO1_DEMAND", "Cement")
    assert price != demand


def test_seed_is_stable_within_a_process() -> None:
    module = _load_module()
    first = module.cell_seed("RO1_PRICE", "Cement", 3, 0)
    second = module.cell_seed("RO1_PRICE", "Cement", 3, 0)
    assert first == second
    assert first == (
        module.BOOTSTRAP_SEED
        + 3 * 100
        + 0
        + module.cell_seed_offset("RO1_PRICE", "Cement")
    )


def test_seed_offset_is_identical_across_pythonhashseed_processes() -> None:
    code = (
        "import importlib.util, json, pathlib;"
        f"p = pathlib.Path({str(SCRIPT)!r});"
        "s = importlib.util.spec_from_file_location('ro1_step26c3f', p);"
        "m = importlib.util.module_from_spec(s);"
        "s.loader.exec_module(m);"
        "print(json.dumps(["
        "m.cell_seed('RO1_PRICE', 'Cement', 3, 0),"
        "m.cell_seed('RO1_DEMAND', 'Cement', 3, 0),"
        "m.cell_seed('RO1_PRICE', 'Ready Mixed Concrete', 12, 5)"
        "]))"
    )
    observed: list[list[int]] = []
    for hashseed in ("0", "1", "12345", "random"):
        env = dict(os.environ)
        env["PYTHONHASHSEED"] = hashseed
        result = subprocess.run(
            [sys.executable, "-c", code],
            capture_output=True,
            text=True,
            env=env,
            timeout=120,
        )
        assert result.returncode == 0, result.stderr
        observed.append(json.loads(result.stdout.strip().splitlines()[-1]))
    assert all(seeds == observed[0] for seeds in observed)
