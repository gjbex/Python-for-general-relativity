from __future__ import annotations

import json
from pathlib import Path

import h5py
import numpy as np
import pytest


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = (
    REPOSITORY_ROOT
    / "source-code/06_gravitational_wave_detection/data/gw150914_manifest.json"
)


def _write_gwosc_fixture(path: Path, *, detector: str = "H1") -> None:
    sample_rate = 64.0
    duration = 2
    strain = np.linspace(-1.0, 1.0, int(sample_rate * duration))
    with h5py.File(path, "w") as handle:
        strain_dataset = handle.create_dataset("strain/Strain", data=strain)
        strain_dataset.attrs["Npoints"] = strain.size
        strain_dataset.attrs["Xspacing"] = 1.0 / sample_rate
        strain_dataset.attrs["Xstart"] = 1_000_000_000
        handle.create_dataset("quality/simple/DQmask", data=np.full(duration, 127))
        handle.create_dataset(
            "quality/injections/Injmask", data=np.full(duration, 31)
        )
        handle.create_dataset("meta/Detector", data=detector)
        handle.create_dataset("meta/Duration", data=duration)
        handle.create_dataset("meta/GPSstart", data=1_000_000_000)


def test_load_gwosc_strain_validates_metadata(tmp_path, observational) -> None:
    path = tmp_path / "fixture.hdf5"
    _write_gwosc_fixture(path)
    record = observational.load_gwosc_strain(path)
    assert record.detector == "H1"
    assert record.sample_rate_hz == pytest.approx(64.0)
    assert record.gps_start == 1_000_000_000
    assert record.strain.shape == (128,)
    assert np.all(record.data_quality_mask & 1)


def test_load_gwosc_strain_rejects_inconsistent_point_count(
    tmp_path, observational
) -> None:
    path = tmp_path / "fixture.hdf5"
    _write_gwosc_fixture(path)
    with h5py.File(path, "r+") as handle:
        handle["strain/Strain"].attrs["Npoints"] = 127
    with pytest.raises(ValueError, match="Npoints"):
        observational.load_gwosc_strain(path)


def test_cross_correlation_lag_sign_and_value(observational) -> None:
    sample_rate = 1024.0
    sample_count = 2048
    pulse = np.exp(-0.5 * ((np.arange(sample_count) - 700) / 12.0) ** 2)
    delay_samples = 7
    delayed = np.roll(pulse, delay_samples)
    lag, coefficient = observational.peak_cross_correlation_lag(
        delayed,
        pulse,
        sample_rate,
        maximum_absolute_lag_s=0.02,
    )
    assert lag == pytest.approx(delay_samples / sample_rate, abs=0.5 / sample_rate)
    assert coefficient > 0.999


def test_bandpass_rejects_frequency_above_nyquist(observational) -> None:
    with pytest.raises(ValueError, match="Nyquist"):
        observational.bandpass_zero_phase(np.ones(128), 64.0, 10.0, 32.0)


def test_observational_manifest_records_identity_and_provenance() -> None:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    assert manifest["event"] == "GW150914"
    assert manifest["data_revision"] == 2
    assert manifest["license"] == "CC BY 4.0"
    assert len(manifest["files"]) == 3
    for entry in manifest["files"]:
        assert entry["url"].startswith("https://gwosc.org/")
        assert len(entry["md5"]) == 32
        assert entry["md5_origin"]
        assert len(entry["sha256"]) == 64
