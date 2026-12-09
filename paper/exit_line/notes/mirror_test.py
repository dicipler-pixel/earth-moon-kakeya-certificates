#!/usr/bin/env python3
"""The mirror test: does the peel archive contain, for each of its eight outside-wall
steps, a partner step with Gamma*Gamma' = 1/2 ?

Algebra (exact, sympy):
  Gamma(z) = (z-1)/(z+1),  z = e^eta = ratio of successive removal energies.
  Gamma(mirror z) = 1/(2 Gamma(z))  <=>  z' = (3z-1)/(z-3), an involution whose fixed
  points are z = 3 -+ 2*sqrt(2) = the wall.
  In the paper's own dictionary (VOTKP 25.1): below the wall K = 1/(1-2 Gamma^2) and
  cos^2(a/2) = 2 Gamma^2; above it K = 2 Gamma^2/(2 Gamma^2-1) and cos^2(a/2) = 1/(2 Gamma^2).
  The mirror swaps the two branches at fixed K and fixed a.

Archive: the deposited peel table v1.1 (Zenodo 24432624), whose HTML carries the JSON
with every element's removal thresholds, every step ratio and its side of the wall.
Only Z <= 85 is scored there; that restriction travels with every count below.

Usage: python3 mirror_test.py [path-to-peel-html]
"""
import json, math, os, sys
import sympy as sp

WALL = 3 + 2*math.sqrt(2)

def Gamma(z):
    return (z-1)/(z+1)

def mirror(z):
    return (3*z-1)/(z-3)

def K_of(g2):
    """Petermann factor as the paper defines it, on whichever side of the wall g2 lies."""
    return 1/(1-2*g2) if g2 < 0.5 else 2*g2/(2*g2-1)

def algebra():
    z = sp.symbols('z', positive=True)
    m = (3*z-1)/(z-3)
    G = (z-1)/(z+1)
    out = []
    out.append(('mirror is an involution', sp.simplify((3*m-1)/(m-3) - z) == 0))
    out.append(('Gamma(z)*Gamma(mirror z) == 1/2 identically', sp.simplify(G*((m-1)/(m+1)) - sp.Rational(1, 2)) == 0))
    out.append(('fixed points of the mirror == the wall', sp.solve(sp.Eq(m, z), z) == [3 - 2*sp.sqrt(2), 3 + 2*sp.sqrt(2)]))
    x = sp.symbols('x', positive=True)
    below, above = 1/(1-2*x), 2*x/(2*x-1)
    out.append(('K above at the mirror == K below at x', sp.simplify(above.subs(x, 1/(4*x)) - below) == 0))
    out.append(('cos^2(a/2) above at the mirror == below at x', sp.simplify(1/(2*(1/(4*x))) - 2*x) == 0))
    out.append(('K == 2 below the wall at Gamma^2', sp.solve(sp.Eq(below, 2), x)))
    out.append(('K == 2 above the wall at Gamma^2', sp.solve(sp.Eq(above, 2), x)))
    return out

def load(path):
    if path.endswith('.json'):
        d = json.load(open(path))
        return d if 'elements' in d else {'elements': d, 'wall': 3 + 2*math.sqrt(2)}
    t = open(path, encoding='utf-8', errors='replace').read()
    key = 'setTimeout(()=>{const d='
    i = t.find(key)
    s = t.index('{', i + len(key))
    depth = 0; instr = False; esc = False
    for j in range(s, len(t)):
        c = t[j]
        if instr:
            if esc: esc = False
            elif c == '\\': esc = True
            elif c == '"': instr = False
            continue
        if c == '"': instr = True
        elif c == '{': depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return json.loads(t[s:j+1])
    raise ValueError('no JSON blob found')

