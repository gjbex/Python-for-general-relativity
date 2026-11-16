# Python for General Relativity

## Training concept and relationship to Scientific Python

**Status:** Curriculum and repository design proposal

## 1. Motivation

General relativity and gravitational wave physics provide a coherent application domain for scientific computing in Python. In the context of the gravitational wave research project, a dedicated collection of computational examples could serve both as an alternative track in *Scientific Python* and as the basis for an independent domain-specific training.

The objective is not to teach general relativity from first principles, but to use physically meaningful problems to develop computational skills: mathematical modelling, numerical approximation, verification, simulation, visualization, observational data analysis and physical inference.

The material should be accessible to participants with basic Python programming skills, calculus and linear algebra. Familiarity with ordinary differential equations and mechanics is useful. Advanced differential geometry should not be a prerequisite for the introductory examples; mathematical background should be introduced as needed.

## 2. Relationship to Scientific Python

The proposed material should reside in a **separate sister repository**, rather than a subdirectory or fork of Scientific Python.

| Scientific Python | Python for General Relativity |
| --- | --- |
| General-purpose scientific computing | Domain-specific scientific computing |
| Examples from multiple disciplines | Examples from relativity and gravitational wave physics |
| Canonical explanations of numerical methods and Python libraries | Canonical implementations and explanations of relativistic applications |
| Core scientific Python dependencies | Core dependencies plus optional domain-specific packages |
| Broad research audience | Physicists, mathematicians, astronomers and interested researchers |

The repositories should cross-reference one another but remain independently installable and usable. Git submodules and cross-repository runtime dependencies are unnecessary. Limited repetition is acceptable when it makes a notebook self-contained.

This arrangement supports three usage scenarios:

- Alternative examples and exercises during Scientific Python, without changing its core learning objectives.
- A standalone Python for General Relativity training, using a physics-oriented progression.
- A collection of reproducible computational experiments for self-study and research-oriented reference.

## 3. Learning objectives

After completing the relevant modules, participants should be able to:

- Translate mathematical models into vectorized numerical implementations.
- Use numerical quadrature, root finding, ODE integration and symbolic computation to investigate relativistic systems.
- Design visualizations that reveal physical behaviour and communicate numerical results.
- Verify numerical solutions using analytical limits, conservation laws and convergence studies.
- Generate simplified gravitational wave signals and characterize simulated detector noise.
- Apply basic signal processing and matched filtering to detect signals and estimate physical parameters.
- Understand where simplified models cease to be physically or numerically adequate.

## 4. Proposed curriculum

### Module 1 — Special relativity

Introduce relativistic kinematics through problems requiring only elementary algebra and linear algebra.

| Example | Computational techniques |
| --- | --- |
| Time dilation and length contraction | NumPy arrays, vectorization, plotting |
| Lorentz transformations of events and four-vectors | Broadcasting, matrix multiplication |
| Minkowski diagrams and light cones | Coordinate transformations, visualization |
| Relativistic energy and momentum | Floating-point accuracy, invariants, numerical validation |

Possible exercise: verify the invariance of the spacetime interval under Lorentz boosts, and investigate numerical errors at high Lorentz factors.

### Module 2 — Curved spacetime

Introduce the Schwarzschild metric as a supplied mathematical model, rather than deriving it from Einstein's field equations.

| Example | Computational techniques |
| --- | --- |
| Gravitational time dilation | Vectorization, broadcasting, masking, logarithmic scales |
| Proper radial distance | Numerical quadrature, comparison with analytical results |
| Flamm's paraboloid | Mesh grids, coordinate transformations, 3D visualization |
| Metric, Christoffel symbols and curvature (optional) | SymPy, differentiation, tensor operations |

The embedding diagram represents a particular spatial slice, not four-dimensional spacetime. The distinction between coordinate quantities and quantities measured by physical observers should be made explicit.

### Module 3 — Geodesics and relativistic orbits

Compare Newtonian trajectories with timelike geodesics in Schwarzschild spacetime.

