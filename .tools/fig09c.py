# -*- coding: utf-8 -*-
# Ch9 9.1: restriction enzymes (shape of the cut ends), ligase, insert sources
from cardfig import *

def stagger(x, y, gap, col_top, col_bot):
    """Two duplex halves left by a staggered cut: top strand overhangs on the right piece."""
    o = f'<line x1="{x}" y1="{y}" x2="{x + 40}" y2="{y}" stroke="{col_top}" stroke-width="2.4"/>'
    o += f'<line x1="{x}" y1="{y + 7}" x2="{x + 52}" y2="{y + 7}" stroke="{col_bot}" stroke-width="2.4"/>'
    o += f'<line x1="{x + 40 + gap}" y1="{y}" x2="{x + 104 + gap}" y2="{y}" stroke="{col_top}" stroke-width="2.4"/>'
    o += f'<line x1="{x + 52 + gap}" y1="{y + 7}" x2="{x + 104 + gap}" y2="{y + 7}" stroke="{col_bot}" stroke-width="2.4"/>'
    return o

def flat(x, y, gap, col_top, col_bot):
    o = f'<line x1="{x}" y1="{y}" x2="{x + 46}" y2="{y}" stroke="{col_top}" stroke-width="2.4"/>'
    o += f'<line x1="{x}" y1="{y + 7}" x2="{x + 46}" y2="{y + 7}" stroke="{col_bot}" stroke-width="2.4"/>'
    o += f'<line x1="{x + 46 + gap}" y1="{y}" x2="{x + 104 + gap}" y2="{y}" stroke="{col_top}" stroke-width="2.4"/>'
    o += f'<line x1="{x + 46 + gap}" y1="{y + 7}" x2="{x + 104 + gap}" y2="{y + 7}" stroke="{col_bot}" stroke-width="2.4"/>'
    return o

@fig('ch09-9.1-1', '限制酶:黏性末端與平滑末端,以及切點放在引子尾端')
def _():
    o = t(8, 14, 'type II:不需 ATP,在辨識位點內切', I, 9, w='700')
    o += stagger(8, 30, 14, A, M)
    o += tag(54, 30, 140, 30, '黏性末端', A, 'start', 9.5, sub='EcoRI、BamHI')
    o += t(140, 54, 'HindIII、PstI', M, 8)
    o += flat(8, 66, 14, G, M)
    o += tag(61, 70, 140, 76, '平滑末端', G, 'start', 9.5, sub='PvuII、EcoRV')
    o += t(140, 100, 'HaeIII', M, 8)
    o += t(8, 98, '辨識位點 4–8 bp,多為回文', M, 8.5)
    o += f'<line x1="8" y1="106" x2="232" y2="106" stroke="{L}"/>'
    o += f'<line x1="40" y1="128" x2="140" y2="128" stroke="{A}" stroke-width="2.4"/>'
    o += f'<path d="M 40 128 L 30 118 L 10 118" fill="none" stroke="{B}" stroke-width="2.4"/>'
    o += tag(20, 118, 8, 146, '切點放在引子 5′ 尾端', B, 'start', 9)
    o += tag(140, 128, 150, 124, '引子', A, 'start', 9, sub='目標內不可有切點')
    return o

@fig('ch09-9.1-2', 'DNA ligase 封口三步驟')
def _():
    o = f'<line x1="8" y1="46" x2="104" y2="46" stroke="{A}" stroke-width="2.4"/>'
    o += f'<line x1="120" y1="46" x2="232" y2="46" stroke="{A}" stroke-width="2.4"/>'
    o += f'<line x1="8" y1="56" x2="232" y2="56" stroke="{M}" stroke-width="2.4" stroke-opacity=".6"/>'
    o += tag(104, 46, 70, 22, '3′-OH', A, 'end', 9.5)
    o += tag(120, 46, 150, 22, '5′-P', B, 'start', 9.5)
    o += f'<circle cx="112" cy="46" r="3" fill="{B}"/>'
    steps = (('①', '酵素先接上 AMP', '來自 ATP 或 NAD⁺'),
             ('②', 'AMP 轉到 5′ 磷酸', '把它活化'),
             ('③', '3′-OH 攻擊,放出 AMP', '缺口封起'))
    for i, (n, a, b) in enumerate(steps):
        y = 82 + i * 22
        o += t(8, y, n, A, 9.5, w='700') + t(24, y, a, I, 9) + t(150, y, b, M, 8.5)
    return o

@fig('ch09-9.1-3', '插入片段的三種來源')
def _():
    o = t(8, 14, '基因體 DNA', I, 9.5, w='700')
    o += f'<line x1="8" y1="28" x2="232" y2="28" stroke="{M}" stroke-width="1.6"/>'
    for x, w in ((14, 20), (60, 16), (110, 26)):
        o += f'<rect x="{x}" y="22" width="{w}" height="12" rx="2" fill="{AS}" stroke="{A}" stroke-width="1.2"/>'
    o += tag(47, 28, 52, 46, '含 intron', M, 'start', 8.5)
    o += t(150, 46, 'PCR:直接放大', I, 8.5, w='600')
    o += f'<line x1="8" y1="68" x2="232" y2="68" stroke="{L}"/>'
    o += t(8, 86, 'mRNA', G, 9.5, w='700')
    o += f'<line x1="44" y1="82" x2="140" y2="82" stroke="{G}" stroke-width="2"/>'
    o += arrow(92, 88, 92, 110, M) + t(98, 102, 'reverse transcriptase', M, 8.5)
    o += f'<rect x="44" y="114" width="96" height="12" rx="2" fill="{AS}" stroke="{A}" stroke-width="1.2"/>'
    o += tag(140, 120, 150, 124, 'cDNA', A, 'start', 10, sub='沒有 intron')
    o += t(8, 146, '收集所有 cDNA = cDNA library', I, 8.5)
    return o
