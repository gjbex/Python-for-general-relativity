# Module 4: photon trajectories and gravitational lensing

This module studies equatorial null trajectories in Schwarzschild spacetime.
It turns ODE output into explicit captured, scattered or undetermined
classifications and then locates the critical impact parameter separating
capture from scattering.


## Prerequisites

Complete module 3 first. You should understand first-order ODE systems,
direction-aware events, bracketing and residual checks. No ray-tracing or image
processing experience is required.


## Learning objectives

After this module, you should be able to:

- map an asymptotic impact parameter to consistent finite-radius initial data;
- classify a simulated trajectory from physical terminal events;
- preserve an explicit undetermined state when the integration interval is too
  short;
- derive the photon sphere and exact critical impact parameter from a symbolic
  double-root condition;
- bracket the capture/scattering transition and quantify its numerical
  uncertainty;
- distinguish the horizon, photon sphere, critical impact parameter and
  observed black-hole shadow.


## Order

1. `01_photon_trajectories.ipynb`
2. `02_critical_impact_parameter.ipynb`
3. [`../../hands-on/04_gravitational_lensing/`](../../hands-on/04_gravitational_lensing/)

The notebooks use `photon_orbits.py`, which contains the ODE, initial-condition
mapping, event-based classification and threshold bisection.
The implementation prioritizes transparent classification over throughput.
Near-critical bisection repeatedly solves ODEs and becomes expensive as the
requested bracket narrows; parallel or surrogate approaches belong in a later
performance-oriented extension, not in this introductory algorithm.


## Model and conventions

Define

$$
u=\frac{GM}{rc^2}, \qquad B=\frac{bc^2}{GM},
$$

where $r$ is Schwarzschild coordinate radius and $b$ is the asymptotic impact
parameter. The orbital equation and its first integral are

$$
\frac{d^2u}{d\phi^2}=-u+3u^2,
\qquad
\left(\frac{du}{d\phi}\right)^2+u^2-2u^3=\frac{1}{B^2}.
$$

The horizon is at $u=1/2$, the photon sphere at $u=1/3$, and the exact critical
impact parameter is $B_{\mathrm{crit}}=3\sqrt{3}$. A finite integration that
reaches neither capture nor escape is inconclusive, not evidence for a stable
photon orbit.


## Computational cross-reference

This module reuses the event semantics from Scientific Python's
[`pendulum_period.ipynb`](https://github.com/gjbex/Scientific-Python/blob/master/source-code/pendulum_period.ipynb)
in a classification problem. The threshold search adds an important caveat:
root-like bisection is trustworthy only when every categorical evaluation is
itself resolved.


## Run and validate

From the repository root:

```bash
pixi run lab
pixi run test
pixi run validate-notebooks
```

The notebooks work offline. Automated checks cover initial-state consistency,
first-integral conservation, representative classifications, the explicit
undetermined state and recovery of the exact critical value. Independent
domain review and participant pilots remain release gates.
