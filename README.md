# Brusselator: linear stability and Hopf bifurcation

An undergraduate expository project by **Ibrahim Arnous**, reproducing established results about the onset of chemical oscillations. Faculty mentor named on the poster: Dr. Ronald Adams, Embry-Riddle Aeronautical University.

**[Read the finished poster](poster/Brusselator_Poster.pdf)** · **[Numerical results](RESULTS.md)** · **[Derivation](docs/analysis.md)**

## Model and findings

$$\dot x=1-(b+1)x+ax^2y,\qquad \dot y=bx-ax^2y,\qquad a,b>0.$$

The equilibrium is $(1,b/a)$ and the local stability threshold is $b_c=1+a$. At threshold the eigenvalues are $\pm i\sqrt a$, giving limiting period $2\pi/\sqrt a$.

For $a=1$, the simulations examine damped oscillations at $b=1.8$ and sustained oscillations at $b=2.2$. A sweep over 24 values from $2.002$ to $2.200$ tests the predicted near-threshold law $A\propto\sqrt{b-2}$.

- Near-threshold fitted exponent: **0.503379**, compared with the asymptotic prediction **0.5**.
- Free-intercept fit of squared amplitude extrapolates to **b = 2.00007698** (using 2.002–2.020).
- Period at b = 2.002: **6.283885**, approaching **2π ≈ 6.283185**.

![Amplitude scaling](figures/04_amplitude_scaling.png)

## Reproduce

Use Python 3.12 (the recorded environment uses 3.12.14):

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python simulate.py
```

On Windows, activate with `.venv\Scripts\activate`. The script regenerates `results/` and `figures/`; the manually finalized poster PDF is an archived artifact and is not rebuilt by the simulation script. Near-threshold runs deliberately discard long transients, so allow several minutes. There is no randomness.

## Contents

| Path | Contents |
|---|---|
| `simulate.py` | Integration, settling checks, fits, and figure generation |
| `requirements.txt` | Exact numerical package versions |
| `results/amplitudes.csv` | Amplitudes, periods, and settling diagnostics for 24 parameter values |
| `results/summary.json` | Fits, numerical checks, and actual runtime versions |
| `results/trajectory_*.csv` | Sampled phase-portrait trajectories |
| `figures/` | PNG and vector PDF figures |
| `poster/Brusselator_Poster.pdf` | Final PDF supplied by the author |
| `docs/` | Derivation, numerical method, poster clarifications, and proposed future work |

## Validation and limits

The script checks convergence in successive measurement windows, tighter integration tolerances, alternative initial conditions, and an independent Radau integration. These are numerical sensitivity checks, not rigorous error bounds. See [method](docs/numerical-method.md) and [verification](docs/verification.md).

This project reproduces known results. Numerical evidence does not prove global attraction, uniqueness of the cycle, or supercriticality for every a. The first Lyapunov coefficient is not computed here; the supercritical classification is supported by the literature below. Spiral behavior applies near the threshold; sufficiently far away, equilibria can be nodes. See [clarifications to the archived poster](docs/poster-notes.md).

## References

1. S. H. Strogatz, *Nonlinear Dynamics and Chaos*, 2nd ed., Westview Press (2015).
2. I. Prigogine and R. Lefever, “Symmetry Breaking Instabilities in Dissipative Systems. II,” *J. Chem. Phys.* 48, 1695–1700 (1968). https://doi.org/10.1063/1.1668896
3. B. Ferčec et al., “Supercritical Hopf Bifurcations in Two Biochemical Reaction Systems,” *MATCH* 85, 525–544 (2021), §2. [Full text](https://match.pmf.kg.ac.rs/electronic_versions/Match85/n3/match85n3_525-544.pdf).

## Future work

[The research notes](docs/future-work.md) discuss a possible third-species reversible-binding extension. It has not been simulated or established as novel in this repository.
