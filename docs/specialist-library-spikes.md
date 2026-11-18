# Optional specialist-library compatibility spikes

These checks decide whether a library can support a focused comparison
notebook. Passing a solve and import check is necessary but not sufficient:
the library must also answer a concrete computational question without becoming
a hidden prerequisite or an API survey.


## Recorded environment

- Date: 2026-11-17
- Platform: Linux 64-bit, glibc 2.35
- Python: 3.12
- Pixi: 0.83.0
- Channel: conda-forge

Only Linux was tested. The optional environments must not be advertised as
validated on macOS or Windows until their solve, import, representative
operation and notebook checks have run there.


## Results and decisions

| Library | Resolved version | Representative operation | Approximate isolated environment footprint | Decision |
| --- | --- | --- | --- | --- |
| Astropy | 8.0.2 | Convert one light-second to kilometres with constants and quantities | 1.1 GB | Adopt a unit-safety comparison in module 2 |
| EinsteinPy | 0.3.1 | Construct the predefined Schwarzschild metric and one Christoffel symbol | 479 MB | Adopt one symbolic cross-check, with an API-stability warning |
| GWpy | 4.1.0 | Construct a `TimeSeries` and compute its Fourier transform | 168 MB | Adopt a metadata-aware time-series/PSD comparison in module 6 |
| PyCBC | 2.10.0 | Generate an `IMRPhenomD` inspiral-merger-ringdown waveform | 781 MB | Adopt a model-boundary comparison in module 6 |
| Bilby | 2.8.2 | Evaluate a Gaussian likelihood with explicit priors | 125 MB | Defer sampling and parameter inference to an advanced extension |

The footprints include Python and transitive libraries and are not download
sizes. They were measured with `du` on Pixi's isolated cached environments, so
hard-linking and a warm cache can make actual disk and network costs differ.
Cold solves took approximately 10--30 seconds on the test system; these are
setup observations, not portable performance benchmarks.


## Why Bilby is deferred

Bilby is technically compatible, but a defensible inference notebook also
requires prior design, likelihood assumptions, sampler convergence diagnostics,
posterior checks and substantially more runtime. Adding a token sampler call
would demonstrate syntax rather than scientific inference. Deferral preserves
the computational focus of milestone 5 and avoids implying that parameter
estimation is validated merely because a sampler returned samples. The minimal
Bilby 2.8.2 check also emits a deprecation warning for legacy parameter-state
access scheduled for removal in Bilby 3, which reinforces the cost of adding a
version-sensitive notebook without a strong learning objective.


## Reproduce the checks

Each adopted library has a separate locked Pixi environment and notebook task:

```bash
pixi run -e astropy validate-astropy
pixi run -e einsteinpy validate-einsteinpy
pixi run -e gwpy validate-gwpy
pixi run -e pycbc validate-pycbc
```

Bilby remains installable for follow-up experimentation:

```bash
pixi run -e bilby python -c "import bilby; print(bilby.__version__)"
```

The core training and its validation do not install or import any of these
packages.
