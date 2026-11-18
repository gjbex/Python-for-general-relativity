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
- Module 3 uses $w=p/r$, $p=h^2/(GM)$ and
  $\varepsilon=GM/(pc^2)$, with azimuth $\phi$ as the independent variable.
  The input called eccentricity is exactly Newtonian only when
  $\varepsilon=0$.
- Module 4 uses $u=GM/(rc^2)$ and dimensionless impact parameter
  $B=bc^2/(GM)$. In these variables the horizon is at $u=1/2$, the photon
  sphere at $u=1/3$ and the exact capture threshold is
  $B_{\mathrm{crit}}=3\sqrt{3}$.
- Module 5 uses gravitational-wave frequency $f$ in hertz, equal to twice the
  orbital frequency for the dominant quadrupole harmonic. Component masses and
  chirp mass $\mathcal{M}$ are expressed in solar masses, time in seconds and
  distance in megaparsecs. A plane wave propagates in the positive $z$
  direction with a transverse $(x,y)$ basis. The simplified waveform is
  inspiral-only and is terminated at or below its stated ISCO cutoff.
- Module 6 uses one-sided PSDs $S_n(f)$ in strain squared per hertz. Whitening
  targets unit variance away from tapered edges. Matched-filter lag is the
  template start time, and SNR is never described as false-alarm probability or
  detection significance.
- Core numerical calculations are dimensionless. A notebook must make any
  conversion to SI or geometric units explicit.
- Coordinate quantities, proper quantities and observer-dependent measurements
  must be labelled as such.


## Numerical evidence

A successful library call is not accepted as proof of correctness. Depending
on the problem, notebooks and tests use analytical limits, original-equation
residuals, invariants, conservation laws, independent methods or convergence
studies.

Event-driven classifications may be `undetermined` when an integration ends
before a defining event occurs. That state must not be silently converted into
a physical class.


## Notebook structure and outputs

- Every heading occupies its own Markdown cell so sections remain navigable
  and collapsible.
- Inline mathematics uses `$...$`; display mathematics uses `$$...$$`.
- Notebook outputs are not committed. Run notebooks from top to bottom in a
  clean kernel.
- Each notebook ends with a summary, limitations and a clear next step.
- Optional material is labelled and is never a hidden prerequisite for the
  next core notebook.
