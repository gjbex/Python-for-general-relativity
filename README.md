# Python for general relativity

Computational training material that uses special and general relativity to
teach modelling, numerical approximation, verification and visualization with
Python.

The material is being developed for both self-paced learning and
instructor-led sessions. The duration is intentionally not fixed yet; it will
be determined after the complete learning path has been implemented and
piloted.


## What is it?

1. [`docs/README.md`](docs/README.md): learning outcomes, audience,
   prerequisites and curriculum status.
2. [`source-code`](source-code): explanatory notebooks, demonstrations and
   small reusable numerical routines.
3. [`hands-on`](hands-on): participant exercises and separate reference
   solutions.
4. [`SETUP.md`](SETUP.md): installation and setup verification.
5. [`IMPLEMENTATION_PLAN.md`](IMPLEMENTATION_PLAN.md): module work packages,
   validation gates and development sequence.
6. [`python_for_general_relativity.md`](python_for_general_relativity.md): the
   curriculum and repository design proposal on which the implementation is
   based.


## Website

The training website is rendered from `docs/` using GitHub Pages with Jekyll and
the `jekyll-theme-slate` theme.

After creating the GitHub repository, configure Pages as follows:

* Source: deploy from a branch.
* Branch: `main` or `master`.
* Folder: `/docs`.


## Current content

Milestones 1--3 provide technically validated material for:

- module 1: special relativity, Lorentz transformations and numerical
  invariants;
- module 2: Schwarzschild time dilation, proper radial distance and Flamm's
  paraboloid;
- module 3: relativistic orbit integration, event-based perihelion precession,
  convergence and circular-orbit stability;
- module 4: photon capture, scattering and the critical impact parameter;
- module 5: gravitational-wave polarizations, a leading-order inspiral chirp,
  sampling and Fourier analysis.

Modules 6 and 7 remain part of the implementation plan and should not yet be
described as available training material. The implemented modules still need
independent domain review and representative learner pilots before release.


## Setup

See [SETUP.md](SETUP.md) for the preferred Pixi setup, the Conda-compatible
fallback and validation commands.


## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before
opening issues or pull requests.
