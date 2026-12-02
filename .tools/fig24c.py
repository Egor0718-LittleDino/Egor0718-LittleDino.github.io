# -*- coding: utf-8 -*-
# 24.3 batch 1: chromatin, nucleosome, higher-order structure, bacterial nucleoid
from cardfig import *

@fig('ch24-24.3-0', 'Chromatin 的組成與 G0')
def _():
    o = t(8, 16, 'chromatin 組成', I, 10, w='700')
    x = 8
    for w, lab, f, c in ((100, 'DNA', AS, A), (100, '蛋白', GS, G), (14, '', BS, B)):
        o += f'<rect x="{x}" y="24" width="{w}" height="22" fill="{f}" stroke="{c}" stroke-width="1.4"/>'
        if lab:
            o += t(x + w / 2, 39, lab, c, 10, 'middle', w='600')
        x += w
    o += tag(215, 46, 232, 66, 'RNA', B, 'end', 9.5)
    o += t(8, 64, 'DNA 與蛋白約等重', M, 9)
    cx, cy, r = 52, 112, 24
    o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{M}" stroke-width="5" stroke-opacity=".35"/>'
    for i, s_ in enumerate(('G1', 'S', 'G2', 'M')):
        a = math.radians(-45 + i * 90)
        o += t(cx + 13 * math.cos(a), cy + 13 * math.sin(a) + 3, s_, M, 8, 'middle', mono=True)
    o += f'<line x1="{cx + r}" y1="{cy}" x2="{cx + r + 24}" y2="{cy}" stroke="{A}" stroke-width="2"/>'
    o += f'<circle cx="{cx + r + 33}" cy="{cy}" r="9" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
    o += t(cx + r + 33, cy + 3, 'G0', A, 8.5, 'middle', w='700')
    o += tag(cx + r + 42, cy, 136, 104, '分化細胞', A, 'start', 9.5, sub='多停在 G0')
    return o

@fig('ch24-24.3-2', 'Nucleosome:核心八聚體、146 bp、linker 與 H1')
def _():
    o = f'<path d="M 4 96 L 52 96" fill="none" stroke="{M}" stroke-width="2.2"/>'
    o += f'<path d="M 128 96 L 176 96" fill="none" stroke="{M}" stroke-width="2.2"/>'
    o += f'<circle cx="90" cy="72" r="26" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
    o += f'<path d="M 52 96 C 40 60 70 38 98 42 C 126 46 124 92 96 98 C 74 102 66 80 82 66 C 96 54 118 66 128 96" fill="none" stroke="{M}" stroke-width="2.2"/>'
    o += f'<rect x="120" y="88" width="14" height="14" rx="3" fill="{BS}" stroke="{B}" stroke-width="1.4"/>'
    o += tag(90, 60, 140, 16, '核心八聚體', A, sub='(H2A·H2B·H3·H4)×2')
    o += tag(64, 46, 52, 16, '146 bp', I, 'end', sub='纏 1.67 圈')
    o += tag(127, 95, 182, 66, 'H1', B, 'start', sub='在 linker')
    o += tag(160, 96, 182, 112, 'linker DNA', M, 'start', 9.5)
    o += f'<path d="M 4 128 v -6 M 4 125 H 176 M 176 128 v -6" fill="none" stroke="{M}" stroke-width="1"/>'
    o += t(90, 142, '重複單位約 200 bp', M, 9, 'middle')
    return o

@fig('ch24-24.3-5', '高階結構:scaffold loop → TAD → compartment → territory')
def _():
    o = f'<line x1="8" y1="62" x2="128" y2="62" stroke="{L}" stroke-width="6" stroke-linecap="round"/>'
    for k, x in enumerate((14, 52, 90)):
        o += f'<path d="M {x} 62 C {x} 14 {x + 30} 14 {x + 30} 62" fill="none" stroke="{A}" stroke-width="2"/>'
        o += f'<circle cx="{x}" cy="62" r="3.4" fill="{G}"/><circle cx="{x + 30}" cy="62" r="3.4" fill="{G}"/>'
    o += tag(67, 22, 140, 14, 'loop / TAD', A, sub='~800 kb')
    o += tag(120, 62, 140, 44, 'CTCF · cohesin', G, 'start', 9.5, sub='定錨在環基部')
    o += tag(126, 64, 140, 78, 'scaffold', M, 'start', 9.5, sub='topo II')
    o += f'<circle cx="44" cy="118" r="26" fill="none" stroke="{M}" stroke-width="1.4"/>'
    for (x, y, rr, c) in ((34, 110, 10, AS), (54, 110, 9, GS), (42, 128, 9, BS)):
        o += f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{c}" stroke="none"/>'
    o += tag(54, 110, 92, 112, 'territory', I, 'start', 9.5, sub='每條染色體一塊')
    o += t(168, 130, 'Xist lncRNA', B, 9.5, w='600') + t(168, 143, '→ Barr body', B, 9)
    return o

@fig('ch24-24.3-7', '細菌 nucleoid:約 500 個 domain,HU 動態結合')
def _():
    o = f'<rect x="8" y="30" width="140" height="74" rx="37" fill="{AS}" fill-opacity=".35" stroke="{M}" stroke-width="1.6"/>'
    for k in range(6):
        cx = 30 + k * 19
        cy = 67 + (-1) ** k * 10
        o += f'<circle cx="{cx}" cy="{cy}" r="10" fill="none" stroke="{A}" stroke-width="1.6"/>'
    for (x, y) in ((40, 77), (78, 77), (116, 77)):
        o += f'<circle cx="{x}" cy="{y}" r="3.2" fill="{G}"/>'
    o += tag(87, 57, 158, 32, 'domain', A, 'start', sub='~500 個 × 10 kb')
    o += tag(116, 77, 160, 84, 'HU', G, 'start', sub='動態結合')
    o += t(8, 128, '沒有核膜,DNA 集中在 nucleoid', M, 9)
    return o
