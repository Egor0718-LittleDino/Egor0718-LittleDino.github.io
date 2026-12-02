# -*- coding: utf-8 -*-
# Ch9 9.3
from cardfig import *

@fig('ch09-9.3-0', '人類基因體的組成:protein-coding 只佔 1.5%')
def _():
    segs = (('introns', 25.9, A), ('LINEs', 20.4, M), ('SINEs', 13.1, M),
            ('其他', 39.1, L), ('coding', 1.5, B))
    L0, R0 = 8, 232
    x = L0
    o = ''
    for n, pct, c in segs:
        w = (R0 - L0) * pct / 100
        o += f'<rect x="{x:.1f}" y="30" width="{max(w, 2.6):.1f}" height="26" fill="{c}" fill-opacity="{1 if c == L else .5}"/>'
        if w > 40:
            o += t(x + w / 2, 47, n, I, 8.5, 'middle', w='600')
            o += t(x + w / 2, 68, f'{pct}%', M, 8, 'middle', mono=True)
        x += w
    o += f'<rect x="{L0}" y="30" width="{R0 - L0}" height="26" fill="none" stroke="{M}" stroke-width="1.2"/>'
    o += tag(230, 30, 190, 14, 'protein-coding 1.5%', B, 'end', 9.5)
    sx = 8 + (232 - 8) * (25.9 + 20.4 + 13.1 / 2) / 100
    o += tag(sx, 56, 96, 92, 'SINEs 13.1%', M, 'start', 8.5)
    o += f'<line x1="8" y1="106" x2="232" y2="106" stroke="{L}"/>'
    o += t(8, 124, '功能分類', I, 9.5, w='700')
    o += f'<rect x="8" y="132" width="{224 * 0.374:.0f}" height="14" rx="3" fill="{B}" fill-opacity=".45"/>'
    o += f'<rect x="{8 + 224 * 0.374:.0f}" y="132" width="{224 * 0.626:.0f}" height="14" rx="3" fill="{L}"/>'
    o += t(10, 143, 'unknown 37.4%', B, 8.5, w='600')
    return o

@fig('ch09-9.3-1', 'ENCODE:超過 80% 的 DNA 有功能活動')
def _():
    o = f'<rect x="8" y="26" width="224" height="24" rx="4" fill="{L}"/>'
    o += f'<rect x="8" y="26" width="{224 * 0.8:.0f}" height="24" rx="4" fill="{G}" fill-opacity=".5"/>'
    o += tag(100, 38, 20, 16, '>80% 被轉錄或參與染色質功能', G, 'start', 9)
    o += f'<rect x="8" y="76" width="224" height="24" rx="4" fill="{L}"/>'
    o += f'<rect x="8" y="76" width="{max(224 * 0.015, 3):.0f}" height="24" rx="4" fill="{B}"/>'
    o += tag(11, 100, 24, 118, '只有 1.5% 轉譯成蛋白', B, 'start', 9)
    o += t(8, 142, '兩者不衝突:「不編碼蛋白」不等於「沒功能」', I, 9, w='600')
    return o

@fig('ch09-9.3-2', 'SSR:短串聯重複,集中在 centromere 與 telomere')
def _():
    o = t(8, 16, 'SSR = short tandem repeat', I, 9.5, w='700')
    for k in range(7):
        o += f'<rect x="{8 + k * 22}" y="26" width="18" height="16" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.3"/>'
        o += t(17 + k * 22, 38, 'CA', A, 8, 'middle', mono=True)
    o += f'<path d="M 8 48 v 5 h 152 v -5" fill="none" stroke="{M}" stroke-width="1"/>'
    o += t(84, 66, '單位 <10 bp,一個接一個重複', M, 8.5, 'middle')
    o += tag(170, 34, 178, 32, '約佔 3%', A, 'start', 9)
    o += f'<path d="M 46 90 Q 62 116 46 142 M 62 90 Q 78 116 62 142" fill="none" stroke="{M}" stroke-width="7" stroke-linecap="round"/>'
    o += f'<circle cx="54" cy="116" r="5" fill="{A}"/>'
    for x, y in ((44, 90), (64, 90), (44, 142), (64, 142)):
        o += f'<circle cx="{x}" cy="{y}" r="4" fill="{G}"/>'
    o += tag(59, 116, 88, 112, 'centromere', A, 'start', 9)
    o += tag(68, 90, 88, 90, 'telomere', G, 'start', 9)
    o += t(88, 134, '鑑識用的 STR 就是這個', I, 9)
    return o

