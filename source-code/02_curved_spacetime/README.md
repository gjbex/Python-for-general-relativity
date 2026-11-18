# Module 2: curved spacetime

This module treats the Schwarzschild metric as a supplied physical model. It
uses numerical quadrature, symbolic cross-checks, domain checks and
three-dimensional visualization without attempting to derive Einstein's field
equations.


## Learning objectives

After this module, you should be able to:

- distinguish Schwarzschild coordinate radius from proper radial distance;
- evaluate a model only on its valid coordinate domain;
- derive an analytical reference and endpoint limit with SymPy;
- compare numerical quadrature with that analytical reference;
- distinguish an exact symbolic identity from its floating-point evaluation;
- interpret Flamm's paraboloid as an embedding of one spatial slice rather than
  a picture of four-dimensional spacetime or a black hole's material surface.


## Order

1. `01_schwarzschild_time_and_distance.ipynb`
2. `02_flamms_paraboloid.ipynb`
3. [`../../hands-on/02_curved_spacetime/`](../../hands-on/02_curved_spacetime/)

The notebooks use `schwarzschild.py`, whose numerical and analytical distance
calculations are tested independently.

After the core module, two independent optional comparisons are available:

- `03_astropy_units.ipynb` uses quantity-aware constants and conversions at the
  boundary of the dimensionless calculation;
- `04_einsteinpy_christoffel.ipynb` cross-checks one Schwarzschild connection
  coefficient without introducing a second tensor-calculus path.

Run them in their isolated environments:

```bash
pixi run -e astropy validate-astropy
pixi run -e einsteinpy validate-einsteinpy
```


## Run

From the repository root:

```bash
pixi run lab
```

The notebooks work offline and create no persistent output files.


## Conventions and limitations

The Schwarzschild radius is $r_s=2GM/c^2$. Core calculations use radii in units
of $r_s$ and the metric signature $(+,-,-,-)$. Static observers and
Schwarzschild coordinates are meaningful only in the exterior region $r>r_s$
for the examples used here.

Flamm's paraboloid embeds the equatorial plane of a constant Schwarzschild-time
slice. It does not include time, does not display the event horizon as a
physical surface and is not a unique representation of curved spacetime.


## Validation

```bash
pixi run test
pixi run validate-notebooks
```

Expected notebook runtime is seconds. Participant completion times remain to be
measured.
