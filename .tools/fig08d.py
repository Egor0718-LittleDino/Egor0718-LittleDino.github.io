# -*- coding: utf-8 -*-
# Ch8 8.3 batch 1
from cardfig import *

def sigmoid(x0, x1, y0, y1, mid, k, col, dash=''):
    pts = []
    for i in range(61):
        x = x0 + (x1 - x0) * i / 60
        v = 1 / (1 + math.exp(-(x - mid) / k))
        pts.append(f'{x:.1f} {y0 - (y0 - y1) * v:.1f}')
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="M {" L ".join(pts)}" fill="none" stroke="{col}" stroke-width="2.2"{d}/>'

@fig('ch08-8.3-0', '變性:A=T 區先開、共價鍵不斷、A260 上升')
def _():
    o = f'<path d="M 8 30 H 48 Q 72 8 96 30 H 120" fill="none" stroke="{A}" stroke-width="2.2"/>'
    o += f'<path d="M 8 38 H 48 Q 72 60 96 38 H 120" fill="none" stroke="{M}" stroke-width="2.2"/>'
    for x in (14, 24, 34, 44, 102, 112):
        o += f'<line x1="{x}" y1="30" x2="{x}" y2="38" stroke="{I}" stroke-opacity=".3" stroke-width="1.3"/>'
    o += tag(72, 20, 130, 18, 'A=T 區先開', A, 'start', 9.5, sub='氫鍵斷,共價鍵不斷')
    o += f'<line x1="20" y1="140" x2="120" y2="140" stroke="{L}"/><line x1="20" y1="140" x2="20" y2="74" stroke="{L}"/>'
    o += sigmoid(20, 120, 136, 80, 70, 6, A)
    o += f'<line x1="70" y1="108" x2="70" y2="140" stroke="{B}" stroke-dasharray="3 2"/>'
    o += tag(70, 108, 130, 92, 'tm', B, 'start', 10, sub='G+C 多 → 升高')
    o += tag(108, 82, 130, 70, 'A260 上升', A, 'start', 9.5)
    o += t(130, 126, '> 80 °C 或極端 pH', I, 9) + t(130, 140, '復性:先慢後快', M, 8.5)
    return o

@fig('ch08-8.3-1', '雙股 RNA 比 DNA 難變性至少 20 °C')
def _():
    o = f'<line x1="16" y1="118" x2="228" y2="118" stroke="{L}"/><line x1="16" y1="118" x2="16" y2="20" stroke="{L}"/>'
    o += sigmoid(16, 228, 114, 26, 88, 8, M, '5 3') + sigmoid(16, 228, 114, 26, 150, 8, G)
    o += f'<line x1="88" y1="70" x2="150" y2="70" stroke="{B}" stroke-width="1.4"/>'
    o += f'<polygon points="88,70 95,66 95,74" fill="{B}"/><polygon points="150,70 143,66 143,74" fill="{B}"/>'
    o += t(119, 62, '≥ 20 °C', B, 10, 'middle', w='700')
    o += tag(70, 104, 36, 36, 'DNA', M, 'start', 10)
    o += tag(170, 40, 186, 102, 'RNA', G, 'start', 10, sub='雙股更穩')
    o += t(122, 136, '溫度 →', M, 8.5, 'middle')
    return o

@fig('ch08-8.3-2', 'DNA 損傷的五種類型')
def _():
    o = f'<line x1="8" y1="70" x2="232" y2="70" stroke="{M}" stroke-width="2.4"/>'
    pts = ((44, 'C 脫胺 → U', 'DNA 用 T 的原因', A, 18), (86, 'depurination', '→ AP site', B, 112),
           (124, 'UV', '嘧啶二聚體', B, 18), (166, 'O⁶-methylG', '會錯配 T', M, 112),
           (206, '氧化', '最重要', B, 18))
    for x, n, d, c, ly in pts:
        o += f'<line x1="{x}" y1="70" x2="{x}" y2="{58 if ly < 70 else 82}" stroke="{c}" stroke-width="2.4"/>'
        o += f'<circle cx="{x}" cy="{58 if ly < 70 else 82}" r="4" fill="{c}"/>'
        o += t(x, ly if ly < 70 else ly, n, c, 9, 'middle', w='700')
        o += t(x, (ly + 12), d, M, 8, 'middle')
        o += f'<line x1="{x}" y1="{(ly + 16) if ly < 70 else (ly - 12)}" x2="{x}" y2="{54 if ly < 70 else 86}" stroke="{c}" stroke-width="1" stroke-opacity=".6"/>'
    o += t(120, 144, 'U 出現在 DNA 一律視為錯誤', A, 9, 'middle')
    return o

@fig('ch08-8.3-3', '甲基化:SAM 提供甲基;真核 CpG 的 C、E. coli Dam 的 GATC')
def _():
    o = f'<rect x="8" y="58" width="44" height="28" rx="6" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
    o += t(30, 76, 'SAM', A, 10, 'middle', w='700')
    o += tag(52, 64, 20, 40, '甲基供體', A, 'start', 9)
    for y, lab, seq, hot, c in ((40, '真核:CpG 的 C', 'C G', 0, G), (112, 'E. coli Dam:GATC 的 A', 'G A T C', 1, B)):
        o += f'<path d="M 52 72 C 72 72 72 {y} 92 {y}" fill="none" stroke="{M}" stroke-width="1.2"/>'
        letters = seq.split()
        for i, ch in enumerate(letters):
            x = 100 + i * 20
            on = (i == hot)
            o += f'<rect x="{x}" y="{y - 10}" width="18" height="20" rx="3" fill="{(GS if c == G else BS) if on else "var(--bg)"}" stroke="{c if on else L}" stroke-width="1.4"/>'
            o += t(x + 9, y + 4, ch, c if on else M, 10, 'middle', mono=True, w='700')
            if on:
                o += t(x + 9, y - 14, 'CH₃', c, 8, 'middle', w='700')
        o += t(100, y + 24, lab, c, 9, w='600')
    return o
