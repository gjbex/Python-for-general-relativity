# Python for General Relativity implementation plan

**Status:** technical material implemented through milestone 5; external
review, participant pilots and release-candidate gates remain open

**Source:** `python_for_general_relativity.md`

**Primary organizing principle:** the six physics modules proposed in the
curriculum, followed by a capstone project


## 1. Aim and scope

The first implementation should produce a coherent, independently usable
training that teaches scientific-computing practice through relativity and
gravitational-wave examples. It should not attempt to teach general relativity
from first principles or present the resulting calculations as research-grade
gravitational-wave analysis.

The implementation should support two uses without duplicating notebooks:

1. a physics path from special relativity to gravitational-wave detection;
2. a computational path that selects individual notebooks as alternatives or
   extensions to Scientific Python material.

The initial release should cover all six modules at least at demonstration
level, but only the explicitly marked **core** items should be commitments for
the first standalone delivery. Optional symbolic tensor calculations, image
lensing, PDEs, black-hole ray tracing and Bayesian inference should not delay
that release.


## Implementation status

| Area | Implemented | Still required before the milestone gate is closed |
| --- | --- | --- |
| Milestone 0 foundation | Participant documentation, notation conventions, Pixi environment and lockfile, Conda fallback, setup verification, unit-test task and clean-kernel notebook runner | Choose the license and appoint named domain reviewers; validate an additional participant platform before advertising it |
| Module 1 | Three explanatory notebooks, module-local numerical routines, one reasoning-based starter exercise, complete solution and automated invariant checks | Relativity-domain review, teaching review and representative self-paced/instructor-led pilots |
| Module 2 | Two explanatory notebooks, module-local quadrature and embedding routines, one reasoning-based starter exercise, complete solution and analytical cross-checks | Relativity-domain review, teaching review and representative self-paced/instructor-led pilots |
| Module 3 | Three explanatory notebooks, dimensionless orbit routines, a convergence-and-diagnosis exercise, complete solution, Newtonian-limit checks, invariant checks and root/stability tests | Relativity-domain review, teaching review and representative self-paced/instructor-led pilots |
| Module 4 | Two explanatory notebooks, event-classified photon routines, a guarded-threshold exercise, complete solution, first-integral checks and exact critical-value comparison | Relativity-domain review, teaching review and representative self-paced/instructor-led pilots |
| Module 5 | Three explanatory notebooks, deterministic polarization and inspiral routines, a chirp-mass and undersampling exercise, complete solution, analytic/numerical consistency checks and FFT validation | Gravitational-wave domain review, teaching review and representative self-paced/instructor-led pilots |
| Module 6 | Four explanatory notebooks, one-sided PSD and matched-filter routines, a documented offline HDF5 fixture, a recovery exercise, complete solution and normalization tests | Gravitational-wave data-analysis review, teaching review and representative self-paced/instructor-led pilots |
| Capstone stage A | Synthetic equal-mass template-bank starter and complete solution with predeclared recovery tolerances | Whole-course external review and timed pilots after the remaining material is assembled |
| Milestone 5 observational extension | Checksummed GW150914 downloader and manifest, observational HDF5/PSD/correlation notebook, locked optional environments, recorded compatibility spikes and focused Astropy, EinsteinPy, GWpy and PyCBC comparisons | Gravitational-wave data-analysis review, teaching review, a second supported platform and participant pilots; Bilby inference remains deliberately deferred |
| Duration | Explicitly left open in participant documentation and templates | Determine only after the complete material exists and both delivery modes have been piloted |

`training.toml` and fixed schedules are deliberately deferred because their
duration fields would otherwise encode an unsupported estimate.


## 2. Decisions to make before substantial content development

Resolve these items in a short foundation milestone. They affect every module
and are expensive to change after notebooks and exercises proliferate.