@fig('ch09-9.3-3', 'SNP、haplotype 與 tag SNP')
def _():
    o = t(8, 14, '三個人的同一段染色體', M, 8.5)
    cols = (28, 58, 88, 118, 148)
    pat = ((1, 0, 1, 0, 1), (1, 0, 1, 0, 1), (0, 1, 0, 1, 0))
    for r in range(3):
        y = 36 + r * 24
        o += f'<line x1="16" y1="{y}" x2="174" y2="{y}" stroke="{M}" stroke-width="2" stroke-opacity=".6"/>'
        for c, x in enumerate(cols):
            o += f'<circle cx="{x}" cy="{y}" r="5" fill="{A if pat[r][c] else B}"/>'
    o += f'<rect x="10" y="24" width="170" height="48" rx="5" fill="none" stroke="{A}" stroke-width="1.4" stroke-dasharray="4 3"/>'
    o += tag(180, 48, 232, 42, 'haplotype', A, 'end', 9, sub='整段一起遺傳')
    o += f'<circle cx="16" cy="108" r="5" fill="{A}"/>'
    o += t(28, 111, 'SNP:同一位點的不同鹼基', I, 9)
    o += f'<circle cx="16" cy="130" r="7" fill="none" stroke="{B}" stroke-width="2"/>'
    o += t(28, 133, 'tag SNP:測一個就代表整段', B, 9, w='600')
    o += t(28, 146, '不必整段定序,大幅省成本', M, 8.3)
    return o

@fig('ch09-9.3-4', '親緣樹用哪些變異,以及 outgroup 的作用')
def _():
    o = t(8, 14, '用來建樹的變異', I, 9, w='700')
    o += t(8, 30, 'SNP · inversion · insertion', M, 8.3)
    o += t(8, 42, 'deletion · fusion · duplication', M, 8.3)
    o += f'<line x1="8" y1="52" x2="232" y2="52" stroke="{L}"/>'
    o += f'<path d="M 12 96 H 34 M 34 76 V 120 M 34 76 H 76 M 34 120 H 56 M 56 106 V 134 M 56 106 H 140 M 56 134 H 140 M 76 66 V 86 M 76 66 H 140 M 76 86 H 140" fill="none" stroke="{A}" stroke-width="1.8"/>'
    for y, lab in ((66, '物種 A'), (86, '物種 B'), (106, '物種 C'), (134, 'outgroup')):
        c = B if lab == 'outgroup' else G
        o += f'<circle cx="140" cy="{y}" r="4" fill="{c}"/>'
        o += t(148, y + 3, lab, c, 9, w='700' if lab == 'outgroup' else None)
    o += tag(140, 134, 232, 120, '判斷哪一支是祖先', B, 'end', 9)
    return o

@fig('ch09-9.3-5', 'Linkage analysis:用標記把疾病基因定位')
def _():
    o = t(8, 14, '家系中疾病與標記一起傳下去', M, 8.5)
    o += f'<line x1="14" y1="40" x2="150" y2="40" stroke="{M}" stroke-width="2.4"/>'
    o += f'<circle cx="56" cy="40" r="6" fill="{A}"/><circle cx="104" cy="40" r="6" fill="{B}"/>'
    o += tag(56, 34, 44, 24, '標記', A, 'start', 8.5)
    o += tag(104, 34, 112, 24, '疾病基因', B, 'start', 8.5)
    o += f'<path d="M 56 48 v 6 h 48 v -6" fill="none" stroke="{G}" stroke-width="1.4"/>'
    o += t(80, 70, '距離近 → 幾乎不分離', G, 8.5, 'middle', w='600')
    o += tag(80, 54, 160, 54, '所以追到標記', G, 'start', 9, sub='就等於追到基因')
    o += f'<line x1="8" y1="88" x2="232" y2="88" stroke="{L}"/>'
    o += f'<rect x="8" y="100" width="100" height="22" rx="5" fill="{AS}" stroke="{A}" stroke-width="1.3"/>'
    o += t(58, 115, '>6,000 種表型', A, 9, 'middle', w='600')
    o += t(114, 115, '已定位', M, 8.5)
    o += t(8, 142, 'haplotype 也用來追溯人類遷徙', I, 9)
    return o
