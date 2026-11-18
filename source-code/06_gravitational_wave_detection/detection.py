"""Transparent signal-processing helpers for the synthetic detection module.

The module uses a one-sided power spectral density (PSD) throughout.  The
functions are intended for controlled teaching examples, not for producing a
scientific gravitational-wave detection claim.
"""

from __future__ import annotations

import numpy as np
import numpy.typing as npt
from scipy.signal import welch
from scipy.signal.windows import tukey


ArrayLike = npt.ArrayLike


def _positive_finite(value: float, name: str) -> float:
    result = float(value)
    if not np.isfinite(result) or result <= 0.0:
        raise ValueError(f"{name} must be finite and positive")
    return result


def _finite_series(values: ArrayLike, name: str, *, minimum_size: int = 2) -> npt.NDArray[np.float64]:
    result = np.asarray(values, dtype=float)
    if result.ndim != 1 or result.size < minimum_size or not np.all(np.isfinite(result)):
        raise ValueError(
            f"{name} must be a finite one-dimensional array with at least {minimum_size} values"
        )
    return result


def toy_detector_psd(frequency_hz: ArrayLike, *, scale: float = 1.0e-46) -> npt.NDArray[np.float64]:
    """Return a smooth, positive one-sided teaching PSD in strain squared/Hz.

    The curve has elevated low- and high-frequency noise but is not a fit to a
    real detector or observing run.
    """
    frequency = np.asarray(frequency_hz, dtype=float)
    if np.any(~np.isfinite(frequency)) or np.any(frequency < 0.0):
        raise ValueError("frequency_hz must contain finite non-negative values")
    level = _positive_finite(scale, "scale")
    effective_frequency = np.maximum(frequency, 10.0)
    return level * (
        1.0
        + (35.0 / effective_frequency) ** 4
        + (effective_frequency / 300.0) ** 2
    )


def generate_colored_noise(
    sample_count: int,
    sample_rate_hz: float,
    *,
    seed: int,
    psd_scale: float = 1.0e-46,
) -> npt.NDArray[np.float64]:
    """Generate stationary Gaussian noise with ``toy_detector_psd``.

    For interior positive-frequency bins, the coefficient variance is chosen
    so that ``2 |X[k]|^2 / (sample_rate * sample_count)`` has the requested
    one-sided PSD in expectation.  DC and Nyquist are set to zero.
    """
    if isinstance(sample_count, bool) or int(sample_count) != sample_count or sample_count < 4:
        raise ValueError("sample_count must be an integer of at least four")
    count = int(sample_count)
    sample_rate = _positive_finite(sample_rate_hz, "sample_rate_hz")
    if isinstance(seed, bool) or int(seed) != seed or seed < 0:
        raise ValueError("seed must be a non-negative integer")
    frequencies = np.fft.rfftfreq(count, d=1.0 / sample_rate)
    psd = toy_detector_psd(frequencies, scale=psd_scale)
    rng = np.random.default_rng(int(seed))
    spectrum = np.zeros(frequencies.size, dtype=complex)
    interior = slice(1, -1 if count % 2 == 0 else None)
    standard_deviation = np.sqrt(0.25 * count * sample_rate * psd[interior])
    spectrum[interior] = standard_deviation * (
        rng.normal(size=standard_deviation.size)
        + 1j * rng.normal(size=standard_deviation.size)
    )
    return np.fft.irfft(spectrum, n=count)


def estimate_psd(
    data: ArrayLike,
    sample_rate_hz: float,
    *,
    segment_seconds: float = 2.0,
) -> tuple[npt.NDArray[np.float64], npt.NDArray[np.float64]]:
    """Estimate a one-sided PSD with overlapping Hann-windowed segments."""
    values = _finite_series(data, "data", minimum_size=8)
    sample_rate = _positive_finite(sample_rate_hz, "sample_rate_hz")
    segment_duration = _positive_finite(segment_seconds, "segment_seconds")
    segment_samples = int(round(segment_duration * sample_rate))
    if segment_samples < 8 or segment_samples > values.size:
        raise ValueError("segment_seconds must correspond to 8..len(data) samples")
    frequencies, psd = welch(
        values,
        fs=sample_rate,
        window="hann",
        nperseg=segment_samples,
        noverlap=segment_samples // 2,
        detrend="constant",
        scaling="density",
        return_onesided=True,
    )
    if np.any(~np.isfinite(psd)) or np.any(psd < 0.0):
        raise RuntimeError("PSD estimation produced invalid values")
    return frequencies, psd


