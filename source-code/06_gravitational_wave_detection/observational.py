"""Small, explicit helpers for the optional GWOSC observational extension.

The functions validate the subset of the GWOSC HDF5 schema used by the
training and expose the signal-processing choices made in the notebook.  They
do not constitute a calibrated search pipeline or a significance analysis.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import NamedTuple

import h5py
import numpy as np
import numpy.typing as npt
from scipy.signal import butter, correlate, correlation_lags, sosfiltfilt


ArrayLike = npt.ArrayLike


class GWOSCStrain(NamedTuple):
    """Validated strain and metadata from one GWOSC event file."""

    strain: npt.NDArray[np.float64]
    sample_rate_hz: float
    gps_start: float
    detector: str
    data_quality_mask: npt.NDArray[np.uint32]
    injection_mask: npt.NDArray[np.uint32]


def sha256_digest(path: str | Path) -> str:
    """Return the SHA-256 digest of a file without loading it all at once."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _text(value: object) -> str:
    if isinstance(value, bytes):
        return value.decode("utf-8")
    return str(value)


def load_gwosc_strain(path: str | Path) -> GWOSCStrain:
    """Load and validate a GWOSC event HDF5 strain file.

    The expected datasets are ``strain/Strain``, ``quality/simple/DQmask`` and
    ``quality/injections/Injmask``.  The sample spacing and start time are read
    from the strain dataset rather than inferred from the filename.
    """
    source = Path(path)
    with h5py.File(source, "r") as handle:
        required = {
            "strain/Strain",
            "quality/simple/DQmask",
            "quality/injections/Injmask",
            "meta/Detector",
            "meta/Duration",
            "meta/GPSstart",
        }
        missing = sorted(name for name in required if name not in handle)
        if missing:
            raise ValueError(f"missing GWOSC objects: {', '.join(missing)}")

        strain_dataset = handle["strain/Strain"]
        strain = np.asarray(strain_dataset[:], dtype=float)
        spacing = float(strain_dataset.attrs["Xspacing"])
        gps_start = float(strain_dataset.attrs["Xstart"])
        declared_points = int(strain_dataset.attrs["Npoints"])
        detector = _text(handle["meta/Detector"][()])
        duration = float(handle["meta/Duration"][()])
        metadata_start = float(handle["meta/GPSstart"][()])
        data_quality = np.asarray(
            handle["quality/simple/DQmask"][:], dtype=np.uint32
        )
        injection_mask = np.asarray(
            handle["quality/injections/Injmask"][:], dtype=np.uint32
        )

    if strain.ndim != 1 or strain.size < 8 or not np.all(np.isfinite(strain)):
        raise ValueError("strain must be a finite one-dimensional series")
    if not np.isfinite(spacing) or spacing <= 0.0:
        raise ValueError("strain sample spacing must be finite and positive")
    if declared_points != strain.size:
        raise ValueError("strain Npoints metadata does not match the dataset")
    if detector not in {"H1", "L1", "V1", "K1", "G1"}:
        raise ValueError(f"unrecognized detector code {detector!r}")
    if gps_start != metadata_start:
        raise ValueError("strain and file metadata disagree on GPS start time")

    sample_rate = 1.0 / spacing
    expected_points = int(round(duration * sample_rate))
    if expected_points != strain.size:
        raise ValueError("duration, sample rate and strain length are inconsistent")
    expected_quality_points = int(round(duration))
    if (
        data_quality.shape != (expected_quality_points,)
        or injection_mask.shape != (expected_quality_points,)
    ):
        raise ValueError("quality masks must contain one value per second")

    return GWOSCStrain(
        strain=strain,
        sample_rate_hz=sample_rate,
        gps_start=gps_start,
        detector=detector,
        data_quality_mask=data_quality,
        injection_mask=injection_mask,
    )


def bandpass_zero_phase(
    data: ArrayLike,
    sample_rate_hz: float,
    low_frequency_hz: float,
    high_frequency_hz: float,
    *,
    order: int = 4,
) -> npt.NDArray[np.float64]:
    """Apply a Butterworth band-pass twice for zero phase shift."""
    values = np.asarray(data, dtype=float)
    sample_rate = float(sample_rate_hz)
    low = float(low_frequency_hz)
    high = float(high_frequency_hz)
    if values.ndim != 1 or values.size < 32 or not np.all(np.isfinite(values)):
        raise ValueError("data must be a finite one-dimensional series")
    if not np.isfinite(sample_rate) or sample_rate <= 0.0:
        raise ValueError("sample_rate_hz must be finite and positive")
    if not np.isfinite(low) or not np.isfinite(high) or not 0.0 < low < high:
        raise ValueError("require 0 < low_frequency_hz < high_frequency_hz")
    if high >= 0.5 * sample_rate:
        raise ValueError("high_frequency_hz must be below Nyquist")
    if isinstance(order, bool) or int(order) != order or order < 1:
        raise ValueError("order must be a positive integer")
    sections = butter(
        int(order), [low, high], btype="bandpass", fs=sample_rate, output="sos"
    )
    return sosfiltfilt(sections, values)


def peak_cross_correlation_lag(
    first: ArrayLike,
    second: ArrayLike,
    sample_rate_hz: float,
    *,
    maximum_absolute_lag_s: float,
) -> tuple[float, float]:
    """Return peak lag and normalized correlation for two equal series.

    A positive lag means that ``first`` is delayed relative to ``second``.
    The normalization uses the full input-window norms; it is intended for a
    narrow lag search, not for ranking unequal or strongly truncated windows.
    """
    first_values = np.asarray(first, dtype=float)
    second_values = np.asarray(second, dtype=float)
    if (
        first_values.ndim != 1
        or first_values.shape != second_values.shape
        or first_values.size < 8
        or not np.all(np.isfinite(first_values))
        or not np.all(np.isfinite(second_values))
    ):
        raise ValueError("first and second must be equal finite one-dimensional series")
    sample_rate = float(sample_rate_hz)
    maximum_lag = float(maximum_absolute_lag_s)
    if not np.isfinite(sample_rate) or sample_rate <= 0.0:
        raise ValueError("sample_rate_hz must be finite and positive")
    if not np.isfinite(maximum_lag) or maximum_lag <= 0.0:
        raise ValueError("maximum_absolute_lag_s must be finite and positive")

    first_centered = first_values - np.mean(first_values)
    second_centered = second_values - np.mean(second_values)
    normalization = np.linalg.norm(first_centered) * np.linalg.norm(second_centered)
    if normalization == 0.0:
        raise ValueError("both series must have non-zero variation")
    correlation = correlate(first_centered, second_centered, mode="full", method="fft")
    lags = correlation_lags(
        first_centered.size, second_centered.size, mode="full"
    )
    allowed = np.abs(lags / sample_rate) <= maximum_lag
    if not np.any(allowed):
        raise ValueError("maximum lag is smaller than one available lag bin")
    allowed_indices = np.flatnonzero(allowed)
    peak_index = allowed_indices[int(np.argmax(correlation[allowed]))]
    return float(lags[peak_index] / sample_rate), float(
        correlation[peak_index] / normalization
    )