| Decision | Recommended starting point | Reason |
| --- | --- | --- |
| Delivery mode | Support both self-paced learning and instructor-led sessions | Notebooks must preserve the full explanation and recovery path; an instructor may select and present the same material without making spoken narration a prerequisite. |
| Duration | Leave open until the material is complete and representative pilots have been timed | A duration chosen before the exercises, discussion points and setup path exist would be guesswork. |
| Notebook source | Commit ordinary `.ipynb` files initially | This matches Scientific Python. Adding Jupytext now creates another authoring and validation path without demonstrated benefit. Reconsider after the first three notebooks. |
| Environment | A locked Pixi core environment, with a generated or manually maintained `environment.yml` fallback if required | Pixi supports reproducible features; the fallback lowers the entry barrier for participants already using Conda. |
| Core dependencies | Python, NumPy, SciPy, Matplotlib, SymPy, JupyterLab, ipywidgets, h5py and pytest | The core should run without specialist relativity or gravitational-wave packages. |
| Specialist dependencies | Treat Astropy, EinsteinPy, GWpy, PyCBC and Bilby as optional; admit each only after an isolated compatibility spike | These packages can connect the transparent implementations to research practice, but their platform constraints, solve time and API churn must not destabilize the core. Bilby is not required for the first release. |
| Units | Dimensionless variables in numerical kernels; explicit conversion cells for SI or geometric units | This keeps algorithms readable while making unit conventions visible and testable. |
| Metric convention | State the metric signature and coordinate convention in every affected notebook | Sign and coordinate conventions are a common source of silent disagreement. |
| License and data policy | Decide before publishing or downloading observational data | Code, prose, figures and detector data can have different provenance and reuse requirements. |
| Domain review | Name at least one reviewer for relativity and one for gravitational-wave data analysis | Numerically correct code can still embody a misleading physical interpretation. |

Do not advertise a fixed delivery duration until the material is complete and
representative self-paced and instructor-led pilots have established realistic
completion and delivery times.


## 3. Repository structure

Keep the repository's classic training layout. The module structure belongs
inside `source-code/` and `hands-on/`, rather than as seven new top-level
participant-facing directories.

```text
Python-for-general-relativity/
├── README.md
├── SETUP.md
├── IMPLEMENTATION_PLAN.md
├── python_for_general_relativity.md
├── pixi.toml
├── pixi.lock
├── environment.yml
├── training.toml
├── docs/
│   ├── README.md
│   ├── _config.yml
│   ├── learning-paths.md
│   └── conventions.md
├── source-code/
│   ├── README.md
│   ├── 01_special_relativity/
│   ├── 02_curved_spacetime/
│   ├── 03_geodesics/
│   ├── 04_gravitational_lensing/
│   ├── 05_gravitational_waves/
│   ├── 06_gravitational_wave_detection/
│   └── 07_capstone/
├── hands-on/
│   ├── README.md
│   ├── 01_special_relativity/
│   ├── 02_curved_spacetime/
│   ├── 03_geodesics/
│   ├── 04_gravitational_lensing/
│   ├── 05_gravitational_waves/
│   ├── 06_gravitational_wave_detection/
│   └── 07_capstone/
├── tests/
└── validation/
```

Each nontrivial module directory should have a `README.md` containing its
physical and computational prerequisites, notebook order, run commands,
expected runtime, generated artifacts and optional extensions. Exercises and
complete solutions should have matching identifiers, but solutions should be
kept in a clearly separated `solutions/` directory.

Reusable numerical functions should be extracted only when this materially
improves testing or avoids inconsistent copies. Prefer a small, transparent
module-local `.py` file over a hidden framework shared by all notebooks.


## 4. Common notebook and exercise contract

Every explanatory notebook should contain, in this order:

1. purpose and observable learning objectives;
2. prerequisites and an estimated completion time;
3. definitions of all symbols, units, metric signature and coordinates used;
4. physical assumptions and the regime in which the model is valid;
5. a compact mathematical model;
6. an implementation using standard scientific Python tools;
7. at least one analytical limit, invariant, conservation law or independent
   numerical cross-check;
8. interpretation of the result and known failure modes;
9. a summary and links to the related exercise and next module.

Every exercise should provide starter material and require a consequential
prediction, choice, diagnosis, interpretation or transfer task. Retyping a
demonstrated solution is not an exercise. Each exercise also needs:

- a timebox and explicit success criteria;
- hints that can be revealed progressively;
- a complete runnable solution with an explanation of the important choices;
- at least one check that detects a plausible but wrong result;
- an optional extension that does not block the next core module.

Notebooks should normally be committed without bulky generated outputs. A
small plot or animation may be retained only when it is a deliberate part of
the teaching material and its maintenance cost is justified.


## 5. Module work packages

### Module 1 -- Special relativity

**Role in the course:** establish array operations, vectorization, coordinate
transformations and invariant-based verification without requiring differential
geometry.

**Core deliverables**

- `01_relativistic_kinematics.ipynb`: time dilation, length contraction,
  relativistic energy and momentum over parameter arrays;
