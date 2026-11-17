"""Leading-order gravitational-wave helpers for the training module.

The inspiral model uses gravitational-wave frequency (twice the orbital
frequency), source-frame masses in solar masses and SI seconds.  It is a
Newtonian-amplitude, leading-order phase model and is deliberately terminated
at or below the Schwarzschild ISCO frequency.  It is not a merger or ringdown
waveform.
"""

from __future__ import annotations

from typing import NamedTuple

import numpy as np
import numpy.typing as npt
from scipy.constants import c, parsec


ArrayLike = npt.ArrayLike

# G M_sun / c^3 in seconds.  Using the solar-mass time keeps the conversions in
# the formulae visible without requiring an astronomy package.
SOLAR_MASS_TIME_SECONDS = 4.9254909476412675e-6
MEGAPARSEC_METRES = 1.0e6 * parsec


class InspiralWaveform(NamedTuple):
    """Uniformly sampled leading-order inspiral polarizations."""

    time: npt.NDArray[np.float64]
    frequency: npt.NDArray[np.float64]
    phase: npt.NDArray[np.float64]
    amplitude: npt.NDArray[np.float64]
    h_plus: npt.NDArray[np.float64]
    h_cross: npt.NDArray[np.float64]
    sample_rate: float
    cutoff_frequency: float


def _positive_finite(value: float, name: str) -> float:
    result = float(value)
    if not np.isfinite(result) or result <= 0.0:
        raise ValueError(f"{name} must be finite and positive")
    return result


def polarization_tensors(
    polarization_angle: float = 0.0,
) -> tuple[npt.NDArray[np.float64], npt.NDArray[np.float64]]:
    """Return plus and cross tensors for a wave propagating along positive z.

    ``polarization_angle`` rotates the transverse basis counterclockwise in the
    x-y plane.  The returned tensors are symmetric, transverse and trace-free.
    """
    angle = float(polarization_angle)
    if not np.isfinite(angle):
        raise ValueError("polarization_angle must be finite")
    p = np.array([np.cos(angle), np.sin(angle), 0.0])
    q = np.array([-np.sin(angle), np.cos(angle), 0.0])
    plus = np.outer(p, p) - np.outer(q, q)
    cross = np.outer(p, q) + np.outer(q, p)
    return plus, cross


def deform_ring(
    angles: ArrayLike,
    h_plus: float,
    h_cross: float,
    *,
    polarization_angle: float = 0.0,
) -> npt.NDArray[np.float64]:
    """Apply the linearized transverse displacement to a unit ring.

    The returned rows are ``(x, y, z)`` coordinates.  The relation
    ``x' = (I + h/2) x`` is only first order in the dimensionless strain.
    """
    theta = np.asarray(angles, dtype=float)
    if theta.ndim != 1 or theta.size < 3 or not np.all(np.isfinite(theta)):
        raise ValueError("angles must be a finite one-dimensional array")
    plus_value = float(h_plus)
    cross_value = float(h_cross)
    if not np.isfinite(plus_value) or not np.isfinite(cross_value):
        raise ValueError("h_plus and h_cross must be finite")
    plus_tensor, cross_tensor = polarization_tensors(polarization_angle)
    perturbation = plus_value * plus_tensor + cross_value * cross_tensor
    ring = np.column_stack(
        (np.cos(theta), np.sin(theta), np.zeros_like(theta))
    )
    return ring @ (np.eye(3) + 0.5 * perturbation).T


def chirp_mass(mass_1_solar: float, mass_2_solar: float) -> float:
    """Return chirp mass in solar masses from two component masses."""
    mass_1 = _positive_finite(mass_1_solar, "mass_1_solar")
    mass_2 = _positive_finite(mass_2_solar, "mass_2_solar")
    return (mass_1 * mass_2) ** (3.0 / 5.0) / (mass_1 + mass_2) ** (1.0 / 5.0)


def chirp_rate(frequency_hz: ArrayLike, chirp_mass_solar: float) -> npt.NDArray[np.float64]:
    """Return leading-order ``df/dt`` for gravitational-wave frequency."""
    frequency = np.asarray(frequency_hz, dtype=float)
    if np.any(~np.isfinite(frequency)) or np.any(frequency <= 0.0):
        raise ValueError("frequency_hz must contain finite positive values")
    mass = _positive_finite(chirp_mass_solar, "chirp_mass_solar")
    mass_time = SOLAR_MASS_TIME_SECONDS * mass
    coefficient = (96.0 / 5.0) * np.pi ** (8.0 / 3.0) * mass_time ** (5.0 / 3.0)
    return coefficient * frequency ** (11.0 / 3.0)


