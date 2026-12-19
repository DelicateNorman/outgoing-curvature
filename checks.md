# Verification

[Proof](proof.pdf) · [Sources](context.md) · [Test script](submission/check.py) · [Output](check_output.txt)

From this directory, using Python 3.12 and SymPy 1.14.0, with assertions enabled:

~~~sh
python3 -B submission/check.py
python3 -B render.py
~~~

The second command uses Pandoc and pdfLaTeX.

- The curvature control computes the Cartesian Christoffel symbols directly. At the angular maximum no square of a first angular derivative offsets the second derivative. In contrast, radial differentiation in the complex disk costs at most 20 at the first step. The ceiling only increases the curvature lower estimate; $k_n\le 2e^{3n/2}$ still works for one angular derivative.
- Half-density conjugation is checked in one derivative direction with arbitrary coefficients (the divergence calculation extends componentwise). The principal matrix is symmetric; differentiating the Jacobian factors leaves a multiplication operator. The omission control is nonzero.
- For the real multiplier, the code checks the Euler variational derivative of the integrand difference at $h=E=1$ with arbitrary real field, spatial index and cutoff. This independently tests integration by parts: total divergences have zero variation. It detects both deleting the scalar Laplacian term and reversing the energy term. The written proof keeps $h,E$ separate.
- The small angle estimate fails at $sd=1$, but holds for $|sd|\le1/2$. One may fix $t_0$ after choosing the radial profile. Near the inner edge of the distortion the same weight $\eta$ must occur on both the mass error and the recoverable exterior energy. Otherwise the order of absorption in (8)–(9) fails.
- The exact double sum on p. 10 at exponent 2 is $24/7$, by summing both triangles and subtracting the diagonal. A finite square through 31 is within $2^{-28}$. The script also checks the Hamilton derivative and waist linearization independently. The nontrapping bound is only for the plane completion of the end.

There is no machine check of the full Fredholm or resolvent argument. We claim neither equivalence to a wavefront condition nor failure of a gap on a manifold with bounded geometry.
