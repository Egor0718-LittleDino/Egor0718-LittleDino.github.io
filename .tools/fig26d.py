# -*- coding: utf-8 -*-
"""Ch26 26.4 卡片標註圖（6 張）：圖在右、關鍵詞標在圖上、拉線對應。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardfig import *

@fig('ch26-26.4-0','tRNA 修飾最多（81 種）與 mRNA 疫苗假尿苷原理')
def _():
    o=[]
    o.append(t(10,18,'修飾核苷酸種類（國考）',I,9,w='600'))
    o.append(t(10,40,'tRNA',G,9.2,w='600'))
    o.append(f'<rect x="50" y="27" width="142" height="18" rx="4" fill="{GS}" stroke="{G}" stroke-width="1.4"/>')
    o.append(t(198,40,'81 種',G,9.2,w='600'))
    o.append(t(10,64,'rRNA',A,9.2,w='600'))
    o.append(f'<rect x="50" y="51" width="54" height="18" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.3"/>')
    o.append(t(110,64,'30 種',A,9.2,w='600'))
    o.append(f'<line x1="8" y1="80" x2="232" y2="80" stroke="{L}" stroke-width="1"/>')
    o.append(t(10,96,'mRNA 疫苗（諾貝爾獎關鍵）',A,8.8,w='600'))
    o.append(f'<rect x="10" y="104" width="96" height="36" rx="5" fill="{BS}" stroke="{B}" stroke-width="1.2"/>')
    o.append(t(58,119,'未修飾 Uridine',B,8.4,anchor='middle',w='600'))
    o.append(t(58,133,'觸發發炎反應',M,8,anchor='middle'))
    o.append(arrow(108,122,126,122,G,1.5))
    o.append(f'<rect x="128" y="104" width="102" height="36" rx="5" fill="{GS}" stroke="{G}" stroke-width="1.3"/>')
    o.append(t(179,119,'假尿苷 (Ψ)',G,8.6,anchor='middle',w='600'))
    o.append(t(179,133,'不發炎 · 產量高',I,8,anchor='middle'))
    return ''.join(o)

@fig('ch26-26.4-1','E. coli 30S Pre-rRNA 切割與三種修飾')
def _():
    o=[]
    o.append(t(10,18,'30S Pre-rRNA（~6,500 nt）',A,9.2,w='600'))
    segs=[(10,56,'16S',A,AS),(72,30,'tRNA',G,GS),(108,76,'23S',A,AS),(190,40,'5S',M,P)]
    for x,w,lb,col,fl in segs:
        o.append(f'<rect x="{x}" y="30" width="{w}" height="24" rx="4" fill="{fl}" stroke="{col}" stroke-width="1.3"/>')
        o.append(t(x+w/2,46,lb,col,8.8,anchor='middle',w='600'))
    # Cleavage arrows
    for cx,lb in ((69,'III'),(105,'P'),(187,'E')):
        o.append(arrow(cx,76,cx,56,B,1.3))
        o.append(t(cx,88,lb,B,8.5,anchor='middle',w='600'))
    o.append(t(10,112,'切割：RNase III · RNase P(核酶) · RNase E',I,8.5,w='600'))
    o.append(t(10,132,'修飾：甲基化(SAM) · 假尿苷(ΨU) · diHU',M,8.4))
    return ''.join(o)

@fig('ch26-26.4-2','真核 snoRNP：Box H/ACA 做 Ψ、Box C/D 做 2′-O-Me')
def _():
    o=[]
    o.append(f'<rect x="10" y="14" width="220" height="30" rx="6" fill="{P}" stroke="{L}" stroke-width="1.2"/>')
    o.append(t(120,28,'snoRNA（60–300 nt）+ 4–5 蛋白',I,9,anchor='middle',w='600'))
    o.append(t(120,40,'10–21 nt 互補序列精準定位 rRNA 修飾點',M,8,anchor='middle'))
    o.append(arrow(64,46,64,66,A,1.4))
    o.append(arrow(176,46,176,66,G,1.4))
    o.append(f'<rect x="10" y="68" width="106" height="68" rx="7" fill="{AS}" stroke="{A}" stroke-width="1.4"/>')
    o.append(t(63,88,'Box H/ACA',A,10,anchor='middle',w='600'))
    o.append(t(63,108,'假尿苷 (Ψ)',I,9.5,anchor='middle',w='600'))
    o.append(t(63,124,'Pseudouridine',M,8,anchor='middle'))
    o.append(f'<rect x="124" y="68" width="106" height="68" rx="7" fill="{GS}" stroke="{G}" stroke-width="1.4"/>')
    o.append(t(177,88,'Box C/D',G,10,anchor='middle',w='600'))
    o.append(t(177,108,'2′-O-甲基化',I,9.5,anchor='middle',w='600'))
    o.append(t(177,124,'耗 adoMet (SAM)',M,8,anchor='middle'))
    return ''.join(o)

@fig('ch26-26.4-3','tRNA 5′/3′ 修剪與 nucleotidyltransferase 補上 3′-CCA')
def _():
    o=[]
    # Simplified cloverleaf tRNA
    o.append(f'<path d="M 48 24 L 48 64 C 24 64 24 94 48 94 L 48 112 C 48 134 74 134 74 112 L 74 94 C 98 94 98 64 74 64 L 74 18" fill="none" stroke="{A}" stroke-width="2.2"/>')
    o.append(f'<line x1="74" y1="18" x2="74" y2="8" stroke="{G}" stroke-width="3"/>')
    o.append(tag(48,30,118,28,'RNase P 切 5′',B,size=9.2,sub='含 RNA 的核酶'))
    o.append(tag(74,44,118,64,'RNase D 切 3′',M,size=9.2))
    o.append(tag(74,12,118,100,'3′-CCA-OH（國考）',G,size=9.5,sub='tRNA 共同序列'))
    o.append(t(118,128,'nucleotidyltransferase',I,8.2,w='600'))
    o.append(t(118,140,'以結合位為模板（免核酸）',M,7.8))
    return ''.join(o)

@fig('ch26-26.4-4','miRNA 成熟管線：Drosha → Exportin-5 → Dicer → RISC')
def _():
    o=[]
    steps=[(10,'pri-miRNA','核內 Drosha','70–80 nt',A,AS),
           (52,'pre-miRNA','Exportin-5','Ran-GTP',M,P),
           (94,'胞質 Dicer','切出 ~22 nt','成熟 miRNA',G,GS)]
    for y,a,b,c,col,fl in steps:
        o.append(f'<rect x="8" y="{y}" width="114" height="32" rx="5" fill="{fl}" stroke="{col}" stroke-width="1.3"/>')
        o.append(t(65,y+14,f'{a} → {b}',col,8.2,anchor='middle',w='600'))
        o.append(t(65,y+26,c,M,7.8,anchor='middle'))
        if y<90: o.append(arrow(65,y+33,65,y+41,M,1.2))
    o.append(arrow(124,110,142,84,B,1.4))
    o.append(f'<rect x="144" y="24" width="88" height="106" rx="7" fill="{BS}" stroke="{B}" stroke-width="1.4"/>')
    o.append(t(188,46,'RISC',B,11,anchor='middle',w='600'))
    o.append(t(188,68,'近完全互補',I,8.6,anchor='middle',w='600'))
    o.append(t(188,81,'→ 切割 mRNA',B,8.4,anchor='middle'))
    o.append(t(188,104,'部分互補',I,8.6,anchor='middle',w='600'))
    o.append(t(188,117,'→ 抑制轉譯',M,8.4,anchor='middle'))
    return ''.join(o)

@fig('ch26-26.4-5','原核 PNPase（可逆磷酸解）vs 真核 Exosome（桶狀複合體）')
def _():
    o=[]
    # Left: Prokaryote
    o.append(f'<rect x="8" y="14" width="108" height="122" rx="7" fill="{PAPER if False else P}" stroke="{A}" stroke-width="1.3"/>')
    o.append(t(62,32,'原核 ~1.5 min',A,9.2,anchor='middle',w='600'))
    o.append(t(62,50,'RNase E / Y 內切',I,8.4,anchor='middle'))
    o.append(t(62,66,'RNase E(3′→5′)',M,8.2,anchor='middle'))
    o.append(t(62,80,'RNase J(5′→3′)',M,8.2,anchor='middle'))
    o.append(f'<rect x="16" y="90" width="92" height="38" rx="5" fill="{AS}" stroke="{A}" stroke-width="1.1"/>')
    o.append(t(62,106,'PNPase',A,9,anchor='middle',w='600'))
    o.append(t(62,120,'用 Pi 可逆磷酸解',I,7.8,anchor='middle'))
    # Right: Eukaryote
    o.append(f'<rect x="124" y="14" width="108" height="122" rx="7" fill="{P}" stroke="{B}" stroke-width="1.3"/>')
    o.append(t(178,32,'真核 ~3 hr',B,9.2,anchor='middle',w='600'))
    # Barrel icon
    o.append(f'<ellipse cx="178" cy="54" rx="26" ry="8" fill="{BS}" stroke="{B}" stroke-width="1.3"/>')
    o.append(f'<path d="M 152 54 L 152 94 A 26 8 0 0 0 204 94 L 204 54" fill="{BS}" stroke="{B}" stroke-width="1.3"/>')
    o.append(t(178,78,'Exosome',B,9,anchor='middle',w='600'))
    o.append(t(178,90,'~10 蛋白',M,7.8,anchor='middle'))
    o.append(t(178,114,'ATPase + helicase',I,8,anchor='middle'))
    o.append(t(178,128,'3′→5′ 外切降解',M,8,anchor='middle'))
    return ''.join(o)
