# -*- coding: utf-8 -*-
# Ch9 9.2 batch 2
from cardfig import *

@fig('ch09-9.2-3', 'Amount 與 Location 各用什麼工具')
def _():
    o = t(8, 14, 'Amount · 量多少', A, 9.5, w='700')
    o += f'<rect x="8" y="22" width="88" height="20" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.3"/>'
    o += t(52, 36, 'RNA-Seq', A, 9, 'middle', w='600') + t(102, 36, '整群細胞的平均', M, 8.5)
    o += f'<rect x="8" y="46" width="88" height="20" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.3"/>'
    o += t(52, 60, 'scRNA-Seq', A, 9, 'middle', w='600') + t(102, 60, '單一細胞逐顆看', M, 8.5)
    o += f'<line x1="8" y1="78" x2="232" y2="78" stroke="{L}"/>'
    o += t(8, 94, 'Location · 在哪裡', G, 9.5, w='700')
    o += f'<ellipse cx="40" cy="120" rx="28" ry="17" fill="{GS}" fill-opacity=".5" stroke="{G}" stroke-width="1.4"/>'
    o += f'<circle cx="33" cy="120" r="8" fill="none" stroke="{M}" stroke-width="1.2"/>'
    o += f'<circle cx="56" cy="114" r="4.5" fill="{G}"/>'
    o += tag(56, 114, 84, 112, 'GFP 融合', G, 'start', 9, sub='活細胞就能看')
    o += tag(40, 137, 84, 140, '免疫螢光:要固定', B, 'start', 9)
    o += t(8, 150, 'epitope tag:沒抗體時改標小標籤', M, 8)
    return o

@fig('ch09-9.2-4', 'Connection:純化法看既有複合體,two-hybrid 測特定兩者')
def _():
    o = t(8, 14, '純化法 · 看「既有的」複合體', A, 9.5, w='700')
    chain = (('Protein A', A, 52), ('IgG 柱', M, 40), ('TEV 切', B, 40), ('calmodulin 柱', M, 72))
    x = 8
    for i, (n, c, w) in enumerate(chain):
        o += f'<rect x="{x:.0f}" y="24" width="{w:.0f}" height="18" rx="4" fill="var(--bg)" stroke="{c}" stroke-width="1.3"/>'
        o += t(x + w / 2, 37, n, c, 7.6, 'middle', w='600')
        x += w + 3
        if i < 3:
            o += f'<path d="M {x - 3} 33 l 3 0" stroke="{M}" stroke-width="1"/>'
    o += t(8, 56, 'TAP tag 兩段純化 · immunoprecipitation', M, 8.5)
    o += f'<line x1="8" y1="68" x2="232" y2="68" stroke="{L}"/>'
    o += t(8, 84, 'yeast two-hybrid · 測「特定兩者」', G, 9.5, w='700')
    o += f'<rect x="20" y="98" width="42" height="20" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.3"/>'
    o += t(41, 112, 'BD', A, 9, 'middle', w='700')
    o += f'<rect x="78" y="98" width="42" height="20" rx="4" fill="{GS}" stroke="{G}" stroke-width="1.3"/>'
    o += t(99, 112, 'AD', G, 9, 'middle', w='700')
    o += f'<circle cx="41" cy="92" r="6" fill="{AS}" stroke="{A}" stroke-width="1.2"/>'
    o += f'<circle cx="99" cy="92" r="6" fill="{GS}" stroke="{G}" stroke-width="1.2"/>'
    o += f'<line x1="47" y1="92" x2="93" y2="92" stroke="{B}" stroke-width="1.6" stroke-dasharray="3 2"/>'
    o += tag(70, 92, 134, 106, '兩個蛋白若結合', B, 'start', 9)
    o += f'<rect x="20" y="124" width="100" height="14" rx="3" fill="var(--bg)" stroke="{M}" stroke-width="1.2"/>'
    o += t(70, 135, '報導基因', M, 8.5, 'middle')
    o += tag(120, 131, 134, 132, '兩域拉在一起', I, 'start', 9, sub='→ 報導基因啟動')
    return o

@fig('ch09-9.2-5', 'Importance:CRISPR 切完之後接什麼決定結果')
def _():
    o = f'<rect x="8" y="30" width="62" height="36" rx="8" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
    o += t(39, 44, 'Cas9', A, 9.5, 'middle', w='700') + t(39, 58, '+ sgRNA', A, 8.5, 'middle')
    o += t(8, 82, '天然三組件:', M, 8) + t(8, 94, 'gRNA/tracrRNA/Cas', M, 7.5)
    o += t(8, 108, '現行簡化成兩個', A, 8.5, w='600')
    o += f'<line x1="78" y1="48" x2="94" y2="48" stroke="{M}" stroke-width="1.2"/>'
    o += f'<line x1="94" y1="24" x2="94" y2="124" stroke="{M}" stroke-width="1.3"/>'
    outs = ((24, 'NHEJ', 'knockout', '讀框位移 → 失去功能', B),
            (76, '+ 模板 → HDR', 'knockin', '精準置換', G),
            (124, '失活 Cas9', '轉錄 ON/OFF', '不切,只當開關', M))
    for y, how, res, note, c in outs:
        o += f'<line x1="94" y1="{y}" x2="110" y2="{y}" stroke="{M}" stroke-width="1.2"/>'
        o += f'<circle cx="110" cy="{y}" r="3" fill="{c}"/>'
        o += t(118, y - 2, how, c, 9, w='600')
        o += t(118, y + 11, res + ' · ' + note, M, 8.3)
    o += t(8, 148, '規模化:sgRNA 文庫篩選', M, 8)
    return o
