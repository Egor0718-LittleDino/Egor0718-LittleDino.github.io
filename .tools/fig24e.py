# -*- coding: utf-8 -*-
from cardfig import *

@fig('ch24-24.3-1', 'Histone:鹼性胺基酸約四分之一,H3 與 H4 最保守')
def _():
    o = t(8, 14, '胺基酸組成', I, 10, w='700')
    o += f'<rect x="8" y="22" width="56" height="18" fill="{AS}" stroke="{A}" stroke-width="1.4"/>'
    o += f'<rect x="64" y="22" width="168" height="18" fill="var(--bg)" stroke="{L}" stroke-width="1.2"/>'
    o += t(36, 35, 'Arg+Lys', A, 8.5, 'middle', w='600')
    o += tag(36, 40, 72, 58, '約 1/4 → 帶正電', A, 'start', 9.5)
    o += t(8, 84, '演化保守程度(示意)', I, 10, w='700')
    for i, (h, v, c) in enumerate((('H3', .98, G), ('H4', 1.0, G), ('H2A', .7, M), ('H2B', .66, M), ('H1', .35, M))):
        y = 92 + i * 11
        o += t(30, y + 8, h, c, 8.5, 'end', mono=True, w='600')
        o += f'<rect x="36" y="{y}" width="{v * 120:.0f}" height="8" rx="2" fill="{c}" fill-opacity=".6"/>'
    o += tag(158, 96, 172, 100, '最保守', G, 'start', 9.5, sub='H3、H4')
    return o