For equatorial orbits, a convenient dimensionless formulation is

$$
\frac{d^2w}{d\phi^2}=1-w+3\varepsilon w^2,
\qquad w=\frac{p}{r},\quad p=\frac{h^2}{GM},\quad \varepsilon=\frac{GM}{pc^2}.
$$

Here $h$ is the conserved specific angular momentum. Setting $\varepsilon=0$ recovers the Newtonian orbital equation.

| Example | Computational techniques |
| --- | --- |
| Newtonian and relativistic planetary orbits | `scipy.integrate.solve_ivp`, coordinate transformations |
| Perihelion precession | Event detection, parameter sweeps |
| Mercury's relativistic perihelion precession | Error analysis, tolerances, weak-field approximation |
| Stable and unstable circular orbits | Effective potentials, root finding, stability analysis |
| Conservation-law checks | Numerical diagnostics, convergence studies |

Start with exaggerated relativistic corrections for visualization, then investigate realistic weak-field parameters. Choose initial conditions that produce the intended bound orbit and distinguish Newtonian eccentricity parameters from relativistic orbital elements.

### Module 4 — Photon trajectories and gravitational lensing

Study null geodesics in Schwarzschild spacetime. With $u=GM/(rc^2)$, the nonradial orbital equation becomes

$$
\frac{d^2u}{d\phi^2}=-u+3u^2.
$$

| Example | Computational techniques |
| --- | --- |
| Gravitational light bending | ODE integration, asymptotic boundary conditions |
| Photon capture versus scattering | Event detection, classification |
| Critical impact parameter | Bracketing and root finding |
| Gravitational lensing | Interpolation, coordinate mapping, image manipulation |
| Black hole shadow (optional) | Ray tracing, multidimensional parameter sweeps |

The exact critical impact parameter $b_{\mathrm{crit}}=3\sqrt{3}GM/c^2$ provides a reference for numerical verification. The shadow and photon sphere should not be confused with the event horizon.

### Module 5 — Gravitational waves

Introduce gravitational waves in the weak-field approximation and simplified models of binary inspiral.

| Example | Computational techniques |
| --- | --- |
| Plus and cross polarizations | Linear algebra, vectorization, animation |
| Deformation of a ring of test particles | Matrix operations, interactive visualization |
| Linear wave propagation (optional) | Finite differences, PDEs, stability and convergence |
| Binary inspiral and chirp generation | ODEs, numerical integration, parameter sweeps |
| Frequency-domain representation | FFT, sampling, windowing |

A leading-order circular inspiral model can be constructed using

$$
\frac{df}{dt}=\frac{96}{5}\pi^{8/3}\left(\frac{G\mathcal{M}}{c^3}\right)^{5/3}f^{11/3},
\qquad
\mathcal{M}=\frac{(m_1m_2)^{3/5}}{(m_1+m_2)^{1/5}}.
$$

The approximation is restricted to the inspiral regime and must not be extrapolated through merger or ringdown. It provides a useful bridge between the orbital examples and gravitational wave detection.

### Module 6 — Gravitational wave detection

Move from idealized physical models to signals embedded in noise and eventually to publicly available observational data.

| Example | Computational techniques |
| --- | --- |
| Simulated detector noise | Random generators, statistics, reproducibility |
| Detector strain data | HDF5, time series, metadata |
| Power spectral density | FFT, Welch estimation, frequency-domain analysis |
| Whitening and filtering | SciPy signal processing |
| Matched filtering | Correlation, FFT-based algorithms, noise weighting |
| Chirp mass estimation | Optimization, parameter estimation, uncertainty |
| Bayesian inference (optional) | Likelihoods, priors, sampling, posterior analysis |

Emphasize the difference between a pedagogical detection pipeline and a scientifically validated analysis. Real detector noise is not generally stationary, white or Gaussian.

## 5. Capstone project — Detecting a binary black hole merger

Use GW150914 as the motivating observational event.

