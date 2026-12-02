# -*- coding: utf-8 -*-
# Ch8 8.1 batch 1
from cardfig import *

def hexagon(cx, cy, r, fill, col, w=1.6):
    p = ' '.join(f'{cx + r * math.cos(math.radians(a)):.1f},{cy + r * math.sin(math.radians(a)):.1f}' for a in range(30, 390, 60))
    return f'<polygon points="{p}" fill="{fill}" stroke="{col}" stroke-width="{w}"/>'

def pentagon(cx, cy, r, fill, col, w=1.6):
    p = ' '.join(f'{cx + r * math.cos(math.radians(a)):.1f},{cy + r * math.sin(math.radians(a)):.1f}' for a in range(-90, 270, 72))
    return f'<polygon points="{p}" fill="{fill}" stroke="{col}" stroke-width="{w}"/>'

@fig('ch08-8.1-0', 'DNA 儲存遺傳資訊;RNA 的四種角色')
def _():
    o = f'<rect x="8" y="58" width="52" height="30" rx="6" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
    o += t(34, 77, 'DNA', A, 11, 'middle', w='700')
    o += t(8, 104, '唯一已知功能:', M, 8.5) + t(8, 117, '儲存與傳遞', A, 9, w='600')
    rows = (('mRNA', '攜帶訊息', G), ('tRNA', 'adapter', G), ('rRNA', '構成核糖體', G), ('ncRNA', '不譯成蛋白', M))
    for i, (n, d, c) in enumerate(rows):
        y = 20 + i * 34
        o += f'<path d="M 60 73 C 80 73 80 {y} 100 {y}" fill="none" stroke="{M}" stroke-width="1.2"/>'
        o += f'<rect x="102" y="{y - 11}" width="44" height="22" rx="11" fill="{GS if c == G else "var(--bg)"}" stroke="{c}" stroke-width="1.4"/>'
        o += t(124, y + 4, n, c, 9.5, 'middle', w='700')
        o += t(154, y + 4, d, I, 9.5)
    o += t(66, 56, '轉錄', M, 8)
    return o

@fig('ch08-8.1-1', 'Nucleotide = 鹼基 + 五碳糖 + 磷酸')
def _():
    o = f'<line x1="36" y1="88" x2="64" y2="88" stroke="{M}" stroke-width="2"/>'
    o += f'<circle cx="26" cy="88" r="12" fill="{BS}" stroke="{B}" stroke-width="1.6"/>' + t(26, 92, 'P', B, 10, 'middle', w='700')
    o += pentagon(84, 84, 18, AS, A)
    o += f'<line x1="101" y1="78" x2="124" y2="62" stroke="{A}" stroke-width="2.6"/>'
    o += hexagon(138, 52, 16, GS, G)
    o += tag(50, 92, 64, 124, '磷酸接 C-5′', B, 'end', 9.5)
    o += tag(101, 78, 160, 96, 'N-β-糖苷鍵', A, 'start', 9.5, sub='接糖的 C-1′')
    o += tag(150, 44, 162, 20, '鹼基', G, 'start', 9.5, sub='purine N-9')
    o += t(162, 44, 'pyrimidine N-1', M, 8.5)
    o += f'<path d="M 70 112 v 6 h 88 v -6" fill="none" stroke="{M}" stroke-width="1"/>'
    o += t(110, 132, 'nucleoside(無磷酸)', M, 9, 'middle')
    return o

@fig('ch08-8.1-2', 'DNA 或 RNA 由五碳糖的 2′ 位決定')
def _():
    o = ''
    for cx, lab, tagtxt, f, c in ((56, 'RNA · ribose', '2′-OH', GS, G), (176, 'DNA · 2′-deoxyribose', '2′-H', AS, A)):
        o += pentagon(cx, 64, 26, f, c)
        o += t(cx, 22, lab, c, 9.5, 'middle', w='700')
        o += tag(cx + 15, 85, cx + 12, 120, tagtxt, c, 'start', 10)
        o += t(cx + 28, 56, '1′', M, 8, mono=True) + t(cx - 40, 56, '4′', M, 8, mono=True)
        o += t(cx - 26, 100, '3′', M, 8, mono=True) + t(cx, 30, 'O', M, 8, 'middle', mono=True)
    o += t(120, 144, '看糖不看鹼基 · 只有 β-furanose 環', I, 9.5, 'middle', w='600')
    return o

@fig('ch08-8.1-3', '核苷命名:purine 用 -osine、pyrimidine 用 -idine')
def _():
    o = t(8, 16, 'purine', A, 10, w='700') + t(124, 16, 'pyrimidine', G, 10, w='700')
    for i, (b, n) in enumerate((('A', 'adenosine'), ('G', 'guanosine'), ('Hx', 'inosine'))):
        y = 36 + i * 20
        o += t(14, y, b, I, 9.5, mono=True, w='600') + arrow(30, y - 3, 44, y - 3, M, 1) + t(48, y, n, A, 9.5)
    for i, (b, n) in enumerate((('C', 'cytidine'), ('U', 'uridine'), ('T', 'thymidine'))):
        y = 36 + i * 20
        o += t(130, y, b, I, 9.5, mono=True, w='600') + arrow(144, y - 3, 158, y - 3, M, 1) + t(162, y, n, G, 9.5)
    o += t(8, 98, 'Hx = hypoxanthine', M, 8.5)
    o += hexagon(160, 118, 14, GS, G)
    o += f'<circle cx="172" cy="111" r="3.6" fill="{B}"/>'
    o += tag(172, 111, 232, 92, 'pseudouridine', B, 'end', 9, sub='C-5 接糖')
    o += t(8, 128, '縮寫不寫位置', M, 8.5) + t(8, 141, '= 預設 5′ 磷酸', I, 9, w='600')
    return o


