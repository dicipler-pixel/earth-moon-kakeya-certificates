Peel-wall insert into the nilpotent principle: certificate and grading
=====================================================================
2026-11-23. Files: peel_nilpotent_certificate.py (sympy, exact) and
peel_certificate.json (its output). Run: python3 peel_nilpotent_certificate.py
Optional: append four matrix entries to certify any W, e.g.
  python3 peel_nilpotent_certificate.py "-1" "1" "0" "-1"

WHAT WAS ASKED
  Exhibit W, prove the nilpotent, unfold the discriminant, grade honestly, and
  keep it out of v15 until that is done.

1. THE CRITERION  [EXACT]
   For W in M2(C), the matrix W+1 is nilpotent exactly when tr W = -2 and
   det W = 1; it is nonzero exactly when W is not -I. Proof on the page: with
   tr W = -2, the characteristic polynomial is (lambda+1)^2, and substituting
   d = -2-a and c = -(a+1)^2/b into (W+1)^2 returns the zero matrix, checked
   symbolically. So the whole question reduces to two numbers.

2. THE ISCO INSTANCE  [EXACT]
   bh_isco_10's model: M = [[0,1],[-V''/2,0]] with V''/2 = (r-6)/(r^3(r-3)) on
   the circular family. Simple zero at r = 6, M = [[0,1],[0,0]] there, and
   gap/sqrt(delta) -> 2/sqrt(648) = sqrt(2)/18 = 0.07856742. This is a genuine
   nonzero nilpotent at the wall and the quoted constant is right.

3. THE PEEL WALL  [NOT ESTABLISHED; three constructions tested, all negative]
   The peel's own text names three objects. None of them produces W+1 nilpotent.
   (a) Scattering matrix. With Gamma = (z-1)/(z+1) and T = 2 sqrt(z)/(z+1),
       S = [[Gamma, T], [T, -Gamma]] satisfies S^2 = I at every z: it is an
       involution, so S+1 has trace 2 and determinant 0. Rank one, eigenvalue 2,
       never nilpotent.  [EXACT]
   (b) Loop product. W = M(Gamma_a) M(Gamma_b) with M(G) = (1/T)[[1,G],[G,1]] is
       unimodular with trace 2(1+Gamma_a Gamma_b)/(T_a T_b). The trace equals +2
       exactly at Gamma_b = -Gamma_a, where W is the identity; the trace equals
       -2 has no solution for |Gamma| < 1. At the wall with equal faces,
       W = [[3, 2sqrt2],[2sqrt2, 3]] with eigenvalues 3 -+ 2sqrt2: the wall values
       themselves, nondegenerate.  [DERIVED]
   (c) Velocity addition. The peel composes by Einstein's law, so two equal wall
       steps give 2 Gamma/(1+Gamma^2) = 2sqrt2/3 = 0.9428, not a wall. Composition
       never produces a coalescence.  [EXACT]
   The wall z = 3 + 2sqrt2 is an EQUAL-FACE REFLECTION condition (Gamma^2 = 1/2,
   equivalently sinh h_a sinh h_b = 1, as lean/LoopWall.lean proves). A reflection
   magnitude reaching 1/sqrt2 is not a spectral coalescence, so it is a different
   species from the ISCO wall, where V'' genuinely vanishes.

4. WHAT WOULD MAKE THE PEEL A COMPLEX INSTANCE
   An explicit 2x2 W built from peel data with tr W = -2, det W = 1, W != -I, and
   a discriminant that vanishes there. None of the 43 deposits supplies one; the
   proposed numbers ("discriminant ~ 128 delta", "kappa sqrt(delta) -> sqrt2") do
   not follow from the constructions above (the loop matrix at the wall has
   discriminant 6^2 - 4 = 32, not zero). Whoever has that W can now certify it in
   one command.

5. ARITHMETIC
   sqrt(2) against sqrt(2)/18 is a factor 18, not 36.

GRADING FOR v15 (its own five-grade scheme)
   - criterion:            EXACT
   - ISCO instance:        EXACT
   - peel instance:        BROKEN as stated. Not "absent": the claim is made and
                           fails for every natural construction, so it is not
                           merely unproven.
   Recommended edit to v15: add nothing. If the comparison is worth recording, it
   belongs as an open item - "the peel wall is an equal-face reflection condition;
   whether it admits a complex nilpotent representative is open, and the three
   natural candidates do not" - with this certificate attached.
