"""High-precision, direct-cycle corroboration for the exit-ladder identity.

Run: python3 verify_identity.py
All main quantities are obtained by quadrature, not by elliptic-K/F identities.
The K/F formulas are evaluated separately as additional checks.

Branches:
  On B<z<0, y=+sqrt(-z*(V+W*z)*(V*z+W)).
  On A<z<B, y=+i*q on the B->A half of the vertical cycle and y=-i*q
  on its A->B half, q=+sqrt(z*(V+W*z)*(V*z+W)).
The substitutions z=B+(zend-B)*sin(t)^2 and
z=A+(B-A)*sin(t)^2, followed by exact cancellation of the endpoint factors,
leave bounded integrands. They are changes of integration variable only.
"""
import mpmath as mp

mp.mp.dps = 80
PI = mp.pi


def point_data(v, u, w=mp.mpf(1)):
    v, u, w = mp.mpf(v), mp.mpf(u), mp.mpf(w)
    E0 = mp.sqrt((v + w)**2 - u**2)
    Epi = mp.sqrt((w - v)**2 - u**2)
    V = (E0 - Epi)/2
    W = (E0 + Epi)/2
    assert 0 < V < W and 0 < v < w and Epi > 0
    return dict(v=v, u=u, w=w, V=V, W=W, A=-W/V, B=-V/W,
                z0=-v/w, ell=mp.log(W/V), m=(V/W)**2,
                s=u*w/(w**2-V**2))


def direct_quantities(d):
    v, u, w, V, W = (d[x] for x in ('v', 'u', 'w', 'V', 'W'))
    A, B, z0, ell = (d[x] for x in ('A', 'B', 'z0', 'ell'))

    # Direct quadrature on B -> zend on the positive-y real sheet.
    def real_segment(zend):
        D = zend-B
        def integrand(t):
            sn, cs = mp.sin(t), mp.cos(t)
            # Use the second expression near zend to avoid cancellation.
            z = B+D*sn**2 if sn**2 < mp.mpf('0.5') else zend-D*cs**2
            # y^2=-VW*z*(z-A)*D*sn^2. Cancel D*sn^2
            # analytically, including at the branch point B.
            return 2*mp.sqrt(D)*cs/mp.sqrt(-V*W*z*(z-A))
        return mp.quad(integrand, [0, PI/4, PI/2])

    Ab = real_segment(z0)
    Phi_oval = 2*real_segment(mp.mpf(0))  # two equally oriented sheet halves

    # Independent smooth parametrisation of the real cycle z=exp(i*k).
    def E(k):
        return mp.sqrt(V**2+W**2+2*V*W*mp.cos(k))

    Phi = mp.quad(lambda k: 1/E(k), [-PI, 0, PI])

    # dJ/dk=u*w*z/(2*E*f), integrated directly on -pi<=k<=pi.
    def dJdk(k):
        z = mp.exp(1j*k)
        return u*w*z/(2*E(k)*(v+w*z))

    alpha_complex = mp.quad(dJdk, [-PI, 0, PI])

    # A separately evaluated real form of exactly the same real-cycle integral.
    def alpha_real_integrand(k):
        D = v**2+w**2+2*v*w*mp.cos(k)
        return u*w*(w+v*mp.cos(k))/(E(k)*D)

    alpha_real = mp.quad(alpha_real_integrand, [0, PI/2, PI])

    # Two oriented halves of the vertical period cycle. With
    # z=-exp(-tv), exp(-tv)*dtv=dz. Each half therefore contributes
    # i*S0=i*int_A^B dz/q to int(omega), and i*u*S1/2 to int(dJ).
    Dz = B-A

    def vertical_pieces(t, which):
        sn = mp.sin(t)
        z = A+Dz*sn**2
        factor = z/(z-z0) if which else mp.mpf(1)
        # q^2=-VW*z*Dz^2*sin(t)^2*cos(t)^2, hence after
        # analytic cancellation dz/q=2/sqrt(-VW*z).
        return factor*2/mp.sqrt(-V*W*z)

    S0 = mp.quad(lambda t: vertical_pieces(t, 0), [0, PI/4, PI/2])
    S1 = mp.quad(lambda t: vertical_pieces(t, 1), [0, PI/4, PI/2])
    Psi = 2*S0
    b = u*S1

    # Classical K/F evaluations are independent checks, not inputs above.
    K = mp.ellipk(d['m'])
    Kp = mp.ellipk(1-d['m'])
    F = mp.ellipf(mp.asin(d['s']), d['m'])
    theta_KF = PI*F/K

    return dict(Phi=Phi, Phi_oval=Phi_oval, Psi=Psi,
                alpha=alpha_complex, alpha_real=alpha_real,
                alpha_imag=mp.im(alpha_complex), b=b, Ab=Ab,
                K=K, Kp=Kp, theta_KF=theta_KF)


