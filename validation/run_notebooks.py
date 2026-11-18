#!/usr/bin/env python3
"""Execute core notebooks in memory without rewriting their source files."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_NOTEBOOKS = [
    "source-code/01_special_relativity/01_relativistic_kinematics.ipynb",
    "source-code/01_special_relativity/02_lorentz_transformations.ipynb",
    "source-code/01_special_relativity/03_minkowski_diagrams.ipynb",
    "source-code/02_curved_spacetime/01_schwarzschild_time_and_distance.ipynb",
    "source-code/02_curved_spacetime/02_flamms_paraboloid.ipynb",
    "hands-on/01_special_relativity/solutions/interval_invariance_solution.ipynb",
    "hands-on/02_curved_spacetime/solutions/proper_distance_solution.ipynb",
    "source-code/03_geodesics/01_orbit_equation.ipynb",
    "source-code/03_geodesics/02_perihelion_precession.ipynb",
    "source-code/03_geodesics/03_effective_potential.ipynb",
    "hands-on/03_geodesics/solutions/weak_field_precession_solution.ipynb",
    "source-code/04_gravitational_lensing/01_photon_trajectories.ipynb",
    "source-code/04_gravitational_lensing/02_critical_impact_parameter.ipynb",
    "hands-on/04_gravitational_lensing/solutions/critical_impact_parameter_solution.ipynb",
    "source-code/05_gravitational_waves/01_polarizations.ipynb",
    "source-code/05_gravitational_waves/02_inspiral_chirp.ipynb",
    "source-code/05_gravitational_waves/03_sampling_and_fft.ipynb",
    "hands-on/05_gravitational_waves/solutions/chirp_mass_and_sampling_solution.ipynb",
    "source-code/06_gravitational_wave_detection/01_noise_and_psd.ipynb",
    "source-code/06_gravitational_wave_detection/02_whitening.ipynb",
    "source-code/06_gravitational_wave_detection/03_matched_filter.ipynb",
    "source-code/06_gravitational_wave_detection/04_detector_data.ipynb",
    "hands-on/06_gravitational_wave_detection/solutions/recover_synthetic_injection_solution.ipynb",
    "hands-on/07_capstone/solutions/synthetic_detection_capstone_solution.ipynb",
]


def execute_one(path: Path) -> None:
    with path.open(encoding="utf-8") as handle:
        notebook = nbformat.read(handle, as_version=4)
    client = NotebookClient(
        notebook,
        timeout=60,
        kernel_name="python3",
        resources={"metadata": {"path": str(path.parent)}},
    )
    client.execute()


def run_parent(notebooks: list[str], total_timeout: int) -> int:
    failures = 0
    for relative_path in notebooks:
        path = (REPOSITORY_ROOT / relative_path).resolve()
        if not path.is_relative_to(REPOSITORY_ROOT) or not path.is_file():
            print(f"FAIL {relative_path}: notebook does not exist", file=sys.stderr)
            failures += 1
            continue
        command = [sys.executable, __file__, "--execute-one", str(path)]
        try:
            result = subprocess.run(
                command,
                cwd=REPOSITORY_ROOT,
                check=False,
                timeout=total_timeout,
                text=True,
                capture_output=True,
            )
        except subprocess.TimeoutExpired:
            print(f"FAIL {relative_path}: exceeded {total_timeout} seconds")
            failures += 1
            continue
        if result.returncode == 0:
            print(f"PASS {relative_path}")
        else:
            print(f"FAIL {relative_path}")
            print(result.stdout, end="")
            print(result.stderr, end="", file=sys.stderr)
            failures += 1
    return failures


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("notebooks", nargs="*", default=DEFAULT_NOTEBOOKS)
    parser.add_argument("--total-timeout", type=int, default=180)
    parser.add_argument("--execute-one", type=Path, help=argparse.SUPPRESS)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.execute_one is not None:
        execute_one(args.execute_one)
        return 0
    failures = run_parent(args.notebooks, args.total_timeout)
    print(f"{len(args.notebooks) - failures}/{len(args.notebooks)} notebooks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
