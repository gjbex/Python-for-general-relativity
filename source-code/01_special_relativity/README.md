# Module 1: special relativity

This module introduces vectorized scientific Python through relativistic
kinematics and Lorentz transformations. It requires basic Python, elementary
algebra and matrix multiplication, but no general relativity.


## Learning objectives

After this module, you should be able to:

- evaluate relativistic relations over NumPy arrays;
- apply a Lorentz boost to one event or a batch of events;
- use the spacetime interval and energy-momentum relation as numerical checks;
- explain why floating-point cancellation becomes visible at high Lorentz
  factors;
- distinguish a physical singular limit from avoidable numerical error.


## Order

1. `01_relativistic_kinematics.ipynb`
2. `02_lorentz_transformations.ipynb`
3. `03_minkowski_diagrams.ipynb`
4. [`../../hands-on/01_special_relativity/`](../../hands-on/01_special_relativity/)

The notebooks use `special_relativity.py`, whose small numerical functions are
also covered by unit tests.


## Run

From the repository root, start JupyterLab with:

```bash
pixi run lab
```

Open this directory and run each notebook from a clean kernel. The module works
offline and creates no persistent output files.


## Physical and numerical conventions

Coordinates are ordered as $(ct,x)$ and the metric is
$\eta=\operatorname{diag}(1,-1)$. A positive boost speed uses

$$
ct'=\gamma(ct-\beta x), \qquad x'=\gamma(x-\beta ct),
$$

where $\beta=v/c$ and $\gamma=1/\sqrt{1-\beta^2}$. Only
$|\beta|<1$ is valid for the material here.


## Validation

```bash
pixi run test
pixi run validate-notebooks
```

Expected notebook runtime is seconds, not minutes. Timings for self-paced and
instructor-led completion have not yet been measured and are intentionally not
claimed.
