# -*- coding: utf-8 -*-
# Ch9 9.1-6 / 9.1-7 / 9.1-8
from cardfig import *

@fig('ch09-9.1-6', '四種表現宿主的取捨')
def _():
    o = t(8, 14, 'expression vector 的啟動子', I, 9.5, w='700')
    o += f'<rect x="8" y="22" width="104" height="20" rx="4" fill="{BS}" stroke="{B}" stroke-width="1.3"/>'
    o += t(60, 36, 'lac promoter', B, 9, 'middle', w='600')
    o += t(118, 36, '會漏(leaky)', B, 8.5)
    o += f'<rect x="8" y="46" width="104" height="20" rx="4" fill="{GS}" stroke="{G}" stroke-width="1.3"/>'
    o += t(60, 60, 'T7 系統', G, 9, 'middle', w='600')
    o += t(118, 60, '嚴密、產量高', G, 8.5)
    o += f'<line x1="8" y1="78" x2="232" y2="78" stroke="{L}"/>'
    hosts = (('細菌', '便宜、快', '不會轉譯後修飾', '易形成 inclusion body', B),
             ('baculovirus', '昆蟲細胞', '修飾較接近', '', M),
             ('哺乳類細胞', '修飾正確', '', '昂貴', A))
    y = 96
    for n, p1, p2, con, c in hosts:
        o += f'<circle cx="16" cy="{y - 4}" r="5" fill="{c}"/>'
        o += t(28, y, n, c, 9.5, w='700')
        good = ' · '.join(x for x in (p1, p2) if x)
        o += t(100, y, good, G, 8.5)
        if con:
            o += t(100, y + 11, con, B, 8.5)
            y += 11
        y += 22
    return o

@fig('ch09-9.1-7', '定點突變:甲基化專一核酸酶除掉親代模板')
def _():
    o = f'<circle cx="40" cy="42" r="22" fill="none" stroke="{M}" stroke-width="2.2"/>'
    for a in (-60, 20, 140, 230):
        x = 40 + 22 * math.cos(math.radians(a)); yy = 42 + 22 * math.sin(math.radians(a))
        o += f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="3.4" fill="{B}"/>'
    o += tag(40, 20, 74, 14, '親代模板', B, 'start', 9, sub='細菌來的 → 已甲基化')
    o += arrow(40, 70, 40, 92, M) + t(48, 86, 'PCR 帶入突變', M, 8.5)
    o += f'<circle cx="40" cy="116" r="22" fill="none" stroke="{A}" stroke-width="2.2"/>'
    o += f'<circle cx="62" cy="116" r="4" fill="{A}"/>'
    o += tag(62, 116, 74, 104, '新股有突變', A, 'start', 9, sub='未甲基化')
    o += f'<rect x="74" y="124" width="158" height="22" rx="5" fill="{GS}" stroke="{G}" stroke-width="1.3"/>'
    o += t(153, 139, '只切甲基化的那條 → 剩新股', G, 9, 'middle', w='600')
    o += t(74, 62, 'site-directed', I, 9) + t(74, 74, 'oligonucleotide-directed', I, 9)
    return o

@fig('ch09-9.1-8', 'Tag 親和純化與 qPCR 的 CT')
def _():
    o = t(8, 14, '(His)₆ tag 純化', I, 9.5, w='700')
    o += f'<rect x="8" y="24" width="18" height="38" rx="4" fill="{L}"/>'
    for yy in (32, 44, 56):
        o += f'<circle cx="17" cy="{yy}" r="3.4" fill="{G}"/>'
    o += tag(17, 44, 32, 30, 'Ni²⁺ 管柱', G, 'start', 9)
    o += f'<rect x="32" y="48" width="26" height="12" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.3"/>'
    o += t(45, 58, 'His₆', A, 7.5, 'middle', w='700')
    o += f'<ellipse cx="88" cy="54" rx="17" ry="10" fill="{AS}" stroke="{A}" stroke-width="1.3"/>'
    o += t(88, 57, '目標蛋白', A, 7.5, 'middle')
    o += tag(60, 54, 112, 72, '標籤抓住管柱,雜蛋白被洗掉', A, 'start', 8.5)
    o += f'<line x1="8" y1="86" x2="232" y2="86" stroke="{L}"/>'
    L0, R0, B0, T0 = 20, 130, 142, 100
    o += f'<line x1="{L0}" y1="{B0}" x2="{R0}" y2="{B0}" stroke="{L}"/><line x1="{L0}" y1="{B0}" x2="{L0}" y2="{T0}" stroke="{L}"/>'
    for mid, c, dash in ((56, A, ''), (84, M, '4 3')):
        pts = []
        for i in range(41):
            x = L0 + (R0 - L0) * i / 40
            v = 1 / (1 + math.exp(-(x - mid) / 7))
            pts.append(f'{x:.1f} {B0 - (B0 - T0) * v:.1f}')
        d = f' stroke-dasharray="{dash}"' if dash else ''
        o += f'<path d="M {" L ".join(pts)}" fill="none" stroke="{c}" stroke-width="2"{d}/>'
    o += f'<line x1="{L0}" y1="121" x2="{R0}" y2="121" stroke="{B}" stroke-dasharray="3 2"/>'
    o += t(L0 + 2, 118, '閾值', B, 8)
    for x, lab, c in ((56, 'CT 小', A), (84, 'CT 大', M)):
        o += f'<circle cx="{x}" cy="121" r="3" fill="{c}"/>'
    o += tag(56, 121, 140, 108, 'CT 越小 → 起始量越多', A, 'start', 9, sub='qPCR 測相對 copy number')
    o += t(140, 138, 'RT-PCR:RNA → cDNA', M, 8.5)
    return o