def report(v, u):
    d = point_data(v, u)
    q = direct_quantities(d)
    Phi, Psi, Ab = q['Phi'], q['Psi'], q['Ab']
    alpha, b = q['alpha'].real, q['b']
    theta_period = PI+alpha*Psi/Phi-b
    theta_Abel = 2*PI*Ab/Phi
    residual_1 = theta_period-theta_Abel
    residual_2 = Phi*b-Psi*alpha-(PI*Phi-2*PI*Ab)
    residual_KF = theta_period-q['theta_KF']
    exit_margin = (d['w']**2-d['v']**2)**2-2*d['u']**2*(d['w']**2+d['v']**2)

    print('\n'+'='*100)
    print(f"v={mp.nstr(d['v'],5)} u={mp.nstr(d['u'],5)} w=1  "
          f"exit margin={mp.nstr(exit_margin,8)} ({'before' if exit_margin>0 else 'past'})")
    print('  k            =', mp.nstr(mp.sqrt(d['m']), 42))
    print('  s            =', mp.nstr(d['s'], 42))
    for name in ('Phi', 'Psi', 'b', 'Ab'):
        print(f'  {name:12s} =', mp.nstr(q[name], 42))
    print('  alpha       =', mp.nstr(alpha, 42))
    print('  theta(period)=', mp.nstr(theta_period, 42))
    print('  theta(Abel) =', mp.nstr(theta_Abel, 42))
    print('  theta(K,F)  =', mp.nstr(q['theta_KF'], 42))
    print('  form 1 residual                 =', mp.nstr(residual_1, 5))
    print('  form 2 residual                 =', mp.nstr(residual_2, 5))
    print('  period theta - K/F theta        =', mp.nstr(residual_KF, 5))
    print('  Phi(k cycle) - Phi(real oval)   =', mp.nstr(Phi-q['Phi_oval'], 5))
    print('  Phi - 4K/W                      =', mp.nstr(Phi-4*q['K']/d['W'], 5))
    print('  Psi - 4Kprime/W                 =', mp.nstr(Psi-4*q['Kp']/d['W'], 5))
    print('  alpha(complex) - alpha(real)    =', mp.nstr(alpha-q['alpha_real'], 5))
    print('  Im alpha(complex quadrature)    =', mp.nstr(q['alpha_imag'], 5))
    print('  Ab - 2F/W                       =', mp.nstr(Ab-2*q['K']*q['theta_KF']/(PI*d['W']), 5))
    return dict(d=d, q=q, residuals=(residual_1, residual_2, residual_KF),
                exit_margin=exit_margin, theta_period=theta_period)


if __name__ == '__main__':
    # Three points on each side of the exit line, all in the gapped domain.
    points = [(mp.mpf('0.50'), mp.mpf('0.40')),
              (mp.mpf('0.30'), mp.mpf('0.50')),
              (mp.mpf('0.60'), mp.mpf('0.30')),
              (mp.mpf('0.20'), mp.mpf('0.70')),
              (mp.mpf('0.10'), mp.mpf('0.80')),
              (mp.mpf('0.45'), mp.mpf('0.52'))]
    print('mpmath dps =', mp.mp.dps)
    results = [report(v, u) for v, u in points]
    worst = mp.mpf(0)
    for r in results:
        for e in r['residuals']:
            worst = max(worst, abs(e))
    print('\n'+'='*100)
    print('Largest absolute residual among both identity forms and K/F comparison:',
          mp.nstr(worst, 6))
    assert len(results) >= 4
    assert sum(r['exit_margin'] > 0 for r in results) >= 1
    assert sum(r['exit_margin'] < 0 for r in results) >= 1
    assert worst < mp.mpf('1e-60'), 'identity failed the 60-digit acceptance check'
    print('PASS: >=4 gapped points, both exit-line sides, all residuals < 1e-60.')
