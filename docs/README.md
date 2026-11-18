# Python for general relativity

This training uses physically meaningful examples from relativity to develop
transferable scientific-computing skills in Python. It is not a first course in
general relativity and does not attempt research-grade gravitational-wave data
analysis.

The same notebooks support self-paced learning and instructor-led sessions.
The complete duration has deliberately not been set. It will be determined
after all core modules are finished and both delivery modes have been piloted.


## Learning outcomes

After completing the relevant modules, you will be able to:

- translate supplied relativistic models into vectorized NumPy calculations;
- apply numerical quadrature, root finding and ODE integration while checking
  domains, residuals, invariants and convergence;
- create visualizations that expose physical behaviour without confusing a
  coordinate representation with a directly observed quantity;
- generate and sample simplified gravitational-wave signals;
- explain the roles of noise spectra, whitening and matched filtering in a
  pedagogical detection pipeline;
- identify where a numerical implementation is inaccurate and where the
  underlying physical model is inadequate.


## Schedule

No fixed schedule is published during development. The intended module order
is:

1. special relativity;
2. curved spacetime;
3. geodesics and relativistic orbits;
4. photon trajectories and gravitational lensing;
5. gravitational waves;
6. gravitational-wave detection;
7. a synthetic and, optionally, observational capstone.

Modules 1--6, synthetic capstone stage A and the optional observational
extension are implemented and pass their automated numerical and notebook
checks, but they are not considered complete. External review and participant
pilots are deferred until the complete training can be assessed together. A future
instructor-led schedule will include setup, questions, exercises, solution
discussion, breaks and contingency rather than reporting only presentation
time.


## Training materials

- [`source-code/`](https://github.com/gjbex/Python-for-general-relativity/tree/main/source-code)
  contains explanatory notebooks and the numerical routines they demonstrate.
- [`hands-on/`](https://github.com/gjbex/Python-for-general-relativity/tree/main/hands-on)
  contains starter exercises and complete reference solutions in separate
  directories.
- [`SETUP.md`](https://github.com/gjbex/Python-for-general-relativity/blob/main/SETUP.md)
  describes installation and verification.
- [`docs/conventions.md`](conventions.md) records the notation and notebook
  conventions used by the implemented modules.
- [`docs/learning-paths.md`](learning-paths.md) separates the ordered physics
  path from technique-focused computational selections.
- [`docs/python-library-concepts.md`](python-library-concepts.md) maps every
  tutorial and exercise to the Python-library concepts it teaches or
  reinforces.
- [`docs/specialist-library-spikes.md`](specialist-library-spikes.md) records
  the optional dependency checks, environment cost and adopt/defer decisions.

For self-paced use, follow each module README and complete its exercise before
reading the solution. In an instructor-led session, the instructor may select
notebooks and group the exercises into a contiguous hands-on block; the
notebooks remain the persistent reference after the session.


## Target audience

The training is intended for physicists, mathematicians, astronomers and other
researchers who want to develop scientific-computing skills through relativity
and gravitational-wave examples. Prior study of differential geometry is not
required for the introductory modules.


## Prerequisites

Required prerequisites are:

- basic Python: variables, functions, imports, arrays or lists, conditionals
  and loops;
- elementary calculus and linear algebra;
- the ability to run a Jupyter notebook and read a short Python function.

Familiarity with mechanics and ordinary differential equations is required for
modules 3 and 4, but not for modules 1 and 2. General relativity, tensor
calculus and gravitational-wave data-analysis packages are not assumed.


### Quick self-assessment

You are ready for modules 1 and 2 if you can do most of the following without
needing an introduction to the Python syntax itself:

- create a NumPy array and apply a mathematical function to all its elements;
- write and call a function with one or two arguments;
- interpret a two-dimensional matrix-vector product;
- plot one array against another;
- explain the difference between a computational result and a check that the
  result is credible.

If the NumPy-specific items are unfamiliar but basic Python is comfortable,
the notebooks provide enough explanation to proceed slowly in self-paced mode.
An introductory NumPy course remains a more efficient prerequisite for a fast
instructor-led session.

Before modules 3 and 4, you should additionally be able to rewrite a simple
second-order ODE as two first-order equations and interpret a root of a scalar
function. The notebooks introduce SciPy's interfaces, but not the underlying
calculus from scratch.

Before module 5, you should also be comfortable with complex numbers, uniform
sampling and the idea that a sinusoid has a frequency. The module introduces
the FFT conventions it uses; prior signal-processing coursework is not
required.


### Software and access requirements

You need a laptop or desktop on which you can create the documented Python
environment and run JupyterLab. The initial locked Pixi environment is
validated on Linux. The Conda-compatible environment is provided for other
platforms but has not yet received the same clean-environment validation.

Modules 1--6 and synthetic capstone stage A work offline after installation.
They require no account, remote service, GPU or observational data download.
The milestone 5 GW150914 notebook is explicitly optional and requires one
checksummed download step. Specialist comparison notebooks use separate Pixi
environments so they cannot silently become core dependencies.


## Level of the Material

Modules 1 and 2 are introductory to intermediate scientific Python applied to
relativity. Modules 3 and 4 are intermediate numerical-methods material.
Module 5 introduces intermediate signal processing through a simplified
inspiral model. Module 6 and capstone stage A introduce intermediate PSD,
whitening and matched-filter reasoning. The observational and specialist
comparisons are advanced extensions rather than hidden prerequisites.


## Trainer(s)

- Geert Jan Bex

Domain reviewers for relativity and gravitational-wave data analysis still
need to be appointed before the corresponding material is released.
