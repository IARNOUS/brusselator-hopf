# Brusselator: linear stability and Hopf bifurcation

**Ibrahim Arnous**

Faculty mentor: Dr. Ronald Adams

Embry-Riddle Aeronautical University

This project studies how the Brusselator changes from a steady state to sustained oscillation. It reproduces the known Hopf threshold and compares the predicted amplitude scaling with numerical solutions.

[Poster](poster/Brusselator_Poster.pdf) · [Results](RESULTS.md) · [Derivation](docs/analysis.md)

## Model and findings

$$\dot x=1-(b+1)x+ax^2y,\qquad \dot y=bx-ax^2y,\qquad a,b>0.$$

The equilibrium is $(1,b/a)$ and the local stability threshold is $b_c=1+a$. At threshold the eigenvalues are $\pm i\sqrt a$, giving limiting period $2\pi/\sqrt a$.

For $a=1$, the simulations examine damped oscillations at $b=1.8$ and sustained oscillations at $b=2.2$. A sweep over 24 values from $2.002$ to $2.200$ tests the predicted near-threshold law $A\propto\sqrt{b-2}$.

Fitting the amplitudes over $2.002\leq b\leq2.020$ gives an exponent of 0.503379, close to the predicted 0.5. A separate linear fit of squared amplitude reaches zero at $b=2.00007698$, close to the analytical threshold of 2. The measured period at $b=2.002$ is 6.283885, compared with the limiting value $2\pi\approx6.283185$.

![Amplitude scaling](figures/04_amplitude_scaling.png)

## Running the simulations

Use Python 3.12 (the recorded environment uses 3.12.14):

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python simulate.py
```

On Windows, activate with `.venv\Scripts\activate`. Running the script replaces the data in `results/` and the plots in `figures/`. Allow several minutes: solutions close to the threshold take a long time to settle. The poster PDF was finalized separately.

## Contents

| Path | Contents |
|---|---|
| `simulate.py` | Integration, settling checks, fits, and figure generation |
| `requirements.txt` | Exact numerical package versions |
| `results/amplitudes.csv` | Amplitudes, periods, and settling diagnostics for 24 parameter values |
| `results/summary.json` | Fits, numerical checks, and actual runtime versions |
| `results/trajectory_*.csv` | Sampled phase-portrait trajectories |
| `figures/` | PNG and vector PDF figures |
| `poster/Brusselator_Poster.pdf` | Finished poster |
| `docs/` | Derivation, numerical method, poster clarifications, and proposed future work |

## Checks and limitations

Measurements are accepted only after amplitude and period have settled. Selected runs are repeated with tighter tolerances, another initial condition, and the Radau solver. The [methods](docs/numerical-method.md) describe these checks; the [rerun notes](docs/verification.md) record agreement with the original results.

The calculations describe local stability and the trajectories tested. A proof of global attraction or uniqueness of the cycle would require further analysis. The supercritical classification comes from Ferčec et al. below; this project does not calculate the first Lyapunov coefficient. A few statements in the poster need these [qualifications](docs/poster-notes.md).

## References

1. S. H. Strogatz, *Nonlinear Dynamics and Chaos*, 2nd ed., Westview Press (2015).
2. I. Prigogine and R. Lefever, “Symmetry Breaking Instabilities in Dissipative Systems. II,” *J. Chem. Phys.* 48, 1695–1700 (1968). https://doi.org/10.1063/1.1668896
3. B. Ferčec et al., “Supercritical Hopf Bifurcations in Two Biochemical Reaction Systems,” *MATCH* 85, 525–544 (2021), §2. [Full text](https://match.pmf.kg.ac.rs/electronic_versions/Match85/n3/match85n3_525-544.pdf).

## Future work

The next question is whether temporary binding to a third species can change the stability of the oscillator. The [research notes](docs/future-work.md) give a candidate model and related papers. Work so far is limited to the literature review; the model still needs analysis and comparison with earlier studies.
