# Checking the rerun

The full `python simulate.py` run passed before the first upload to GitHub. This included the settling checks, tighter solver tolerances, alternative initial conditions, comparison with Radau, and convergence to the stable equilibrium.

The fitted slopes, intercepts, exponents, and extrapolated thresholds matched the original results within relative tolerance 1e-7 and absolute tolerance 1e-10. The rounded numbers in the poster and `RESULTS.md` agreed as well. Package versions are recorded in `results/summary.json`.

The script regenerates the data and figures. The poster PDF is the separately finalized version.
