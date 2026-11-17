# Source code

Explanatory notebooks and small numerical routines for the training.


## Implemented modules

1. [`01_special_relativity/`](01_special_relativity/): relativistic
   kinematics, Lorentz transformations, invariants and Minkowski diagrams.
2. [`02_curved_spacetime/`](02_curved_spacetime/): Schwarzschild time
   dilation, proper radial distance and Flamm's paraboloid.
3. [`03_geodesics/`](03_geodesics/): relativistic orbit integration,
   event-based perihelion precession, convergence and circular-orbit stability.
4. [`04_gravitational_lensing/`](04_gravitational_lensing/): photon capture,
   scattering and the critical impact parameter.
5. [`05_gravitational_waves/`](05_gravitational_waves/): polarization tensors,
   a leading-order inspiral chirp, sampling and Fourier analysis.

The remaining modules in `IMPLEMENTATION_PLAN.md` have not yet been
implemented. Modules 1--5 pass automated checks but still need independent
domain review and participant pilots before release.


## Running the notebooks

From the repository root:

```bash
pixi run lab
```

Follow each module's README for its notebook order, prerequisites and expected
behaviour.


## Conventions

The notebooks are tutorials: their explanations must be sufficient for
self-paced use and their executable sections must remain usable in an
instructor-led session. Reusable or scientifically testable computations live
in short module-local Python files rather than being available only as hidden
notebook state.

Committed notebooks contain no generated outputs. Validation executes an
in-memory copy and does not rewrite the source.
