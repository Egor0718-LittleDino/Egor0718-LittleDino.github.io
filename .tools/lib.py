# -*- coding: utf-8 -*-
"""Inline-SVG helpers for the biochem site, following the diagram-design skill:
4px structural grid, orthogonal elbows only, masked arrow labels with a 6-10px gap,
<=9 nodes / <=12 arrows / <=2 accent / <=2 callouts per diagram, accessible contract.
Colours are site CSS variables so every figure follows the page's light/dark theme."""
from html import escape as esc

INK='var(--ink)'; MUT='var(--muted)'; LINE='var(--line)'; PAPER='var(--surface)'
PAPER2='var(--bg)'; ACC='var(--accent)'; ACCS='var(--accent-soft)'
GOOD='var(--good)'; GOODS='var(--good-soft)'; BAD='var(--bad)'; BADS='var(--bad-soft)'
MONO='var(--font-mono)'

# width budget: wide/full-width char = 1em, latin = .60em sans / .62em mono
def w_em(s, mono=False):
    k = 0.62 if mono else 0.60
    t = 0.0
    for ch in s:
        o = ord(ch)
        wide = (0x1100<=o<=0x115F or 0x2E80<=o<=0xA4CF or 0xAC00<=o<=0xD7A3
                or 0xF900<=o<=0xFAFF or 0xFE30<=o<=0xFE4F or 0xFF00<=o<=0xFF60
                or 0xFFE0<=o<=0xFFE6 or 0x3000<=o<=0x303E)
        t += 1.0 if wide else (0.0 if 0x0300<=o<=0x036F else k)
    return t
def textw(s, size, mono=False): return w_em(s, mono)*size

def head(slug, title, desc, w, h):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-labelledby="{slug}-title {slug}-desc" '
            f'style="min-width:{w-40}px">'
            f'<title id="{slug}-title">{esc(title)}</title>'
            f'<desc id="{slug}-desc">{esc(desc)}</desc>'
            f'<defs>'
            f'<marker id="{slug}-a" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">'
            f'<polygon points="0 0, 8 3, 0 6" fill="{MUT}"/></marker>'
            f'<marker id="{slug}-ac" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">'
            f'<polygon points="0 0, 8 3, 0 6" fill="{ACC}"/></marker>'
            f'<marker id="{slug}-g" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">'
            f'<polygon points="0 0, 8 3, 0 6" fill="{GOOD}"/></marker>'
            f'<marker id="{slug}-b" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">'
            f'<polygon points="0 0, 8 3, 0 6" fill="{BAD}"/></marker>'
            f'</defs>')
TAIL='</svg>'

