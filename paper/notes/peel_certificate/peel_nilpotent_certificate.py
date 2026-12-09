#!/usr/bin/env python3
"""Certificate for the proposed peel-wall nilpotency.

Question: at the peel wall z = 3 + 2*sqrt(2), is the peel's own 2x2 object a
nonzero nilpotent of the form W + 1, as proposed, and does its discriminant
unfold with the stated constants?

Everything here is exact (sympy), with the ISCO comparison reproduced from
bh_isco_10.py's model. Output: peel_certificate.json, printed in full.
"""
import json
import sympy as sp

out = {}

# ---------------------------------------------------------------- criterion
a, b, c, d = sp.symbols('a b c d', real=False)
W = sp.Matrix([[a, b], [c, d]])
I2 = sp.eye(2)
trW, detW = sp.trace(W), W.det()
# impose tr W = -2 and det W = 1, then square (W+1)
Wd = W.subs(d, -2 - a)
c_sol = sp.solve(sp.Eq(sp.expand(Wd.det()), 1), c)[0]
N = sp.simplify((Wd + I2).subs(c, c_sol))
N2 = sp.simplify(N * N)
criterion_ok = (N2 == sp.zeros(2, 2))
out = {}
out['criterion'] = {
    'statement': 'W+1 is nilpotent iff tr W = -2 and det W = 1; it is nonzero iff W != -I',
    'substitution_used': {'d': '-2 - a', 'c': str(c_sol)},
    'square_of_W_plus_1': str(N2),
    'checked_symbolically': bool(criterion_ok),
    'nonzero_requires_W_not_minus_I': 'W = -I has det 1 and trace -2 but W+1 = 0',
    'grade': 'EXACT',
}

# ---------------------------------------------------------------- the wall
z = sp.symbols('z', positive=True)
Gamma = (z - 1) / (z + 1)
T = 2 * sp.sqrt(z) / (z + 1)
out['wall'] = {
    'reflection': 'Gamma = (z-1)/(z+1)',
    'transmission': 'T = 2 sqrt(z)/(z+1)',
    'unitarity_Gamma2_plus_T2': bool(sp.simplify(Gamma**2 + T**2 - 1) == 0),
    'Gamma_sq_eq_half_solution': str(sp.solve(sp.Eq(sp.simplify(Gamma**2), sp.Rational(1, 2)), z)),
    'solutions_include_3_plus_2sqrt2': bool(any(
        sp.simplify(r0 - (3 + 2 * sp.sqrt(2))) == 0
        for r0 in sp.solve(sp.Eq(Gamma**2, sp.Rational(1, 2)), z))),
}

# ---------------------------------------------------- peel scattering matrix
S = sp.Matrix([[Gamma, T], [T, -Gamma]])
S2 = sp.simplify(S * S)
trS = sp.simplify(sp.trace(S))
detS = sp.simplify(S.det())
Splus = S + sp.eye(2)
out['scattering_matrix'] = {
    'S': '[[Gamma, T], [T, -Gamma]]',
    'S_squared_is_identity': bool(S2 == sp.eye(2)),
    'trace': str(trS),
    'det': str(detS),
    'trace_of_S_plus_1': str(sp.simplify(sp.trace(Splus))),
    'det_of_S_plus_1': str(sp.simplify(Splus.det())),
    'conclusion': ('S is an involution at every z, so S+1 has trace 2 != 0 and is '
                   'never nilpotent; it is rank one with eigenvalue 2'),
    'grade': 'EXACT (negative)',
}

# -------------------------------------------------- transfer-matrix product
Ga, Gb = sp.symbols('Gamma_a Gamma_b', real=True)
Ta = sp.sqrt(1 - Ga**2)
Tb = sp.sqrt(1 - Gb**2)
M = lambda G, Tt: (1 / Tt) * sp.Matrix([[1, G], [G, 1]])
Wloop = sp.simplify(M(Ga, Ta) * M(Gb, Tb))
trloop = sp.simplify(sp.trace(Wloop))
detloop = sp.simplify(Wloop.det())
# parabolic means trace = +-2 with det 1
sol_plus = sp.solve(sp.Eq(sp.simplify(trloop - 2), 0), Gb)
sol_minus = sp.solve(sp.Eq(sp.simplify(trloop + 2), 0), Gb)
W_at_equal = sp.simplify(Wloop.subs(Gb, Ga))
out['loop_product'] = {
    'W': 'M(Gamma_a) M(Gamma_b), M(G) = (1/T)[[1,G],[G,1]]',
    'det': str(detloop),
    'trace': str(trloop),
    'trace_equals_2_solutions_in_Gamma_b': [str(s) for s in sol_plus],
    'trace_equals_minus_2_solutions_in_Gamma_b': [str(s) for s in sol_minus],
    'W_at_Gamma_a_equals_Gamma_b': str(W_at_equal),
    'conclusion': ('the loop product is unimodular and parabolic exactly at '
                   'Gamma_b = -Gamma_a (trace +2), where it equals the identity; '
                   'at equal faces Gamma_b = Gamma_a the trace is 2(1+Gamma^2)/(1-Gamma^2) > 2. '
                   'No nontrivial parabolic, hence no nonzero W+1 nilpotent, arises '
                   'from this construction at any |Gamma| < 1'),
    'grade': 'DERIVED (negative)',
}
# explicit check at the wall, equal faces
g = 1 / sp.sqrt(2)
Wwall_equal = sp.simplify(Wloop.subs({Ga: g, Gb: g}))
out['loop_product']['W_at_wall_equal_faces'] = str(sp.simplify(Wwall_equal))
out['loop_product']['eigenvalues_at_wall_equal_faces'] = [
    str(sp.simplify(e)) for e in Wwall_equal.eigenvals().keys()]