- `02_lorentz_transformations.ipynb`: events, four-vectors, broadcasting and
  matrix multiplication;
- `03_minkowski_diagrams.ipynb`: light cones and transformed events, kept
  visually focused rather than mathematically expansive;
- a small module-local implementation for the Lorentz factor, boost matrices,
  the spacetime interval and invariant mass;
- one exercise on interval invariance and loss of floating-point accuracy as
  the dimensionless speed $\beta=v/c$ approaches one.

**Verification**

- the boost matrix preserves the stated Minkowski metric within a tolerance
  justified by the data type and parameter range;
- energy and momentum satisfy the invariant relation;
- tests include invalid values with $|\beta|\geq 1$, not only typical inputs;
- the notebook distinguishes mathematical divergence near $\beta=1$ from
  avoidable cancellation or overflow in a particular implementation.

**Optional:** rapidity and composition of non-collinear boosts. Defer the
optional item unless it directly supports a later notebook.

**Exit criterion:** a participant can implement a boost for a batch of events,
state which quantity should remain invariant and diagnose a failed invariance
check.


### Module 2 -- Curved spacetime

**Role in the course:** introduce a supplied metric model and show how numerical
integration and visualization depend on coordinates, domains and observer
interpretation.

**Core deliverables**

- `01_schwarzschild_time_and_distance.ipynb`: gravitational time dilation,
  masked domains and proper radial distance by quadrature;
- `02_flamms_paraboloid.ipynb`: mesh construction, the embedding coordinate and
  a clearly labelled 3-D visualization;
- one exercise comparing proper and coordinate radial distances and explaining
  the behaviour near the Schwarzschild radius.

**Verification**

- compare numerical quadrature with a known antiderivative or a high-accuracy
  independent reference;
- check the weak-field or large-radius limit;
- validate the domain before evaluating square roots or logarithms;
- explicitly state that Flamm's paraboloid is an embedding of a spatial slice,
  not a picture of four-dimensional spacetime or the black hole's shape.

**Optional:** `03_symbolic_geometry.ipynb` for the metric, selected Christoffel
symbols and one curvature check. It should not become an exhaustive tensor API
tour.

**Exit criterion:** a participant can distinguish a coordinate expression from
an observer-measured quantity and can justify the integration domain and
numerical check.


### Module 3 -- Geodesics and relativistic orbits

**Role in the course:** provide the main numerical-methods track through ODE
integration, event location, root finding, parameter sweeps and conservation
diagnostics.

**Core deliverables**

- `01_orbit_equation.ipynb`: convert
  $d^2w/d\phi^2=1-w+3\varepsilon w^2$ to a first-order system and compare
  Newtonian and deliberately exaggerated relativistic cases;
- `02_perihelion_precession.ipynb`: robust perihelion event detection, measured
  angular advance and a tolerance/convergence study;
- `03_effective_potential.ipynb`: circular-orbit roots and stability, with a
  clear distinction between finding a root and establishing its stability;
- an orbit helper module containing the right-hand side, event function and
  diagnostics, with no plotting hidden inside the solver;
- one exercise that estimates precession for an unfamiliar weak-field case and
  must reconcile a numerical result with the analytical approximation.

**Verification**

- recover the Newtonian limit when $\varepsilon=0$;
- validate the residual of every root in the original equation;
- check a conserved first integral or equivalent invariant along the numerical
  trajectory;
- demonstrate convergence of the precession estimate as tolerances are
  tightened;
- compare the weak-field result with
  $\Delta\phi\approx6\pi GM/[a(1-e^2)c^2]$, defining the semi-major axis
  $a$ and eccentricity $e$;
- keep exaggerated and Mercury-like parameters in separate, explicitly
  labelled sections.

**Optional:** a realistic Mercury calculation after the dimensionless model is
validated. Do not let unit conversion dominate the core notebook.

**Exit criterion:** a participant can formulate the second-order equation for
an ODE solver, configure an event, and argue from convergence and physical
diagnostics that the measured precession is credible.


### Module 4 -- Photon trajectories and gravitational lensing

**Role in the course:** extend the ODE workflow to qualitative classification
and a threshold problem with an exact reference value.

**Core deliverables**

- `01_photon_trajectories.ipynb`: scattering and capture trajectories with
  terminal events and explicit classification criteria;
- `02_critical_impact_parameter.ipynb`: bracket the transition and solve for the
  dimensionless impact parameter;
