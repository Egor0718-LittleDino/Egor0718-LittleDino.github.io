# -*- coding: utf-8 -*-
"""Ch26 26.1 卡片標註圖（7 張）：圖在右、關鍵詞標在圖上、拉線對應。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardfig import *

@fig('ch26-26.1-0','RNA 四大類與具催化活性的 ribozyme')
def _():
    o=[]
    items=[(18,'mRNA','編碼蛋白',A,AS),(50,'tRNA','攜胺基酸',G,GS),
           (82,'rRNA','核糖體核心',M,P),(114,'ncRNA','調控/催化',B,BS)]
    for y,nm,sub,col,fl in items:
        o.append(f'<rect x="8" y="{y}" width="64" height="22" rx="5" fill="{fl}" stroke="{col}" stroke-width="1.3"/>')
        o.append(t(40,y+15,nm,col,9.5,anchor='middle',w='600'))
        o.append(tag(72,y+11,116,y+14,sub,col,size=9.5))
    o.append(f'<path d="M 186 24 C 228 24 228 74 196 74 C 174 74 174 106 218 106" fill="none" stroke="{B}" stroke-width="2.2"/>')
    o.append(f'<circle cx="198" cy="68" r="6" fill="{BS}" stroke="{B}" stroke-width="1.4"/>')
    o.append(t(200,126,'Ribozyme',B,9.5,anchor='middle',w='600'))
    o.append(t(200,139,'RNA 也能當酵素',M,8.2,anchor='middle'))
    return ''.join(o)

@fig('ch26-26.1-1','轉錄 5′→3′ 雙 Mg²⁺ 催化與鹼催化 RNA 水解')
def _():
    o=[]
    o.append(f'<line x1="8" y1="30" x2="72" y2="30" stroke="{A}" stroke-width="2.2"/>')
    o.append(f'<circle cx="74" cy="30" r="4.5" fill="{GS}" stroke="{G}" stroke-width="1.5"/>')
    o.append(f'<rect x="102" y="20" width="28" height="20" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.3"/>')
    o.append(t(116,34,'NTP',A,8.5,anchor='middle',w='600'))
    o.append(f'<path d="M 78 35 Q 92 50 105 38" fill="none" stroke="{G}" stroke-width="1.4"/>')
    o.append(f'<circle cx="88" cy="54" r="6" fill="{BS}" stroke="{B}" stroke-width="1.2"/>')
    o.append(f'<circle cx="106" cy="54" r="6" fill="{BS}" stroke="{B}" stroke-width="1.2"/>')
    o.append(t(97,57,'2 Mg²⁺',B,7.8,anchor='middle',w='600'))
    o.append(tag(74,25,146,24,'3′-OH 攻擊 α-P',G,size=9.5,sub='5′→3′ · 免 primer'))
    # Base-catalyzed hydrolysis below
    o.append(f'<line x1="8" y1="84" x2="232" y2="84" stroke="{L}" stroke-width="1"/>')
    o.append(f'<polygon points="22,100 44,100 50,118 33,128 16,118" fill="{P}" stroke="{M}" stroke-width="1.4"/>')
    o.append(f'<circle cx="48" cy="124" r="4" fill="{BS}" stroke="{B}" stroke-width="1.3"/>')
    o.append(t(48,140,'2′-OH',B,8.5,anchor='middle',w='600'))
    o.append(arrow(62,114,96,114,B,1.4))
    o.append(f'<rect x="102" y="98" width="128" height="36" rx="5" fill="{BS}" stroke="{B}" stroke-width="1.2"/>')
    o.append(t(166,113,'2′,3′-環單磷酸',B,9.2,anchor='middle',w='600'))
    o.append(t(166,127,'RNA 遇鹼不穩定',M,8.5,anchor='middle'))
    return ''.join(o)

@fig('ch26-26.1-2','Template strand 與 Coding strand 的序列對應')
def _():
    o=[]
    o.append(f'<line x1="14" y1="32" x2="144" y2="32" stroke="{M}" stroke-width="2.4"/>')
    o.append(f'<line x1="14" y1="68" x2="144" y2="68" stroke="{A}" stroke-width="2.4"/>')
    o.append(f'<line x1="14" y1="104" x2="144" y2="104" stroke="{G}" stroke-width="2.4"/>')
    o.append(t(16,25,"5′  A T G C T A  3′",M,9,mono=True))
    o.append(t(16,61,"3′  T A C G A T  5′",A,9,mono=True))
    o.append(t(16,97,"5′  A U G C U A  3′",G,9,mono=True,w='600'))
    o.append(tag(144,32,156,30,'Coding 股',M,size=9.5,sub='與 RNA 同(T→U)'))
    o.append(tag(144,68,156,74,'Template 股',A,size=9.5,sub='實際被抄的股'))
    o.append(tag(144,104,156,116,'新生 RNA',G,size=9.5,sub='5′→3′ 合成'))
    o.append(t(12,142,'雙股 DNA 皆可在不同基因作模板',M,8.5))
    return ''.join(o)

@fig('ch26-26.1-3','細菌 RNA pol 全酶：α₂ββ′ω 核心酶 + σ 因子')
def _():
    o=[]
    # Crab claw core
    o.append(f'<path d="M 32 54 C 14 26 98 18 112 48 L 82 58 L 112 72 C 98 106 14 98 32 68 Z" fill="{AS}" stroke="{A}" stroke-width="1.8"/>')
    o.append(t(62,42,"β′",A,10,anchor='middle',w='600'))
    o.append(t(62,84,"β",B,10,anchor='middle',w='600'))
    o.append(f'<circle cx="24" cy="61" r="10" fill="{P}" stroke="{M}" stroke-width="1.4"/>')
    o.append(t(24,64,'α₂',I,8.5,anchor='middle',w='600'))
    o.append(f'<circle cx="42" cy="96" r="7" fill="{P}" stroke="{M}" stroke-width="1.2"/>')
    o.append(t(42,99,'ω',M,8,anchor='middle'))
    # Sigma attached loosely
    o.append(f'<ellipse cx="102" cy="112" rx="20" ry="13" fill="{GS}" stroke="{G}" stroke-width="1.5" stroke-dasharray="3 2"/>')
    o.append(t(102,116,'σ',G,10.5,anchor='middle',w='600'))
    o.append(tag(72,36,136,24,'β′ 結合 DNA',A,size=9.2))
    o.append(tag(72,78,136,56,'β 主催化中心',B,size=9.2))
    o.append(tag(24,52,136,88,'α₂ 認 UP · ω 防變性',M,size=8.8))
    o.append(tag(118,112,136,120,'σ 不在核心酶',G,size=9.5,sub='專一認啟動子'))
    return ''.join(o)

@fig('ch26-26.1-4','轉錄泡 ~17 bp、前正後負超螺旋與無校對錯誤率')
def _():
    o=[]
    # negative supercoils behind, bubble in middle, positive supercoils ahead
    o.append(f'<path d="M 8 54 Q 20 42 32 54 T 56 54" fill="none" stroke="{G}" stroke-width="2"/>')
    o.append(t(30,38,'負超螺旋',G,8.5,anchor='middle',w='600'))
    o.append(f'<path d="M 56 54 Q 98 24 140 54" fill="none" stroke="{M}" stroke-width="2"/>')
    o.append(f'<path d="M 56 54 Q 98 84 140 54" fill="none" stroke="{M}" stroke-width="2"/>')
    o.append(f'<path d="M 80 65 L 122 65" stroke="{A}" stroke-width="2.4"/>')
    o.append(f'<path d="M 80 65 Q 64 78 52 94" fill="none" stroke="{A}" stroke-width="2"/>')
    o.append(f'<path d="M 140 54 Q 152 40 164 54 T 188 54 T 212 54" fill="none" stroke="{B}" stroke-width="2.2"/>')
    o.append(t(182,38,'正超螺旋',B,8.5,anchor='middle',w='600'))
    o.append(tag(98,38,98,18,'泡 ~17 bp',A,anchor='middle',size=9))
    o.append(tag(104,67,138,98,'hybrid ~8 bp',A,size=9,sub='50–90 nt/s'))
    o.append(tag(184,58,150,130,'Topo 解除正超',B,size=8.8))
    o.append(t(8,128,'無 3′→5′ 校對',B,9,w='600'))
    o.append(t(8,142,'錯率 1/10⁴–10⁵',M,8.5))
    return ''.join(o)

@fig('ch26-26.1-5','E. coli 啟動子元件、DNase I footprinting 與六步循環')
def _():
    o=[]
    o.append(ds(8,232,38,M,4,2.0,.5))
    for x,w,lb,col,fl in [(16,38,'UP',G,GS),(66,44,'-35',A,AS),(124,48,'-10',A,AS),(188,30,'+1',B,BS)]:
        o.append(f'<rect x="{x}" y="28" width="{w}" height="24" rx="4" fill="{fl}" stroke="{col}" stroke-width="1.3"/>')
        o.append(t(x+w/2,44,lb,col,9,anchor='middle',w='600'))
    o.append(t(88,65,'TTGACA',A,8,anchor='middle',mono=True))
    o.append(t(148,65,'TATAAT',A,8,anchor='middle',mono=True))
    o.append(t(148,76,'Pribnow box',M,8,anchor='middle'))
    # Cycle flow
    o.append(f'<rect x="8" y="90" width="64" height="24" rx="5" fill="{P}" stroke="{A}" stroke-width="1.2"/>')
    o.append(t(40,106,'Closed→Open',A,8.2,anchor='middle',w='600'))
    o.append(arrow(73,102,90,102,M,1.3))
    o.append(f'<rect x="92" y="90" width="64" height="24" rx="5" fill="{GS}" stroke="{G}" stroke-width="1.2"/>')
    o.append(t(124,106,'釋放 σ',G,8.5,anchor='middle',w='600'))
    o.append(arrow(157,102,174,102,M,1.3))
    o.append(f'<rect x="176" y="90" width="56" height="24" rx="5" fill="{AS}" stroke="{A}" stroke-width="1.2"/>')
    o.append(t(204,106,'NusA 延長',A,8.2,anchor='middle',w='600'))
    o.append(t(8,136,'DNase I footprinting：空白帶 = Pol 結合處',M,8.4))
    return ''.join(o)

@fig('ch26-26.1-6','換 σ 因子調控與兩種原核終止機制')
def _():
    o=[]
    # Top: sigma swap
    o.append(f'<rect x="8" y="10" width="102" height="32" rx="6" fill="{AS}" stroke="{A}" stroke-width="1.3"/>')
    o.append(t(59,24,'σ⁷⁰ 管家基因',A,8.8,anchor='middle',w='600'))
    o.append(t(59,36,'換 σ = 原核主調控',M,7.8,anchor='middle'))
    o.append(arrow(112,26,132,26,B,1.4))
    o.append(f'<rect x="134" y="10" width="98" height="32" rx="6" fill="{BS}" stroke="{B}" stroke-width="1.3"/>')
    o.append(t(183,24,'σ³² 熱休克',B,9,anchor='middle',w='600'))
    o.append(t(183,36,'應變整批基因',M,7.8,anchor='middle'))
    # Bottom left: rho-indep hairpin
    o.append(f'<path d="M 16 120 L 42 120 L 42 74 A 10 10 0 0 1 62 74 L 62 120 L 96 120" fill="none" stroke="{A}" stroke-width="2.2"/>')
    o.append(t(79,115,'UUUU',B,8.5,anchor='middle',w='600',mono=True))
    o.append(t(56,136,'ρ-indep：髮夾+U',A,8.6,anchor='middle',w='600'))
    # Bottom right: rho-dep hexamer
    o.append(f'<line x1="130" y1="98" x2="230" y2="98" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<rect x="138" y="92" width="26" height="12" rx="3" fill="{GS}" stroke="{G}" stroke-width="1.2"/>')
    o.append(t(151,101,'rut',G,8,anchor='middle',w='600'))
    o.append(f'<circle cx="196" cy="98" r="14" fill="{BS}" stroke="{B}" stroke-width="1.5"/>')
    o.append(t(196,102,'ρ',B,10,anchor='middle',w='600'))
    o.append(t(180,76,'ATP 解旋酶',B,8.2,anchor='middle'))
    o.append(t(180,136,'ρ-dep：rut + ATP',B,8.6,anchor='middle',w='600'))
    return ''.join(o)