1. Generate a simplified inspiral waveform from a pair of black hole masses.
2. Inject the waveform into reproducible simulated noise.
3. Estimate the noise power spectral density and explore whitening.
4. Implement a basic matched filter and recover the injected signal.
5. Explore detection performance as a function of noise amplitude and template mismatch.
6. Estimate the chirp mass and investigate uncertainty and parameter degeneracy.
7. Retrieve public detector strain data from the Gravitational Wave Open Science Center (GWOSC).
8. Repeat an appropriately adapted analysis using realistic waveform templates and compare results with published reference information.

This project connects forward modelling and inverse problems. A leading-order inspiral model is useful for synthetic exercises, but a realistic analysis of GW150914 requires waveform models that account for merger and ringdown as appropriate. The objective is educational reproduction of selected features, not an independent claim of detection significance or full astrophysical inference.

## 6. Mapping to Scientific Python

The same notebooks can be indexed by computational technique as well as by physics topic.

| Scientific Python topic | Relativity application | Module |
| --- | --- | --- |
| NumPy arrays and vectorization | Time dilation | 1–2 |
| Broadcasting | Lorentz transformations and parameter grids | 1–2 |
| Linear algebra | Four-vectors, metric tensors, polarizations | 1, 2, 5 |
| Eigenvalue problems | Principal axes of tidal deformation | 5 |
| Floating-point precision | Lorentz factors and weak-field precession | 1, 3 |
| Numerical quadrature | Proper distance and proper time | 2 |
| Symbolic computation | Christoffel symbols and curvature | 2 |
| ODE integration | Geodesics and binary inspiral | 3–5 |
| Event detection | Perihelia and photon capture | 3–4 |
| Root finding | Circular orbit stability and critical impact parameter | 3–4 |
| Interpolation | Gravitational lensing | 4 |
| PDE discretization (optional) | Linear wave propagation | 5 |
| FFT and signal processing | Chirps, detector noise and matched filtering | 5–6 |
| Random number generation | Simulated detector noise | 6 |
| Statistics and optimization | Parameter estimation | 6 |
| Scientific data formats | Detector strain and metadata | 6 |
| Matplotlib and ipywidgets | Orbits, curvature, lensing and wave polarization | 1–6 |

The mapping is a proposed alignment, not an audit of the current Scientific Python repository. Exact notebook cross-references and any gaps in coverage should be established during implementation.

## 7. Repository organization

Proposed repository name: `Python-for-General-Relativity`.

```text
Python-for-General-Relativity/
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── CITATION.cff
├── pixi.toml
├── pixi.lock
├── docs/
│   ├── learning-paths.md
│   └── design.md
├── 01_special_relativity/
├── 02_curved_spacetime/
├── 03_geodesics/
├── 04_gravitational_lensing/
├── 05_gravitational_waves/
├── 06_gravitational_wave_detection/
├── 07_projects/
├── data/
│   └── README.md
└── tests/
```

Each module should contain explanatory notebooks, exercises and solutions. Naming, notebook representation and authoring conventions should follow Scientific Python where practical. Git-friendly notebook sources (for example, Jupytext percent format) are worth considering if consistent with the existing workflow.

Two index pages, or two sections of a single learning-path index, should provide navigation:

- **Computational path:** grouped by scientific Python techniques, for use alongside Scientific Python.
- **Physics path:** ordered from relativistic kinematics through curved spacetime, geodesics, gravitational waves and detection.

The notebooks should be the same in both paths; duplication of notebooks is unnecessary. Explicit prerequisites will ensure that learners following the computational path can skip unrelated physics modules safely.

## 8. Software and data

### Core environment

- Python, NumPy, SciPy, Matplotlib and SymPy.
- JupyterLab and ipywidgets for interactive notebooks.
- HDF5 support (e.g. h5py) for observational data.
- pytest for verification of reusable numerical routines.

### Optional domain-specific environments