- one exercise that recovers the critical value from numerical classifications
  and assesses sensitivity to solver and classification tolerances.

**Verification**

- derive or state how impact parameter and asymptotic initial conditions map to
  the dimensionless ODE; do not treat them as unrelated inputs;
- compare with $b_{\mathrm{crit}}=3\sqrt{3}GM/c^2$;
- validate the classification on both sides of the critical value;
- explain why finite integration range can misclassify a near-critical orbit;
- distinguish the event horizon, photon sphere and observed shadow.

**Optional:** light-deflection comparison with the weak-field approximation,
followed later by image mapping or a small ray-tracing example. Image lensing
and multidimensional shadow rendering are separate advanced work packages, not
requirements for the first release.

**Exit criterion:** a participant can turn simulation output into a defensible
classification, bracket a physical threshold and quantify the numerical
uncertainty in that threshold.


### Module 5 -- Gravitational waves

**Role in the course:** connect forward modelling, sampling and frequency-domain
reasoning before detector noise is introduced.

**Core deliverables**

- `01_polarizations.ipynb`: plus and cross tensors and deformation of a ring of
  test particles;
- `02_inspiral_chirp.ipynb`: leading-order circular-inspiral frequency evolution,
  phase accumulation and strain with every approximation stated;
- `03_sampling_and_fft.ipynb`: sampling rate, duration, windowing, leakage and
  interpretation of the Fourier spectrum;
- a deterministic waveform helper that separates physical parameters,
  sampling choices and visualization;
- one exercise that predicts and then measures how chirp mass changes the
  frequency evolution, and diagnoses an intentionally undersampled waveform.

Here $f$ must be identified consistently as orbital or gravitational-wave
frequency; the coefficient in $df/dt$ depends on that convention. The chirp
mass $\mathcal{M}$, component masses, time and frequency units must be defined
where the model is introduced.

**Verification**

- compare numerical integration with the analytic leading-order time-to-
  coalescence relation over the valid inspiral interval;
- ensure phase is integrated consistently with the chosen frequency
  convention;
- verify symmetry or trace properties of the polarization tensors;
- include a Nyquist and sample-spacing check before taking an FFT;
- terminate the model before its assumptions fail and never label the result a
  merger or ringdown waveform.

**Optional:** finite-difference propagation of a linear wave. This introduces
a new numerical method and should be an advanced notebook with its own
stability and convergence exercise, not a brief detour in the core module.

**Exit criterion:** a participant can generate a reproducible inspiral-only
signal, explain the model's validity boundary and choose sampling parameters
that preserve the intended frequency content.


### Module 6 -- Gravitational-wave detection

**Role in the course:** move from a controlled forward model to inference in
noise while separating educational algorithms from validated scientific
pipelines.

**Core deliverables**

- `01_noise_and_psd.ipynb`: seeded white and coloured noise, stationarity,
  Welch power spectral density (PSD) estimation and normalization;
- `02_whitening.ipynb`: frequency-domain whitening with edge handling and an
  honest discussion of transients;
- `03_matched_filter.ipynb`: a basic noise-weighted matched filter, recovered
  time and signal-to-noise ratio (SNR), and template mismatch;
- `04_detector_data.ipynb`: HDF5 structure, metadata and a small local fixture;
- deterministic fixture-generation and download scripts, with downloaded data
  excluded from Git;
- one exercise that recovers a hidden synthetic injection and explains how
  mismatch and noise realization affect the result.

**Verification**

- validate the PSD and FFT normalization with synthetic signals of known
  variance and amplitude;
- test the matched-filter time/sign convention using a known injection;
- run a seeded end-to-end test with acceptance intervals for recovered time and
  SNR rather than exact floating-point equality;
- show a counterexample using nonstationary or non-Gaussian noise;
- make clear that a high pedagogical SNR is not a false-alarm probability or a
  detection claim.

**Optional:** a GWpy notebook using a small curated data segment and a PyCBC
comparison after the NumPy/SciPy implementation is understood. Bayesian
inference with Bilby is a later advanced module and should not block the
standalone core course. Astropy and EinsteinPy comparisons belong with the
earlier modules whose units, symbolic calculations or geodesics they extend,
not in this detection module.

**Exit criterion:** a participant can explain the role of the PSD, recover a
known injection and identify at least two reasons why the exercise is not a
scientifically complete detection analysis.


### Module 7 -- GW150914 capstone