def time_between_frequencies(
    start_frequency_hz: float,
    end_frequency_hz: float,
    chirp_mass_solar: float,
) -> float:
    """Return the leading-order elapsed time between two GW frequencies."""
    start = _positive_finite(start_frequency_hz, "start_frequency_hz")
    end = _positive_finite(end_frequency_hz, "end_frequency_hz")
    if end <= start:
        raise ValueError("end_frequency_hz must exceed start_frequency_hz")
    mass = _positive_finite(chirp_mass_solar, "chirp_mass_solar")
    mass_time = SOLAR_MASS_TIME_SECONDS * mass
    prefactor = 5.0 / 256.0 * (np.pi * mass_time) ** (-8.0 / 3.0) * mass_time
    return float(prefactor * (start ** (-8.0 / 3.0) - end ** (-8.0 / 3.0)))


def frequency_evolution(
    elapsed_time_s: ArrayLike,
    chirp_mass_solar: float,
    start_frequency_hz: float,
) -> npt.NDArray[np.float64]:
    """Evaluate the analytic leading-order frequency evolution.

    Time is measured from ``start_frequency_hz``.  Values at or beyond the
    model's formal divergent coalescence time are rejected.
    """
    elapsed = np.asarray(elapsed_time_s, dtype=float)
    if np.any(~np.isfinite(elapsed)) or np.any(elapsed < 0.0):
        raise ValueError("elapsed_time_s must contain finite non-negative values")
    start = _positive_finite(start_frequency_hz, "start_frequency_hz")
    mass = _positive_finite(chirp_mass_solar, "chirp_mass_solar")
    mass_time = SOLAR_MASS_TIME_SECONDS * mass
    coefficient = (96.0 / 5.0) * np.pi ** (8.0 / 3.0) * mass_time ** (5.0 / 3.0)
    bracket = start ** (-8.0 / 3.0) - (8.0 / 3.0) * coefficient * elapsed
    if np.any(bracket <= 0.0):
        raise ValueError("elapsed_time_s reaches the formal coalescence singularity")
    return bracket ** (-3.0 / 8.0)


def phase_from_frequency(
    frequency_hz: ArrayLike,
    chirp_mass_solar: float,
    start_frequency_hz: float,
    *,
    phase_0: float = 0.0,
) -> npt.NDArray[np.float64]:
    """Return analytic GW phase satisfying ``d phase / dt = 2 pi f``."""
    frequency = np.asarray(frequency_hz, dtype=float)
    if np.any(~np.isfinite(frequency)) or np.any(frequency <= 0.0):
        raise ValueError("frequency_hz must contain finite positive values")
    start = _positive_finite(start_frequency_hz, "start_frequency_hz")
    roundoff_floor = start * (1.0 - 16.0 * np.finfo(float).eps)
    if np.any(frequency < roundoff_floor):
        raise ValueError("frequency_hz must not be below start_frequency_hz")
    frequency = np.maximum(frequency, start)
    mass = _positive_finite(chirp_mass_solar, "chirp_mass_solar")
    initial_phase = float(phase_0)
    if not np.isfinite(initial_phase):
        raise ValueError("phase_0 must be finite")
    mass_time = SOLAR_MASS_TIME_SECONDS * mass
    coefficient = (96.0 / 5.0) * np.pi ** (8.0 / 3.0) * mass_time ** (5.0 / 3.0)
    accumulated = (
        6.0
        * np.pi
        / (5.0 * coefficient)
        * (start ** (-5.0 / 3.0) - frequency ** (-5.0 / 3.0))
    )
    return initial_phase + accumulated


def isco_frequency(total_mass_solar: float) -> float:
    """Return the Schwarzschild-ISCO GW frequency in hertz.

    This is used only as a transparent inspiral cutoff convention.  For a
    comparable-mass binary it is not an exact merger frequency.
    """
    total_mass = _positive_finite(total_mass_solar, "total_mass_solar")
    return float(
        1.0
        / (
            6.0 ** (3.0 / 2.0)
            * np.pi
            * SOLAR_MASS_TIME_SECONDS
            * total_mass
        )
    )


