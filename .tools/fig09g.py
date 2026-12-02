# -*- coding: utf-8 -*-
# Ch9 9.2 batch 1
from cardfig import *

@fig('ch09-9.2-0', '探究功能的三個層次:由粗到細')
def _():
    rows = (('phenotypic', '個體的外顯表型', '看得到但不知機制', B, 124),
            ('cellular', '細胞的行為改變', '範圍縮小', A, 96),
            ('molecular', '分子的直接作用', '真正的機制', G, 70))
    o = ''
    for i, (n, d, note, c, w) in enumerate(rows):
        y = 24 + i * 40
        x = 8 + (120 - w) / 2
        o += f'<rect x="{x:.0f}" y="{y}" width="{w}" height="26" rx="6" fill="{"var(--bg)" if c == B else (AS if c == A else GS)}" stroke="{c}" stroke-width="1.5"/>'
        o += t(68, y + 17, n, c, 9.5, 'middle', w='700')
        o += tag(68 + w / 2, y + 13, 140, y + 12, d, I, 'start', 9, sub=note)
        if i < 2:
            o += arrow(68, y + 28, 68, y + 38, M, 1.2)
    o += t(8, 146, '排查順序:先看表型,再往下縮到分子', M, 8.5)
    return o

@fig('ch09-9.2-1', 'Genome 是定值,transcriptome 與 proteome 是快照')
def _():
    o = f'<rect x="8" y="22" width="60" height="98" rx="8" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
    o += t(38, 66, 'genome', A, 10, 'middle', w='700')
    o += t(38, 82, '每個細胞', M, 8.5, 'middle') + t(38, 94, '都一樣', M, 8.5, 'middle')
    o += t(38, 136, '定值', A, 9.5, 'middle', w='700') + t(38, 148, '一輩子不變', M, 8.5, 'middle')
    o += f'<line x1="38" y1="120" x2="38" y2="128" stroke="{A}" stroke-width="1"/>'
    for i, (n, c, hs) in enumerate((('transcriptome', G, (16, 30, 10, 24)), ('proteome', B, (26, 12, 22, 18)))):
        y = 40 + i * 58
        o += t(150, y - 18, n, c, 9.5, 'middle', w='700')
        for k, h in enumerate(hs):
            o += f'<rect x="{112 + k * 18}" y="{y + 20 - h}" width="13" height="{h}" rx="2" fill="{c}" fill-opacity=".55"/>'
        o += f'<line x1="108" y1="{y + 20}" x2="192" y2="{y + 20}" stroke="{L}"/>'
    o += t(206, 40, '某一刻', I, 9, 'middle', w='600')
    o += t(206, 52, '的快照', I, 9, 'middle', w='600')
    o += t(206, 100, '會隨時間', M, 8.5, 'middle') + t(206, 112, '與處理改變', M, 8.5, 'middle')
    return o

@fig('ch09-9.2-2', 'Similarity:ortholog 跨物種、paralog 同物種、synteny')
def _():
    o = t(8, 14, 'ortholog', A, 9.5, w='700') + t(64, 14, '跨物種的同一基因', M, 8.5)
    o += f'<rect x="8" y="22" width="80" height="14" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.3"/>'
    o += f'<rect x="8" y="42" width="80" height="14" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.3"/>'
    o += t(96, 33, '人', M, 8.5) + t(96, 53, '鼠', M, 8.5)
    o += f'<line x1="48" y1="36" x2="48" y2="42" stroke="{A}" stroke-width="1.2" stroke-dasharray="2 2"/>'
    o += f'<line x1="8" y1="68" x2="232" y2="68" stroke="{L}"/>'
    o += t(8, 84, 'paralog', G, 9.5, w='700') + t(60, 84, '同物種內的複製品', M, 8.5)
    o += f'<rect x="8" y="92" width="44" height="14" rx="3" fill="{GS}" stroke="{G}" stroke-width="1.3"/>'
    o += f'<rect x="60" y="92" width="44" height="14" rx="3" fill="{GS}" stroke="{G}" stroke-width="1.3"/>'
    o += t(112, 103, '同一物種', M, 8.5)
    o += f'<line x1="8" y1="118" x2="232" y2="118" stroke="{L}"/>'
    o += t(8, 134, 'synteny', I, 9.5, w='700')
    for k in range(4):
        o += f'<rect x="{62 + k * 18}" y="126" width="14" height="7" rx="2" fill="{A}" fill-opacity=".6"/>'
        o += f'<rect x="{62 + k * 18}" y="139" width="14" height="7" rx="2" fill="{A}" fill-opacity=".6"/>'
    o += t(142, 138, '連基因順序都保留', M, 8.5)
    o += t(142, 126, '工具:BLAST、annotation', M, 8.5)
    return o