Build the capstone in two independently runnable stages.

**Stage A -- required synthetic capstone**

1. choose component masses and generate an inspiral-only template;
2. generate or load a deterministic coloured-noise realization;
3. inject the signal at a hidden time and controlled amplitude;
4. estimate the PSD, whiten where appropriate and recover the injection;
5. sweep chirp mass or template mismatch and interpret the response surface;
6. report numerical checks, assumptions and limitations.

This stage is the first-release capstone because it is reproducible, works
offline and has a known truth against which the full pipeline can be tested.

**Stage B -- optional observational extension**

1. retrieve a documented GWOSC segment using a separate download command;
2. record event, detector, GPS interval, sample rate, source URL, checksum and
   license/provenance information;
3. inspect data-quality metadata before analysis;
4. use an appropriate published waveform or domain package for the merger and
   ringdown region;
5. reproduce only explicitly selected educational features and compare them
   with a cited reference result.

The leading-order inspiral model is not adequate for an end-to-end analysis of
GW150914. Passing the synthetic capstone is therefore not evidence that the
observational extension is correct.

**Exit criterion:** the participant submits a short, reproducible analysis that
separates measured results from assumptions, quantifies at least one source of
uncertainty and avoids an unsupported claim of astrophysical significance.


## 6. Learning paths and delivery scope

Create `docs/learning-paths.md` only after the first notebook in every module
exists, so it links to real material rather than promises.

The physics path should use modules 1 through 6 in order. The computational
path should list notebooks under techniques such as vectorization, quadrature,
ODEs, event detection, root finding, FFTs, HDF5 and optimization, and should
state the minimum physics prerequisite for every entry.

Maintain separate navigation for the complete self-paced path and for
instructor-selected sessions. Do not define fixed-duration profiles yet. After
the material is complete, measure self-paced completion time and instructor-led
delivery time separately; they are not interchangeable quantities.

For instructor-led timing, breaks, setup, questions, exercise discussion and
troubleshooting count against the advertised duration. Pilot timings must be
based on representative participants, not the author executing a finished
solution.


## 7. Environment, data and reproducibility work packages

### Core environment

1. create `pixi.toml` with a locked `core` environment and tasks for Jupyter,
   tests and notebook smoke execution;
2. pin only where reproducibility or known incompatibility requires it;
3. verify Linux and one additional participant platform before advertising
   support;
4. provide a setup verification command that imports dependencies, executes a
   tiny numerical check and reports versions;
5. keep network access out of core notebook execution.

### Optional dependency spike

In a disposable branch or isolated change, test Astropy, EinsteinPy, GWpy,
PyCBC and Bilby separately for solver success, importability, platform
availability, download size and a minimal representative operation. Record the
result. Do not add all packages merely because they appear in the curriculum
proposal.

### Optional specialist-library comparison track

Retain the explicit NumPy/SciPy/SymPy implementation as the teaching baseline.
A specialist comparison should start from a result participants have already
computed, show what the domain library adds, and compare conventions, units and
numerical results. It must not become a second mandatory learning path or an
API survey.

| Library | Proposed comparison | Placement and boundary |
| --- | --- | --- |
| Astropy | Replace manual constants and unit conversions with quantity-aware calculations; demonstrate an incompatible-unit failure | Modules 2 or 5, after the explicit SI/geometric-unit conversion. Do not hide the dimensionless numerical kernel behind quantities. |
| EinsteinPy | Reproduce one selected symbolic tensor or geodesic result and compare it with the existing implementation | Modules 2--4, after the underlying calculation is visible. Limit the notebook to one validation question rather than introducing a second general-relativity formalism. |
| GWpy | Read and inspect the local fixture, then extend the same workflow to a documented GWOSC data segment | Module 6 or capstone stage B. The core remains offline; network retrieval and changing remote services stay optional. |
| PyCBC | Generate an appropriate inspiral-merger-ringdown waveform and compare matched-filter conventions and recovery with the pedagogical implementation | Module 6 or capstone stage B. This comparison addresses a known limitation of the leading-order inspiral model, but use of PyCBC alone is not evidence that the analysis is scientifically complete. |
| Bilby | Formulate a small parameter-inference extension with explicit priors, likelihood assumptions and posterior diagnostics | A later advanced capstone extension only. Defer it unless the detection path, dependency spike and available participant time justify the added statistical and computational load. |

Apply these rules to every comparison:

