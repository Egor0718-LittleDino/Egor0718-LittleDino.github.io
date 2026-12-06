# -*- coding: utf-8 -*-
"""Small topic illustrations for outline cards. viewBox 0 0 120 64, site CSS vars only,
no ids (dozens share a page), gentle CSS animations that stop under reduced-motion."""
import math
A='var(--accent)'; M='var(--muted)'; G='var(--good)'; B='var(--bad)'
L='var(--line)'; I='var(--ink)'; AS='var(--accent-soft)'; GS='var(--good-soft)'; BS='var(--bad-soft)'

def svg(body, cls=''):
    return (f'<svg class="gl {cls}" viewBox="0 0 120 64" aria-hidden="true" '
            f'preserveAspectRatio="xMidYMid meet">{body}</svg>')

def sine(y0, amp, ph, x0, x1, period=40, step=2):
    pts=[]
    x=x0
    while x<=x1:
        pts.append(f'{x:.1f} {y0+amp*math.sin(2*math.pi*x/period+ph):.1f}')
        x+=step
    return 'M '+' L '.join(pts)

def strandline(y=40, x0=10, x1=110, ticks=7, col=M, tcol=None, up=True, hot=None):
    o=[f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{col}" stroke-width="2.4" stroke-linecap="round"/>']
    for k in range(ticks):
        x=x0+8+k*(x1-x0-16)/(ticks-1)
        c = B if hot==k else (tcol or M)
        cls=' class="a-blink"' if hot==k else ''
        o.append(f'<line{cls} x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y-12 if up else y+12}" '
                 f'stroke="{c}" stroke-width="{2.6 if hot==k else 1.6}" stroke-linecap="round"/>')
    return ''.join(o)

# ---------------------------------------------------------------- glyphs
def helix():
    rungs=''.join(f'<line x1="{x}" y1="{32+13*math.sin(2*math.pi*x/40):.1f}" x2="{x}" '
                  f'y2="{32+13*math.sin(2*math.pi*x/40+math.pi):.1f}" stroke="{I}" stroke-opacity=".22" stroke-width="1.4"/>'
                  for x in range(-10,250,7))
    return svg(f'<g class="a-scroll">{rungs}'
               f'<path d="{sine(32,13,0,-10,250)}" fill="none" stroke="{A}" stroke-width="2.4"/>'
               f'<path d="{sine(32,13,math.pi,-10,250)}" fill="none" stroke="{M}" stroke-width="2.2" stroke-opacity=".75"/></g>')

def nucleotide():
    pent=' '.join(f'{60+15*math.cos(math.radians(a)):.1f},{34+15*math.sin(math.radians(a)):.1f}' for a in range(-90,270,72))
    hexa=' '.join(f'{98+13*math.cos(math.radians(a)):.1f},{22+13*math.sin(math.radians(a)):.1f}' for a in range(30,390,60))
    return svg(f'<line x1="30" y1="40" x2="47" y2="40" stroke="{M}" stroke-width="2"/>'
               f'<line class="a-blink" x1="73" y1="28" x2="86" y2="24" stroke="{A}" stroke-width="2.6"/>'
               f'<circle cx="22" cy="40" r="10" fill="{BS}" stroke="{B}" stroke-width="1.6"/>'
               f'<text x="22" y="44" font-size="10" text-anchor="middle" fill="{B}" font-weight="700">P</text>'
               f'<polygon points="{pent}" fill="{AS}" stroke="{A}" stroke-width="1.8"/>'
               f'<polygon class="a-bob" points="{hexa}" fill="{GS}" stroke="{G}" stroke-width="1.8"/>')

def strand():
    return svg(strandline(42,8,112,7,M,A)
               + f'<text x="6" y="60" font-size="9" fill="{M}">5′</text>'
               + f'<text x="104" y="60" font-size="9" fill="{M}">3′</text>'
               + f'<g class="a-move" style="--dx:72px"><polygon points="20,18 32,24 20,30" fill="{A}"/></g>')

def hairpin():
    rungs=''.join(f'<line x1="48" y1="{y}" x2="72" y2="{y}" stroke="{I}" stroke-opacity=".25" stroke-width="1.4"/>' for y in range(30,60,6))
    return svg(f'{rungs}<path d="M 48 62 V 26 A 12 12 0 1 1 72 26 V 62" fill="none" stroke="{A}" stroke-width="2.4"/>'
               f'<circle class="a-pulse" cx="60" cy="14" r="3" fill="{G}"/>')

def melt():
    return svg(f'<path d="M 6 26 H 40 Q 60 8 80 26 H 114" fill="none" stroke="{A}" stroke-width="2.4"/>'
               f'<path d="M 6 38 H 40 Q 60 56 80 38 H 114" fill="none" stroke="{M}" stroke-width="2.2"/>'
               + ''.join(f'<line x1="{x}" y1="26" x2="{x}" y2="38" stroke="{I}" stroke-opacity=".25" stroke-width="1.4"/>' for x in (12,20,28,36,84,92,100,108))
               + f'<g class="a-pulse"><rect x="57" y="20" width="6" height="16" rx="3" fill="none" stroke="{B}" stroke-width="1.4"/>'
               f'<circle cx="60" cy="40" r="4.5" fill="{B}"/><line x1="60" y1="26" x2="60" y2="38" stroke="{B}" stroke-width="2"/></g>')

def damage():
    return svg(strandline(48,8,112,7,M,M,True,3)
               + f'<circle cx="18" cy="14" r="7" fill="{BS}" stroke="{B}" stroke-width="1.4"/>'
               + ''.join(f'<line class="a-pulse" style="animation-delay:{d}s" x1="{24+d*12}" y1="{18+d*6}" x2="{40+d*14}" y2="{30+d*3}" '
                         f'stroke="{B}" stroke-width="1.4" stroke-dasharray="3 3"/>' for d in (0,0.6,1.2)))

def methyl():
    return svg(strandline(46,8,112,7,M,M)
               + f'<g class="a-bob"><line x1="60" y1="34" x2="60" y2="22" stroke="{A}" stroke-width="1.6"/>'
               f'<rect x="44" y="6" width="32" height="16" rx="8" fill="{AS}" stroke="{A}" stroke-width="1.4"/>'
               f'<text x="60" y="18" font-size="9" text-anchor="middle" fill="{A}" font-weight="700">CH₃</text></g>')

def synth():
    beads=''.join(f'<circle cx="{30+k*13}" cy="32" r="5" fill="{AS if k<5 else GS}" stroke="{A if k<5 else G}" stroke-width="1.4"/>' for k in range(6))
    return svg(f'<rect x="6" y="18" width="16" height="28" rx="3" fill="{L}"/>'
               f'<g class="a-grow" style="transform-origin:22px 32px">{beads}</g>')

def pcr():
    return svg(f'<path class="a-draw" style="--len:180" d="M 6 14 H 26 V 40 H 42 V 26 H 58 V 14 H 78 V 40 H 94 V 26 H 114" '
               f'fill="none" stroke="{B}" stroke-width="2" stroke-dasharray="180"/>'
               + ''.join(f'<rect class="a-growy" style="animation-delay:{k*.25}s" x="{14+k*26}" y="{60-h}" width="14" height="{h}" rx="2" fill="{A}" fill-opacity=".55"/>'
                         for k,h in enumerate((3,6,12,20))))

def seq():
    cols=(A,G,B,M)
    peaks=''
    for k in range(-1,14):
        x=k*20; c=cols[k%4]; h=[30,22,36,26][k%4]
        peaks+=f'<path d="M {x-8} 56 Q {x} {56-2*h} {x+8} 56" fill="none" stroke="{c}" stroke-width="1.8"/>'
    return svg(f'<g class="a-scroll80">{peaks}</g><line x1="0" y1="56" x2="120" y2="56" stroke="{L}" stroke-width="1"/>')

def atp():
    return svg(f'<polygon points="12,26 22,20 32,26 32,38 22,44 12,38" fill="{GS}" stroke="{G}" stroke-width="1.6"/>'
               f'<polygon points="38,24 52,24 56,36 45,44 34,36" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
               f'<line x1="56" y1="32" x2="64" y2="32" stroke="{M}" stroke-width="1.6"/>'
               + ''.join(f'<circle {"class=\"a-bob\" " if k==2 else ""}cx="{72+k*16}" cy="32" r="7" fill="{BS}" stroke="{B}" stroke-width="1.4"/>'
                         f'<text x="{72+k*16}" y="35" font-size="7.5" text-anchor="middle" fill="{B}">{"αβγ"[k]}</text>' for k in range(3))
               + ''.join(f'<line x1="{79+k*16}" y1="32" x2="{81+k*16}" y2="32" stroke="{M}" stroke-width="1.6"/>' for k in range(2)))

def coenzyme():
    return svg(f'<rect x="8" y="20" width="34" height="24" rx="6" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
               f'<text x="25" y="36" font-size="9" text-anchor="middle" fill="{A}" font-weight="700">Ado</text>'
               f'<path d="M 42 32 H 92" stroke="{M}" stroke-width="2" stroke-dasharray="4 3"/>'
               f'<circle class="a-pulse" cx="102" cy="32" r="9" fill="{GS}" stroke="{G}" stroke-width="1.6"/>')

def signal():
    return svg(f'<circle cx="60" cy="32" r="6" fill="{A}"/>'
               + ''.join(f'<circle class="a-ring" style="animation-delay:{d}s" cx="60" cy="32" r="10" fill="none" stroke="{A}" stroke-width="1.6"/>' for d in (0,.8,1.6)))

def scissors():
    return svg(f'<line x1="4" y1="48" x2="116" y2="48" stroke="{M}" stroke-width="2.4"/>'
               f'<line x1="4" y1="56" x2="116" y2="56" stroke="{M}" stroke-width="2.4" stroke-opacity=".6"/>'
               f'<path d="M 56 44 V 48 H 64 V 60" fill="none" stroke="{B}" stroke-width="1.6" stroke-dasharray="2 2"/>'
               f'<g class="a-snip" style="transform-origin:60px 24px"><line x1="60" y1="24" x2="40" y2="6" stroke="{A}" stroke-width="3" stroke-linecap="round"/><circle cx="34" cy="4" r="4" fill="none" stroke="{A}" stroke-width="1.6"/></g>'
               f'<g class="a-snip2" style="transform-origin:60px 24px"><line x1="60" y1="24" x2="80" y2="6" stroke="{A}" stroke-width="3" stroke-linecap="round"/><circle cx="86" cy="4" r="4" fill="none" stroke="{A}" stroke-width="1.6"/></g>'
               f'<line x1="60" y1="24" x2="60" y2="40" stroke="{A}" stroke-width="2"/>')

def ligase():
    return svg(f'<line x1="6" y1="28" x2="56" y2="28" stroke="{A}" stroke-width="2.4"/>'
               f'<line x1="6" y1="38" x2="114" y2="38" stroke="{M}" stroke-width="2.4" stroke-opacity=".7"/>'
               f'<g class="a-join"><line x1="64" y1="28" x2="114" y2="28" stroke="{A}" stroke-width="2.4"/></g>'
               f'<circle class="a-pulse" cx="60" cy="28" r="4" fill="{G}"/>')

def plasmid():
    return svg(f'<g class="a-spin" style="transform-origin:60px 32px">'
               f'<circle cx="60" cy="32" r="22" fill="none" stroke="{M}" stroke-width="2.4"/>'
               f'<circle cx="60" cy="32" r="17" fill="none" stroke="{M}" stroke-width="1.4" stroke-opacity=".5"/>'
               f'<path d="M 60 10 A 22 22 0 0 1 81 26" fill="none" stroke="{A}" stroke-width="5"/>'
               f'<path d="M 44 48 A 22 22 0 0 1 39 38" fill="none" stroke="{G}" stroke-width="5"/></g>')

def colony():
    dots=[(42,26,A,0),(58,20,None,.4),(74,30,A,.8),(50,40,None,1.2),(68,44,A,1.6),(84,40,None,2)]
    return svg(f'<ellipse cx="62" cy="32" rx="40" ry="26" fill="{AS}" fill-opacity=".35" stroke="{M}" stroke-width="1.6"/>'
               + ''.join(f'<circle class="a-pop" style="animation-delay:{d}s" cx="{x}" cy="{y}" r="5" '
                         f'fill="{c or "var(--surface)"}" stroke="{A if c else M}" stroke-width="1.4"/>' for x,y,c,d in dots))

def qpcr():
    return svg(f'<line x1="10" y1="56" x2="112" y2="56" stroke="{L}" stroke-width="1.2"/>'
               f'<line x1="10" y1="56" x2="10" y2="6" stroke="{L}" stroke-width="1.2"/>'
               f'<line x1="10" y1="34" x2="112" y2="34" stroke="{B}" stroke-width="1" stroke-dasharray="3 3"/>'
               f'<path class="a-draw" style="--len:140" d="M 10 54 C 46 54 52 52 60 34 C 66 20 80 10 112 9" fill="none" stroke="{A}" stroke-width="2.4" stroke-dasharray="140"/>'
               f'<line x1="60" y1="34" x2="60" y2="56" stroke="{A}" stroke-width="1" stroke-dasharray="2 2"/>'
               f'<text x="60" y="63" font-size="7" text-anchor="middle" fill="{A}">CT</text>')

def gel():
    lanes=''
    for i,bands in enumerate(((14,30,44),(22,30),(18,38,50))):
        x=20+i*30
        lanes+=f'<rect x="{x}" y="6" width="20" height="52" rx="2" fill="{L}" fill-opacity=".45"/>'
        for j,y in enumerate(bands):
            lanes+=f'<rect class="a-pulse" style="animation-delay:{(i+j)*.35}s" x="{x+2}" y="{y}" width="16" height="4" rx="1" fill="{A}"/>'
    return svg(lanes)

def mutate():
    seq='ATGCAT'; o=''
    for k,c in enumerate(seq):
        hot = k==3
        o+=(f'<text {"class=\"a-blink\" " if hot else ""}x="{16+k*18}" y="40" font-size="15" font-family="var(--font-mono)" '
            f'text-anchor="middle" fill="{B if hot else M}" font-weight="{700 if hot else 400}">{"T" if hot else c}</text>')
    return svg(o+f'<line x1="6" y1="48" x2="114" y2="48" stroke="{L}" stroke-width="2"/>')

def search():
    bars=''.join(f'<rect x="8" y="{10+k*12}" width="{[96,80,100,70][k]}" height="5" rx="2" fill="{L}"/>' for k in range(4))
    return svg(bars+f'<g class="a-move" style="--dx:60px"><circle cx="26" cy="30" r="11" fill="{AS}" fill-opacity=".6" stroke="{A}" stroke-width="2.2"/>'
               f'<line x1="34" y1="38" x2="42" y2="46" stroke="{A}" stroke-width="3" stroke-linecap="round"/></g>')

def cell():
    return svg(f'<ellipse cx="60" cy="32" rx="46" ry="26" fill="{AS}" fill-opacity=".35" stroke="{M}" stroke-width="1.8"/>'
               f'<circle cx="52" cy="32" r="11" fill="none" stroke="{M}" stroke-width="1.4"/>'
               f'<circle class="a-glow" cx="80" cy="26" r="5" fill="{G}"/>')

def network():
    pts=[(20,20),(46,42),(64,14),(86,40),(104,20)]
    e=[(0,1),(1,2),(1,3),(3,4),(2,4)]
    o=''.join(f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}" stroke="{M}" stroke-width="1.6" stroke-opacity=".6"/>' for a,b in e)
    o+=f'<line class="a-draw" style="--len:40" x1="46" y1="42" x2="86" y2="40" stroke="{A}" stroke-width="2.6" stroke-dasharray="40"/>'
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{AS if i in (1,3) else "var(--surface)"}" stroke="{A if i in (1,3) else M}" stroke-width="1.6"/>' for i,(x,y) in enumerate(pts))
    return svg(o)

def crispr():
    return svg(f'<line x1="4" y1="40" x2="116" y2="40" stroke="{M}" stroke-width="2.4"/>'
               f'<line x1="4" y1="48" x2="116" y2="48" stroke="{M}" stroke-width="2.4" stroke-opacity=".6"/>'
               f'<g class="a-bob"><rect x="40" y="10" width="40" height="24" rx="10" fill="{AS}" stroke="{A}" stroke-width="1.8"/>'
               f'<path d="M 46 22 C 60 14 70 30 96 18" fill="none" stroke="{G}" stroke-width="1.6"/></g>'
               f'<path class="a-blink" d="M 58 36 L 62 44 L 58 52" fill="none" stroke="{B}" stroke-width="2"/>')

def levels():
    return svg(''.join(f'<rect class="a-pulse" style="animation-delay:{k*.5}s" x="{14+k*16}" y="{8+k*18}" width="{92-k*32}" height="12" rx="3" '
                       f'fill="{[GS,AS,BS][k]}" stroke="{[G,A,B][k]}" stroke-width="1.4"/>' for k in range(3)))

def genomebar():
    segs=[(26,M,.55),(20,M,.4),(13,M,.25),(39.5,L,1),(1.5,A,1)]
    x=6; o=''
    for w,c,op in segs:
        ww=w*1.08
        cls=' class="a-blink"' if c==A else ''
        o+=f'<rect{cls} x="{x:.1f}" y="22" width="{max(ww,2.4):.1f}" height="20" fill="{c}" fill-opacity="{op}"/>'
        x+=ww
    return svg(o+f'<rect x="6" y="22" width="108" height="20" fill="none" stroke="{M}" stroke-width="1.2"/>'
               f'<line x1="113" y1="44" x2="113" y2="54" stroke="{A}" stroke-width="1.4"/>')

def snp():
    o=''
    for k in range(3):
        y=16+k*16
        o+=f'<line x1="8" y1="{y}" x2="112" y2="{y}" stroke="{M}" stroke-width="2" stroke-opacity=".7"/>'
        o+=f'<circle class="a-pulse" style="animation-delay:{k*.4}s" cx="46" cy="{y}" r="4" fill="{[A,G,A][k]}"/>'
        o+=f'<circle class="a-pulse" style="animation-delay:{k*.4+.6}s" cx="82" cy="{y}" r="4" fill="{[B,B,G][k]}"/>'
    return svg(o)

def phylo():
    return svg(f'<path class="a-draw" style="--len:260" d="M 8 32 H 30 M 30 14 V 50 M 30 14 H 64 M 30 50 H 52 M 52 40 V 60 M 52 40 H 112 M 52 60 H 112 M 64 6 V 22 M 64 6 H 112 M 64 22 H 112" '
               f'fill="none" stroke="{A}" stroke-width="2" stroke-dasharray="260"/>'
               + ''.join(f'<circle cx="112" cy="{y}" r="3" fill="{G}"/>' for y in (6,22,40,60)))

def chromosome():
    return svg(f'<path d="M 30 10 Q 46 32 30 54 M 42 10 Q 58 32 42 54" fill="none" stroke="{M}" stroke-width="7" stroke-linecap="round" transform="translate(16,0)"/>'
               f'<path d="M 90 10 Q 74 32 90 54 M 78 10 Q 62 32 78 54" fill="none" stroke="{M}" stroke-width="7" stroke-linecap="round" transform="translate(-16,0)"/>'
               f'<circle cx="60" cy="32" r="6" fill="{A}"/>'
               + ''.join(f'<circle class="a-pulse" style="animation-delay:{k*.3}s" cx="{x}" cy="{y}" r="4" fill="{G}"/>'
                         for k,(x,y) in enumerate(((46,10),(58,10),(62,10),(74,10),(46,54),(58,54),(62,54),(74,54)))))

def exon():
    return svg(f'<line x1="6" y1="32" x2="114" y2="32" stroke="{M}" stroke-width="1.6"/>'
               + ''.join(f'<rect class="a-pulse" style="animation-delay:{k*.4}s" x="{x}" y="22" width="{w}" height="20" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
                         for k,(x,w) in enumerate(((10,16),(46,12),(78,22)))))

def repeats():
    blk=''.join(f'<rect x="{x}" y="24" width="14" height="16" rx="2" fill="{AS if (x//20)%2 else GS}" stroke="{A if (x//20)%2 else G}" stroke-width="1.2"/>'
                for x in range(-20,240,20))
    return svg(f'<g class="a-scroll">{blk}</g>')

def supercoil():
    pts=[]
    for i in range(121):
        t=2*math.pi*i/120
        pts.append(f'{60+46*math.sin(2*t):.1f} {32+22*math.sin(t):.1f}')
    return svg(f'<g class="a-wob" style="transform-origin:60px 32px"><path d="M {" L ".join(pts)} Z" fill="none" stroke="{A}" stroke-width="2.6"/></g>')

def topo():
    return svg(f'<line x1="6" y1="28" x2="48" y2="28" stroke="{M}" stroke-width="2.4"/><line x1="72" y1="28" x2="114" y2="28" stroke="{M}" stroke-width="2.4"/>'
               f'<line x1="6" y1="36" x2="48" y2="36" stroke="{M}" stroke-width="2.4" stroke-opacity=".6"/><line x1="72" y1="36" x2="114" y2="36" stroke="{M}" stroke-width="2.4" stroke-opacity=".6"/>'
               f'<g class="a-pass"><line x1="56" y1="-8" x2="56" y2="18" stroke="{A}" stroke-width="2.4"/><line x1="64" y1="-8" x2="64" y2="18" stroke="{A}" stroke-width="2.4" stroke-opacity=".6"/></g>')

def pill():
    return svg(f'<g class="a-bob" transform="rotate(-24 50 32)"><rect x="22" y="22" width="56" height="20" rx="10" fill="{BS}" stroke="{B}" stroke-width="1.6"/>'
               f'<path d="M 50 22 H 68 A 10 10 0 0 1 68 42 H 50 Z" fill="{AS}" stroke="{A}" stroke-width="1.6"/></g>'
               f'<circle cx="98" cy="40" r="10" fill="none" stroke="{M}" stroke-width="1.6" stroke-dasharray="4 3"/>')

def nucleosome():
    o=f'<path d="M 4 44 Q 16 30 26 40 T 50 40 T 74 40 T 98 40 T 116 30" fill="none" stroke="{M}" stroke-width="1.8"/>'
    o+=''.join(f'<g class="a-bob" style="animation-delay:{k*.3}s"><circle cx="{26+k*24}" cy="34" r="9" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
               f'<path d="M {18+k*24} 30 Q {26+k*24} 22 {34+k*24} 30" fill="none" stroke="{M}" stroke-width="1.6"/></g>' for k in range(4))
    return svg(o)

def histone():
    o=''
    for r in range(2):
        for c in range(4):
            hot = (r,c)==(0,2)
            o+=(f'<circle {"class=\"a-blink\" " if hot else ""}cx="{33+c*18}" cy="{22+r*20}" r="8" '
                f'fill="{BS if hot else AS}" stroke="{B if hot else A}" stroke-width="1.5"/>')
    return svg(o)

def chromatin():
    return svg(f'<circle cx="60" cy="32" r="28" fill="{AS}" fill-opacity=".3" stroke="{M}" stroke-width="1.6"/>'
               f'<path class="a-wob" style="transform-origin:60px 32px" d="M 40 22 C 52 8 62 40 74 24 S 86 44 70 46 S 44 50 48 36 S 64 26 58 18" '
               f'fill="none" stroke="{A}" stroke-width="2"/>')

def loops():
    o=f'<line x1="6" y1="52" x2="114" y2="52" stroke="{M}" stroke-width="2"/>'
    for k,(x,w) in enumerate(((10,28),(44,32),(82,28))):
        o+=(f'<path class="a-wobY" style="transform-origin:{x+w/2}px 52px;animation-delay:{k*.4}s" '
            f'd="M {x} 52 C {x} 10 {x+w} 10 {x+w} 52" fill="none" stroke="{A}" stroke-width="2"/>')
        o+=f'<rect x="{x-3}" y="48" width="{w+6}" height="8" rx="4" fill="none" stroke="{G}" stroke-width="1.6"/>'
    return svg(o)

def smc():
    return svg(f'<line x1="6" y1="28" x2="114" y2="28" stroke="{M}" stroke-width="2.4"/>'
               f'<line x1="6" y1="38" x2="114" y2="38" stroke="{M}" stroke-width="2.4" stroke-opacity=".6"/>'
               f'<g class="a-slide"><ellipse cx="40" cy="33" rx="9" ry="16" fill="none" stroke="{A}" stroke-width="3"/></g>')

def nucleoid():
    return svg(f'<rect x="10" y="12" width="100" height="40" rx="20" fill="{AS}" fill-opacity=".3" stroke="{M}" stroke-width="1.6"/>'
               + ''.join(f'<circle class="a-pulse" style="animation-delay:{k*.25}s" cx="{28+k*16}" cy="{32+(-1)**k*7}" r="6" fill="none" stroke="{A}" stroke-width="1.6"/>' for k in range(5)))

def mito():
    return svg(f'<ellipse cx="60" cy="32" rx="48" ry="24" fill="{GS}" stroke="{G}" stroke-width="1.8"/>'
               f'<path d="M 22 32 C 30 16 34 48 42 32 S 54 16 60 32 S 74 48 80 32 S 92 16 98 32" fill="none" stroke="{G}" stroke-width="1.4"/>'
               f'<g class="a-spin" style="transform-origin:60px 32px"><circle cx="60" cy="32" r="8" fill="none" stroke="{A}" stroke-width="2"/></g>')

def tube():
    return svg(f'<path d="M 46 6 V 46 A 14 14 0 0 0 74 46 V 6" fill="{AS}" fill-opacity=".35" stroke="{M}" stroke-width="1.8"/>'
               f'<path d="M 46 32 H 74 V 46 A 14 14 0 0 1 46 46 Z" fill="{A}" fill-opacity=".45"/>'
               + ''.join(f'<circle class="a-rise" style="animation-delay:{d}s" cx="{x}" cy="50" r="2.4" fill="{A}"/>' for x,d in ((54,0),(62,.7),(58,1.4))))

def poly():
    return svg(f'<line x1="6" y1="36" x2="114" y2="36" stroke="{M}" stroke-width="2"/>'
               + ''.join(f'<rect class="a-pulse" style="animation-delay:{k*.4}s" x="{x}" y="28" width="22" height="16" rx="3" fill="{[AS,GS,BS][k]}" stroke="{[A,G,B][k]}" stroke-width="1.4"/>'
                         for k,x in enumerate((14,46,78)))
               + f'<text x="10" y="22" font-size="8" fill="{M}">5′</text>')

GLYPH={k:v for k,v in globals().items() if callable(v) and k not in ('svg','sine','strandline')}

# keyword -> glyph, first match wins; matched against heading + body + sub-items
RULES=[
 (r'mtDNA|粒線體', 'mito'),
 (r'cloning 五步驟', 'plasmid'),
 (r'限制酶', 'scissors'),
 (r'ligase', 'ligase'),
 (r'片段來源|cDNA', 'gel'),
 (r'導入與篩選|transformation|selectable', 'colony'),
 (r'三種 vector|BAC|YAC', 'plasmid'),
 (r'^表現|expression', 'cell'),
 (r'改造|mutagenesis', 'mutate'),
 (r'Tag 純化|qPCR|RT-PCR', 'qpcr'),
 (r'Similarity|BLAST|annotation|ortholog|比較', 'search'),
 (r'Location|GFP|免疫螢光', 'cell'),
 (r'Connection|two-hybrid|免疫沉澱|TAP', 'network'),
 (r'CRISPR|knockout|Importance|剔除', 'crispr'),
 (r'phenotypic|層次|表型', 'levels'),
 (r'1\.5%|ENCODE|基因體組成|protein-coding|功能分類', 'genomebar'),
 (r'SSR|satellite|重複序列|串聯重複', 'repeats'),
 (r'SNP|haplotype|單倍型|連鎖', 'snp'),
 (r'遷徙|親緣|phylo|人類的故事|演化', 'phylo'),
 (r'三元件|centromere', 'chromosome'),
 (r'Intron|exon', 'exon'),
 (r'基因體大小', 'chromosome'),
 (r'^基因', 'exon'),
 (r'藥物|quinolone|irinotecan', 'pill'),
 (r'Topoisomerase|gyrase|Type I', 'topo'),
 (r'Lk 只有切斷', 'topo'),
 (r'Underwinding|cruciform', 'hairpin'),
 (r'underwound|超螺旋|Lk₀|Plectonemic|solenoidal|計算', 'supercoil'),
 (r'Chromatin|G0', 'chromatin'),
 (r'組裝與變體|CAF1|H2AX', 'histone'),
 (r'^Histone', 'histone'),
 (r'真核 underwinding', 'supercoil'),
 (r'Nucleosome|核小體', 'nucleosome'),
 (r'高階結構|TAD|territory', 'loops'),
 (r'SMC|cohesin|condensin', 'smc'),
 (r'nucleoid|HU', 'nucleoid'),
 (r'證據|Avery|Hershey|Chargaff', 'tube'),
 (r'變性|tm |A260|難變性', 'melt'),
 (r'損傷|脫胺|UV', 'damage'),
 (r'甲基化|SAM', 'methyl'),
 (r'化學合成|phosphoramidite', 'synth'),
 (r'PCR|STR', 'pcr'),
 (r'定序|Sanger|Illumina|SMRT|contig|coverage|depth', 'seq'),
 (r'α、β、γ|NTP 的', 'atp'),
 (r'^ATP|kJ', 'atp'),
 (r'輔酶|CoA', 'coenzyme'),
 (r'訊號|cAMP|ppGpp', 'signal'),
 (r'mRNA|polycistronic', 'poly'),
 (r'特殊結構|palindrome|hairpin|triplex', 'hairpin'),
 (r'2′-OH|鹼水解|^RNA', 'hairpin'),
 (r'Phosphodiester|5′-P', 'strand'),
 (r'Nucleotide|五碳糖|命名|anti|syn', 'nucleotide'),
 (r'Watson|穩定性|鹼基性質|stacking|A\(右|唯一已知功能', 'helix'),
]
FALLBACK={'ch08':'helix','ch09':'plasmid','ch24':'chromosome','ch25':'polymerase'}

ANIM_CSS = """
/* ---- 卡片小圖與動畫 ---- */
.oc .ill{flex:1 1 0;min-height:0;display:flex;align-items:center;justify-content:center;
  container-type:size;overflow:hidden;margin:4px 0 0}
.oc .ill .gl{height:100%;max-height:96px;width:auto;max-width:100%;display:block;overflow:hidden}
@container (max-height:30px){.oc .ill .gl{display:none}}
.oc.s2 .ill .gl{max-height:150px}
.gl .a-scroll{animation:g-scroll 3.2s linear infinite}
.gl .a-scroll80{animation:g-scroll80 5s linear infinite}
.gl .a-pulse{animation:g-pulse 2.4s ease-in-out infinite}
.gl .a-blink{animation:g-blink 2.2s steps(1) infinite}
.gl .a-bob{animation:g-bob 2.6s ease-in-out infinite;transform-box:fill-box}
.gl .a-spin{animation:g-spin 14s linear infinite}
.gl .a-move{animation:g-move 3.6s ease-in-out infinite alternate}
.gl .a-grow{animation:g-grow 3.2s ease-out infinite}
.gl .a-growy{animation:g-growy 2.8s ease-out infinite;transform-box:fill-box;transform-origin:bottom}
.gl .a-draw{animation:g-draw 3.4s ease-in-out infinite}
.gl .a-snip{animation:g-snip 1.6s ease-in-out infinite}
.gl .a-snip2{animation:g-snip2 1.6s ease-in-out infinite}
.gl .a-join{animation:g-join 2.4s ease-in-out infinite alternate}
.gl .a-wob{animation:g-wob 3s ease-in-out infinite}
.gl .a-wobY{animation:g-wobY 3s ease-in-out infinite}
.gl .a-ring{animation:g-ring 2.4s ease-out infinite;transform-box:fill-box;transform-origin:center}
.gl .a-pop{animation:g-pop 3s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
.gl .a-glow{animation:g-glow 2s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
.gl .a-pass{animation:g-pass 2.8s ease-in-out infinite}
.gl .a-slide{animation:g-slide 4s ease-in-out infinite alternate}
.gl .a-rise{animation:g-rise 2.1s ease-in infinite}
@keyframes g-scroll{to{transform:translateX(-40px)}}
@keyframes g-scroll80{to{transform:translateX(-80px)}}
@keyframes g-pulse{0%,100%{opacity:.35}50%{opacity:1}}
@keyframes g-blink{0%{opacity:1}50%{opacity:.15}}
@keyframes g-bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}
@keyframes g-spin{to{transform:rotate(360deg)}}
@keyframes g-move{from{transform:translateX(0)}to{transform:translateX(var(--dx,40px))}}
@keyframes g-grow{0%{transform:scaleX(.2)}55%,100%{transform:scaleX(1)}}
@keyframes g-growy{0%{transform:scaleY(.1)}60%,100%{transform:scaleY(1)}}
@keyframes g-draw{0%{stroke-dashoffset:var(--len,200)}60%,100%{stroke-dashoffset:0}}
@keyframes g-snip{0%,100%{transform:rotate(0)}50%{transform:rotate(14deg)}}
@keyframes g-snip2{0%,100%{transform:rotate(0)}50%{transform:rotate(-14deg)}}
@keyframes g-join{from{transform:translateX(8px)}to{transform:translateX(0)}}
@keyframes g-wob{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.86)}}
@keyframes g-wobY{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.8)}}
@keyframes g-ring{0%{transform:scale(.6);opacity:.9}100%{transform:scale(2.4);opacity:0}}
@keyframes g-pop{0%,100%{transform:scale(.7)}50%{transform:scale(1)}}
@keyframes g-glow{0%,100%{transform:scale(.8);opacity:.6}50%{transform:scale(1.25);opacity:1}}
@keyframes g-pass{0%{transform:translateY(0)}60%,100%{transform:translateY(48px)}}
@keyframes g-slide{from{transform:translateX(0)}to{transform:translateX(60px)}}
@keyframes g-rise{0%{transform:translateY(0);opacity:1}100%{transform:translateY(-22px);opacity:0}}
@media (max-width:640px){.oc .ill{flex:0 0 64px}}
@media (prefers-reduced-motion:reduce){.gl *{animation:none!important}}
"""

import re as _re
def pick(ch, text):
    for pat,g in RULES:
        if _re.search(pat, text): return g
    return FALLBACK[ch]

def render(name): return GLYPH[name]()

# ================================================================ second batch
def dogma():
    box=lambda x,t,f,s: (f'<rect x="{x}" y="22" width="26" height="20" rx="4" fill="{f}" stroke="{s}" stroke-width="1.5"/>'
                         f'<text x="{x+13}" y="35.5" font-size="8" text-anchor="middle" fill="{s}" font-weight="700">{t}</text>')
    return svg(box(6,'DNA',AS,A)+box(47,'RNA',GS,G)+box(88,'蛋白',BS,B)
               + ''.join(f'<g class="a-pulse" style="animation-delay:{d}s"><line x1="{x}" y1="32" x2="{x+9}" y2="32" stroke="{M}" stroke-width="1.6"/>'
                         f'<polygon points="{x+9},28 {x+14},32 {x+9},36" fill="{M}"/></g>' for x,d in ((33,0),(74,.6))))

def _pent(cx,cy,r=14):
    return ' '.join(f'{cx+r*math.cos(math.radians(a)):.1f},{cy+r*math.sin(math.radians(a)):.1f}' for a in range(-90,270,72))

def sugar2():
    o=''
    for cx,lab,f,s,tag in ((32,'RNA',GS,G,'OH'),(88,'DNA',AS,A,'H')):
        o+=f'<polygon points="{_pent(cx,30)}" fill="{f}" stroke="{s}" stroke-width="1.6"/>'
        o+=(f'<g class="a-blink"><line x1="{cx+8}" y1="42" x2="{cx+12}" y2="52" stroke="{s}" stroke-width="1.4"/>'
            f'<text x="{cx+14}" y="60" font-size="8" fill="{s}" font-weight="700">2′-{tag}</text></g>')
        o+=f'<text x="{cx}" y="10" font-size="8" text-anchor="middle" fill="{M}">{lab}</text>'
    return svg(o)

def naming():
    pill_=lambda x,y,t,f,s: (f'<rect x="{x}" y="{y}" width="50" height="18" rx="9" fill="{f}" stroke="{s}" stroke-width="1.4"/>'
                             f'<text x="{x+25}" y="{y+12.5}" font-size="9" text-anchor="middle" fill="{s}">{t}</text>')
    return svg(f'<g class="a-bob">{pill_(6,12,"-osine",AS,A)}</g>'
               f'<g class="a-bob" style="animation-delay:.5s">{pill_(64,12,"-idine",GS,G)}</g>'
               f'<text x="31" y="48" font-size="8" text-anchor="middle" fill="{M}">purine</text>'
               f'<text x="89" y="48" font-size="8" text-anchor="middle" fill="{M}">pyrimidine</text>')

def alkali():
    return svg(f'<line x1="6" y1="38" x2="52" y2="38" stroke="{G}" stroke-width="2.6"/>'
               f'<g class="a-join" style="animation-direction:alternate-reverse"><line x1="66" y1="38" x2="114" y2="38" stroke="{G}" stroke-width="2.6"/></g>'
               f'<text class="a-pulse" x="59" y="22" font-size="10" text-anchor="middle" fill="{B}" font-weight="700">OH⁻</text>'
               f'<line x1="6" y1="54" x2="114" y2="54" stroke="{A}" stroke-width="2.6"/>'
               f'<text x="10" y="32" font-size="7.5" fill="{G}">RNA</text><text x="10" y="61" font-size="7.5" fill="{A}">DNA 耐鹼</text>')

def uvabs():
    hexa=' '.join(f'{84+16*math.cos(math.radians(a)):.1f},{32+16*math.sin(math.radians(a)):.1f}' for a in range(30,390,60))
    return svg(f'<g class="a-scroll"><path d="{sine(32,8,0,-40,64,20)}" fill="none" stroke="{B}" stroke-width="1.8"/></g>'
               f'<rect x="62" y="0" width="58" height="64" fill="var(--surface)"/>'
               f'<polygon points="{hexa}" fill="{GS}" stroke="{G}" stroke-width="1.8"/>'
               f'<text x="30" y="60" font-size="8" text-anchor="middle" fill="{B}">260 nm</text>')

def stack():
    return svg(''.join(f'<g class="a-bob" style="animation-delay:{k*.25}s"><rect x="{30+k*3}" y="{10+k*10}" width="60" height="6" rx="3" '
                       f'fill="{[AS,GS][k%2]}" stroke="{[A,G][k%2]}" stroke-width="1.3"/></g>' for k in range(5)))

def antisyn():
    return svg(f'<polygon points="{_pent(36,40,12)}" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
               f'<g class="a-flip" style="transform-origin:46px 32px"><line x1="46" y1="32" x2="62" y2="22" stroke="{M}" stroke-width="1.6"/>'
               f'<polygon points="{" ".join(f"{76+12*math.cos(math.radians(a)):.1f},{18+12*math.sin(math.radians(a)):.1f}" for a in range(30,390,60))}" '
               f'fill="{GS}" stroke="{G}" stroke-width="1.6"/></g>'
               f'<text x="60" y="62" font-size="8" text-anchor="middle" fill="{M}">anti ⇄ syn</text>')

def abz3():
    from_=''
    for k,(cx,right,col,zig) in enumerate(((22,True,M,False),(60,True,M,False),(98,False,A,True))):
        s=1 if right else -1
        pts=[]
        for i in range(0,57,2):
            th=s*2*math.pi*i/28
            x=cx+9*math.sin(th)+(2.5*((i//4)%2*2-1) if zig else 0)
            pts.append(f'{x:.1f} {4+i}')
        pts2=[]
        for i in range(0,57,2):
            th=s*2*math.pi*i/28+math.pi
            x=cx+9*math.sin(th)+(2.5*((i//4)%2*2-1) if zig else 0)
            pts2.append(f'{x:.1f} {4+i}')
        from_+=(f'<path d="M {" L ".join(pts)}" fill="none" stroke="{col}" stroke-width="2"/>'
                f'<path d="M {" L ".join(pts2)}" fill="none" stroke="{col}" stroke-width="1.6" stroke-opacity=".5"/>')
    return svg(f'<g class="a-pulse">{from_}</g>')

def cruciform():
    return svg(f'<line x1="4" y1="30" x2="46" y2="30" stroke="{A}" stroke-width="2.4"/><line x1="74" y1="30" x2="116" y2="30" stroke="{A}" stroke-width="2.4"/>'
               f'<line x1="4" y1="36" x2="46" y2="36" stroke="{M}" stroke-width="2.4"/><line x1="74" y1="36" x2="116" y2="36" stroke="{M}" stroke-width="2.4"/>'
               f'<g class="a-wobY" style="transform-origin:60px 30px"><path d="M 46 30 V 14 A 7 7 0 0 1 60 6 A 7 7 0 0 1 74 14 V 30" fill="none" stroke="{A}" stroke-width="2.2"/></g>'
               f'<g class="a-wobY" style="transform-origin:60px 36px;animation-delay:.4s"><path d="M 46 36 V 50 A 7 7 0 0 0 60 58 A 7 7 0 0 0 74 50 V 36" fill="none" stroke="{M}" stroke-width="2.2"/></g>')

def tmshift():
    def cur(x0,col,dash=''):
        return (f'<path d="M 8 54 C {x0} 54 {x0+6} 52 {x0+12} 32 C {x0+18} 12 {x0+26} 10 112 10" '
                f'fill="none" stroke="{col}" stroke-width="2.2" {dash}/>')
    return svg(f'<line x1="8" y1="58" x2="112" y2="58" stroke="{L}" stroke-width="1.2"/>'
               + cur(30,M,'stroke-dasharray="4 3"') + cur(56,G)
               + f'<g class="a-move" style="--dx:22px"><polygon points="44,20 52,16 52,24" fill="{G}"/></g>'
               f'<text x="30" y="61" font-size="7" fill="{M}">DNA</text><text x="80" y="61" font-size="7" fill="{G}">RNA ≥20°C</text>')

def energybars():
    return svg(f'<line x1="18" y1="56" x2="112" y2="56" stroke="{L}" stroke-width="1.2"/>'
               f'<rect class="a-growy" x="34" y="42" width="22" height="14" rx="2" fill="{AS}" stroke="{A}" stroke-width="1.4"/>'
               f'<rect class="a-growy" style="animation-delay:.3s" x="74" y="26" width="22" height="30" rx="2" fill="{BS}" stroke="{B}" stroke-width="1.4"/>'
               f'<text x="45" y="38" font-size="8" text-anchor="middle" fill="{A}">~14</text>'
               f'<text x="85" y="22" font-size="8" text-anchor="middle" fill="{B}">~30</text>'
               f'<text x="45" y="61" font-size="7" text-anchor="middle" fill="{M}">酯鍵</text>'
               f'<text x="85" y="61" font-size="7" text-anchor="middle" fill="{M}">酸酐鍵</text>')

def polymerase():
    return svg(f'<line x1="6" y1="44" x2="114" y2="44" stroke="{M}" stroke-width="2.4" stroke-opacity=".6"/>'
               f'<line x1="6" y1="34" x2="50" y2="34" stroke="{A}" stroke-width="2.4"/>'
               f'<g class="a-move" style="--dx:40px"><ellipse cx="58" cy="34" rx="12" ry="14" fill="{GS}" stroke="{G}" stroke-width="1.6"/>'
               f'<text x="58" y="37" font-size="7" text-anchor="middle" fill="{G}">3′→</text></g>'
               f'<text x="6" y="22" font-size="8" fill="{M}">primer 5′</text>')

def depth():
    reads=[(8,40,0),(30,50,1),(16,44,2),(58,40,0),(44,48,3),(74,38,1),(86,26,2)]
    o=''.join(f'<rect class="a-pop" style="animation-delay:{i*.2}s" x="{x}" y="{8+r*9}" width="{w}" height="5" rx="2" fill="{A}" fill-opacity=".55"/>'
              for i,(x,w,r) in enumerate(reads))
    return svg(o+f'<rect x="8" y="50" width="104" height="8" rx="3" fill="{GS}" stroke="{G}" stroke-width="1.4"/>'
               f'<text x="60" y="61" font-size="7" text-anchor="middle" fill="{G}">contig</text>')

def steps5():
    o=''
    for k in range(5):
        x=12+k*24
        o+=(f'<circle class="a-step" style="animation-delay:{k*.5}s" cx="{x}" cy="32" r="8" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
            f'<text x="{x}" y="35" font-size="8" text-anchor="middle" fill="{A}" font-weight="700">{k+1}</text>')
        if k<4: o+=f'<line x1="{x+9}" y1="32" x2="{x+15}" y2="32" stroke="{M}" stroke-width="1.6"/>'
    return svg(o)

def sizes3():
    o=''
    for cx,r,lab,s in ((20,7,'plasmid',M),(52,13,'BAC',M),(94,22,'YAC',A)):
        o+=f'<circle class="a-pop" cx="{cx}" cy="{36-r+18}" r="{r}" fill="none" stroke="{s}" stroke-width="2"/>'
        o+=f'<text x="{cx}" y="62" font-size="7" text-anchor="middle" fill="{s}">{lab}</text>'
    return svg(o)

def omics():
    o=''
    for r,(lab,c,n) in enumerate((('DNA',A,12),('RNA',G,8),('蛋白',B,5))):
        y=12+r*18
        o+=f'<text x="4" y="{y+4}" font-size="7.5" fill="{c}">{lab}</text>'
        for k in range(n):
            o+=f'<circle class="a-pulse" style="animation-delay:{(k*37%10)/5}s" cx="{30+k*7.2}" cy="{y}" r="2.6" fill="{c}"/>'
    return svg(o)

def transcribed():
    o=f'<line x1="6" y1="46" x2="114" y2="46" stroke="{M}" stroke-width="2.4"/>'
    for k in range(9):
        x=8+k*11
        o+=(f'<g class="a-pulse" style="animation-delay:{k*.2}s"><path d="M {x} 38 h 8" stroke="{G}" stroke-width="1.8"/>'
            f'<polygon points="{x+8},35 {x+11},38 {x+8},41" fill="{G}"/></g>')
    return svg(o+f'<rect x="6" y="52" width="{108*.8:.0f}" height="5" rx="2" fill="{G}" fill-opacity=".5"/>'
               f'<text x="96" y="62" font-size="7" fill="{G}">&gt;80%</text>')

def pedigree():
    sq=lambda x,y,aff: f'<rect x="{x-6}" y="{y-6}" width="12" height="12" fill="{B if aff else "var(--surface)"}" stroke="{M}" stroke-width="1.4"/>'
    ci=lambda x,y,aff: f'<circle cx="{x}" cy="{y}" r="6" fill="{B if aff else "var(--surface)"}" stroke="{M}" stroke-width="1.4"/>'
    return svg(f'<line x1="46" y1="14" x2="74" y2="14" stroke="{M}" stroke-width="1.4"/><line x1="60" y1="14" x2="60" y2="30" stroke="{M}" stroke-width="1.4"/>'
               f'<line x1="30" y1="30" x2="90" y2="30" stroke="{M}" stroke-width="1.4"/>'
               + ''.join(f'<line x1="{x}" y1="30" x2="{x}" y2="40" stroke="{M}" stroke-width="1.4"/>' for x in (30,60,90))
               + sq(40,14,True)+ci(80,14,False)+ci(30,46,False)+f'<g class="a-blink">{sq(60,46,True)}</g>'+sq(90,46,False))

def sizecmp():
    rows=(('mtDNA',16.6,G),('E. coli',4641,M),('人類',3.1e6,A))
    o=''
    for i,(lab,kb,c) in enumerate(rows):
        y=10+i*18; w=6+math.log10(kb)/math.log10(3.1e6)*78
        o+=f'<text x="4" y="{y+8}" font-size="7.5" fill="{c}">{lab}</text>'
        o+=f'<rect class="a-grow" style="transform-origin:36px {y}px;animation-delay:{i*.3}s" x="36" y="{y}" width="{w:.0f}" height="10" rx="3" fill="{c}" fill-opacity=".55"/>'
    return svg(o+f'<text x="116" y="62" font-size="6.5" text-anchor="end" fill="{M}">log kb</text>')

def gauge():
    o=(f'<path d="M 20 52 A 40 40 0 0 1 100 52" fill="none" stroke="{L}" stroke-width="7"/>'
       f'<path d="M 49 15 A 40 40 0 0 1 60 12" fill="none" stroke="{A}" stroke-width="7"/>'
       f'<g class="a-needle" style="transform-origin:60px 52px"><line x1="60" y1="52" x2="56" y2="18" stroke="{B}" stroke-width="2.4" stroke-linecap="round"/></g>'
       f'<circle cx="60" cy="52" r="4" fill="{B}"/>'
       f'<text x="20" y="62" font-size="7" text-anchor="middle" fill="{M}">−</text><text x="100" y="62" font-size="7" text-anchor="middle" fill="{M}">+</text>'
       f'<text x="60" y="63" font-size="7.5" text-anchor="middle" fill="{A}">σ ≈ −0.06</text>')
    return svg(o)

def nick():
    return svg(f'<circle cx="60" cy="32" r="22" fill="none" stroke="{M}" stroke-width="2.4"/>'
               f'<path d="M 60 13 A 19 19 0 1 1 52 14.8" fill="none" stroke="{A}" stroke-width="2.4"/>'
               f'<g class="a-blink"><line x1="54" y1="6" x2="58" y2="20" stroke="{B}" stroke-width="2"/></g>'
               f'<text x="96" y="16" font-size="8" fill="{B}">nick</text>')

def coils():
    pts=[]
    for i in range(81):
        t=2*math.pi*i/80
        pts.append(f'{30+22*math.sin(2*t):.1f} {32+18*math.sin(t):.1f}')
    sol=[]
    for i in range(0,121):
        t=i/120*5*2*math.pi
        sol.append(f'{70+i*0.36+6*math.cos(t):.1f} {32+14*math.sin(t):.1f}')
    return svg(f'<g class="a-wob" style="transform-origin:30px 32px"><path d="M {" L ".join(pts)} Z" fill="none" stroke="{M}" stroke-width="2"/></g>'
               f'<g class="a-pulse"><path d="M {" L ".join(sol)}" fill="none" stroke="{A}" stroke-width="2"/></g>'
               f'<text x="30" y="62" font-size="7" text-anchor="middle" fill="{M}">plectonemic</text>'
               f'<text x="92" y="62" font-size="7" text-anchor="middle" fill="{A}">solenoidal</text>')

def charges():
    o=f'<rect x="30" y="18" width="60" height="28" rx="14" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
    for k,(x,y) in enumerate(((42,26),(56,38),(70,26),(82,38),(48,38))):
        o+=f'<text class="a-pulse" style="animation-delay:{k*.3}s" x="{x}" y="{y+3}" font-size="10" text-anchor="middle" fill="{A}" font-weight="700">+</text>'
    o+=f'<path d="M 6 58 Q 30 48 60 58 T 114 58" fill="none" stroke="{B}" stroke-width="1.8"/>'
    o+=f'<text x="6" y="52" font-size="7" fill="{B}">DNA −</text>'
    return svg(o)

def wrap():
    return svg(f'<circle cx="60" cy="32" r="16" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
               f'<g class="a-spin" style="transform-origin:60px 32px"><path d="M 34 40 C 34 6 86 6 86 32 C 86 58 40 56 42 30" fill="none" stroke="{M}" stroke-width="2.2"/></g>'
               f'<line x1="6" y1="40" x2="34" y2="40" stroke="{M}" stroke-width="2.2"/>'
               f'<text x="104" y="58" font-size="9" text-anchor="middle" fill="{B}" font-weight="700">ΔLk −1</text>')

GLYPH.update({k:v for k,v in dict(globals()).items() if callable(v) and k not in ('svg','sine','strandline','pick','render','_pent') and not k.startswith('_')})

ASSIGN = {
 'ch08-8.1-0':'dogma','ch08-8.1-1':'nucleotide','ch08-8.1-2':'sugar2','ch08-8.1-3':'naming',
 'ch08-8.1-4':'strand','ch08-8.1-5':'alkali','ch08-8.1-6':'uvabs',
 'ch08-8.2-0':'tube','ch08-8.2-1':'helix','ch08-8.2-2':'stack','ch08-8.2-3':'antisyn',
 'ch08-8.2-4':'abz3','ch08-8.2-5':'cruciform','ch08-8.2-6':'poly','ch08-8.2-7':'hairpin',
 'ch08-8.3-0':'melt','ch08-8.3-1':'tmshift','ch08-8.3-2':'damage','ch08-8.3-3':'methyl',
 'ch08-8.3-4':'synth','ch08-8.3-5':'pcr','ch08-8.3-6':'seq',
 'ch08-8.4-0':'atp','ch08-8.4-1':'energybars','ch08-8.4-2':'coenzyme','ch08-8.4-3':'signal',
 'ch09-9.0-0':'polymerase','ch09-9.0-1':'seq','ch09-9.0-2':'depth',
 'ch09-9.1-0':'steps5','ch09-9.1-1':'scissors','ch09-9.1-2':'ligase','ch09-9.1-3':'gel',
 'ch09-9.1-4':'colony','ch09-9.1-5':'sizes3','ch09-9.1-6':'plasmid','ch09-9.1-7':'mutate','ch09-9.1-8':'qpcr',
 'ch09-9.2-0':'levels','ch09-9.2-1':'omics','ch09-9.2-2':'search','ch09-9.2-3':'cell',
 'ch09-9.2-4':'network','ch09-9.2-5':'crispr',
 'ch09-9.3-0':'genomebar','ch09-9.3-1':'transcribed','ch09-9.3-2':'repeats','ch09-9.3-3':'snp',
 'ch09-9.3-4':'phylo','ch09-9.3-5':'pedigree',
 'ch24-24.1-0':'dogma','ch24-24.1-1':'sizecmp','ch24-24.1-2':'exon','ch24-24.1-3':'repeats','ch24-24.1-4':'chromosome',
 'ch24-24.2-0':'supercoil','ch24-24.2-1':'gauge','ch24-24.2-2':'nick','ch24-24.2-3':'cruciform',
 'ch24-24.2-4':'topo','ch24-24.2-5':'pill','ch24-24.2-6':'coils',
 'ch24-24.3-0':'chromatin','ch24-24.3-1':'charges','ch24-24.3-2':'nucleosome','ch24-24.3-3':'wrap',
 'ch24-24.3-4':'histone','ch24-24.3-5':'loops','ch24-24.3-6':'smc','ch24-24.3-7':'nucleoid',
}

ANIM_CSS = ANIM_CSS.replace("@keyframes g-scroll{", """.gl .a-flip{animation:g-flip 3s ease-in-out infinite}
.gl .a-step{animation:g-step 2.5s ease-in-out infinite}
.gl .a-needle{animation:g-needle 3.2s ease-in-out infinite}
@keyframes g-flip{0%,100%{transform:rotate(0)}50%{transform:rotate(-150deg)}}
@keyframes g-step{0%,100%{fill:var(--accent-soft)}20%{fill:var(--accent)}}
@keyframes g-needle{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}}
@keyframes g-scroll{""")
