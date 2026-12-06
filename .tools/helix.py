# -*- coding: utf-8 -*-
"""Vertical double-helix schematic. Handedness is drawn, not asserted:
the front strand is continuous and the back one breaks at each crossing,
so a right-handed and a left-handed helix really look different in 2-D."""
import math, sys; sys.path.insert(0,'/home/claude/dgm')
from lib import INK, MUT, LINE, ACC, PAPER

def helix(cx, y0, h, amp, pitch, right=True, rungs=True, col=None, acc=False,
          zig=False, sw=2.0):
    """pitch = px per full turn. right=False -> left-handed."""
    col = col or (ACC if acc else MUT)
    s = 1.0 if right else -1.0
    N = max(60, int(h))
    def tri(u):                      # triangle wave in [-1,1], period 1
        u = u - math.floor(u)
        return 4*abs(u-0.5) - 1
    def pt(t, phase):
        th = s*2*math.pi*(t/pitch) + phase
        x = cx + amp*math.sin(th)
        if zig:                      # Z-DNA: the backbone zigzags once per dinucleotide
            x += amp*0.30*tri(t/(pitch/6) + phase/(2*math.pi))
        return (x, y0 + t, math.cos(th))   # x, y, depth
    out = []
    # back strand pieces first, then rungs, then front pieces -> real occlusion
    for phase, name in ((0.0,'A'), (math.pi,'B')):
        for front in (False, True):
            seg = []
            for i in range(N+1):
                t = h*i/N
                x, y, z = pt(t, phase)
                infront = (z > 0)
                if infront == front:
                    seg.append((x, y))
                else:
                    if len(seg) > 1: out.append((front, seg))
                    seg = []
            if len(seg) > 1: out.append((front, seg))
    o = []
    def path(seg, opa, width):
        d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in seg)
        return f'<path d="{d}" fill="none" stroke="{col}" stroke-opacity="{opa}" stroke-width="{width}" stroke-linecap="round"/>'
    for front, seg in out:
        if not front: o.append(path(seg, .38, sw*0.85))
    if rungs:
        k = 9
        for i in range(k):
            t = h*(i+0.5)/k
            x1, y1, z1 = pt(t, 0.0); x2, y2, _ = pt(t, math.pi)
            if abs(x1-x2) < amp*0.5: continue
            o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                     f'stroke="{INK}" stroke-opacity=".22" stroke-width="1.2"/>')
    for front, seg in out:
        if front: o.append(path(seg, 1, sw))
    return ''.join(o)

def hand_arrow(cx, cy, r, right=True, col=None):
    """A circular arrow showing the turning sense, seen from above."""
    col = col or MUT
    a0, a1 = (-150, 60) if right else (150, -60)
    def P(a):
        t = math.radians(a); return (cx + r*math.cos(t), cy + r*math.sin(t)*0.52)
    x0, y0 = P(a0); x1, y1 = P(a1)
    sweep = 1 if right else 0
    tip = math.radians(a1); dx = -math.sin(tip)*(1 if right else -1); dy = math.cos(tip)*0.52*(1 if right else -1)
    n = math.hypot(dx, dy); dx, dy = dx/n*7, dy/n*7
    px, py = -dy*0.55, dx*0.55
    return (f'<path d="M {x0:.1f} {y0:.1f} A {r} {r*0.52} 0 1 {sweep} {x1:.1f} {y1:.1f}" '
            f'fill="none" stroke="{col}" stroke-width="1.6"/>'
            f'<polygon points="{x1+dx:.1f} {y1+dy:.1f} {x1-px:.1f} {y1-py:.1f} {x1+px:.1f} {y1+py:.1f}" fill="{col}"/>')
