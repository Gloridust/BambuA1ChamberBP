# Checks that no two screws meet inside the wood. Run: python3 drawings/screw_clash_check.py (needs numpy)
# Screw clash check for the plain-strip enclosure.
# Coordinates (mm): X 0..640 left->right, Z 0..700 front->back (Z=0 frame front face), Y 0..680 up from base top.
import itertools, math, sys

W, D, H, S = 640, 700, 680, 30   # S = 30 side of strip; rails are 40 tall
def seg_dist(p1, q1, p2, q2):
    # closest distance between segments p1-q1 and p2-q2
    import numpy as np
    p1, q1, p2, q2 = map(np.array, (p1, q1, p2, q2))
    d1, d2, r = q1 - p1, q2 - p2, p1 - p2
    a, e, f = d1 @ d1, d2 @ d2, d2 @ r
    c, b = d1 @ r, d1 @ d2
    den = a * e - b * b
    s = np.clip((b * f - c * e) / den, 0, 1) if den > 1e-9 else 0.0
    t = (b * s + f) / e
    if t < 0: t, s = 0, np.clip(-c / a, 0, 1)
    elif t > 1: t, s = 1, np.clip((b - c) / a, 0, 1)
    return float(np.linalg.norm(p1 + d1 * s - (p2 + d2 * t)))

def spaced(a, b, mx=175):
    n = max(1, math.ceil((b - a) / mx)); return [a + (b - a) * i / n for i in range(n + 1)]

def build(cfg):
    t, L = cfg['t'], cfg['L']
    p = L - t - 1.2                       # thread length in wood
    e, c = 15, cfg['cov']                 # normal inset, inset on a covered edge
    sc = []                               # (name, start, end)
    def add(n, a, b): sc.append((n, a, b))
    # side panels (P1 700 x 680): u = Z, v = Y ; covered edges: back (Z=700) and top (Y=680)
    for side, x0, dx in (('L', 0, 1), ('R', W, -1)):
        z0, z1 = e, D - c; y0, y1 = e, H - c
        zs, ys = spaced(z0, z1), spaced(y0, y1)
        pts = [(z, y0) for z in zs] + [(z, y1) for z in zs] + [(z0, y) for y in ys[1:-1]] + [(z1, y) for y in ys[1:-1]]
        for z, y in pts:
            if side == 'L' and abs(z - z0) < 1 and abs(y - 340) < 2: continue   # under middle hinge
            add(f'P1{side}', (x0, y, z), (x0 + dx * p, y, z))
    # back panel P2 646 x 680, X from -3: covered edge = top
    xa, xb = -3 + e, W + 3 - e
    ys = spaced(e, H - c); xs = spaced(xa, xb)
    for x, y in [(x, e) for x in xs] + [(x, H - c) for x in xs] + [(xa, y) for y in ys[1:-1]] + [(xb, y) for y in ys[1:-1]]:
        add('P2', (x, y, D), (x, y, D - p))
    # top panel P3 646 x 703, not covered
    zs = spaced(e, 703 - e)
    for x, z in [(x, e) for x in xs] + [(x, 703 - e) for x in xs] + [(xa, z) for z in zs[1:-1]] + [(xb, z) for z in zs[1:-1]]:
        add('P3', (x, H, z), (x, H - p, z))
    # frame: B->C corner screws, from B outer face into C end, length 60
    for (bx, by) in cfg['bc']:
        for X in (bx, W - bx):
            for (Y) in (by, H - by):
                add('BC', (X, Y, 0), (X, Y, 60)); add('BC', (X, Y, D), (X, Y, D - 60))
    # post screws, 4x60, from below / above, footprint X 0..30, Z 0..40 at front-left
    for (px, pz) in cfg['post']:
        for X in (px, W - px):
            for Z in (pz, D - pz):
                add('PO', (X, 0, Z), (X, 60, Z)); add('PO', (X, H, Z), (X, H - 60, Z))
    # base screws 4x40 from below (base 15 thick) on rail centre lines
    for x in cfg['baseX']:
        for Z in (15, D - 15): add('BA', (x, -15, Z), (x, 25, Z))
    for z in cfg['baseZ']:
        for X in (15, W - 15): add('BA', (X, -15, z), (X, 25, z))
    return sc

def clashes(sc, need=6.0):
    out = []
    for (n1, a1, b1), (n2, a2, b2) in itertools.combinations(sc, 2):
        if n1 == n2 and n1.startswith('P'): continue
        # quick reject
        lo = [min(a1[i], b1[i], a2[i], b2[i]) for i in range(3)]
        if any(max(a1[i], b1[i]) + need < min(a2[i], b2[i]) or max(a2[i], b2[i]) + need < min(a1[i], b1[i]) for i in range(3)): continue
        d = seg_dist(a1, b1, a2, b2)
        if d < need: out.append((round(d, 1), n1, a1, n2, a2))
    return out

CUR = dict(t=2, L=25, cov=15, bc=[(15, 12), (15, 28)], post=[(8, 8), (22, 32)],
           baseX=[120, 320, 520], baseZ=[150, 350, 550])
NEW = dict(t=2, L=12, cov=15, bc=[(15, 22), (15, 32)], post=[(8, 22), (22, 8)],
           baseX=[89, 243, 397, 551], baseZ=[98.75, 266.25, 433.75, 601.25])
if __name__ == "__main__":
    for name, cfg in (("old plan (4x25)", CUR), ("new plan (4x12)", NEW), ("new plan, 3 mm sheet", dict(NEW, t=3)), ("new plan, 4 mm sheet + 4x14", dict(NEW, t=4, L=14))):
      cl = clashes(build(cfg)); print(name, "-> screws touching:", len([c for c in cl if c[0] < 4]), " closer than 2 mm gap:", len(cl))
    cl = clashes(build(CUR))
    hard = [c for c in cl if c[0] < 4]
    print('current plan: clashes <4 mm (screws touch):', len(hard), ' <6 mm:', len(cl))
    from collections import Counter
    print(Counter(tuple(sorted((c[1][:2], c[3][:2]))) for c in hard))
