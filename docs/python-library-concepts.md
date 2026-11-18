# Python library concepts by notebook

This page shows which Python and scientific-computing concepts are introduced
or practised in each notebook. Use it to choose a computational path through
the material or to identify notebooks that reinforce a technique you already
use.

The course is not an API survey. Library functions are used to expose durable
ideas: array-oriented calculation, explicit numerical assumptions,
independent checks, reproducibility and defensible interpretation. Module-local
helpers such as `special_relativity.py` and `detection.py` keep the notebooks
readable; their implementations remain short, inspectable and tested.


## Libraries used across the training

| Library | Concepts developed |
| --- | --- |
| NumPy | Array creation, vectorization, broadcasting, masks, matrix products, numerical summaries, random generators and real FFTs |
| Matplotlib | Line, polar, three-dimensional and image-style plots; axes, legends, scales and visual diagnostics |
| SciPy | Quadrature, ODE integration, events, root finding, physical constants, cumulative integration, windowing and Welch PSD estimation |
| SymPy | Exact integration, differentiation, limits, series, algebraic roots and symbolic residual checks |
| h5py | HDF5 groups, datasets, attributes, slicing and metadata-first file inspection |
| Python standard library | Paths, module discovery, JSON manifests, SHA-256 checksums and explicit exception handling |
| Astropy (optional) | Physical quantities, constants, explicit unit conversion and incompatible-unit failures |
| EinsteinPy (optional) | Predefined metrics, symbolic tensor components and convention-aware cross-checks |
| GWpy (optional) | Metadata-aware time series, unit-bearing sampling information and domain PSD estimation |
| PyCBC (optional) | Inspiral-merger-ringdown waveform generation and model-boundary comparison |


## Module 1: special relativity

| Notebook | Main library concepts | What you practise |
| --- | --- | --- |
| [Relativistic kinematics with arrays](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/01_special_relativity/01_relativistic_kinematics.ipynb) | NumPy array creation, vectorized functions, Boolean classification and floating-point limits; Matplotlib line plots | Evaluate one model over many parameter values, classify timelike/lightlike/spacelike intervals and diagnose loss of accuracy as $\lvert\beta\rvert\to1$ |
| [Lorentz transformations and invariant checks](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/01_special_relativity/02_lorentz_transformations.ipynb) | NumPy shapes, broadcasting, matrix multiplication, transposes and `allclose`-style comparisons | Transform a batch of events and verify both example invariants and the matrix identity behind them |
| [Minkowski diagrams](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/01_special_relativity/03_minkowski_diagrams.ipynb) | NumPy coordinate arrays; Matplotlib multiple curves, scatter points, annotations, legends and equal-aspect axes | Build a coordinate visualization without mistaking plotted coordinates for observer-independent geometry |


## Module 2: curved spacetime