# ---------------------------------------------------------------- ISCO side
r, L2 = sp.symbols('r L2', positive=True)
V = (1 - 2 / r) * (1 + L2 / r**2)
Vp, Vpp = sp.diff(V, r), sp.diff(V, r, 2)
L2c = sp.solve(sp.Eq(Vp, 0), L2)[0]
Wfun = sp.simplify(Vpp.subs(L2, L2c) / 2)
slope = sp.simplify(sp.diff(Wfun, r).subs(r, 6))
gap_const = sp.simplify(2 * sp.sqrt(slope))   # |gap|/sqrt(delta); sign of V'' selects real vs imaginary
out['isco'] = {
    'vpp_over_2_on_circular_family': str(sp.factor(Wfun)),
    'zero': str(sp.solve(sp.numer(sp.together(Wfun)), r)),
    'slope_at_6': str(slope),
    'gap_over_sqrt_delta': str(gap_const),
    'gap_over_sqrt_delta_float': float(gap_const),
    'equals_sqrt2_over_18': bool(sp.simplify(gap_const - sp.sqrt(2) / 18) == 0),
    'grade': 'EXACT',
}

# ------------------------------------------------------------ ratio of the
ratio = sp.simplify(sp.sqrt(2) / (sp.sqrt(2) / 18))
out['constants'] = {
    'isco_constant': 'sqrt(2)/18',
    'claimed_peel_constant': 'sqrt(2)',
    'ratio': int(ratio),
    'note': 'the two constants differ by a factor 18, not 36',
    'grade': 'EXACT',
}

# ---------------------------------------- velocity-addition composition
Gp = sp.symbols('Gamma', positive=True)
comp = sp.simplify((Gp + Gp) / (1 + Gp**2))
out['velocity_addition'] = {
    'composition_of_two_equal_steps': str(comp),
    'at_wall_Gamma_1_over_sqrt2': str(sp.simplify(comp.subs(Gp, 1 / sp.sqrt(2)))),
    'is_again_a_wall': bool(sp.simplify(comp.subs(Gp, 1 / sp.sqrt(2)) - 1 / sp.sqrt(2)) == 0),
    'conclusion': 'two equal wall steps compose to 2 Gamma/(1+Gamma^2) = 2 sqrt(2)/3, not to the wall; composition never produces a coalescence',
    'grade': 'EXACT (negative)',
}

# --------------------------------------------------------------- verdict
out['verdict'] = {
    'criterion': 'EXACT',
    'isco_instance': 'EXACT, constant sqrt(2)/18 reproduced symbolically',
    'peel_instance': ('NOT ESTABLISHED: the peel scattering matrix is an involution '
                      'and its loop product is parabolic only where it equals the '
                      'identity, so neither yields a nonzero W+1 nilpotent. '
                      'The proposed complex instance needs an explicit W that no '
                      'deposit supplies.'),
    'grade_for_v15': ('do not add the peel to v15 as an instance; add it, if at all, '
                      'as an open comparison with the construction named and the '
                      'certificate attached'),
}
# ------------------------------------------- certify an arbitrary W, if given
def certify_matrix(entries):
    """entries: four strings, row major. Returns the grade of W+1."""
    M2 = sp.Matrix(2, 2, [sp.sympify(e) for e in entries])
    Nn = M2 + sp.eye(2)
    return {
        'W': str(M2),
        'trace': str(sp.simplify(sp.trace(M2))),
        'det': str(sp.simplify(M2.det())),
        'is_minus_identity': bool(sp.simplify(M2 + sp.eye(2)) == sp.zeros(2, 2)),
        'W_plus_1_squared': str(sp.simplify(Nn * Nn)),
        'nilpotent': bool(sp.simplify(Nn * Nn) == sp.zeros(2, 2)),
        'grade': ('EXACT instance of the principle' if sp.simplify(Nn * Nn) == sp.zeros(2, 2)
                  and sp.simplify(M2 + sp.eye(2)) != sp.zeros(2, 2) else
                  'not an instance (see trace, det, W+1)'),
    }

import sys
if len(sys.argv) == 5:
    out['requested_matrix'] = certify_matrix(sys.argv[1:5])
    print(json.dumps(out['requested_matrix'], indent=1))

print(json.dumps(out, indent=1))
json.dump(out, open('peel_certificate.json', 'w'), indent=1)
