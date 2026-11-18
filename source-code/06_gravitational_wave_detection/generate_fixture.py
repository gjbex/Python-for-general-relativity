#!/usr/bin/env python3
"""Generate the small offline HDF5 fixture used by modules 6 and 7."""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

import h5py
import numpy as np


MODULE_DIRECTORY = Path(__file__).resolve().parent
REPOSITORY_ROOT = MODULE_DIRECTORY.parents[1]
WAVEFORM_DIRECTORY = REPOSITORY_ROOT / "source-code/05_gravitational_waves"
if str(MODULE_DIRECTORY) not in sys.path:
    sys.path.insert(0, str(MODULE_DIRECTORY))
if str(WAVEFORM_DIRECTORY) not in sys.path:
    sys.path.insert(0, str(WAVEFORM_DIRECTORY))

from detection import (  # noqa: E402
    generate_colored_noise,
    inject_at_index,
    padded_template,
    scale_to_optimal_snr,
    toy_detector_psd,
)
from waveforms import generate_inspiral  # noqa: E402


SCHEMA_VERSION = "1.0"
SAMPLE_RATE_HZ = 512.0
DATA_DURATION_S = 8.0
REFERENCE_DURATION_S = 64.0
NOISE_SEED = 20261117
REFERENCE_SEED = 20261118
INJECTION_TIME_S = 3.25
TARGET_OPTIMAL_SNR = 12.0
MASS_1_SOLAR = 15.0
MASS_2_SOLAR = 15.0
START_FREQUENCY_HZ = 30.0
END_FREQUENCY_HZ = 120.0
LOW_FREQUENCY_HZ = 25.0
DISTANCE_MPC = 100.0


def sha256(path: Path) -> str:
    """Return the SHA-256 digest of ``path``."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def generate(path: Path) -> None:
    """Write the deterministic synthetic detector fixture to ``path``."""
    sample_count = int(DATA_DURATION_S * SAMPLE_RATE_HZ)
    reference_count = int(REFERENCE_DURATION_S * SAMPLE_RATE_HZ)
    frequencies = np.fft.rfftfreq(sample_count, d=1.0 / SAMPLE_RATE_HZ)
    psd = toy_detector_psd(frequencies)

    waveform = generate_inspiral(
        MASS_1_SOLAR,
        MASS_2_SOLAR,
        start_frequency_hz=START_FREQUENCY_HZ,
        end_frequency_hz=END_FREQUENCY_HZ,
        sample_rate_hz=SAMPLE_RATE_HZ,
        distance_mpc=DISTANCE_MPC,
    )
    base_template = padded_template(waveform.h_plus, sample_count)
    scaled_template, scale = scale_to_optimal_snr(
        base_template,
        TARGET_OPTIMAL_SNR,
        SAMPLE_RATE_HZ,
        frequencies,
        psd,
        low_frequency_hz=LOW_FREQUENCY_HZ,
    )
    scaled_signal = scaled_template[: waveform.h_plus.size]
    injection_index = int(round(INJECTION_TIME_S * SAMPLE_RATE_HZ))
    noise = generate_colored_noise(sample_count, SAMPLE_RATE_HZ, seed=NOISE_SEED)
    strain = inject_at_index(noise, scaled_signal, injection_index)
    reference_noise = generate_colored_noise(
        reference_count, SAMPLE_RATE_HZ, seed=REFERENCE_SEED
    )

    path.parent.mkdir(parents=True, exist_ok=True)
    with h5py.File(path, "w", track_order=True) as handle:
        handle.attrs["schema_version"] = SCHEMA_VERSION
        handle.attrs["title"] = "Synthetic strain with a leading-order inspiral injection"
        handle.attrs["detector"] = "SYNTHETIC"
        handle.attrs["sample_rate_hz"] = SAMPLE_RATE_HZ
        handle.attrs["start_time_s"] = 0.0
        handle.attrs["units"] = "dimensionless strain"
        handle.attrs["generator"] = "source-code/06_gravitational_wave_detection/generate_fixture.py"
        handle.attrs["noise_model"] = "toy_detector_psd; stationary Gaussian realization"
        handle.attrs["waveform_model"] = "leading-order inspiral-only h_plus"

        strain_dataset = handle.create_dataset(
            "strain", data=strain, dtype="f8", track_times=False
        )
        strain_dataset.attrs["sample_rate_hz"] = SAMPLE_RATE_HZ
        strain_dataset.attrs["start_time_s"] = 0.0
        strain_dataset.attrs["units"] = "dimensionless strain"
        strain_dataset.attrs["description"] = "coloured noise plus one synthetic injection"

        reference_dataset = handle.create_dataset(
            "reference_noise", data=reference_noise, dtype="f8", track_times=False
        )
        reference_dataset.attrs["sample_rate_hz"] = SAMPLE_RATE_HZ
        reference_dataset.attrs["start_time_s"] = -REFERENCE_DURATION_S
        reference_dataset.attrs["units"] = "dimensionless strain"
        reference_dataset.attrs["description"] = "independent noise used for PSD estimation"

        template_group = handle.create_group("template_parameters", track_order=True)
        template_group.attrs["mass_1_solar"] = MASS_1_SOLAR
        template_group.attrs["mass_2_solar"] = MASS_2_SOLAR
        template_group.attrs["start_frequency_hz"] = START_FREQUENCY_HZ
        template_group.attrs["end_frequency_hz"] = END_FREQUENCY_HZ
        template_group.attrs["distance_mpc_before_scaling"] = DISTANCE_MPC
        template_group.attrs["amplitude_scale"] = scale
        template_group.attrs["low_frequency_hz"] = LOW_FREQUENCY_HZ
        template_group.attrs["target_optimal_snr"] = TARGET_OPTIMAL_SNR


def parse_args() -> argparse.Namespace:
    default = MODULE_DIRECTORY / "data/synthetic_detector.h5"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, default=default)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    output = args.output.resolve()
    generate(output)
    print(f"wrote {output}")
    print(f"sha256 {sha256(output)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