def box(x,y,w,h,name,sub=None,tag=None,fill=PAPER,stroke=LINE,sw=1.1,
        nsize=12.5,ssize=10,tcol=None,lines=None,r=6):
    """Node box: opaque mask rect, then the styled box, then tag/name/sublabel."""
    tcol = tcol or stroke
    o=[f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{PAPER}"/>',
       f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>']
    cx=x+w/2
    top=y+16
    if tag:
        tw=textw(tag,7.5,True)+10
        o.append(f'<rect x="{x+8}" y="{y+7}" width="{tw:.0f}" height="13" rx="2" fill="none" stroke="{tcol}" stroke-opacity=".45" stroke-width=".8"/>')
        o.append(f'<text x="{x+8+tw/2:.0f}" y="{y+16.5}" fill="{tcol}" font-size="7.5" font-family="{MONO}" text-anchor="middle" letter-spacing=".08em">{esc(tag)}</text>')
        top=y+36
    body=lines or ([] if sub is None else ([sub] if isinstance(sub,str) else list(sub)))
    nh=nsize+2; bh=len(body)*(ssize+3.5)
    cy=top + (y+h-top-(nh+bh))/2 + nsize
    o.append(f'<text x="{cx:.0f}" y="{cy:.1f}" fill="{INK}" font-size="{nsize}" font-weight="600" text-anchor="middle">{name}</text>')
    yy=cy+ssize+5
    for ln in body:
        o.append(f'<text x="{cx:.0f}" y="{yy:.1f}" fill="{MUT}" font-size="{ssize}" text-anchor="middle">{ln}</text>')
        yy+=ssize+3.5
    return ''.join(o)

def hline(x1,x2,y,col=MUT,mk=None,dash=None,sw=1.4):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    m=f' marker-end="url(#{mk})"' if mk else ''
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{col}" stroke-width="{sw}"{d}{m}/>'
def vline(x,y1,y2,col=MUT,mk=None,dash=None,sw=1.4):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    m=f' marker-end="url(#{mk})"' if mk else ''
    return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{col}" stroke-width="{sw}"{d}{m}/>'

def elbow(x1,y1,x2,y2,col=MUT,mk=None,dash=None,r=8,sw=1.4,vfirst=False):
    """Rounded right-angle connector. vfirst: go vertical then horizontal."""
    d=f' stroke-dasharray="{dash}"' if dash else ''
    m=f' marker-end="url(#{mk})"' if mk else ''
    sx=1 if x2>x1 else -1; sy=1 if y2>y1 else -1
    r=min(r,abs(x2-x1),abs(y2-y1)) or 0
    if vfirst:
        p=f'M {x1} {y1} V {y2-sy*r} Q {x1} {y2} {x1+sx*r} {y2} H {x2}'
    else:
        p=f'M {x1} {y1} H {x2-sx*r} Q {x2} {y1} {x2} {y1+sy*r} V {y2}'
    return f'<path d="{p}" fill="none" stroke="{col}" stroke-width="{sw}"{d}{m}/>'

def zdown(x1,y1,x2,ymid,y2,col=MUT,mk=None,dash=None,r=8,sw=1.4):
    """Down -> across -> down. All bends are quarter arcs; no diagonals."""
    d=f' stroke-dasharray="{dash}"' if dash else ''
    m=f' marker-end="url(#{mk})"' if mk else ''
    if abs(x2-x1)<1:
        return f'<line x1="{x1}" y1="{y1}" x2="{x1}" y2="{y2}" stroke="{col}" stroke-width="{sw}"{d}{m}/>'
    sx=1 if x2>x1 else -1
    s1=1 if ymid>y1 else -1          # first leg direction
    s2=1 if y2>ymid else -1          # last leg direction
    rr=min(r,abs(x2-x1)/2,abs(ymid-y1),abs(y2-ymid))
    p=(f'M {x1} {y1} V {ymid-s1*rr:.1f} Q {x1} {ymid} {x1+sx*rr:.1f} {ymid} '
       f'H {x2-sx*rr:.1f} Q {x2} {ymid} {x2} {ymid+s2*rr:.1f} V {y2}')
    return f'<path d="{p}" fill="none" stroke="{col}" stroke-width="{sw}"{d}{m}/>'

def alabel(cx,y,txt,col=MUT,size=8.5,above=True,gap=7):
    """Arrow label: all-caps-ish short tag on an opaque mask, 7px clear of the stroke."""
    w=textw(txt,size,True)+10; h=size+5
    my = y-gap-h if above else y+gap
    return (f'<rect x="{cx-w/2:.1f}" y="{my:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" fill="{PAPER}"/>'
            f'<text x="{cx:.0f}" y="{my+h-4:.1f}" fill="{col}" font-size="{size}" font-family="{MONO}" '
            f'text-anchor="middle" letter-spacing=".05em">{esc(txt)}</text>')
def slabel(x,y,txt,col=MUT,size=8.5,anchor='start'):
    w=textw(txt,size,True)+10; h=size+5
    mx = x if anchor=='start' else (x-w if anchor=='end' else x-w/2)
    return (f'<rect x="{mx:.1f}" y="{y-h+3:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" fill="{PAPER}"/>'
            f'<text x="{x}" y="{y-1}" fill="{col}" font-size="{size}" font-family="{MONO}" '
            f'text-anchor="{anchor}" letter-spacing=".05em">{esc(txt)}</text>')

def eyebrow(x,y,txt,col=MUT,size=8.5,anchor='start'):
    return (f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" font-family="{MONO}" '
            f'text-anchor="{anchor}" letter-spacing=".14em">{esc(txt)}</text>')
def label(x,y,txt,col=INK,size=11,anchor='start',weight=None,italic=False,mono=False):
    a=f' font-weight="{weight}"' if weight else ''
    i=' font-style="italic"' if italic else ''
    f=f' font-family="{MONO}"' if mono else ''
    return f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" text-anchor="{anchor}"{a}{i}{f}>{txt}</text>'

def callout(x,y,txt,w=None,col=ACC,size=10.5,anchor='start'):
    """Editorial callout: no box, a 2px rule on the leading edge."""
    o=[]
    lines=txt if isinstance(txt,(list,tuple)) else [txt]
    h=len(lines)*(size+4)
    o.append(f'<rect x="{x-8}" y="{y-size}" width="2" height="{h:.0f}" fill="{col}"/>')
    yy=y
    for ln in lines:
        o.append(f'<text x="{x}" y="{yy:.0f}" fill="{col}" font-size="{size}">{ln}</text>'); yy+=size+4
    return ''.join(o)

def legend(x,y,w,items,size=8.5):
    o=[f'<line x1="{x}" y1="{y-10}" x2="{x+w}" y2="{y-10}" stroke="{INK}" stroke-opacity=".12" stroke-width=".8"/>',
       eyebrow(x,y+6,'圖例')]
    cx=x+46
    for col,txt in items:
        o.append(f'<rect x="{cx}" y="{y-1}" width="12" height="9" rx="2" fill="{col}" stroke="{INK}" stroke-opacity=".18" stroke-width=".7"/>')
        o.append(f'<text x="{cx+17}" y="{y+6}" fill="{MUT}" font-size="{size}" font-family="{MONO}">{esc(txt)}</text>')
        cx += 17+textw(txt,size,True)+28
    return ''.join(o)

def matrix(x,y,cols,rows,cw,rh,lw,focal=None,hdr_h=26):
    """Comparison matrix: row labels in a left gutter, column headers on top.
    rows = [(label, [cell,...]), ...]; cell = str | (str, fill) | (str, fill, bold)
    focal = (row_i, col_i) -> the single accent cell."""
    o=[]
    for j,c in enumerate(cols):
        cx=x+lw+j*cw+cw/2
        o.append(f'<text x="{cx:.0f}" y="{y+hdr_h-9}" fill="{INK}" font-size="11" font-weight="600" text-anchor="middle">{c}</text>')
    o.append(f'<line x1="{x}" y1="{y+hdr_h}" x2="{x+lw+len(cols)*cw}" y2="{y+hdr_h}" stroke="{LINE}" stroke-width="1.1"/>')
    for i,(rl,cells) in enumerate(rows):
        ry=y+hdr_h+i*rh
        o.append(f'<text x="{x+lw-12}" y="{ry+rh/2+4:.0f}" fill="{INK}" font-size="11" font-weight="600" text-anchor="end">{rl}</text>')
        for j,cell in enumerate(cells):
            txt,fill,bold=(list(cell)+[None,None])[:3] if isinstance(cell,(list,tuple)) else (cell,None,None)
            cxs=x+lw+j*cw
            isf = focal==(i,j)
            f = ACCS if isf else (fill or 'none')
            o.append(f'<rect x="{cxs+2}" y="{ry+3}" width="{cw-4}" height="{rh-6}" rx="4" fill="{f}"'
                     + (f' stroke="{ACC}" stroke-width="1.2"' if isf else '')+'/>')
            parts = txt if isinstance(txt,(list,tuple)) else [txt]
            ty = ry+rh/2+4-(len(parts)-1)*6.5
            for p in parts:
                col = ACC if isf else INK
                o.append(f'<text x="{cxs+cw/2:.0f}" y="{ty:.0f}" fill="{col}" font-size="10.5"'
                         + (' font-weight="600"' if (bold or isf) else '')
                         + f' text-anchor="middle">{p}</text>'); ty+=13
        if i:
            o.append(f'<line x1="{x+lw-4}" y1="{ry}" x2="{x+lw+len(cols)*cw}" y2="{ry}" stroke="{INK}" stroke-opacity=".10" stroke-width=".8"/>')
    return ''.join(o)

def figure(slug, cap, note, svg, wide=False):
    sw = '<span class="sw">← 左右滑動看完整圖 →</span>' if wide else ''
    return (f'<figure class="dg{" wide" if wide else ""}" id="fig-{slug}">'
            f'<figcaption class="dgc"><b>{cap}</b>'
            + (f'<i>{note}</i>' if note else '') + sw + '</figcaption>'
            f'<div class="dgw">{svg}</div></figure>')