@fig('ch08-8.1-4', 'Phosphodiester:3′-OH 接下一個的 5′-P,序列由 5′ 寫向 3′')
def _():
    o = f'<line x1="70" y1="20" x2="70" y2="126" stroke="{M}" stroke-width="2.2"/>'
    o += f'<circle cx="70" cy="14" r="8" fill="{BS}" stroke="{B}" stroke-width="1.4"/>' + t(70, 17.5, 'P', B, 8.5, 'middle', w='700')
    for y in (40, 100):
        o += pentagon(70, y, 13, AS, A)
        o += f'<line x1="83" y1="{y - 4}" x2="98" y2="{y - 4}" stroke="{M}" stroke-width="1.6"/>'
        o += hexagon(108, y - 4, 10, GS, G)
    o += f'<circle cx="70" cy="70" r="8" fill="{A}"/>' + t(70, 73.5, 'P', P, 8.5, 'middle', w='700')
    o += t(70, 142, '3′-OH', I, 9, 'middle', mono=True, w='600')
    o += tag(62, 14, 8, 22, '5′ 端', B, 'start', 9.5)
    o += tag(78, 70, 130, 64, '磷酸雙酯鍵', A, 'start', 10, sub='上一個 3′-OH')
    o += t(130, 88, '接下一個 5′-P', M, 9)
    o += arrow(30, 40, 30, 118, M) + t(14, 132, '讀 5′→3′', M, 8.5)
    o += f'<rect x="128" y="112" width="104" height="20" rx="5" fill="var(--bg)" stroke="{L}"/>'
    o += t(180, 126, '≤ 50 nt = oligo', I, 9, 'middle')
    return o

@fig('ch08-8.1-5', 'RNA 的 2′-OH 造成鹼水解,DNA 耐鹼')
def _():
    o = t(8, 14, 'RNA', G, 10, w='700')
    o += pentagon(40, 46, 13, GS, G) + f'<line x1="53" y1="46" x2="84" y2="46" stroke="{M}" stroke-width="2"/>'
    o += f'<circle cx="92" cy="46" r="8" fill="{BS}" stroke="{B}" stroke-width="1.4"/>' + t(92, 49.5, 'P', B, 8.5, 'middle', w='700')
    o += f'<line x1="100" y1="46" x2="124" y2="46" stroke="{M}" stroke-width="2" stroke-dasharray="3 3"/>'
    o += t(48, 72, 'OH', G, 9, w='700')
    o += f'<path d="M 56 64 Q 76 70 86 54" fill="none" stroke="{B}" stroke-width="1.4"/><polygon points="86,54 80,57 86,60" fill="{B}"/>'
    o += tag(48, 68, 8, 92, '2′-OH 攻擊磷酸', B, 'start', 9.5)
    o += tag(112, 46, 136, 30, '2′,3′-cyclic', B, 'start', 9.5, sub='中間物 → 斷鏈')
    o += f'<line x1="8" y1="104" x2="232" y2="104" stroke="{L}" stroke-width="1"/>'
    o += t(8, 122, 'DNA', A, 10, w='700')
    o += pentagon(64, 128, 11, AS, A) + t(80, 146, '2′-H', A, 9, mono=True)
    o += t(136, 132, '沒有 2′-OH → 耐鹼', A, 10, w='600')
    return o

@fig('ch08-8.1-6', '鹼基性質:氫鍵數、平面堆疊、260 nm 吸收')
def _():
    o = ''
    for i, (l, r, n, c) in enumerate((('G', 'C', 3, A), ('A', 'T', 2, G))):
        y = 26 + i * 40
        o += f'<rect x="8" y="{y - 12}" width="28" height="24" rx="5" fill="{AS if c == A else GS}" stroke="{c}" stroke-width="1.4"/>'
        o += f'<rect x="74" y="{y - 12}" width="28" height="24" rx="5" fill="{AS if c == A else GS}" stroke="{c}" stroke-width="1.4"/>'
        o += t(22, y + 4, l, c, 11, 'middle', w='700') + t(88, y + 4, r, c, 11, 'middle', w='700')
        for k in range(n):
            yy = y - (n - 1) * 4 + k * 8
            o += f'<line x1="38" y1="{yy}" x2="72" y2="{yy}" stroke="{c}" stroke-width="1.4" stroke-dasharray="3 2"/>'
        o += tag(102, y, 112, y + 4, f'{n} 個氫鍵', c, 'start', 9.5)
    for k in range(4):
        o += f'<rect x="{160 + k * 3}" y="{24 + k * 12}" width="54" height="6" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.2"/>'
    o += tag(186, 64, 186, 84, '平面 · stacking', A, 'middle', 9)
    pts = ' L '.join(f'{8 + i * 0.9:.1f} {124 + 7 * math.sin(i / 20 * 2 * math.pi):.1f}' for i in range(0, 81))
    o += f'<path d="M {pts}" fill="none" stroke="{B}" stroke-width="1.8"/>'
    o += arrow(82, 124, 98, 124, B) + hexagon(112, 124, 11, GS, G)
    o += t(8, 146, '260 nm 吸收', B, 9, w='600')
    o += t(136, 118, 'pH 7:lactam 形式', I, 9) + t(136, 132, '(tautomer)', M, 8.5)
    return o
