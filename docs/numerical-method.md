# Brusselator numerical verification

This project integrates the original nonlinear system

    dx/dt = 1 - (b+1)x + a*x*x*y
    dy/dt = b*x - a*x*x*y

with a = 1. The analytical equilibrium is (1,b); the local stability
threshold is b = 2, with limiting Hopf period 2*pi.

## Reproduce

Install the dependencies in requirements.txt and run:

    python simulate.py

The script writes all outputs beside itself. There is no randomness.
Actual package versions are recorded in results/summary.json.

## Files

- simulate.py: complete, rerunnable computation and plotting code.
- results/amplitudes.csv: all 24 simulated parameter values, amplitudes,
  periods, extrema, transient lengths, and settling diagnostics.
- results/summary.json: fits and numerical verification results.
- results/trajectory_*.csv: sampled phase-portrait trajectories.
- results/simulation_figures.pdf: five pages of figures, not a finished poster.
- figures/: separate PNG and vector PDF versions of the five planned figures.
- figures/overview.png: preview of the figure set.

## Measurement and verification

The primary integrator is scipy.integrate.solve_ivp with DOP853,
rtol=1e-9, atol=1e-12, and maximum time step 0.3. Positive concentrations
and successful integration are checked. Phase portraits use two initial
conditions, one near and one farther from equilibrium. Field arrows are
normalized to display direction; their length does not encode speed.

For cycles, each run starts from (1.05,b). At least max(400,24/(b-2))
time units are discarded. Subsequent 200-unit windows locate x extrema
by zero crossings of dx/dt, using the integrator's continuous interpolant.
Amplitude is half the difference between mean late maxima and mean late
minima; this estimates the same half-range as (max x - min x)/2 once the
cycle has settled, while avoiding a discrete sampling-grid error. Period
is the mean spacing of successive maxima. Each accepted window contains
at least 20 maxima and minima.

Amplitude and period must agree to relative tolerance 1e-6 in consecutive
windows. The first and last ten extrema within the accepted window must
also give amplitudes agreeing to 1e-6. Failure to settle raises an error.

At b=2.002, 2.01, and 2.2 the full measurement is repeated using tighter
tolerances (1e-11, 1e-14) and maximum step 0.15, and also with an initial
condition (1.8,b). At b=2.2 it is additionally repeated using the independent
Radau solver. Relative differences must be below 1e-5. Below threshold,
three trajectories at b=1.8 must finish within 1e-7 of equilibrium after
400 time units. Detailed results are stored in summary.json.

## Fits and interpretation

The requested b=2.01 through 2.20 range is sampled in increments of 0.01.
Additional b=2.002, 2.004, 2.006, 2.008 values test the asymptotic prediction
closer to threshold. A^2 is fitted against b-2 with BOTH slope and intercept
free; the threshold is therefore not imposed on the fit. Nested fitting
ranges show dependence on distance from threshold. Log(A) versus log(b-2)
also estimates the exponent, whose asymptotic prediction is 1/2.

These fits describe deterministic simulations; R-squared is not a
probability or proof. Numerical convergence and matching cycles from two
initial conditions support the observed stable periodic orbit, but do not
establish global attraction or analytically prove supercriticality.
The first Lyapunov coefficient is not computed. See the repository README for references supporting supercriticality.
