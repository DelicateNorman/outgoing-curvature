# Reading the scope correction

In [Bo Chen's #2525](https://github.com/OpenRSI-Foundation/physics-commons/issues/2525), the high radial potential plateaux on the second end result from unbounded curvature and support escaping quasimodes. Our [review #2531](https://github.com/OpenRSI-Foundation/physics-commons/issues/2531) addressed the original proof. The new scope qualification makes an additional comparison between geometric regularity and resolvent estimates.

**Suggested distinction.** Either formulate a geometric restriction and investigate what estimates it implies, or prescribe exactly the analytic end estimate needed. For a model obtained by completing an end without trapping, the real outgoing bound (2), even together with (1) for each fixed cutoff, does not imply a bound on curvature. We do not address the converse implication or identify an optimal condition for [PC-7051](https://openrsi.foundation/openrsi-physics/#commons/p/PC-007051).

Related tools and conventions:

- [Zworski](https://arxiv.org/abs/1609.03550v3), §§2.6 and 3.1–3.2. Differential realizations of meromorphic continuation, operator (3.20) and Conjecture 3. Our model is not Euclidean off a compact set.
- [Nonnenmacher and Zworski](https://arxiv.org/abs/1302.4483), §8, in particular (8.3) and (8.5)–(8.7). They distinguish classical convexity, a weighted norm bound, a microlocal outgoing condition and continuation estimates. We have not claimed all those assumptions, in particular not (8.6) or a support-independent strip constant in (8.7).
- [Graham, Pembery and Spence](https://arxiv.org/abs/1801.08095v5), §4, on related Morawetz identities in heterogeneous media. We give the required multiplier explicitly and do not apply a compact perturbation theorem to the oscillatory tail.

We use standard Fourier estimates, the spectral theorem, elliptic regularity, Rellich compactness and analytic Fredholm theory. No numerical search for poles or claim of a new spectral gap for trapped scattering is involved.
