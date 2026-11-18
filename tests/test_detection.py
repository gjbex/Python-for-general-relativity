from __future__ import annotations

import hashlib
import json
from pathlib import Path

import h5py
import numpy as np
import pytest


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
FIXTURE_DIRECTORY = (
    REPOSITORY_ROOT / "source-code/06_gravitational_wave_detection/data"
)


def _inspiral_signal(waveforms, mass: float, sample_rate: float) -> np.ndarray:
    waveform = waveforms.generate_inspiral(
        mass,
        mass,
        start_frequency_hz=30.0,
        end_frequency_hz=120.0,
        sample_rate_hz=sample_rate,
        distance_mpc=100.0,
    )
    return waveform.h_plus


def test_colored_noise_variance_matches_integrated_psd(detection) -> None:
    sample_rate = 512.0
    sample_count = 65_536
    noise = detection.generate_colored_noise(
        sample_count, sample_rate, seed=1742
    )
    frequencies = np.fft.rfftfreq(sample_count, d=1.0 / sample_rate)
    expected_variance = np.trapezoid(
        detection.toy_detector_psd(frequencies), frequencies
    )
    assert np.var(noise) == pytest.approx(expected_variance, rel=0.04)


def test_welch_estimate_recovers_target_psd_in_central_band(detection) -> None:
    sample_rate = 512.0
    noise = detection.generate_colored_noise(
        64 * int(sample_rate), sample_rate, seed=1931
    )
    frequencies, estimated = detection.estimate_psd(
        noise, sample_rate, segment_seconds=2.0
    )
    expected = detection.toy_detector_psd(frequencies)
    band = (frequencies >= 30.0) & (frequencies <= 200.0)
    median_ratio = np.median(estimated[band] / expected[band])
    assert median_ratio == pytest.approx(1.0, rel=0.12)


def test_whitening_has_unit_variance_away_from_tapered_edges(detection) -> None:
    sample_rate = 512.0
    noise = detection.generate_colored_noise(
        32 * int(sample_rate), sample_rate, seed=2407
    )
    frequencies = np.fft.rfftfreq(noise.size, d=1.0 / sample_rate)
    psd = detection.toy_detector_psd(frequencies)
    whitened = detection.whiten(noise, sample_rate, frequencies, psd)
    central = whitened[noise.size // 10 : -noise.size // 10]
    assert np.mean(central) == pytest.approx(0.0, abs=0.04)
    assert np.std(central) == pytest.approx(1.0, rel=0.06)


def test_matched_filter_self_overlap_equals_template_norm(detection, waveforms) -> None:
    sample_rate = 512.0
    signal = _inspiral_signal(waveforms, 15.0, sample_rate)
    template = detection.padded_template(signal, int(8 * sample_rate))
    frequencies = np.fft.rfftfreq(template.size, d=1.0 / sample_rate)
    psd = detection.toy_detector_psd(frequencies)
    norm = detection.noise_weighted_norm(
        template, sample_rate, frequencies, psd, low_frequency_hz=25.0
    )
    _, snr = detection.matched_filter_snr(
        template,
        template,
        sample_rate,
        frequencies,
        psd,
        low_frequency_hz=25.0,
    )
    assert snr[0] == pytest.approx(norm, rel=2.0e-15)


def test_seeded_injection_recovers_time_and_expected_snr(detection, waveforms) -> None:
    sample_rate = 512.0
    sample_count = int(8 * sample_rate)
    signal = _inspiral_signal(waveforms, 15.0, sample_rate)
    base_template = detection.padded_template(signal, sample_count)
    frequencies = np.fft.rfftfreq(sample_count, d=1.0 / sample_rate)
    psd = detection.toy_detector_psd(frequencies)
    template, _ = detection.scale_to_optimal_snr(
        base_template,
        12.0,
        sample_rate,
        frequencies,
        psd,
        low_frequency_hz=25.0,
    )
    start_index = int(3.25 * sample_rate)
    noise = detection.generate_colored_noise(
        sample_count, sample_rate, seed=20261117
    )
    data = noise + np.roll(template, start_index)
    lags, snr = detection.matched_filter_snr(
        data,
        template,
        sample_rate,
        frequencies,
        psd,
        low_frequency_hz=25.0,
    )
    peak_index = int(np.argmax(snr))
    assert lags[peak_index] == pytest.approx(3.25, abs=1.0 / sample_rate)
    assert 9.0 < snr[peak_index] < 15.0


def test_mismatched_mass_reduces_recovered_peak(detection, waveforms) -> None:
    sample_rate = 512.0
    sample_count = int(8 * sample_rate)
    frequencies = np.fft.rfftfreq(sample_count, d=1.0 / sample_rate)
    psd = detection.toy_detector_psd(frequencies)
    correct = detection.padded_template(
        _inspiral_signal(waveforms, 15.0, sample_rate), sample_count
    )
    correct, scale = detection.scale_to_optimal_snr(
        correct,
        12.0,
        sample_rate,
        frequencies,
        psd,
        low_frequency_hz=25.0,
    )
    wrong = detection.padded_template(
        _inspiral_signal(waveforms, 12.0, sample_rate), sample_count
    ) * scale
    data = np.roll(correct, int(3.25 * sample_rate))
    _, correct_snr = detection.matched_filter_snr(
        data, correct, sample_rate, frequencies, psd, low_frequency_hz=25.0
    )
    _, wrong_snr = detection.matched_filter_snr(
        data, wrong, sample_rate, frequencies, psd, low_frequency_hz=25.0
    )
    assert np.max(wrong_snr) < 0.75 * np.max(correct_snr)


def test_injection_rejects_wrapping(detection) -> None:
    with pytest.raises(ValueError, match="does not fit"):
        detection.inject_at_index(np.zeros(10), np.ones(4), 8)


def test_offline_fixture_checksum_schema_and_end_to_end_recovery(
    detection, waveforms
) -> None:
    manifest = json.loads((FIXTURE_DIRECTORY / "manifest.json").read_text())
    fixture_path = FIXTURE_DIRECTORY / manifest["file"]
    digest = hashlib.sha256(fixture_path.read_bytes()).hexdigest()
    assert digest == manifest["sha256"]

    with h5py.File(fixture_path, "r") as handle:
        assert handle.attrs["schema_version"] == manifest["schema_version"]
        assert set(handle) == {"reference_noise", "strain", "template_parameters"}
        sample_rate = float(handle.attrs["sample_rate_hz"])
        strain = handle["strain"][:]
        reference_noise = handle["reference_noise"][:]
        parameters = dict(handle["template_parameters"].attrs)

    psd_frequency, psd = detection.estimate_psd(
        reference_noise, sample_rate, segment_seconds=2.0
    )
    waveform = waveforms.generate_inspiral(
        parameters["mass_1_solar"],
        parameters["mass_2_solar"],
        start_frequency_hz=parameters["start_frequency_hz"],
        end_frequency_hz=parameters["end_frequency_hz"],
        sample_rate_hz=sample_rate,
        distance_mpc=parameters["distance_mpc_before_scaling"],
    )
    template = detection.padded_template(waveform.h_plus, strain.size)
    lags, snr = detection.matched_filter_snr(
        strain,
        template,
        sample_rate,
        psd_frequency,
        psd,
        low_frequency_hz=parameters["low_frequency_hz"],
    )
    peak_index = int(np.argmax(snr))
    truth = manifest["injection"]
    assert lags[peak_index] == pytest.approx(truth["time_s"], abs=1.0 / sample_rate)
    assert 9.0 < snr[peak_index] < 15.0
