# Outgoing bounds without bounded curvature

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 19 December 2026 / Review addendum for PC-7051

The new scope paragraph in [#2525, revised proof](https://github.com/bochencs/pc7051-hyperbolic-trapping-spectral-gap-counterexample/blob/4db5676d7ad5d7d449008f6ef2bba8cd6a4d2478/PROOF.md) proposes alternative restrictions on the ends. We recommend deleting “or equivalently”. Here is a separation for the usual outgoing norm bounds.

**Theorem.** There is a smooth complete nontrapping plane metric $g$ of unbounded Gaussian curvature at infinity with the following properties. Put $P=-h^2\Delta_g$. For absolute $c,C,h_0>0$, $R\ge1$, $0<h<h_0$, every cutoff $|\chi|\le1$ supported in $|x|\le R$ has
$$
               \|\chi(P-z)^{-1}\chi\|_{L^2_g\to L^2_g}
                         \le C R/h,\qquad
    1\le\Re z\le2,\quad |\Im z|\le c h/R , \tag{1}
$$
by holomorphic continuation from above. We give a differential realization by radial distortion. In particular every fixed compact cutoff has a nontrapping estimate in a strip of width proportional to $h$; the strip constant here depends on the support. On the real axis the outgoing kernel also satisfies
$$
  \|\langle x\rangle^{-a}(P-E-i0)^{-1}\langle x\rangle^{-a}\|
                   \le C_a/h,\qquad a>1,\quad 1\le E\le2 . \tag{2}
$$
Thus even a nontrapping model for an end with these estimates need not have bounded curvature. This comparison is not a counterexample to a resonance gap. There is no trapped core in our example.
