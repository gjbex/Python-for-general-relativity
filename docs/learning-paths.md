# Learning paths

The duration of these paths remains open until the complete training has been
externally reviewed and piloted in both delivery modes.

For a notebook-by-notebook inventory of NumPy, SciPy, SymPy, Matplotlib, h5py
and standard-library concepts, see
[Python library concepts by notebook](python-library-concepts.md).


## Physics path

Follow modules 1 through 6 in order, then complete synthetic capstone stage A:

1. special relativity;
2. curved spacetime;
3. timelike geodesics and relativistic orbits;
4. photon trajectories;
5. inspiral-only gravitational-wave generation;
6. synthetic gravitational-wave detection;
7. synthetic template-bank capstone.

The optional observational extension follows the synthetic capstone. It is
separate because it needs downloaded data, additional provenance and a waveform
model that includes the relevant merger and ringdown interval:

1. run the checksummed GW150914 downloader;
2. complete `05_gw150914_observational.ipynb` in module 6;
3. optionally compare the transparent workflow with the GWpy and PyCBC
   notebooks in their isolated environments.

This path is technically validated on Linux but still awaits independent
gravitational-wave data-analysis review and participant pilots.


## Computational path

| Technique | Material | Minimum physics prerequisite |
| --- | --- | --- |
| Vectorization and invariants | Module 1 | Introductory special-relativity definitions supplied in the notebooks |
| Quadrature and endpoint limits | Module 2 | Schwarzschild metric accepted as a supplied model |
| ODEs, events and convergence | Module 3 | Central-force orbits and ordinary differential equations |
| Classification and threshold search | Module 4 | Module 3 event semantics |
| Sampling, FFTs and windowing | Module 5 | Sinusoids, complex numbers and the supplied inspiral equation |
| PSDs and whitening | Module 6 notebooks 1--2 | Module 5 sampling conventions |
| Matched filtering and HDF5 | Module 6 notebooks 3--4 | PSD weighting and the supplied waveform model |
| End-to-end parameter sweep | Capstone stage A | Modules 5--6 |
| Download integrity, observational HDF5 and cross-correlation | Module 6 notebook 5 | Module 6 synthetic path; requires optional GWOSC download |
| Unit-aware physical interfaces | Module 2 Astropy comparison | Module 2 core; requires the Astropy environment |
| Symbolic tensor cross-checking | Module 2 EinsteinPy comparison | Module 2 metric conventions; requires the EinsteinPy environment |
| Metadata-aware time series and domain PSDs | Module 6 GWpy comparison | Module 6 PSD conventions; requires the GWpy environment |
| Waveform model-boundary comparison | Module 6 PyCBC comparison | Module 5 inspiral limitations; requires the PyCBC environment |


## Delivery modes

For self-paced use, follow each module README and complete its exercise before
reading the solution. For instructor-led use, the same notebooks can support
selected demonstrations, with exercises grouped into a contiguous hands-on
block. Neither path has a defensible fixed duration until representative pilots
have been completed.
