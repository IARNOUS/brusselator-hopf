# Analytical stability calculation

Write the right-hand sides as f(x,y) and g(x,y). Since f+g=1-x, any equilibrium has x*=1; g=0 then gives y*=b/a.

$$J(x,y)=\begin{pmatrix}-(b+1)+2axy&ax^2\\ b-2axy&-ax^2\end{pmatrix},\qquad J_* = \begin{pmatrix}b-1&a\\-b&-a\end{pmatrix}.$$

Thus the trace is τ=b−1−a and determinant is Δ=a>0. The characteristic equation is λ²−τλ+a=0.

For b<1+a the equilibrium is locally asymptotically stable; for b>1+a it is unstable. Complex eigenvalues occur when (b−1−a)²<4a; otherwise real eigenvalues give node behavior away from the repeated-eigenvalue boundary. There is no saddle because the determinant stays positive.

At b=1+a the eigenvalues are ±i√a. Near this point their real part is (b−1−a)/2, which crosses zero with derivative 1/2 as b varies. This gives the spectral and transversality conditions for Hopf bifurcation. A nondegenerate Hopf bifurcation additionally requires a nonzero first Lyapunov coefficient. Ferčec et al. (2021) show that this coefficient is negative, giving a supercritical bifurcation. The calculation here stops at the linear conditions.

The emerging oscillation has limiting period 2π/√a. Its x half-range amplitude has leading form C(a)√(b−bc), with a nonzero prefactor; this is an asymptotic statement, not an exact formula at finite distance from threshold. The numerical fits hold a=1 fixed.
