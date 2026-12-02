# -*- coding: utf-8 -*-
# 24.3 batch 2: source of eukaryotic underwinding, assembly order and variants, SMC proteins
from cardfig import *

@fig('ch24-24.3-3', '真核 underwinding 的來源:ΔLk −1')
def _():
    o = t(8, 14, '① 纏上 histone', I, 9.5, w='700')
    o += f'<circle cx="44" cy="52" r="15" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
    o += f'<path d="M 8 64 C 14 30 70 26 66 54 C 62 72 34 70 34 50" fill="none" stroke="{M}" stroke-width="2"/>'
    o += tag(60, 40, 84, 30, '負超螺旋', A, 'start', 9.5, sub='被纏繞吸收')
    o += t(8, 100, '② 別處出現正超螺旋', I, 9.5, w='700')
    pts = ' L '.join(f'{14 + i * 0.6:.1f} {124 + 8 * math.sin(i / 10 * 2 * math.pi):.1f}' for i in range(0, 121))
    o += f'<path d="M {pts}" fill="none" stroke="{B}" stroke-width="2"/>'
    o += tag(60, 116, 92, 140, '+ 補償', B, 'start', 9.5)
    o += arrow(150, 70, 150, 98, M)
    o += t(136, 56, '③ topo 鬆掉 +', G, 9.5, w='700')
    o += f'<rect x="132" y="108" width="100" height="26" rx="6" fill="{AS}" stroke="{A}" stroke-width="1.4"/>'
    o += t(182, 126, '淨 ΔLk = −1', A, 11, 'middle', w='700')
    return o

@fig('ch24-24.3-4', '核小體組裝順序與 histone 變體')
def _():
    o = t(8, 14, '組裝順序', I, 10, w='700')
    o += f'<rect x="8" y="22" width="44" height="30" rx="8" fill="{AS}" stroke="{A}" stroke-width="1.5"/>'
    o += t(30, 41, 'H3–H4', A, 8.5, 'middle', w='600')
    o += t(30, 64, '① (H3–H4)₂', A, 8.5, 'middle')
    o += arrow(56, 37, 74, 37, M)
    o += f'<rect x="78" y="22" width="44" height="30" rx="8" fill="{GS}" stroke="{G}" stroke-width="1.5"/>'
    o += t(100, 41, 'H2A–H2B', G, 8.5, 'middle', w='600')
    o += t(100, 64, '② 再加 ×2', G, 8.5, 'middle')
    o += t(132, 30, 'CAF1(接 PCNA)', M, 8.5)
    o += t(132, 44, 'ASF1', M, 8.5)
    o += t(132, 58, '負責遞送', M, 8.5)
    o += f'<line x1="8" y1="76" x2="232" y2="76" stroke="{L}" stroke-width="1"/>'
    o += t(8, 94, '變體', I, 10, w='700')
    for i, (v, note, c) in enumerate((('H3.3', '活躍轉錄區', A), ('H2AZ', '啟動子附近', A),
                                       ('H2AX', 'Ser139 磷酸化 → DNA 斷裂', B), ('CENPA', 'centromere', G))):
        y = 108 + i * 12
        o += t(44, y, v, c, 9, mono=True, w='600') + t(84, y, note, M, 8.5)
    return o

@fig('ch24-24.3-6', 'SMC:cohesin 綁姊妹、condensin 凝縮、separase 切 cohesin')
def _():
    o = ds(8, 120, 30, M, 8)
    for x in (36, 84):
        o += f'<ellipse cx="{x}" cy="34" rx="7" ry="13" fill="none" stroke="{A}" stroke-width="2.6"/>'
    o += tag(84, 21, 136, 18, 'cohesin', A, 'start', sub='SMC1–3 · 綁住姊妹')
    o += f'<path d="M 8 92 C 16 70 26 110 34 90 C 42 70 52 110 60 90 C 68 70 78 110 86 92" fill="none" stroke="{M}" stroke-width="2"/>'
    o += f'<ellipse cx="47" cy="91" rx="24" ry="14" fill="none" stroke="{G}" stroke-width="2.4"/>'
    o += tag(71, 91, 136, 82, 'condensin', G, 'start', sub='SMC2–4 · 凝縮')
    o += f'<rect x="8" y="122" width="224" height="22" rx="5" fill="{BS}"/>'
    o += t(16, 137, '後期:separase 切斷 cohesin → 姊妹分開', B, 9.5, w='600')
    return o
