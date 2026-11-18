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
4. [`docs/python-library-concepts.md`](docs/python-library-concepts.md):
   notebook-by-notebook overview of the Python concepts being taught.
5. [`SETUP.md`](SETUP.md): installation and setup verification.
6. [`IMPLEMENTATION_PLAN.md`](IMPLEMENTATION_PLAN.md): module work packages,
   validation gates and development sequence.
7. [`python_for_general_relativity.md`](python_for_general_relativity.md): the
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

Technical material through milestone 5 is implemented and passes the repository's
technical checks. This does not mean that the milestones or training are
complete: external domain review, teaching review and representative pilots are
deliberately deferred until the complete training can be assessed together.

The available material covers:

- module 1: special relativity, Lorentz transformations and numerical
  invariants;
- module 2: Schwarzschild time dilation, proper radial distance and Flamm's
  paraboloid;
- module 3: relativistic orbit integration, event-based perihelion precession,
  convergence and circular-orbit stability;
- module 4: photon capture, scattering and the critical impact parameter;
- module 5: gravitational-wave polarizations, a leading-order inspiral chirp,
  sampling and Fourier analysis;
- module 6: synthetic noise, PSD estimation, whitening, matched filtering and
  HDF5 data;
- capstone stage A: an offline synthetic template-bank recovery;
- optional milestone 5 extension: checksummed GW150914 data, a two-detector
  observational workflow and focused Astropy, EinsteinPy, GWpy and PyCBC
  comparisons in isolated environments.

Bilby parameter inference remains deliberately deferred because a defensible
extension needs explicit prior, likelihood and sampler-validation material.
The observational path is technically runnable but is not release-ready until
it has received independent gravitational-wave data-analysis review.


## Setup

See [SETUP.md](SETUP.md) for the preferred Pixi setup, the Conda-compatible
fallback and validation commands.


## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before
opening issues or pull requests.