1. keep it in a separately selectable optional environment or feature, with no
   installation cells in notebooks;
2. state the computational question and the pre-existing core reference result
   before introducing the package;
3. record the package result, unit or convention differences, a numerical
   acceptance criterion and limitations;
4. keep the core path executable without the package, a network connection or
   knowledge introduced only in the comparison;
5. validate the optional environment on every advertised platform and record
   solve time, import success, data volume and representative runtime;
6. require relativity review for EinsteinPy comparisons and gravitational-wave
   data-analysis review for GWpy, PyCBC and Bilby comparisons.

The comparison track is valuable because it connects inspectable algorithms to
tools used in practice. Its cost is a larger environment matrix, more API churn
and additional cognitive load. A failed spike or an unclear learning question
is therefore a reason to document the deferral, not to force the library into
the training.

### Data policy

- Generate synthetic data from versioned scripts and fixed seeds.
- Keep small fixtures only when they make offline teaching or tests reliable.
- Put download commands close to the consuming module.
- Cache downloads outside tracked paths and verify checksums when stable files
  are provided.
- Record provenance and processing assumptions in a machine-readable manifest
  plus a participant-facing README.
- Never make a live external download a prerequisite for the core course or CI.


## 8. Validation strategy

Start small and grow validation with the material.

### Layer 1 -- numerical unit tests

Use pytest for module-local numerical kernels. Tests should cover analytical
limits, invariants, domains, event behaviour and residuals of original
equations. Solver success flags alone are insufficient.

### Layer 2 -- notebook execution

Execute every core notebook from a clean environment with a noninteractive
Matplotlib backend, a total-notebook timeout and no network. Execute a temporary
copy so validation never rewrites the teaching source. Start with a simple
runner; adopt the richer Scientific Python validation scaffold only if the
number of notebooks, environments or scientific assertions justifies it.

### Layer 3 -- scientific assertions

Add explicit acceptance checks for at least:

- Lorentz-interval invariance;
- proper-distance reference agreement;
- orbit conservation and precession convergence;
- critical impact parameter recovery;
- inspiral analytic/numerical agreement;
- synthetic matched-filter recovery.

### Layer 4 -- pedagogical review

Automated execution cannot verify physical interpretation or educational
quality. Each module therefore needs:

- a domain review of equations, conventions and claims;
- a teaching review of prerequisites, cognitive load and exercise alignment;
- a timed pilot including setup and solution discussion;
- a check that the complete solution works in the documented environment.


## 9. Incremental delivery sequence

Keep each milestone reviewable and avoid a repository-wide content dump.

### Milestone 0 -- foundation

- decide license, delivery mode, conventions and reviewers;
- replace template placeholders needed for a development landing page;
- create the core environment and setup verification;
- establish notebook and exercise templates;
- add minimal test and notebook-execution commands.

**Gate:** a new contributor can install the environment, run the verification
command and understand where a module, exercise and solution belong.

### Milestone 1 -- introductory pilot (modules 1 and 2)

- implement the core notebooks and one exercise per module;
- test the shared notebook contract and output policy;
- pilot the material and revise the module template based on evidence.

**Gate:** all notebooks execute cleanly, numerical checks pass, solutions are
complete, and observed teaching times are recorded.

### Milestone 2 -- numerical-methods track (modules 3 and 4)

- implement relativistic orbits, events and critical photon trajectories;
- add convergence and original-equation residual checks;
- create the first computational-path cross-references to Scientific Python.

**Gate:** an independent reviewer can reproduce the reference values and the
exercises require reasoning rather than transcription.

This is an early timing review point, not the point at which a duration must be
published. Use the evidence to adjust scope and pacing, then determine the
overall duration only after the remaining material is complete.

### Milestone 3 -- waveform generation (module 5)

- implement polarization, chirp generation and FFT notebooks;
- test sampling and analytic/numerical consistency;
- connect the geodesic/orbital narrative to the signal model without implying
  that the leading-order model includes merger and ringdown.

**Gate:** the generated waveform has a stated convention, validity interval
and reproducible numerical reference.

### Milestone 4 -- synthetic detection (module 6 and capstone stage A)

- implement noise, PSD, whitening and matched filtering;
- add the offline HDF5 fixture and end-to-end synthetic injection test;
- run the complete synthetic capstone with a fresh environment.

**Gate:** the recovered injection satisfies predeclared tolerances, and both
the notebooks and participant conclusions distinguish SNR from significance.

