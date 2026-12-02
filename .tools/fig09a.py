# -*- coding: utf-8 -*-
# Ch9 batch 1: 9.0 review + cloning overview
from cardfig import *

@fig('ch09-9.0-0', '聚合酶只能把核苷酸加到 primer 的 3′ 端')
def _():
    o = f'<line x1="8" y1="76" x2="232" y2="76" stroke="{M}" stroke-width="2.4" stroke-opacity=".6"/>'
    o += t(8, 94, '3′', M, 9, mono=True) + t(226, 94, '5′', M, 9, mono=True) + t(120, 94, '模板股', M, 8.5, 'middle')
    o += f'<line x1="40" y1="66" x2="120" y2="66" stroke="{A}" stroke-width="2.6"/>'
    o += t(34, 60, '5′', A, 9, 'end', mono=True)
    o += f'<ellipse cx="136" cy="62" rx="16" ry="14" fill="{GS}" stroke="{G}" stroke-width="1.6"/>'
    o += t(136, 66, 'pol', G, 8.5, 'middle', w='700')
    o += f'<circle cx="170" cy="40" r="6" fill="{AS}" stroke="{A}" stroke-width="1.4"/>'
    o += arrow(164, 44, 148, 53, A, 1.2)
    o += tag(120, 66, 150, 120, 'primer 的 3′-OH', A, 'start', 9.5, sub='新核苷酸只接這裡')
    o += tag(170, 34, 184, 20, 'dNTP', A, 'start', 9.5)
    o += cross(40, 66, 5) + tag(40, 72, 8, 124, '5′ 端不能延長', B, 'start', 9)
    return o

@fig('ch09-9.0-1', 'Sanger 與兩種 NGS 的終止或讀取方式')
def _():
    o = t(8, 14, 'Sanger', I, 10, w='700')
    o += f'<line x1="8" y1="34" x2="70" y2="34" stroke="{A}" stroke-width="2.4"/>'
    o += f'<circle cx="78" cy="34" r="6" fill="{BS}" stroke="{B}" stroke-width="1.4"/>' + t(78, 37, 'dd', B, 7, 'middle', w='700')
    o += tag(84, 34, 96, 40, 'ddNTP 缺 3′-OH', B, 'start', 9, sub='接上即終止')
    o += f'<line x1="8" y1="64" x2="232" y2="64" stroke="{L}"/>'
    o += t(8, 80, 'Illumina', G, 10, w='700')
    o += f'<path d="M 30 106 a 14 14 0 1 1 1 0" fill="none" stroke="{G}" stroke-width="1.6"/><polygon points="31,106 36,102 36,110" fill="{G}"/>'
    o += tag(44, 96, 56, 92, 'reversible terminator', G, 'start', 9, sub='每輪一個鹼基,去保護再繼續')
    o += t(8, 134, 'SMRT', A, 10, w='700')
    o += f'<rect x="50" y="122" width="182" height="8" rx="3" fill="{A}" fill-opacity=".55"/>'
    o += tag(232, 126, 232, 146, '長讀 30–40 kb', A, 'end', 9)
    return o

@fig('ch09-9.0-2', 'Sequencing depth 與 contig')
def _():
    reads = ((14, 60, 0), (40, 86, 1), (70, 56, 2), (96, 72, 0), (130, 64, 1), (150, 70, 2), (178, 54, 3))
    o = ''
    for x, w, r in reads:
        o += f'<rect x="{x}" y="{14 + r * 10}" width="{w}" height="6" rx="2" fill="{A}" fill-opacity=".55"/>'
    o += f'<line x1="120" y1="10" x2="120" y2="56" stroke="{B}" stroke-dasharray="3 2"/>'
    o += tag(120, 56, 132, 62, '這一點被讀 3 次', B, 'start', 9)
    o += t(132, 74, 'depth = 平均覆蓋次數', I, 9, w='600')
    o += arrow(120, 82, 120, 100, M) + t(128, 96, '組裝', M, 8.5)
    o += f'<rect x="14" y="106" width="218" height="12" rx="4" fill="{GS}" stroke="{G}" stroke-width="1.4"/>'
    o += tag(60, 118, 60, 140, 'contig', G, 'start', 10, sub='')
    o += t(110, 140, '= 組裝出的長連續序列', M, 9)
    return o

@fig('ch09-9.1-0', 'DNA cloning 五步驟')
def _():
    o = f'<circle cx="26" cy="40" r="16" fill="none" stroke="{M}" stroke-width="2.2"/>'
    o += t(26, 70, '① vector', I, 8.5, 'middle', w='600')
    o += f'<rect x="56" y="34" width="28" height="10" rx="2" fill="{AS}" stroke="{A}" stroke-width="1.4"/>'
    o += t(70, 70, '② 片段', A, 8.5, 'middle', w='600')
    o += arrow(88, 40, 104, 40, M)
    o += f'<circle cx="126" cy="40" r="16" fill="none" stroke="{M}" stroke-width="2.2"/>'
    o += f'<path d="M 126 24 A 16 16 0 0 1 142 40" fill="none" stroke="{A}" stroke-width="4"/>'
    o += tag(142, 36, 158, 24, '③ ligase 接合', A, 'start', 9)
    o += arrow(126, 60, 126, 82, M)
    o += f'<rect x="96" y="88" width="60" height="26" rx="13" fill="{AS}" fill-opacity=".4" stroke="{M}" stroke-width="1.4"/>'
    o += f'<circle cx="114" cy="101" r="5" fill="none" stroke="{A}" stroke-width="1.6"/>'
    o += tag(156, 101, 168, 98, '④ 送進細菌', I, 'start', 9, sub='transformation')
    o += f'<ellipse cx="60" cy="128" rx="34" ry="14" fill="none" stroke="{M}" stroke-width="1.4"/>'
    for x, y, c in ((46, 126, A), (60, 132, None), (74, 124, A)):
        o += f'<circle cx="{x}" cy="{y}" r="4" fill="{c or P}" stroke="{A if c else M}" stroke-width="1.2"/>'
    o += tag(94, 128, 168, 136, '⑤ 篩選', G, 'start', 9, sub='挑出正確的菌')
    return o
