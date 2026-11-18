# Synthetic detector fixture

`synthetic_detector.h5` is a small, intentionally tracked reference fixture for
offline teaching and automated tests. It is generated data, not observational
detector data.

The file contains:

- `/strain`: eight seconds of dimensionless coloured noise with one injected
  leading-order inspiral signal;
- `/reference_noise`: an independent 64-second realization from the same
  stationary toy PSD, used for PSD estimation;
- `/template_parameters`: the supplied template model and normalization
  metadata.

The injection time is omitted from the HDF5 metadata so it can serve as the
exercise target. It is not a secret: the generator and manifest record the
truth for reproducibility and automated validation. Participants should avoid
reading those values until they have completed the recovery.

Regenerate the file from the repository root with:

```bash
pixi run python source-code/06_gravitational_wave_detection/generate_fixture.py
```

The fixture uses only synthetic data and has no external source, access or
license restriction. `manifest.json` records its SHA-256 checksum, seeds,
dimensions, units and injected truth. A checksum establishes file identity; it
does not validate the signal-processing method.


## Optional GW150914 data

`gw150914_manifest.json` records the URLs, MD5 and SHA-256 checksums, checksum
origins, revision, license and event metadata for two
32-second GWOSC strain files and the supplied numerical-relativity waveform.
The files are not tracked by Git. Download and verify them from the repository
root with:

```bash
pixi run download-gw150914
```

They are stored under `downloads/gw150914/`, which is ignored by Git. Revision
2 of the 4 kHz files is intentional: GWOSC reports a phase error in the
revision-1 downsampled files. Recheck existing files without network access
with:

```bash
pixi run python source-code/06_gravitational_wave_detection/download_gw150914.py --verify-only
```

GWOSC publishes the MD5 values for the two strain records. The manifest labels
the numerical-relativity waveform's MD5 and all SHA-256 values as locally
recorded identities rather than misrepresenting them as GWOSC-published
checksums. The data are released by GWOSC under CC BY 4.0. Follow the
acknowledgement guidance linked from the manifest when redistributing results.
