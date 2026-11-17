# Module 3: geodesics and relativistic orbits

This module compares Newtonian and relativistic bound orbits using a supplied
dimensionless Schwarzschild orbit equation. It teaches ODE formulation, event
detection, convergence studies, root finding and stability analysis; it does
not derive the geodesic equation from differential geometry.


## Prerequisites

You should be comfortable with modules 1 and 2, derivatives, first-order ODE
systems and elementary orbital terminology. `solve_ivp` is introduced here,
so prior SciPy ODE experience is helpful but not required.


## Learning objectives

After this module, you should be able to:

- convert a second-order orbit equation to a first-order system;
- measure perihelion advance with direction-aware ODE events;
- separate solver tolerance error from weak-field approximation error;
- validate trajectories with a conserved first integral;
- obtain exact circular-orbit references with SymPy, find the roots numerically,
  check their original-equation residuals and infer stability from a local
  perturbation equation.


## Order

1. `01_orbit_equation.ipynb`
2. `02_perihelion_precession.ipynb`
3. `03_effective_potential.ipynb`
4. [`../../hands-on/03_geodesics/`](../../hands-on/03_geodesics/)

The notebooks use `relativistic_orbits.py`. That file contains numerical
calculations and diagnostics, not plotting or hidden physical choices.
It favours explicit validation and dense output for teaching. Large parameter
sweeps should benchmark whether repeated validation, dense interpolation and a
fixed `max_step` remain justified.


## Model and conventions

The dimensionless model is

$$
\frac{d^2w}{d\phi^2}=1-w+3\varepsilon w^2,
\qquad
w=\frac{p}{r},
\qquad
p=\frac{h^2}{GM},
\qquad
\varepsilon=\frac{GM}{pc^2}.
$$

Here $\phi$ is azimuthal angle, $r$ is Schwarzschild coordinate radius, $h$ is
conserved specific angular momentum, $G$ is Newton's gravitational constant,
$M$ is the central mass and $c$ is the speed of light. Setting
$\varepsilon=0$ recovers the Newtonian orbit equation. The initial parameter
called eccentricity is exactly Newtonian only in that limit.


## Computational cross-reference

The event-detection and convergence workflow complements the
[`pendulum_period.ipynb`](https://github.com/gjbex/Scientific-Python/blob/master/source-code/pendulum_period.ipynb)
tutorial in Scientific Python. The circular-orbit residual checks reinforce the
root-validation principles in
[`multidimensional_root_finding.ipynb`](https://github.com/gjbex/Scientific-Python/blob/master/source-code/numpy/multidimensional_root_finding.ipynb).
The relativity notebooks are applications, not replacements for those canonical
method explanations.


## Run and validate

From the repository root:

```bash
pixi run lab
pixi run test
pixi run validate-notebooks
```

The notebooks run offline and write no persistent artifacts. Automated checks
cover the Newtonian limit, the conserved first integral, weak-field precession,
circular-root residuals and stability signs. Independent relativity review and
participant pilots remain release gates.