def _psd_on_fft_grid(
    sample_count: int,
    sample_rate_hz: float,
    psd_frequency_hz: ArrayLike,
    psd_values: ArrayLike,
) -> tuple[npt.NDArray[np.float64], npt.NDArray[np.float64]]:
    psd_frequency = _finite_series(psd_frequency_hz, "psd_frequency_hz")
    psd = _finite_series(psd_values, "psd_values")
    if psd_frequency.shape != psd.shape:
        raise ValueError("PSD frequencies and values must have the same shape")
    if np.any(np.diff(psd_frequency) <= 0.0) or psd_frequency[0] < 0.0:
        raise ValueError("PSD frequencies must be strictly increasing and non-negative")
    if np.any(psd <= 0.0):
        raise ValueError("PSD values must be positive")
    fft_frequency = np.fft.rfftfreq(sample_count, d=1.0 / sample_rate_hz)
    interpolated = np.interp(fft_frequency, psd_frequency, psd)
    return fft_frequency, interpolated


def whiten(
    data: ArrayLike,
    sample_rate_hz: float,
    psd_frequency_hz: ArrayLike,
    psd_values: ArrayLike,
    *,
    taper_fraction: float = 0.1,
    low_frequency_hz: float | None = None,
    high_frequency_hz: float | None = None,
) -> npt.NDArray[np.float64]:
    """Whiten a real series with a one-sided PSD estimate.

    A Tukey taper reduces the discontinuity at the segment boundary.  It also
    makes the edges unsuitable for quantitative interpretation; callers should
    inspect a central region or explicitly discard an edge interval.
    """
    values = _finite_series(data, "data", minimum_size=8)
    sample_rate = _positive_finite(sample_rate_hz, "sample_rate_hz")
    taper = float(taper_fraction)
    if not np.isfinite(taper) or not 0.0 <= taper <= 1.0:
        raise ValueError("taper_fraction must lie between zero and one")
    frequencies, psd = _psd_on_fft_grid(
        values.size, sample_rate, psd_frequency_hz, psd_values
    )
    spectrum = np.fft.rfft(values * tukey(values.size, alpha=taper))
    whitened_spectrum = spectrum * np.sqrt(2.0 / (sample_rate * psd))
    mask = np.ones(frequencies.size, dtype=bool)
    if low_frequency_hz is not None:
        low = _positive_finite(low_frequency_hz, "low_frequency_hz")
        mask &= frequencies >= low
    if high_frequency_hz is not None:
        high = _positive_finite(high_frequency_hz, "high_frequency_hz")
        mask &= frequencies <= high
    if low_frequency_hz is not None and high_frequency_hz is not None and low >= high:
        raise ValueError("low_frequency_hz must be below high_frequency_hz")
    whitened_spectrum[~mask] = 0.0
    whitened_spectrum[0] = 0.0
    if values.size % 2 == 0:
        whitened_spectrum[-1] = 0.0
    return np.fft.irfft(whitened_spectrum, n=values.size)


def noise_weighted_norm(
    template: ArrayLike,
    sample_rate_hz: float,
    psd_frequency_hz: ArrayLike,
    psd_values: ArrayLike,
    *,
    low_frequency_hz: float | None = None,
    high_frequency_hz: float | None = None,
) -> float:
    """Return ``sqrt((h|h))`` for a real template and one-sided PSD."""
    values = _finite_series(template, "template", minimum_size=8)
    sample_rate = _positive_finite(sample_rate_hz, "sample_rate_hz")
    frequencies, psd = _psd_on_fft_grid(
        values.size, sample_rate, psd_frequency_hz, psd_values
    )
    mask = (frequencies > 0.0) & (frequencies < sample_rate / 2.0)
    if low_frequency_hz is not None:
        mask &= frequencies >= _positive_finite(low_frequency_hz, "low_frequency_hz")
    if high_frequency_hz is not None:
        mask &= frequencies <= _positive_finite(high_frequency_hz, "high_frequency_hz")
    if not np.any(mask):
        raise ValueError("the selected frequency band contains no FFT bins")
    transform = np.fft.rfft(values) / sample_rate
    frequency_spacing = sample_rate / values.size
    norm_squared = 4.0 * frequency_spacing * np.sum(
        np.abs(transform[mask]) ** 2 / psd[mask]
    )
    if not np.isfinite(norm_squared) or norm_squared <= 0.0:
        raise ValueError("template has zero or invalid noise-weighted norm")
    return float(np.sqrt(norm_squared))


