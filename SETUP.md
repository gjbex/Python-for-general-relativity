# Environment setup

Pixi is the authoritative environment manager for this repository. A
Conda-compatible `environment.yml` is also supplied as a fallback, but it does
not have a lockfile and therefore does not provide the same reproducibility.


## Required software

Install one of:

- [Pixi](https://pixi.sh/), recommended;
- Mamba or another Conda-compatible environment manager.

Git is useful when cloning the repository. No compiler, remote account or
specialist relativity package is required for modules 1 and 2.


## Get the repository

```bash
git clone https://github.com/gjbex/Python-for-general-relativity.git
cd Python-for-general-relativity
```


## Pixi setup

Install the locked environment and run the setup check:

```bash
pixi install
pixi run verify-setup
```

Start JupyterLab at the repository root:

```bash
pixi run lab
```

This keeps both `source-code/` and `hands-on/` visible in the file browser.


## Mamba or Conda fallback

```bash
mamba env create -f environment.yml
mamba activate python_general_relativity
python scripts/verify_setup.py
jupyter lab
```

Update an existing environment with:

```bash
mamba env update -f environment.yml --prune
```

Pixi remains the source of truth when the two dependency declarations differ.


## Verify the material

Run the numerical unit tests:

```bash
pixi run test
```

Execute the demonstration and solution notebooks from clean kernels without
modifying their committed source:

```bash
pixi run validate-notebooks
```

The starter exercise notebooks are deliberately excluded because their tasks
are incomplete by design.


## Expected setup-check output

The exact package versions depend on the lockfile, but the final line should be:

```text
setup verification passed
```

If imports succeed but a numerical check fails, do not ignore it: report the
platform, Python version and package versions printed by the script.


## Current platform status

The initial Pixi lock and automated execution checks target Linux 64-bit. The
NumPy/SciPy code is intended to be portable, but other platforms should not be
advertised as validated until the complete setup, test and notebook commands
have run there.
