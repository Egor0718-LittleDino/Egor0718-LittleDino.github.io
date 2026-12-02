# -*- coding: utf-8 -*-
# Ch8 8.2 batch 1
from cardfig import *
from fig08a import hexagon, pentagon

@fig('ch08-8.2-0', 'DNA 是遺傳物質的證據時間線')
def _():
    o = f'<line x1="16" y1="40" x2="224" y2="40" stroke="{M}" stroke-width="1.6"/>'
    ev = ((24, 'Miescher', '分離出核素', M), (88, 'Avery 等', '轉形因子 = DNA', A),
          (160, 'Hershey–Chase', '噬菌體 ³²P 進入', A))
    for i, (x, n, d, c) in enumerate(ev):
        o += f'<circle cx="{x}" cy="40" r="5" fill="{c}"/>'
        y = 18 if i % 2 == 0 else 64
        o += t(x, y, n, c, 9.5, 'middle' if i else 'start', w='700')
        o += t(x, y + 12, d, M, 8.5, 'middle' if i else 'start')
    o += f'<line x1="8" y1="92" x2="232" y2="92" stroke="{L}" stroke-width="1"/>'
    o += t(8, 110, '結構線索', I, 9.5, w='700')
    o += f'<rect x="8" y="118" width="96" height="24" rx="5" fill="{GS}" stroke="{G}" stroke-width="1.2"/>'
    o += t(56, 134, 'Chargaff A=T G=C', G, 8.5, 'middle', w='600')
    o += f'<rect x="114" y="118" width="118" height="24" rx="5" fill="{AS}" stroke="{A}" stroke-width="1.2"/>'
    o += t(173, 134, 'Franklin、Wilkins X 光', A, 8.5, 'middle', w='600')
    return o

@fig('ch08-8.2-1', 'Watson–Crick 雙螺旋的尺寸與方向')
def _():
    cx = 64
    o = ''
    for i in range(0, 129, 2):
        pass
    pts1 = ' L '.join(f'{cx + 20 * math.sin(i / 72 * 2 * math.pi):.1f} {10 + i}' for i in range(0, 131, 2))
    pts2 = ' L '.join(f'{cx + 20 * math.sin(i / 72 * 2 * math.pi + math.pi):.1f} {10 + i}' for i in range(0, 131, 2))
    for i in range(4, 131, 7):
        x1 = cx + 20 * math.sin(i / 72 * 2 * math.pi); x2 = cx + 20 * math.sin(i / 72 * 2 * math.pi + math.pi)
        o += f'<line x1="{x1:.1f}" y1="{10 + i}" x2="{x2:.1f}" y2="{10 + i}" stroke="{I}" stroke-opacity=".2" stroke-width="1.2"/>'
    o += f'<path d="M {pts1}" fill="none" stroke="{A}" stroke-width="2.2"/><path d="M {pts2}" fill="none" stroke="{G}" stroke-width="2.2"/>'
    o += f'<path d="M 40 142 h 48" stroke="{M}" stroke-width="1"/><path d="M 40 139 v 6 M 88 139 v 6" stroke="{M}" stroke-width="1"/>'
    o += t(64, 152 - 2, '', M)
    o += tag(88, 142, 104, 146, '直徑 20 Å', I, 'start', 9.5)
    o += f'<path d="M 96 10 v 72" stroke="{M}" stroke-width="1"/><path d="M 92 10 h 8 M 92 82 h 8" stroke="{M}" stroke-width="1"/>'
    o += tag(96, 46, 108, 40, '一圈 10.5 bp', I, 'start', 9.5, sub='3.4 Å/bp · 36 Å')
    o += tag(cx + 18, 24, 108, 14, '5′→3′', A, 'start', 9.5)
    o += tag(cx - 18, 96, 108, 96, '3′→5′ 反平行', G, 'start', 9.5)
    o += t(108, 122, '右旋 · 兩股互補', I, 9.5, w='600') + t(108, 134, '但序列不相同', M, 8.5)
    return o

@fig('ch08-8.2-2', '雙螺旋的穩定性:stacking 與陽離子為主,氫鍵給專一性')
def _():
    o = f'<line x1="20" y1="14" x2="20" y2="130" stroke="{M}" stroke-width="2.4"/><line x1="100" y1="14" x2="100" y2="130" stroke="{M}" stroke-width="2.4"/>'
    for k in range(5):
        y = 24 + k * 24
        o += f'<rect x="24" y="{y - 5}" width="30" height="10" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.2"/>'
        o += f'<rect x="66" y="{y - 5}" width="30" height="10" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.2"/>'
        o += f'<line x1="54" y1="{y}" x2="66" y2="{y}" stroke="{G}" stroke-width="1.2" stroke-dasharray="2 2"/>'
    for y in (36, 84):
        o += f'<circle cx="8" cy="{y}" r="5" fill="{BS}" stroke="{B}" stroke-width="1.2"/>' + t(8, y + 3, '+', B, 8, 'middle', w='700')
    o += tag(40, 48, 120, 24, 'base stacking', A, 'start', 10, sub='主要穩定力')
    o += tag(60, 72, 120, 66, '氫鍵', G, 'start', 10, sub='給專一性(配對)')
    o += tag(12, 84, 120, 106, 'Mg²⁺ / Na⁺', B, 'start', 10, sub='中和磷酸負電')
    o += t(120, 144, 'GC 多 → 較穩', I, 9.5, w='600')
    return o

@fig('ch08-8.2-3', 'anti 與 syn:pyrimidine 只能 anti,purine 可 syn')
def _():
    o = ''
    for cx, lab, up, c in ((60, 'anti', False, A), (176, 'syn', True, B)):
        o += pentagon(cx, 96, 16, AS, A)
        bx, by = (cx + 26, 62) if not up else (cx - 2, 56)
        o += f'<line x1="{cx + 15}" y1="91" x2="{bx - 6:.0f}" y2="{by + 8}" stroke="{M}" stroke-width="2"/>'
        o += hexagon(bx, by, 14, GS, G)
        o += t(cx, 140, lab, c, 11, 'middle', w='700')
    o += tag(86, 62, 8, 18, '鹼基背離糖', A, 'start', 9.5)
    o += tag(176, 46, 232, 18, '鹼基壓在糖上方', B, 'end', 9.5)
    o += t(60, 124, 'pyrimidine 只能這樣', A, 8.5, 'middle')
    o += t(176, 124, 'purine 才可能', B, 8.5, 'middle')
    return o
