# Notebook validation

`run_notebooks.py` executes every implemented demonstration notebook and
reference solution in a fresh Python kernel. It reads each source notebook,
executes it in memory with the notebook directory as its working directory and
never writes executed output back to the repository.

Run the default set with:

```bash
pixi run validate-notebooks
```

Starter exercises are excluded because their incomplete functions are
intentional. Numerical kernels are checked separately with `pixi run test`;
successful notebook execution is not a substitute for the invariant,
analytical-reference and domain tests in `tests/`.

Each notebook has a 60-second per-cell limit and a 180-second total process
limit by default. To execute selected notebooks or change the total limit, run:

```bash
pixi run python validation/run_notebooks.py --total-timeout 300 path/to/notebook.ipynb
```

The downloaded-data notebook and specialist comparisons are excluded from the
offline default. Validate them explicitly after following `SETUP.md`:

```bash
pixi run validate-observational
pixi run -e astropy validate-astropy
pixi run -e einsteinpy validate-einsteinpy
pixi run -e gwpy validate-gwpy
pixi run -e pycbc validate-pycbc
```