| Package or resource | Role |
| --- | --- |
| [Astropy](https://www.astropy.org/) | Physical constants and units |
| [EinsteinPy](https://docs.einsteinpy.com/) | Geodesics and symbolic general relativity |
| [GWpy](https://gwpy.github.io/) | Detector data and signal processing |
| [PyCBC](https://pycbc.org/) | Waveforms, matched filtering and gravitational wave analysis |
| [Bilby](https://bilby-dev.github.io/bilby/) | Bayesian inference |
| [GWOSC](https://gwosc.org/) | Public detector data and educational resources |

Pixi features and environments could isolate specialized dependencies from the core environment. The actual package compatibility and platform support must be verified when constructing the environment; the list above is a candidate selection, not a tested dependency specification.

Small synthetic datasets can be generated deterministically. Large observational datasets should be retrieved through documented download scripts rather than committed to Git. Record provenance, event identifiers, detector names, sample rates, data segments, licensing and processing assumptions where relevant.

## 9. Pedagogical and numerical design principles

Every notebook should identify its physical assumptions, prerequisites, computational learning objectives and expected results. Prefer a short mathematical formulation followed by an implementation with standard scientific Python tools, before introducing higher-level domain libraries.

- Use dimensionless variables or explicit units; distinguish geometric units from SI units.
- Document metric signature, coordinate conventions and integration variables when relevant.
- Include an analytical reference, limiting case, conserved quantity or independent verification where possible.
- Treat solver tolerances, discretization errors, sampling and numerical stability as scientific questions rather than implementation details.
- Use fixed random seeds for reproducible stochastic exercises.
- Separate pedagogical examples from performance-oriented or research-grade implementations.
- Keep shared helper code small and transparent so that notebooks do not obscure the algorithms being taught.
- Use automated tests for reference values, numerical invariants and reusable routines; add notebook execution checks where feasible.

## 10. Development roadmap

| Phase | Proposed deliverables | Milestone |
| --- | --- | --- |
| 1 | Lorentz transformations, time dilation, proper distance, Flamm's paraboloid | Introductory NumPy and Matplotlib examples |
| 2 | Relativistic orbits, perihelion precession, photon trajectories | Coherent alternative track for numerical methods |
| 3 | Polarization, chirp simulation and Fourier analysis | Connection to gravitational wave physics |
| 4 | Detector data, matched filtering, parameter estimation, GW150914 capstone | Candidate standalone training |
| 5 | Parallel computing and advanced numerical experiments | Optional HPC-oriented follow-up |

The material should support two delivery modes:

- self-paced learning through the complete documented notebook and exercise
  path;
- instructor-led sessions that select material appropriate to their audience
  while retaining the notebooks as the persistent reference.

No duration should be assigned until the material is complete and
representative self-paced and instructor-led pilots have measured setup,
explanation, exercise, discussion and troubleshooting time. Pilot the
introductory material before committing to a standalone schedule. The amount
of physics background required and the actual exercise completion times should
inform the final curriculum and duration.

## 11. Future extension towards HPC

Potential follow-up examples include parallel gravitational ray tracing, GPU-accelerated numerical simulations or waveform generation, parallel template-bank filtering, distributed parameter sweeps, Monte Carlo sampling and finite-difference wave propagation.

Full numerical relativity — solving the nonlinear Einstein field equations, including gauge choices, constraints and appropriate numerical formulations — is outside the scope of the initial training. It could motivate a separate advanced training rather than expanding the introductory course indefinitely.

## 12. Decisions and open questions

**Proposed design:** a separate sister repository, physics-oriented module structure, two learning paths, common scientific computing foundations, incremental development and observational-data capstone.

**To be decided before implementation:** exact repository name and license; notebook and exercise conventions; maintainers and domain reviewers; precise fit with the existing Scientific Python curriculum; supported platforms and dependency versions; data-distribution policy; and the scope and duration of standalone delivery.

No repository has been created or inspected as part of this design proposal. The curriculum, timings and software recommendations are provisional and should be validated with gravitational wave domain specialists and against the existing Scientific Python materials.
