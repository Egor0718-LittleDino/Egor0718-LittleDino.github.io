# -*- coding: utf-8 -*-
# Ch8 8.3 batch 2: chemical synthesis, PCR, sequencing
from cardfig import *

@fig('ch08-8.3-4', '化學合成:phosphoramidite 固相法')
def _():
    o = f'<circle cx="24" cy="40" r="14" fill="{L}" stroke="{M}" stroke-width="1.4"/>'
    for k in range(5):
        o += f'<circle cx="{48 + k * 16}" cy="40" r="6" fill="{AS}" stroke="{A}" stroke-width="1.4"/>'
    o += f'<rect x="124" y="33" width="20" height="14" rx="3" fill="{BS}" stroke="{B}" stroke-width="1.4"/>'
    o += t(134, 43, 'DMT', B, 7.5, 'middle', w='700')
    o += tag(24, 54, 8, 92, '固相支持物', M, 'start', 9, sub='接 3′ 端')
    o += tag(134, 33, 150, 18, 'DMT 保護 5′-OH', B, 'start', 9)
    o += arrow(48, 64, 112, 64, A) + t(80, 58, '合成方向 3′→5′', A, 8.5, 'middle')
    steps = ('① 去 DMT', '② 接上 phosphoramidite', '③ capping', '④ 碘氧化 P(III)→P(V)')
    for i, s_ in enumerate(steps):
        o += t(112, 92 + i * 13, s_, I if i != 3 else A, 8.8)
    o += f'<rect x="8" y="128" width="92" height="18" rx="4" fill="var(--bg)" stroke="{L}"/>'
    o += t(54, 141, '上限 70–80 nt', I, 9, 'middle', w='600')
    return o

@fig('ch08-8.3-5', 'PCR:三步驟循環與指數放大')
def _():
    o = f'<path d="M 8 20 H 40 V 70 H 74 V 44 H 108 V 20 H 140" fill="none" stroke="{B}" stroke-width="2"/>'
    o += tag(24, 20, 24, 10, '① 變性 ~95 °C', B, 'start', 8.5)
    o += tag(57, 70, 30, 88, '② 黏合 引子', A, 'start', 8.5)
    o += tag(91, 44, 112, 58, '③ 延伸 72 °C', G, 'start', 8.5)
    for k, h in enumerate((4, 8, 16, 32)):
        o += f'<rect x="{150 + k * 21}" y="{86 - h}" width="15" height="{h}" rx="2" fill="{A}" fill-opacity=".55"/>'
    o += tag(213, 54, 232, 30, '每輪 ×2', A, 'end', 9, sub='2ⁿ 指數')
    o += f'<line x1="8" y1="104" x2="232" y2="104" stroke="{L}"/>'
    o += t(8, 120, '四成分', I, 9, w='700') + t(56, 120, '模板 · 一對引子 · dNTP · Taq', M, 8.5)
    o += t(8, 140, '應用', I, 9, w='700') + t(56, 140, 'STR 鑑識', A, 9, w='600')
    return o

@fig('ch08-8.3-6', '定序:Sanger 由下往上讀互補股;Illumina 短讀、SMRT 長讀')
def _():
    o = ''
    lanes = ('A', 'C', 'G', 'T')
    bands = {'A': (32, 104), 'C': (56,), 'G': (80, 116), 'T': (44, 68, 92)}
    for i, b in enumerate(lanes):
        x = 12 + i * 22
        o += f'<rect x="{x}" y="22" width="18" height="108" rx="2" fill="{L}" fill-opacity=".4"/>'
        o += t(x + 9, 16, 'dd' + b, M, 7.5, 'middle', mono=True)
        for y in bands[b]:
            o += f'<rect x="{x + 2}" y="{y}" width="14" height="4" rx="1" fill="{A}"/>'
    o += arrow(100, 126, 100, 32, B)
    o += tag(100, 80, 110, 62, '由下往上讀', B, 'start', 9, sub='= 互補股 5′→3′')
    o += tag(56, 104, 110, 104, 'ddNTP 缺 3′-OH', A, 'start', 9, sub='→ 鏈終止')
    o += t(160, 16, 'NGS 讀長', I, 9, w='700')
    o += f'<rect x="160" y="22" width="18" height="7" rx="2" fill="{G}"/>' + t(182, 29, 'Illumina 短', G, 8.5)
    o += f'<rect x="160" y="34" width="72" height="7" rx="2" fill="{B}" fill-opacity=".7"/>' + t(160, 52, 'SMRT 長讀', B, 8.5)
    o += t(8, 146, 'coverage = 平均覆蓋次數 · contig = 組裝出的連續段', M, 8)
    return o
