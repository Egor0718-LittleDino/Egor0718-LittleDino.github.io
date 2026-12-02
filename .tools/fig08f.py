# -*- coding: utf-8 -*-
# Ch8 8.4: other functions of nucleotides
from cardfig import *
from fig08a import hexagon, pentagon

def ntp(x0, y, cols=(B, B, B), labels=('γ', 'β', 'α')):
    """Phosphate chain to the left of a ribose at x0+70: γ-β-α-ribose-base."""
    o = ''
    for i in range(3):
        cx = x0 + i * 20
        o += f'<circle cx="{cx}" cy="{y}" r="8" fill="{BS}" stroke="{cols[i]}" stroke-width="1.4"/>'
        o += t(cx, y + 3.5, labels[i], cols[i], 8.5, 'middle', w='700')
        if i < 2:
            o += f'<line x1="{cx + 8}" y1="{y}" x2="{cx + 12}" y2="{y}" stroke="{M}" stroke-width="1.6"/>'
    o += f'<line x1="{x0 + 48}" y1="{y}" x2="{x0 + 58}" y2="{y}" stroke="{M}" stroke-width="1.6"/>'
    o += pentagon(x0 + 70, y + 2, 12, AS, A)
    o += f'<line x1="{x0 + 81}" y1="{y - 2}" x2="{x0 + 92}" y2="{y - 10}" stroke="{M}" stroke-width="1.6"/>'
    o += hexagon(x0 + 101, y - 14, 10, GS, G)
    return o

@fig('ch08-8.4-0', 'NTP 的 α、β、γ 磷酸;NTP 與 dNTP 是核酸前驅物')
def _():
    o = ntp(16, 48)
    o += tag(56, 56, 40, 86, 'α:離糖最近', B, 'start', 9, sub='聚合後留在骨架上')
    o += tag(16, 40, 8, 18, 'γ:最外側', B, 'start', 9)
    o += t(150, 30, '聚合時', I, 9, w='700')
    o += t(150, 44, '切下 β+γ', B, 9) + t(150, 58, '= 釋出 PPi', B, 9, w='600')
    o += f'<rect x="8" y="118" width="224" height="22" rx="5" fill="{AS}"/>'
    o += t(120, 133, 'NTP → RNA · dNTP → DNA', A, 9.5, 'middle', w='600')
    return o

@fig('ch08-8.4-1', 'ATP 的酯鍵與酸酐鍵能量')
def _():
    o = ntp(16, 40)
    o += tag(46, 40, 8, 82, '酸酐鍵 ~30 kJ/mol', B, 'start', 9.5, sub='γ–β、β–α 之間')
    o += tag(69, 40, 100, 70, '酯鍵 ~14 kJ/mol', A, 'start', 9.5, sub='α 與糖之間')
    o += f'<line x1="140" y1="132" x2="232" y2="132" stroke="{L}"/>'
    o += f'<rect x="150" y="{132 - 30}" width="26" height="30" rx="2" fill="{BS}" stroke="{B}" stroke-width="1.2"/>'
    o += f'<rect x="196" y="{132 - 14}" width="26" height="14" rx="2" fill="{AS}" stroke="{A}" stroke-width="1.2"/>'
    o += t(163, 146, '酸酐', B, 8.5, 'middle') + t(209, 146, '酯', A, 8.5, 'middle')
    o += t(8, 124, '水解 ΔG 大小', I, 9, w='700')
    return o

@fig('ch08-8.4-2', '含 adenosine 的輔酶:adenosine 是結合把手')
def _():
    o = f'<rect x="8" y="58" width="60" height="30" rx="8" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
    o += t(38, 77, 'adenosine', A, 8.5, 'middle', w='700')
    o += tag(38, 58, 8, 30, '結合把手', A, 'start', 9.5, sub='讓酵素認得')
    rows = (('CoA', '醯基載體'), ('NAD', '電子載體'), ('FAD', '電子載體'), ('B₁₂', '5′-deoxyadenosyl'))
    for i, (n, d) in enumerate(rows):
        y = 26 + i * 30
        o += f'<path d="M 68 73 C 90 73 90 {y} 112 {y}" fill="none" stroke="{M}" stroke-width="1.2"/>'
        o += f'<rect x="114" y="{y - 10}" width="40" height="20" rx="10" fill="{GS}" stroke="{G}" stroke-width="1.3"/>'
        o += t(134, y + 4, n, G, 9.5, 'middle', w='700') + t(160, y + 4, d, M, 8.5)
    return o

@fig('ch08-8.4-3', '核苷酸當訊號分子')
def _():
    o = f'<line x1="8" y1="30" x2="232" y2="30" stroke="{M}" stroke-width="3"/>'
    o += t(8, 52, '細胞膜', M, 8)
    o += f'<rect x="20" y="22" width="20" height="16" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.4"/>'
    o += t(30, 15, 'P2X', A, 8, 'middle', w='700')
    o += f'<rect x="70" y="22" width="20" height="16" rx="4" fill="{BS}" stroke="{B}" stroke-width="1.4"/>'
    o += t(80, 15, 'P2Y', B, 8, 'middle', w='700')
    o += t(108, 18, '胞外 ATP→P2X、ADP→P2Y', I, 8.5)
    o += tag(90, 30, 108, 46, 'clopidogrel 擋 P2Y', B, 'start', 8.5)
    items = (('cAMP', 'adenylyl cyclase 產生', A), ('cGMP', '第二訊息', A), ('ppGpp', '飢餓時抑制 rRNA、tRNA 合成', G))
    for i, (n, d, c) in enumerate(items):
        y = 78 + i * 24
        o += f'<circle cx="20" cy="{y - 4}" r="9" fill="{GS if c == G else AS}" stroke="{c}" stroke-width="1.4"/>'
        o += t(36, y, n, c, 9.5, w='700') + t(80, y, d, M, 8.5)
    return o