| Notebook | Main library concepts | What you practise |
| --- | --- | --- |
| [Time dilation and proper radial distance](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/02_curved_spacetime/01_schwarzschild_time_and_distance.ipynb) | NumPy domain-aware evaluation; SciPy adaptive quadrature; SymPy `integrate`, `diff`, `limit` and `series`; Matplotlib | Combine numerical quadrature with an exact antiderivative and endpoint expansion, while enforcing the exterior coordinate domain |
| [Flamm's paraboloid](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/02_curved_spacetime/02_flamms_paraboloid.ipynb) | SymPy symbolic integration and simplification; NumPy `meshgrid`-style surface construction and broadcasting; Matplotlib three-dimensional surfaces | Derive an embedding profile, construct a surface from radial/angular arrays and distinguish an exact identity from its floating-point residual |
| [Astropy unit comparison](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/02_curved_spacetime/03_astropy_units.ipynb) (optional) | Astropy quantities, constants, `to`/`to_value` and `UnitConversionError` | Keep a numerical kernel dimensionless while making physical-unit conversion and dimensional failures explicit at its boundary |
| [EinsteinPy symbolic comparison](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/02_curved_spacetime/04_einsteinpy_christoffel.ipynb) (optional) | EinsteinPy predefined metrics and Christoffel symbols; SymPy symbol identity and exact simplification | Inspect coordinate order and assumptions before cross-checking one tensor component against an independent expression |


## Module 3: geodesics and relativistic orbits

| Notebook | Main library concepts | What you practise |
| --- | --- | --- |
| [Orbit equations](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/03_geodesics/01_orbit_equation.ipynb) | SciPy `solve_ivp` through a module helper; NumPy state arrays and residual reductions; Matplotlib polar plotting | Rewrite a second-order equation as a first-order system and validate a trajectory with a conserved first integral |
| [Perihelion precession](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/03_geodesics/02_perihelion_precession.ipynb) | Direction-aware `solve_ivp` events, solver tolerances and convergence sweeps; `scipy.constants`; NumPy comparisons | Measure a physical quantity from events and separate solver error from weak-field approximation error |
| [Circular orbits, roots and stability](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/03_geodesics/03_effective_potential.ipynb) | SymPy exact roots and discriminants; SciPy `root_scalar`; NumPy bracketing and residual evaluation | Find every relevant root, check the original equation, avoid cancellation and treat existence and stability as separate questions |


## Module 4: photon trajectories

| Notebook | Main library concepts | What you practise |
| --- | --- | --- |
| [Photon capture and scattering](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/04_gravitational_lensing/01_photon_trajectories.ipynb) | ODE integration with multiple terminal events; NumPy coordinate conversion and maximum residuals; Matplotlib trajectory plots | Turn solver output into captured/scattered/undetermined classifications without guessing unresolved cases |
| [Critical impact parameter](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/04_gravitational_lensing/02_critical_impact_parameter.ipynb) | SymPy simultaneous equations; SciPy `root_scalar`; guarded categorical bisection and exceptions | Compare symbolic, continuous-root and event-classification routes to a threshold and report a defensible numerical interval |


## Module 5: gravitational-wave generation

| Notebook | Main library concepts | What you practise |
| --- | --- | --- |
| [Polarization tensors](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/05_gravitational_waves/01_polarizations.ipynb) | NumPy outer products, tensor contractions, transposes and matrix transformations; Matplotlib subplots | Construct and verify symmetric, transverse, trace-free tensors and apply a linearized deformation |
| [Leading-order inspiral chirp](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/05_gravitational_waves/02_inspiral_chirp.ipynb) | SciPy `solve_ivp` and `cumulative_trapezoid`; NumPy parameter arrays and error metrics; Matplotlib shared-axis plots | Compare analytic and numerical frequency/phase evolution and keep physical parameters separate from sampling choices |
| [Sampling and FFT](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/05_gravitational_waves/03_sampling_and_fft.ipynb) | NumPy `rfft`, `rfftfreq`, sample spacing and amplitude normalization; Hann windows; logarithmic spectral displays | Relate sample rate to Nyquist, duration to bin spacing, and distinguish leakage from aliasing |


## Module 6: gravitational-wave detection

| Notebook | Main library concepts | What you practise |
| --- | --- | --- |
| [Noise and PSD](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/06_gravitational_wave_detection/01_noise_and_psd.ipynb) | NumPy `Generator`, seeded Fourier-domain noise and `trapezoid`; SciPy Welch estimation; Matplotlib log-log plots | Validate PSD normalization against variance and expose a nonstationary counterexample |
| [Whitening](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/06_gravitational_wave_detection/02_whitening.ipynb) | FFT-domain filtering, PSD interpolation, Tukey tapering and NumPy statistics | Check unit variance away from edges and recognize PSD error, edge transients and nonstationarity as distinct problems |
| [Matched filtering](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/06_gravitational_wave_detection/03_matched_filter.ipynb) | Complex FFT products, noise-weighted norms, zero padding, `roll`, `argmax` and parameter comparison | Verify normalization and lag sign, recover a seeded injection and measure template mismatch without equating SNR with significance |
| [HDF5 detector data](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/06_gravitational_wave_detection/04_detector_data.ipynb) | h5py files, groups, datasets and attributes; `pathlib.Path`; JSON parsing; `hashlib.sha256` | Inspect metadata before loading data, verify fixture identity and compare a recovered result with recorded truth |
| [GW150914 observational extension](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/06_gravitational_wave_detection/05_gw150914_observational.ipynb) (optional download) | Checksummed downloads, GWOSC HDF5 metadata, off-source Welch PSDs, zero-phase filtering and bounded cross-correlation | Verify provenance, compare H1/L1 timing and morphology, and distinguish a consistency check from a significance calculation |
| [GWpy time-series comparison](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/06_gravitational_wave_detection/06_gwpy_timeseries.ipynb) (optional) | GWpy `TimeSeries`, quantity metadata and median Welch PSDs | Compare a domain abstraction with the transparent SciPy estimator using a tolerance justified by estimator differences |
| [PyCBC IMR comparison](https://github.com/gjbex/Python-for-general-relativity/blob/main/source-code/06_gravitational_wave_detection/07_pycbc_imr_waveform.ipynb) (optional) | PyCBC time series and `IMRPhenomD`; NumPy alignment and spectral-power summaries | Quantify signal content beyond the explicit inspiral cutoff without treating a waveform generator as a complete analysis |


## Hands-on notebooks and solutions

Each starter notebook is paired with a complete solution in its module's
`solutions/` directory. The solution repeats the same library concepts while
adding a fully executable reference and interpretation; it is therefore not
listed as a separate topic.

| Exercise and solution | Concepts reinforced |
| --- | --- |
| [Interval invariance](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/01_special_relativity/interval_invariance.ipynb) ([solution](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/01_special_relativity/solutions/interval_invariance_solution.ipynb)) | NumPy dtypes, high-$\gamma$ parameter sweeps, absolute/relative error and invariant-based diagnosis |
| [Proper distance](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/02_curved_spacetime/proper_distance.ipynb) ([solution](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/02_curved_spacetime/solutions/proper_distance_solution.ipynb)) | Adaptive quadrature, near-endpoint sequences and comparison with an analytical reference |
| [Weak-field precession](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/03_geodesics/weak_field_precession.ipynb) ([solution](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/03_geodesics/solutions/weak_field_precession_solution.ipynb)) | ODE events, tolerance studies, convergence tables and separation of numerical/model error |
| [Photon capture threshold](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/04_gravitational_lensing/critical_impact_parameter.ipynb) ([solution](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/04_gravitational_lensing/solutions/critical_impact_parameter_solution.ipynb)) | `solve_ivp`, guarded bisection, explicit unresolved states and exception-based failure handling |
| [Chirp mass and sampling](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/05_gravitational_waves/chirp_mass_and_sampling.ipynb) ([solution](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/05_gravitational_waves/solutions/chirp_mass_and_sampling_solution.ipynb)) | Analytic scaling, array decimation, one-sided spectra, Nyquist diagnosis and path-based module discovery |
| [Synthetic injection recovery](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/06_gravitational_wave_detection/recover_synthetic_injection.ipynb) ([solution](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/06_gravitational_wave_detection/solutions/recover_synthetic_injection_solution.ipynb)) | HDF5 loading, PSD estimation, matched filtering, mismatch and seeded-realization comparison |
| [Synthetic capstone](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/07_capstone/synthetic_detection_capstone.ipynb) ([solution](https://github.com/gjbex/Python-for-general-relativity/blob/main/hands-on/07_capstone/solutions/synthetic_detection_capstone_solution.ipynb)) | Template-bank loops, `vstack`, `unravel_index`, two-dimensional `pcolormesh`, sensitivity checks and JSON-based validation |


## Choose notebooks by computational technique

| If you want to practise... | Start with... | Then continue with... |
| --- | --- | --- |
| Vectorization and broadcasting | Relativistic kinematics | Lorentz transformations and Flamm's paraboloid |
| Symbolic/numerical cross-checks | Proper radial distance | Effective potential and critical impact parameter |
| ODE integration and events | Orbit equations | Perihelion precession and photon trajectories |
| Root finding and defensible stopping criteria | Effective potential | Critical impact parameter |
| Sampling and Fourier analysis | Sampling and FFT | Noise and PSD, then whitening |
| Reproducible random calculations | Noise and PSD | Injection recovery and capstone |
| Scientific file formats and provenance | HDF5 detector data | Synthetic injection recovery and capstone |
| End-to-end numerical validation | Module exercises | Synthetic capstone |
| Domain-library trade-offs | Astropy unit comparison | EinsteinPy, GWpy and PyCBC comparisons |
| Observational data integrity | HDF5 detector data | GW150914 observational extension |
