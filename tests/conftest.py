"""Helpers for loading module-local training code without packaging it."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from types import ModuleType

import pytest


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def load_module(relative_path: str, module_name: str) -> ModuleType:
    path = REPOSITORY_ROOT / relative_path
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="session")
def special_relativity() -> ModuleType:
    return load_module(
        "source-code/01_special_relativity/special_relativity.py",
        "special_relativity",
    )


@pytest.fixture(scope="session")
def schwarzschild() -> ModuleType:
    return load_module(
        "source-code/02_curved_spacetime/schwarzschild.py",
        "schwarzschild",
    )


@pytest.fixture(scope="session")
def relativistic_orbits() -> ModuleType:
    return load_module(
        "source-code/03_geodesics/relativistic_orbits.py",
        "relativistic_orbits",
    )


@pytest.fixture(scope="session")
def photon_orbits() -> ModuleType:
    return load_module(
        "source-code/04_gravitational_lensing/photon_orbits.py",
        "photon_orbits",
    )


@pytest.fixture(scope="session")
def waveforms() -> ModuleType:
    return load_module(
        "source-code/05_gravitational_waves/waveforms.py",
        "waveforms",
    )


@pytest.fixture(scope="session")
def detection() -> ModuleType:
    return load_module(
        "source-code/06_gravitational_wave_detection/detection.py",
        "detection",
    )


@pytest.fixture(scope="session")
def observational() -> ModuleType:
    return load_module(
        "source-code/06_gravitational_wave_detection/observational.py",
        "observational",
    )
