# Brusselator: numerical results

All results below use a = 1 and the original nonlinear equations.

The analytical equilibrium is (1,b), with local stability threshold b = 2.
At b = 1.8 the three checked starting states converge to (1,1.8).
At b = 2.2 trajectories starting near and farther from the equilibrium
approach the same periodic orbit. These results support a stable limit cycle.

| b | x amplitude (half-range) | Period (scaled time) |
|---|---:|---:|
| 2.002 | 0.051686 | 6.283885 |
| 2.010 | 0.115990 | 6.286714 |
| 2.050 | 0.264049 | 6.301604 |
| 2.100 | 0.381831 | 6.322066 |
| 2.200 | 0.564226 | 6.369791 |

## Near-threshold scaling

For b = 2.002 to 2.020, a log-log fit gives A proportional to (b-2)^0.503379,
compared with the theoretical asymptotic exponent 0.5.

A free-intercept linear fit gives

    A^2 = 1.36084983 (b-2) -0.00010475

Its R-squared is 0.99997649, and its extrapolated zero is
b = 2.00007698. The zero was not imposed on the fit.
This is a finite-range empirical fit, not an exact amplitude formula.
Narrowing the range to b <= 2.010 gives an exponent of
0.502174. Including the full range through
2.200 gives 0.519259, showing finite-distance
corrections. See summary.json for all nested fits.

The period at b=2.002 is 6.283885, close to the limiting prediction
2*pi = 6.283185. The difference is about 0.0111%.

## Verification and limits

All settling checks passed. At the three selected parameter values,
tighter solver settings changed amplitudes and periods by less than
2e-10 relative. Changing the initial state gave differences below 1e-9.
The independent Radau check at b=2.2 agreed to better than 1e-9.
These are numerical sensitivity checks, not formal error bounds.

The results support supercritical Hopf behavior and the predicted local
scaling. They do not replace an analytical first-Lyapunov-coefficient
calculation, prove global attraction, or establish exact square-root scaling
far from threshold. The supercritical classification is supported by Ferčec et al., MATCH 85,
525–544 (2021), section 2; see the repository README for the reference.

## Poster

The final author-supplied poster is archived at `poster/Brusselator_Poster.pdf`. See `docs/poster-notes.md` for qualifications.
