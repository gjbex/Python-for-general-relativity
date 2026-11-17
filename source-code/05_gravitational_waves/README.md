# Module 5: gravitational waves

This module connects the orbital narrative to a deliberately simplified
gravitational-wave signal model. It uses tensor operations, ODE verification,
uniform sampling and FFTs. The physical model is restricted to a weak-field,
quasi-circular, nonspinning inspiral and is never extended through merger or
ringdown.


## Prerequisites

Complete module 3 first. Module 4 is part of the ordered physics path but is
not a computational prerequisite here. You should be comfortable with NumPy
arrays, matrices, ODE integration and residual or reference checks. No tensor
calculus or gravitational-wave analysis package is assumed.


## Learning objectives

After this module, you should be able to:

- construct and verify transverse, trace-free polarization tensors;
- turn the leading-order frequency equation into a reproducible inspiral-only
  waveform with explicit units and conventions;
- compare analytic frequency and phase relations with numerical integration;
- choose a sample rate and duration from the intended frequency content;
- explain leakage, windowing and aliasing without treating an FFT plot as
  self-validating;
- identify where the simplified physical model must be stopped.


## Order

1. `01_polarizations.ipynb`
2. `02_inspiral_chirp.ipynb`
3. `03_sampling_and_fft.ipynb`
4. [`../../hands-on/05_gravitational_waves/`](../../hands-on/05_gravitational_waves/)

The notebooks use `waveforms.py`. It separates physical parameters from
sampling choices and contains the numerical contracts tested by the repository.
The helper uses gravitational-wave frequency, which is twice the orbital
frequency, throughout.


## Model and conventions

The wave propagates in the positive $z$ direction and uses the $(+,-,-,-)$
metric signature. The transverse basis is $(x,y)$; the sign of the cross
polarization is stated where the strain is generated. Component and chirp
masses are expressed in solar masses, time in seconds, frequency in hertz and
distance in megaparsecs.

The waveform uses leading-order frequency evolution and Newtonian amplitude.
It is terminated at or below the gravitational-wave frequency associated with
the Schwarzschild innermost stable circular orbit (ISCO). For a comparable-mass
binary this is a transparent cutoff convention, not an exact merger frequency.
Spin, eccentricity, higher post-Newtonian terms, cosmological redshift, detector
response, merger and ringdown are omitted.


## Computational cross-reference

This module reuses ODE verification from module 3, then adds uniform sampling,
Nyquist checks and frequency-domain reasoning. Those signal-processing
principles transfer directly to experimental time series; the inspiral model is
the application, not the general definition of an FFT.


## Run and validate

From the repository root:

```bash
pixi run lab
pixi run test
pixi run validate-notebooks
```

The notebooks work offline and normally execute in well under one minute each
on a current laptop. Course completion time remains open until piloting.
Automated checks cover polarization-tensor identities, analytic/numerical
frequency and phase agreement, inspiral cutoff and Nyquist guards, and FFT
amplitude normalization. Independent gravitational-wave domain review and
participant pilots remain release gates.