def generate_inspiral(
    mass_1_solar: float,
    mass_2_solar: float,
    *,
    start_frequency_hz: float,
    sample_rate_hz: float,
    end_frequency_hz: float | None = None,
    distance_mpc: float = 100.0,
    inclination_rad: float = 0.0,
    phase_0: float = 0.0,
) -> InspiralWaveform:
    """Generate uniformly sampled leading-order inspiral polarizations.

    ``f`` is gravitational-wave frequency.  The cross-polarization sign is a
    convention; this implementation uses ``h_cross = A cos(i) sin(phase)``.
    The requested endpoint must not exceed the Schwarzschild-ISCO cutoff and
    must lie strictly below the Nyquist frequency.
    """
    mass_1 = _positive_finite(mass_1_solar, "mass_1_solar")
    mass_2 = _positive_finite(mass_2_solar, "mass_2_solar")
    start = _positive_finite(start_frequency_hz, "start_frequency_hz")
    sample_rate = _positive_finite(sample_rate_hz, "sample_rate_hz")
    distance = _positive_finite(distance_mpc, "distance_mpc")
    inclination = float(inclination_rad)
    if not np.isfinite(inclination):
        raise ValueError("inclination_rad must be finite")

    cutoff = isco_frequency(mass_1 + mass_2)
    end = cutoff if end_frequency_hz is None else _positive_finite(
        end_frequency_hz, "end_frequency_hz"
    )
    if end <= start:
        raise ValueError("end_frequency_hz must exceed start_frequency_hz")
    if end > cutoff * (1.0 + 10.0 * np.finfo(float).eps):
        raise ValueError("end_frequency_hz exceeds the stated inspiral cutoff")
    if end >= 0.5 * sample_rate:
        raise ValueError("sample_rate_hz must place the endpoint below Nyquist")

    mass_chirp = chirp_mass(mass_1, mass_2)
    duration = time_between_frequencies(start, end, mass_chirp)
    sample_count = int(np.floor(duration * sample_rate)) + 1
    if sample_count < 2:
        raise ValueError("sampling choices produce fewer than two samples")
    time = np.arange(sample_count, dtype=float) / sample_rate
    frequency = frequency_evolution(time, mass_chirp, start)
    phase = phase_from_frequency(frequency, mass_chirp, start, phase_0=phase_0)

    mass_time = SOLAR_MASS_TIME_SECONDS * mass_chirp
    distance_metres = distance * MEGAPARSEC_METRES
    amplitude = (
        4.0
        * c
        * mass_time ** (5.0 / 3.0)
        * (np.pi * frequency) ** (2.0 / 3.0)
        / distance_metres
    )
    cosine_inclination = np.cos(inclination)
    h_plus = (
        amplitude
        * 0.5
        * (1.0 + cosine_inclination**2)
        * np.cos(phase)
    )
    h_cross = amplitude * cosine_inclination * np.sin(phase)
    return InspiralWaveform(
        time=time,
        frequency=frequency,
        phase=phase,
        amplitude=amplitude,
        h_plus=h_plus,
        h_cross=h_cross,
        sample_rate=sample_rate,
        cutoff_frequency=cutoff,
    )


def one_sided_amplitude_spectrum(
    signal: ArrayLike,
    sample_rate_hz: float,
    *,
    window: str = "boxcar",
) -> tuple[npt.NDArray[np.float64], npt.NDArray[np.float64]]:
    """Return DFT bin frequencies and a one-sided amplitude spectrum.

    The amplitude normalization compensates for the coherent gain of the
    selected window.  It is suitable for the deterministic demonstrations in
    this module, not a power spectral density estimator for detector noise.
    """
    values = np.asarray(signal, dtype=float)
    if values.ndim != 1 or values.size < 2 or not np.all(np.isfinite(values)):
        raise ValueError("signal must be a finite one-dimensional array")
    sample_rate = _positive_finite(sample_rate_hz, "sample_rate_hz")
    if window == "boxcar":
        weights = np.ones(values.size)
    elif window == "hann":
        weights = np.hanning(values.size)
    else:
        raise ValueError("window must be 'boxcar' or 'hann'")
    coherent_gain = np.sum(weights)
    if coherent_gain == 0.0:
        raise ValueError("window has zero coherent gain")
    transform = np.fft.rfft(values * weights)
    amplitude = 2.0 * np.abs(transform) / coherent_gain
    amplitude[0] *= 0.5
    if values.size % 2 == 0:
        amplitude[-1] *= 0.5
    frequencies = np.fft.rfftfreq(values.size, d=1.0 / sample_rate)
    return frequencies, amplitude
