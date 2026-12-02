# -*- coding: utf-8 -*-
# Ch8 8.2 batch 2
from cardfig import *
from fig08a import hexagon

def mini_helix(cx, y0, h, amp, period, right=True, zig=False, col=M):
    s = 1 if right else -1
    def path(ph):
        pts = []
        for i in range(0, h + 1, 2):
            x = cx + amp * math.sin(s * 2 * math.pi * i / period + ph)
            if zig:
                x += 3 * (1 if (i // 4) % 2 else -1)
            pts.append(f'{x:.1f} {y0 + i}')
        return 'M ' + ' L '.join(pts)
    return (f'<path d="{path(0)}" fill="none" stroke="{col}" stroke-width="2"/>'
            f'<path d="{path(math.pi)}" fill="none" stroke="{col}" stroke-width="1.7" stroke-opacity=".5"/>')

@fig('ch08-8.2-4', 'A、B、Z 三種構型的比較')
def _():
    o = ''
    cols = ((40, 'A-DNA', True, False, 24, 12, M, '右旋 · 11 bp', '缺水'),
            (120, 'B-DNA', True, False, 34, 10, M, '右旋 · 10.5 bp', '生理條件'),
            (200, 'Z-DNA', False, True, 44, 9, B, '左旋 · 12 bp', 'CG 交替'))
    for cx, n, right, zig, per, amp, c, l1, l2 in cols:
        o += mini_helix(cx, 8, 74, amp, per, right, zig, c)
        o += t(cx, 100, n, c, 10, 'middle', w='700')
        o += t(cx, 114, l1, I, 8.8, 'middle')
        o += t(cx, 127, l2, M, 8.5, 'middle')
    o += t(200, 141, 'purine 呈 syn', B, 8.5, 'middle')
    o += tag(188, 50, 176, 40, '鋸齒骨架', B, 'end', 9)
    return o

@fig('ch08-8.2-5', '特殊結構:hairpin、cruciform、triplex、G tetraplex')
def _():
    o = t(8, 14, 'palindrome', A, 9.5, w='700')
    o += f'<line x1="8" y1="58" x2="40" y2="58" stroke="{A}" stroke-width="2"/><line x1="64" y1="58" x2="96" y2="58" stroke="{A}" stroke-width="2"/>'
    o += f'<path d="M 40 58 V 34 A 12 12 0 0 1 64 34 V 58" fill="none" stroke="{A}" stroke-width="2"/>'
    for y in (40, 48, 56):
        o += f'<line x1="40" y1="{y - 6}" x2="64" y2="{y - 6}" stroke="{I}" stroke-opacity=".25"/>'
    o += tag(52, 22, 104, 26, 'hairpin(單股)', A, 'start', 9)
    o += t(104, 46, 'cruciform(雙股)', A, 9) + t(104, 60, 'mirror repeat 不行', B, 8.5)
    o += f'<line x1="8" y1="74" x2="232" y2="74" stroke="{L}" stroke-width="1"/>'
    for k, y in enumerate((92, 102, 112)):
        o += f'<line x1="8" y1="{y}" x2="96" y2="{y}" stroke="{G if k == 2 else M}" stroke-width="2"/>'
    for x in (22, 44, 66, 88):
        o += f'<line x1="{x}" y1="104" x2="{x}" y2="110" stroke="{G}" stroke-width="1.4" stroke-dasharray="2 1"/>'
    o += tag(56, 112, 30, 138, 'triplex', G, 'start', 9.5, sub='Hoogsteen 配對 · 低 pH')
    for (dx, dy) in ((0, 0), (22, 0), (0, 22), (22, 22)):
        o += f'<rect x="{128 + dx}" y="{90 + dy}" width="16" height="16" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.4"/>'
        o += t(136 + dx, 102 + dy, 'G', A, 9, 'middle', w='700')
    o += f'<circle cx="147" cy="109" r="3" fill="{B}"/>'
    o += tag(166, 98, 176, 100, 'G tetraplex', A, 'start', 9, sub='K⁺ 在中央')
    return o

@fig('ch08-8.2-6', 'mRNA:細菌 polycistronic、真核 monocistronic')
def _():
    o = t(8, 14, '細菌 · polycistronic', A, 9.5, w='700')
    o += f'<line x1="8" y1="34" x2="232" y2="34" stroke="{M}" stroke-width="2"/>'
    for k, x in enumerate((24, 92, 160)):
        o += f'<rect x="{x}" y="26" width="52" height="16" rx="3" fill="{[AS, GS, BS][k]}" stroke="{[A, G, B][k]}" stroke-width="1.4"/>'
        o += arrow(x + 26, 44, x + 26, 60, M, 1.1)
        o += f'<circle cx="{x + 26}" cy="68" r="6" fill="{[AS, GS, BS][k]}" stroke="{[A, G, B][k]}" stroke-width="1.4"/>'
    o += tag(170, 68, 196, 80, '3 種蛋白', I, 'start', 9)
    o += f'<line x1="8" y1="94" x2="232" y2="94" stroke="{L}" stroke-width="1"/>'
    o += t(8, 112, '真核 · monocistronic', G, 9.5, w='700')
    o += f'<line x1="8" y1="128" x2="232" y2="128" stroke="{M}" stroke-width="2"/>'
    o += f'<rect x="60" y="120" width="90" height="16" rx="3" fill="{GS}" stroke="{G}" stroke-width="1.4"/>'
    o += tag(150, 128, 166, 146, '1 條 mRNA = 1 種', G, 'start', 9)
    return o

@fig('ch08-8.2-7', 'RNA:hairpin、G–U 配對、A-form 與 ribozyme')
def _():
    o = f'<path d="M 40 140 V 46 A 16 16 0 0 1 72 46 V 140" fill="none" stroke="{G}" stroke-width="2.2"/>'
    for k, y in enumerate(range(60, 136, 12)):
        wob = (k == 3)
        o += f'<line x1="42" y1="{y}" x2="70" y2="{y}" stroke="{B if wob else I}" stroke-opacity="{1 if wob else .25}" stroke-width="{2 if wob else 1.3}"/>'
    o += tag(70, 96, 90, 96, 'G–U 也能配', B, 'start', 9.5)
    o += tag(56, 30, 90, 22, 'loop', G, 'start', 9.5, sub='hairpin 最常見')
    o += tag(72, 120, 90, 128, '雙股 = A-form', A, 'start', 9.5)
    o += f'<rect x="150" y="40" width="82" height="46" rx="6" fill="var(--bg)" stroke="{L}"/>'
    o += t(158, 56, 'ribozyme', I, 9.5, w='700')
    o += t(158, 70, 'RNase P', M, 8.5) + t(158, 82, 'hammerhead', M, 8.5)
    o += t(150, 104, '自我剪接 intron', M, 8.5)
    return o
