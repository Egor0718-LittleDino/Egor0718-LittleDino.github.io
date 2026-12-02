# -*- coding: utf-8 -*-
"""Annotated teaching figures for outline cards.
Principle (user's standing rule): the figure teaches the card. Every key term in the
card text is written on the figure and tied by a leader line to the part it names.
Figure sits on the right of the card. viewBox 240x150; site CSS vars only; no ids."""
import math
from lib import w_em
A='var(--accent)'; M='var(--muted)'; G='var(--good)'; B='var(--bad)'
L='var(--line)'; I='var(--ink)'; AS='var(--accent-soft)'; GS='var(--good-soft)'
BS='var(--bad-soft)'; P='var(--surface)'
HALO='paint-order:stroke;stroke:var(--surface);stroke-width:3.2px;stroke-linejoin:round'
FIGS={}

def fig(key, title):
    def deco(fn):
        FIGS[key]=(title, fn); return fn
    return deco

def render(key):
    title, fn = FIGS[key]
    return (f'<svg class="cf" viewBox="0 0 240 150" role="img" aria-label="{title}" '
            f'preserveAspectRatio="xMidYMid meet">{fn()}</svg>')

def t(x, y, s, col=I, size=10.5, anchor='start', w=None, mono=False):
    f=' font-family="var(--font-mono)"' if mono else ''
    wt=f' font-weight="{w}"' if w else ''
    return (f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" text-anchor="{anchor}"'
            f'{wt}{f} style="{HALO}">{s}</text>')

def tag(px, py, lx, ly, s, col=A, anchor='start', size=10.5, w='600', sub=None):
    """Leader line from a part (px,py) to a label at (lx,ly). Dot marks the part."""
    # leader ends on the nearest edge of the label's box, never inside the text
    tw = w_em(s)*size
    x0 = lx if anchor=='start' else (lx-tw if anchor=='end' else lx-tw/2)
    x1 = x0+tw
    top, bot = ly-size, ly+2
    if sub:
        sw = w_em(sub)*(size-1.5)
        sx0 = lx if anchor=='start' else (lx-sw if anchor=='end' else lx-sw/2)
        x0, x1, bot = min(x0,sx0), max(x1,sx0+sw), ly+14
    ex = min(max(px, x0-3), x1+3)
    ey = min(max(py, top-2), bot+2)
    if x0-3 < px < x1+3 and top-2 < py < bot+2:     # point under the label: drop to its top
        ey = top-2
    o=(f'<line x1="{px}" y1="{py}" x2="{ex}" y2="{ey}" stroke="{col}" stroke-width="1" stroke-opacity=".75"/>'
       f'<circle cx="{px}" cy="{py}" r="2.2" fill="{col}"/>')
    o+=t(lx, ly, s, col, size, anchor, w)
    if sub: o+=t(lx, ly+12, sub, M, size-1.5, anchor)
    return o

def ds(x1, x2, y, col=M, gap=5, w=2.2, op2=.55):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<line x1="{x1}" y1="{y+gap}" x2="{x2}" y2="{y+gap}" stroke="{col}" stroke-width="{w}" stroke-opacity="{op2}" stroke-linecap="round"/>')

def arrow(x1, y1, x2, y2, col=M, w=1.4):
    a=math.atan2(y2-y1, x2-x1); h=6
    p1=(x2-h*math.cos(a-0.45), y2-h*math.sin(a-0.45)); p2=(x2-h*math.cos(a+0.45), y2-h*math.sin(a+0.45))
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2-3*math.cos(a):.1f}" y2="{y2-3*math.sin(a):.1f}" stroke="{col}" stroke-width="{w}"/>'
            f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/>')

def ring(cx, cy, r, col=M, w=2.2, inner=True):
    o=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}"/>'
    if inner: o+=f'<circle cx="{cx}" cy="{cy}" r="{r-4}" fill="none" stroke="{col}" stroke-width="{w*.7}" stroke-opacity=".5"/>'
    return o

def bead(cx, cy, r=11, fill=AS, col=A):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{col}" stroke-width="1.6"/>'
            f'<path d="M {cx-r-3} {cy+2} Q {cx} {cy-r*1.9} {cx+r+3} {cy+2}" fill="none" stroke="{M}" stroke-width="1.8"/>')

def cross(x, y, s=5, col=B):
    return (f'<line x1="{x-s}" y1="{y-s}" x2="{x+s}" y2="{y+s}" stroke="{col}" stroke-width="1.8"/>'
            f'<line x1="{x-s}" y1="{y+s}" x2="{x+s}" y2="{y-s}" stroke="{col}" stroke-width="1.8"/>')

def chromatid_x(cx, cy, h=46, col=M, w=9):
    """An X-shaped mitotic chromosome centred on (cx,cy)."""
    return (f'<path d="M {cx-14} {cy-h} Q {cx} {cy} {cx-14} {cy+h}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M {cx+14} {cy-h} Q {cx} {cy} {cx+14} {cy+h}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