### Milestone 5 -- observational extension

- complete and record separate dependency spikes for Astropy, EinsteinPy,
  GWpy, PyCBC and Bilby, including explicit defer/adopt decisions;
- add the GWOSC download workflow and observational notebook;
- add only those optional comparison notebooks whose spike, learning question
  and review path satisfy the comparison-track rules; do not make them release
  blockers;
- have a gravitational-wave data-analysis specialist review the entire path.

**Gate:** the workflow is reproducible from documented inputs, uses a waveform
model appropriate to the selected data interval and makes only supported
claims. Each adopted comparison reproduces a declared core quantity within a
stated tolerance or explains a physically meaningful model difference.

### Milestone 6 -- standalone release candidate

- finish `docs/README.md`, `docs/learning-paths.md`, `SETUP.md` and the root
  navigation;
- publish a measured schedule and explicit core/optional boundary;
- validate all core notebooks and exercises from a clean checkout;
- run a complete pilot and record changes arising from participant feedback;
- tag the environment, data manifest and teaching release together.

**Gate:** no required step depends on instructor-only knowledge, a live network
or an untested optional package.


## 10. Definition of done for a module

A module is complete only when all of the following are true:

- its README states prerequisites, order, commands, timing and limitations;
- every symbol and convention used in its notebooks is defined;
- its core notebooks execute from a clean locked environment;
- at least one physical or numerical reference check is automated;
- it has a reasoning-based exercise, staged hints and a complete explained
  solution;
- generated data are reproducible and external data have provenance;
- a domain reviewer has checked the physics and interpretation;
- a teaching reviewer has checked alignment with the stated objectives;
- a representative pilot has produced an observed duration;
- it is indexed in the physics path and, where useful, the computational path;
- optional material is clearly marked and is not a hidden prerequisite for a
  later core module.


## 11. Principal risks and controls

| Risk | Consequence | Control |
| --- | --- | --- |
| Curriculum scope expands into a general relativity course | The computational objectives are crowded out | Require every core section to support a stated computational objective; move derivations and advanced physics to references or optional material. |
| A duration is announced before the material is complete | Exercises, questions and verification are cut to fit an unsupported promise | Keep duration open until the full path exists and both delivery modes have been timed with representative learners. |
| Unit or sign conventions drift between modules | Results appear inconsistent while each notebook looks locally plausible | Put conventions near every model, test conversions and review cross-module notation. |
| Exaggerated examples are mistaken for realistic predictions | Participants form incorrect physical intuitions | Separate visualization parameters from realistic cases and label both in plots and prose. |
| Solver completion is accepted as scientific correctness | Plausible but wrong trajectories or roots pass | Test invariants, residuals, limits and convergence against independent references. |
| Specialist packages dominate setup and maintenance | Participants fail before reaching the learning objectives | Keep the core on NumPy/SciPy; isolate and test optional environments. |
| Specialist comparisons turn into API tours or a parallel curriculum | Core computational reasoning is displaced and maintenance grows without a clear learning benefit | Start from one established core result, ask one comparison question and defer any library without a justified objective and review path. |
| Real-data downloads fail or change | Core notebooks and CI become unreliable | Make synthetic offline data the core; use explicit download scripts, provenance and checksums for extensions. |
| Pedagogical matched filtering is described as detection | The course overstates scientific validity | Use known injections, state assumptions, distinguish SNR from significance and require domain review. |
| Notebook helpers hide the algorithm | Participants can run code but cannot reason about it | Keep helpers short and inspectable; show the essential algorithm before higher-level packages. |
| Committed rich outputs become large or stale | Repository review and maintenance degrade | Use a documented output policy and validate temporary executed copies. |


## 12. Immediate next actions

1. Choose the license before public distribution.
2. Appoint a relativity reviewer now and a gravitational-wave data reviewer
   before modules 5--7.
3. Conduct separate self-paced and instructor-led pilots for modules 1--4;
   record observed timings without extrapolating them to the unfinished course.
4. Revise the notebook and exercise contract from the pilot and review evidence.
5. Validate the setup, tests and notebooks on one additional participant
   platform before advertising that platform.
6. Review and pilot modules 1--5 before starting synthetic detection material,
   so event, tolerance, waveform-convention and sampling problems are not
   copied into the matched-filtering workflow.
7. Run the five specialist-library spikes independently and record an
   adopt/defer decision before creating any comparison notebook.