def main(path):
    print('== algebra (sympy, exact)')
    for name, ok in algebra():
        print('   %-46s %s' % (name, ok))

    d = load(path)
    els = {e['sym']: e for e in d['elements']}
    steps = [(e['sym'], s) for e in d['elements'] for s in e['steps']]
    print('\n== archive (peel table v1.1, Zenodo 24432624; Z <= 85 only)')
    print('   wall in the data: %r, 3+2sqrt2 = %.10f' % (d['wall'], WALL))
    print('   elements: %d   steps: %d   outside the wall: %d'
          % (len(d['elements']), len(steps), sum(1 for _, s in steps if s['out'])))
    inwin = [s['z'] for _, s in steps if 3 < s['z'] < WALL]
    print('   steps with 3 < z < wall (the only possible partner ratios): %d (%.1f%% of the archive)'
          % (len(inwin), 100.0*len(inwin)/len(steps)))

    eight = [(sym, s) for sym, s in steps if s['out']]
    print('\n== the eight outside-wall steps, and their required partners')
    hdr = '   %-3s %10s %9s %8s %8s | %9s %9s | %-22s %8s'
    print(hdr % ('el', 'z', 'Gamma', 'Gamma^2', 'K', "z*", "Gamma*", 'nearest same-element step', 'miss'))
    rows = []
    for sym, s in eight:
        z = s['z']; g = Gamma(z); zp = mirror(z)
        others = [t for t in els[sym]['steps'] if not t['out']]
        best = min(others, key=lambda t: abs(math.log(t['z']/zp)))
        rel = best['z']/zp - 1
        rows.append((sym, z, g, zp, best, rel))
        print(hdr % (sym, '%.6f' % z, '%.5f' % g, '%.7f' % s['g2'], '%.3f' % K_of(s['g2']),
                     '%.5f' % zp, '%.5f' % (1/(2*g)), 'k=%d z=%.5f' % (best['k'], best['z']), '%+.1f%%' % (100*rel)))

    print('\n   required partnar K (identical on both sides by the theorem):')
    for sym, z, g, zp, best, rel in rows:
        g2 = g*g; g2p = 1/(4*g2)
        assert abs(K_of(g2) - K_of(g2p)) < 1e-12
    print('   all eight: |K(mirror) - K(step)| < 1e-12, checked above')

    print('\n== the two other readings of "partner"')
    for sym, z, g, zp, best, rel in rows:
        an = els[sym]['anion']
        print('   %-3s anion rung z0 = %-9s  Gamma_anion*Gamma_opening = %s'
              % (sym, ('%.5f' % an['z0']) if an else 'none',
                 ('%.6f' % (Gamma(an['z0'])*g)) if an else '-'))
    print('   closest pair of *any* two steps in one element (not fixed on the opening):')
    for e in d['elements']:
        st = e['steps']
        for i in range(len(st)):
            for j in range(i+1, len(st)):
                pr = Gamma(st[i]['z'])*Gamma(st[j]['z'])
                if abs(pr - 0.5) < 0.02:
                    print('      %-3s k=%d z=%.5f  k=%d z=%.5f  product=%.6f'
                          % (e['sym'], st[i]['k'], st[i]['z'], st[j]['k'], st[j]['z'], pr))
    print('   along a strand (same noble-gas core, next element):')
    from collections import defaultdict
    strand = defaultdict(list)
    for e in els.values():
        for c in e['cores']:
            strand[c['core']].append((e['Z'], e['sym'], c['z']))
    for core in ('helium', 'neon', 'argon', 'krypton', 'xenon'):
        seq = sorted(strand[core])
        for a, b in zip(seq, seq[1:]):
            if Gamma(a[2])**2 > 0.5:
                print('      %-7s %-3s %.5f -> %-3s %.5f   product of Gammas = %.4f  (want 0.5)'
                      % (core, a[1], a[2], b[1], b[2], Gamma(a[2])*Gamma(b[2])))

    print('\n== verdict')
    worst = min(abs(r[5]) for r in rows)
    print('   no outside-wall step has a partner step in its own element.')
    print('   the closest miss is %.1f%%, the widest %.1f%%; the archived ratios carry ~1e-6.'
          % (100*worst, 100*max(abs(r[5]) for r in rows)))

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    shipped = os.path.join(here, 'peel_v1_1.json')
    main(sys.argv[1] if len(sys.argv) > 1 else
         (shipped if os.path.exists(shipped) else
          'paper/zenodo/24432624/Periodic_Table_of_Elemental_Peels_v1_1_Jeromie_Beasley (1).html'))