def matched_filter_snr(
    data: ArrayLike,
    template: ArrayLike,
    sample_rate_hz: float,
    psd_frequency_hz: ArrayLike,
    psd_values: ArrayLike,
    *,
    low_frequency_hz: float | None = None,
    high_frequency_hz: float | None = None,
) -> tuple[npt.NDArray[np.float64], npt.NDArray[np.float64]]:
    """Return circular time lags and a real, phase-specific matched-filter SNR.

    The template and data must have equal length.  The returned lag convention
    is tested so that a template starting at sample zero and injected at sample
    ``k`` peaks at ``k / sample_rate``.  Only one template phase is used.
    """
    data_values = _finite_series(data, "data", minimum_size=8)
    template_values = _finite_series(template, "template", minimum_size=8)
    if data_values.shape != template_values.shape:
        raise ValueError("data and template must have the same shape")
    sample_rate = _positive_finite(sample_rate_hz, "sample_rate_hz")
    frequencies, psd = _psd_on_fft_grid(
        data_values.size, sample_rate, psd_frequency_hz, psd_values
    )
    mask = (frequencies > 0.0) & (frequencies < sample_rate / 2.0)
    if low_frequency_hz is not None:
        mask &= frequencies >= _positive_finite(low_frequency_hz, "low_frequency_hz")
    if high_frequency_hz is not None:
        mask &= frequencies <= _positive_finite(high_frequency_hz, "high_frequency_hz")
    if not np.any(mask):
        raise ValueError("the selected frequency band contains no FFT bins")

    data_transform = np.fft.rfft(data_values) / sample_rate
    template_transform = np.fft.rfft(template_values) / sample_rate
    weighted_product = np.zeros_like(data_transform)
    weighted_product[mask] = (
        data_transform[mask] * np.conjugate(template_transform[mask]) / psd[mask]
    )
    frequency_spacing = sample_rate / data_values.size
    correlation = (
        2.0
        * data_values.size
        * frequency_spacing
        * np.fft.irfft(weighted_product, n=data_values.size)
    )
    sigma = np.sqrt(
        4.0
        * frequency_spacing
        * np.sum(np.abs(template_transform[mask]) ** 2 / psd[mask])
    )
    if not np.isfinite(sigma) or sigma <= 0.0:
        raise ValueError("template has zero or invalid noise-weighted norm")
    lags = np.arange(data_values.size, dtype=float) / sample_rate
    return lags, correlation / sigma


def scale_to_optimal_snr(
    template: ArrayLike,
    target_snr: float,
    sample_rate_hz: float,
    psd_frequency_hz: ArrayLike,
    psd_values: ArrayLike,
    *,
    low_frequency_hz: float | None = None,
    high_frequency_hz: float | None = None,
) -> tuple[npt.NDArray[np.float64], float]:
    """Scale a template to a requested zero-noise optimal SNR."""
    values = _finite_series(template, "template", minimum_size=8)
    target = _positive_finite(target_snr, "target_snr")
    norm = noise_weighted_norm(
        values,
        sample_rate_hz,
        psd_frequency_hz,
        psd_values,
        low_frequency_hz=low_frequency_hz,
        high_frequency_hz=high_frequency_hz,
    )
    scale = target / norm
    return values * scale, float(scale)


def inject_at_index(
    noise: ArrayLike,
    signal: ArrayLike,
    start_index: int,
) -> npt.NDArray[np.float64]:
    """Add ``signal`` to ``noise`` without circular wrapping."""
    noise_values = _finite_series(noise, "noise", minimum_size=2)
    signal_values = _finite_series(signal, "signal", minimum_size=2)
    if isinstance(start_index, bool) or int(start_index) != start_index:
        raise ValueError("start_index must be an integer")
    start = int(start_index)
    if start < 0 or start + signal_values.size > noise_values.size:
        raise ValueError("signal does not fit inside noise at start_index")
    result = noise_values.copy()
    result[start : start + signal_values.size] += signal_values
    return result


def padded_template(signal: ArrayLike, sample_count: int) -> npt.NDArray[np.float64]:
    """Place a shorter signal at the start of a zero-filled template array."""
    signal_values = _finite_series(signal, "signal", minimum_size=2)
    if isinstance(sample_count, bool) or int(sample_count) != sample_count:
        raise ValueError("sample_count must be an integer")
    count = int(sample_count)
    if count < signal_values.size:
        raise ValueError("sample_count must not be shorter than signal")
    result = np.zeros(count, dtype=float)
    result[: signal_values.size] = signal_values
    return result
