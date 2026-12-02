# -*- coding: utf-8 -*-
# Ch9 9.1-1 restriction enzymes: cut geometry rather than spelled-out sequences
from cardfig import *

@fig('ch09-9.1-1', '限制酶:辨識位點、黏性末端與平滑末端')
def _():
    o = t(8, 14, '黏性末端 · 交錯切', A, 9.5, w='700')
    o += f'<line x1="8" y1="34" x2="52" y2="34" stroke="{A}" stroke-width="2.6"/>'
    o += f'<line x1="8" y1="44" x2="78" y2="44" stroke="{A}" stroke-width="2.6" stroke-opacity=".55"/>'
    o += f'<line x1="86" y1="34" x2="150" y2="34" stroke="{A}" stroke-width="2.6"/>'
    o += f'<line x1="112" y1="44" x2="150" y2="44" stroke="{A}" stroke-width="2.6" stroke-opacity=".55"/>'
    o += tag(66, 44, 24, 66, '突出的單股尾', A, 'start', 9, sub='可互相黏合')
    o += t(158, 32, 'EcoRI、BamHI', I, 8.8) + t(158, 44, 'HindIII、PstI', I, 8.8)
    o += f'<line x1="8" y1="78" x2="232" y2="78" stroke="{L}"/>'
    o += t(8, 94, '平滑末端 · 正中切', G, 9.5, w='700')
    o += f'<line x1="8" y1="114" x2="70" y2="114" stroke="{G}" stroke-width="2.6"/>'
    o += f'<line x1="8" y1="124" x2="70" y2="124" stroke="{G}" stroke-width="2.6" stroke-opacity=".55"/>'
    o += f'<line x1="86" y1="114" x2="150" y2="114" stroke="{G}" stroke-width="2.6"/>'
    o += f'<line x1="86" y1="124" x2="150" y2="124" stroke="{G}" stroke-width="2.6" stroke-opacity=".55"/>'
    o += tag(78, 119, 24, 146, '兩股切齊', G, 'start', 9)
    o += t(158, 112, 'PvuII、EcoRV', I, 8.8) + t(158, 124, 'HaeIII', I, 8.8)
    return o
