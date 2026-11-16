# Notation and notebook conventions

## Delivery modes

The explanatory notebooks are the durable source for both self-paced and
instructor-led use. They do not rely on unrecorded instructor narration.
Instructors may omit optional sections or use short prediction prompts during a
session, but should not replace the participant-facing explanation with slides
alone.


## Mathematics and physics

- Every symbol is defined when it first appears in a notebook.
- Module 1 uses coordinates $(ct, x)$ and the two-dimensional Minkowski metric
  $\eta=\operatorname{diag}(1,-1)$. Here $c$ is the speed of light and $t$ is
  coordinate time.
- Module 2 uses the Schwarzschild exterior with signature $(+,-,-,-)$ and
  Schwarzschild radius $r_s=2GM/c^2$, where $G$ is Newton's gravitational
  constant and $M$ is the central mass.
- Core numerical calculations are dimensionless. A notebook must make any
  conversion to SI or geometric units explicit.
- Coordinate quantities, proper quantities and observer-dependent measurements
  must be labelled as such.


## Numerical evidence

A successful library call is not accepted as proof of correctness. Depending
on the problem, notebooks and tests use analytical limits, original-equation
residuals, invariants, conservation laws, independent methods or convergence
studies.


## Notebook structure and outputs

- Every heading occupies its own Markdown cell so sections remain navigable
  and collapsible.
- Inline mathematics uses `$...$`; display mathematics uses `$$...$$`.
- Notebook outputs are not committed. Run notebooks from top to bottom in a
  clean kernel.
- Each notebook ends with a summary, limitations and a clear next step.
- Optional material is labelled and is never a hidden prerequisite for the
  next core notebook.
