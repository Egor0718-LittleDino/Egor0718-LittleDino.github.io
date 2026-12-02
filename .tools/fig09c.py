# -*- coding: utf-8 -*-
# Ch9 9.1: ligase, insert sources, transformation and selection, vectors
from cardfig import *

@fig('ch09-9.1-2', 'DNA ligase 三步驟封住缺口')
def _():
    o = f'<line x1="8" y1="40" x2="104" y2="40" stroke="{A}" stroke-width="2.4"/>'
    o += f'<line x1="120" y1="40" x2="232" y2="40" stroke="{A}" stroke-width="2.4"/>'
    o += f'<line x1="8" y1="48" x2="232" y2="48" stroke="{M}" stroke-width="2.4" stroke-opacity=".55"/>'
    o += tag(104, 40, 92, 18, '3′-OH', G, 'end', 9.5)
    o += tag(120, 40, 132, 18, '5′-P', B, 'start', 9.5)
    steps = (('①', '酵素接上 AMP', 'AMP 來自 ATP 或 NAD⁺'),
             ('②', 'AMP 轉到 5′-P', '把磷酸活化'),
             ('③', '3′-OH 攻擊', '趕走 AMP,缺口封住'))
    for i, (n, a, b) in enumerate(steps):
        y = 76 + i * 24
        o += f'<circle cx="16" cy="{y - 4}" r="8" fill="{AS}" stroke="{A}" stroke-width="1.3"/>'
        o += t(16, y, n[0] if False else str(i + 1), A, 9, 'middle', w='700')
        o += t(30, y, a, I, 9.5, w='600') + t(124, y, b, M, 8.5)
    return o

@fig('ch09-9.1-3', '片段的三種來源與 cDNA library')
def _():
    o = ''
    rows = ((24, '基因體 DNA', '含 intron', M), (60, 'PCR 產物', '指定區段', A))
    for y, n, d, c in rows:
        o += f'<rect x="8" y="{y - 10}" width="70" height="20" rx="4" fill="var(--bg)" stroke="{c}" stroke-width="1.3"/>'
        o += t(43, y + 4, n, c, 9, 'middle', w='600') + t(84, y + 4, d, M, 8.5)
    o += f'<rect x="8" y="88" width="44" height="20" rx="4" fill="{GS}" stroke="{G}" stroke-width="1.3"/>'
    o += t(30, 102, 'mRNA', G, 9, 'middle', w='700')
    o += arrow(54, 98, 100, 98, G)
    o += t(77, 90, 'RT', G, 8.5, 'middle', w='700')
    o += f'<rect x="102" y="88" width="44" height="20" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.3"/>'
    o += t(124, 102, 'cDNA', A, 9, 'middle', w='700')
    o += tag(77, 98, 60, 132, 'reverse transcriptase', G, 'start', 8.5)
    o += tag(146, 98, 160, 80, '沒有 intron', A, 'start', 9, sub='細菌才表現得出')
    o += arrow(146, 106, 178, 124, M)
    o += t(180, 132, 'cDNA library', I, 9, w='600')
    return o

@fig('ch09-9.1-4', '導入與兩層篩選;pBR322 的正負篩選')
def _():
    o = t(8, 14, '導入', I, 9.5, w='700')
    o += t(8, 28, '熱休克(>15 kb 效率差)', M, 8.5) + t(8, 40, '或 electroporation', M, 8.5)
    for cx, lab, sub, cols in ((150, 'Amp 盤', 'selectable', (A, A, A)), (206, 'X-gal', 'screenable', (A, None, None))):
        o += f'<ellipse cx="{cx}" cy="28" rx="24" ry="16" fill="none" stroke="{M}" stroke-width="1.4"/>'
        for (dx, dy), c in zip(((-8, -4), (6, -6), (0, 7)), cols):
            o += f'<circle cx="{cx + dx}" cy="{28 + dy}" r="4" fill="{c or P}" stroke="{A if c else M}" stroke-width="1.2"/>'
    o += arrow(176, 28, 180, 28, M)
    o += t(150, 56, '決定生死', A, 8.5, 'middle', w='600') + t(206, 56, '白 = 有插入', A, 8.5, 'middle', w='600')
    o += f'<line x1="8" y1="70" x2="232" y2="70" stroke="{L}"/>'
    o += t(8, 86, 'pBR322', I, 9.5, w='700')
    o += f'<circle cx="52" cy="116" r="22" fill="none" stroke="{M}" stroke-width="2"/>'
    o += f'<path d="M 30 116 A 22 22 0 0 1 52 94" fill="none" stroke="{B}" stroke-width="5"/>'
    o += f'<path d="M 74 116 A 22 22 0 0 1 52 138" fill="none" stroke="{G}" stroke-width="5"/>'
    o += f'<circle cx="37" cy="100" r="3.4" fill="{I}"/>'
    o += tag(30, 110, 8, 146, 'AmpR', B, 'start', 9)
    o += tag(37, 100, 84, 92, 'PstI 切在 AmpR 內', I, 'start', 9)
    o += tag(70, 128, 98, 130, 'TetR', G, 'start', 9)
    o += t(130, 112, '插入成功 →', M, 8.5) + t(130, 126, 'Tet 盤長、Amp 盤不長', A, 8.5, w='600')
    return o

@fig('ch09-9.1-5', '三種 vector:plasmid、BAC、YAC')
def _():
    o = f'<circle cx="22" cy="30" r="12" fill="none" stroke="{M}" stroke-width="2"/>'
    o += t(42, 26, 'plasmid', I, 9.5, w='700') + t(42, 38, '小片段', M, 8.5)
    o += f'<circle cx="150" cy="30" r="20" fill="none" stroke="{M}" stroke-width="2"/>'
    o += f'<path d="M 150 10 A 20 20 0 0 1 170 30" fill="none" stroke="{A}" stroke-width="4"/>'
    o += f'<path d="M 132 40 A 20 20 0 0 1 135 18" fill="none" stroke="{G}" stroke-width="4"/>'
    o += tag(170, 26, 178, 14, 'CamR + lacZ', A, 'start', 8.5)
    o += tag(132, 34, 96, 46, 'par', G, 'end', 8.5)
    o += t(178, 44, 'BAC', I, 9.5, w='700') + t(178, 56, '100–300 kb', M, 8.5)
    o += t(8, 84, 'YAC(線性)', I, 9.5, w='700')
    parts = (('TEL', G, 24), ('X', M, 18), ('ori', A, 24), ('CEN', B, 26), ('Y', M, 18), ('TEL', G, 24))
    x = 8
    for n, c, w in parts:
        o += f'<rect x="{x}" y="94" width="{w}" height="18" rx="3" fill="var(--bg)" stroke="{c}" stroke-width="1.4"/>'
        o += t(x + w / 2, 107, n, c, 8.5, 'middle', w='700')
        x += w + 4
    o += tag(x - 15, 112, 150, 132, '>150 kb 穩定', A, 'start', 9, sub='<100 kb 會流失')
    return o
