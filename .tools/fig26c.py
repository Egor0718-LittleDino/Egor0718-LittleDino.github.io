# -*- coding: utf-8 -*-
"""Ch26 26.3 卡片標註圖（8 張）：圖在右、關鍵詞標在圖上、拉線對應。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardfig import *

@fig('ch26-26.3-0','磷酸化 CTD 協調 5′ Cap、剪接與 3′ Poly(A) 共轉錄進行')
def _():
    o=[]
    o.append(f'<rect x="16" y="12" width="208" height="28" rx="6" fill="{AS}" stroke="{A}" stroke-width="1.5"/>')
    o.append(t(120,30,'磷酸化 Pol II CTD（總指揮台）',A,9.5,anchor='middle',w='600'))
    cols=[(12,'5′ Cap','前 20–30 nt',G,GS),(86,'Splicing','剪除 intron',B,BS),(160,'Poly(A)','AAUAAA+PAP',A,AS)]
    for x,nm,sub,col,fl in cols:
        o.append(arrow(x+34,42,x+34,66,col,1.4))
        o.append(f'<rect x="{x}" y="68" width="68" height="44" rx="6" fill="{fl}" stroke="{col}" stroke-width="1.3"/>')
        o.append(t(x+34,86,nm,col,9.5,anchor='middle',w='600'))
        o.append(t(x+34,102,sub,M,8,anchor='middle'))
    o.append(t(120,136,'三件事同步協調，不必等 Poly(A) 完成才剪接',I,8.6,anchor='middle',w='600'))
    return ''.join(o)

@fig('ch26-26.3-1','5′ Cap 5′,5′-三磷酸反接使兩端皆有自由 3′-OH')
def _():
    o=[]
    o.append(f'<rect x="10" y="34" width="44" height="30" rx="6" fill="{GS}" stroke="{G}" stroke-width="1.5"/>')
    o.append(t(32,53,'7-mG',G,9.5,anchor='middle',w='600'))
    o.append(t(32,78,"自由 3′-OH",B,8.2,anchor='middle',w='600'))
    o.append(f'<line x1="54" y1="49" x2="114" y2="49" stroke="{A}" stroke-width="2.2"/>')
    for px in (66,84,102):
        o.append(f'<circle cx="{px}" cy="49" r="6" fill="{AS}" stroke="{A}" stroke-width="1.2"/>')
        o.append(t(px,52,'P',A,7.8,anchor='middle',w='600'))
    o.append(t(84,32,"5′,5′-三磷酸",A,8.4,anchor='middle',w='600'))
    o.append(f'<rect x="114" y="34" width="114" height="30" rx="6" fill="{P}" stroke="{M}" stroke-width="1.3"/>')
    o.append(t(171,53,"N₁(2′-OMe) — mRNA",I,8.6,anchor='middle',w='600'))
    o.append(t(208,78,"自由 3′-OH",B,8.2,anchor='middle',w='600'))
    o.append(t(12,104,'四步：去 Pi → 接 GTP → N7 甲基 → 2′-O 甲基',M,8.4))
    o.append(t(12,122,'功能：防 5′-exo、CBC 辨識、促轉譯、出核',I,8.4,w='600'))
    o.append(t(12,140,'國考：真核 mRNA 兩端皆具自由 3′-OH！',B,8.6,w='600'))
    return ''.join(o)

@fig('ch26-26.3-2','真核 Intron 與 Exon 構造；E. coli 無法移除 intron')
def _():
    o=[]
    segs=[(10,36,'E1',A,AS),(46,66,'Intron',B,BS),(112,34,'E2',A,AS),(146,52,'Intron',B,BS),(198,32,'E3',A,AS)]
    for x,w,lb,col,fl in segs:
        o.append(f'<rect x="{x}" y="22" width="{w}" height="24" rx="4" fill="{fl}" stroke="{col}" stroke-width="1.2"/>')
        o.append(t(x+w/2,38,lb,col,8.5,anchor='middle',w='600'))
    o.append(t(12,66,'人類：>20萬 introns / ~2萬基因（均 8 個）',I,8.5))
    o.append(t(12,84,'Exon 100–200 bp；Intron 均 ~1,800 bp',M,8.4))
    o.append(f'<rect x="10" y="96" width="104" height="40" rx="5" fill="{GS}" stroke="{G}" stroke-width="1.2"/>')
    o.append(t(62,113,'Histone 例外',G,9,anchor='middle',w='600'))
    o.append(t(62,127,'脊椎動物無 intron',M,8,anchor='middle'))
    o.append(f'<rect x="122" y="96" width="108" height="40" rx="5" fill="{BS}" stroke="{B}" stroke-width="1.2"/>')
    o.append(t(176,113,'E. coli 無法剪接',B,9,anchor='middle',w='600'))
    o.append(t(176,127,'塞真核基因難表現',M,8,anchor='middle'))
    return ''.join(o)

@fig('ch26-26.3-3','Group I 外來 G 攻擊 vs Group II 內部 A 2′-OH 套繩')
def _():
    o=[]
    # Top: Group I
    o.append(t(8,18,'Group I（Cech 四膜蟲 ribozyme）',A,9,w='600'))
    o.append(f'<line x1="8" y1="42" x2="112" y2="42" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<rect x="16" y="54" width="38" height="16" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.3"/>')
    o.append(t(35,66,'外來 G',A,8,anchor='middle',w='600'))
    o.append(arrow(44,54,54,44,A,1.3))
    o.append(tag(56,42,122,44,'3′-OH 攻擊',A,size=9,sub='無 lariat 套繩'))
    o.append(f'<line x1="8" y1="78" x2="232" y2="78" stroke="{L}" stroke-width="1"/>')
    # Bottom: Group II
    o.append(t(8,96,'Group II（自剪接形成 lariat）',G,9,w='600'))
    o.append(f'<path d="M 16 124 L 46 124 C 46 100 84 100 84 124 L 106 124" fill="none" stroke="{G}" stroke-width="2.2"/>')
    o.append(f'<circle cx="72" cy="112" r="7" fill="{GS}" stroke="{G}" stroke-width="1.4"/>')
    o.append(t(72,115,'A',G,8.5,anchor='middle',w='600'))
    o.append(tag(72,112,122,116,'內部 A 2′-OH',G,size=9,sub='攻擊形成套繩'))
    return ''.join(o)

@fig('ch26-26.3-4','Spliceosome 五個 snRNP 與 GU–AG 套繩剪接')
def _():
    o=[]
    o.append(f'<rect x="8" y="18" width="44" height="20" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.2"/>')
    o.append(t(30,32,'Exon 1',A,8.2,anchor='middle',w='600'))
    o.append(f'<line x1="52" y1="28" x2="188" y2="28" stroke="{B}" stroke-width="2.2"/>')
    o.append(t(66,22,'GU',B,8.5,anchor='middle',w='600',mono=True))
    o.append(t(120,22,'A (分支點)',G,8.2,anchor='middle',w='600'))
    o.append(t(174,22,'AG',B,8.5,anchor='middle',w='600',mono=True))
    o.append(f'<rect x="188" y="18" width="44" height="20" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.2"/>')
    o.append(t(210,32,'Exon 2',A,8.2,anchor='middle',w='600'))
    # 5 snRNP pills
    sn=[(10,54,'U1','認 5′GU',A,AS),(86,54,'U2','認分支 A',G,GS),(162,54,'U4','鎖住 U6',M,P),
        (10,100,'U5','對齊切位',M,P),(86,100,'U6','活性催化',B,BS),(162,100,'NTC','大複合體',A,AS)]
    for x,y,nm,sub,col,fl in sn:
        o.append(f'<rect x="{x}" y="{y}" width="68" height="36" rx="6" fill="{fl}" stroke="{col}" stroke-width="1.3"/>')
        o.append(t(x+34,y+15,nm,col,9.5,anchor='middle',w='600'))
        o.append(t(x+34,y+29,sub,I,8,anchor='middle'))
    return ''.join(o)

@fig('ch26-26.3-5','Minor Spliceosome 處理 ~1% AU–AC 稀有 intron')
def _():
    o=[]
    o.append(t(12,20,'Major (99%) vs Minor (~1%)',I,9.5,w='600'))
    o.append(f'<rect x="10" y="30" width="220" height="44" rx="6" fill="{P}" stroke="{L}" stroke-width="1.2"/>')
    o.append(t(20,48,'Major：GU — AG',A,9.2,w='600'))
    o.append(t(20,64,'U1 · U2 · U4 · U6 (+ U5)',M,8.8,mono=True))
    o.append(arrow(120,76,120,90,B,1.4))
    o.append(f'<rect x="10" y="92" width="220" height="48" rx="6" fill="{BS}" stroke="{B}" stroke-width="1.4"/>')
    o.append(t(20,110,'Minor：5′-AU — AC-3′',B,9.2,w='600'))
    o.append(t(20,128,'U11 · U12 · U4atac · U6atac (+ U5)',I,8.5,mono=True))
    return ''.join(o)

@fig('ch26-26.3-6','3′ Poly(A) Tail 訊號 AAUAAA、PAP 免模板與原核差異')
def _():
    o=[]
    o.append(f'<line x1="8" y1="38" x2="232" y2="38" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<rect x="18" y="26" width="66" height="24" rx="5" fill="{AS}" stroke="{A}" stroke-width="1.4"/>')
    o.append(t(51,42,'AAUAAA',A,9,anchor='middle',w='600',mono=True))
    o.append(t(51,62,'上游 10–30 nt',M,7.8,anchor='middle'))
    o.append(arrow(114,14,114,32,B,1.5))
    o.append(t(114,11,'內切',B,8.5,anchor='middle',w='600'))
    o.append(f'<rect x="148" y="26" width="72" height="24" rx="5" fill="{P}" stroke="{M}" stroke-width="1.2"/>')
    o.append(t(184,42,'G/U-rich',M,8.6,anchor='middle',w='600'))
    o.append(t(184,62,'下游 20–40 nt',M,7.8,anchor='middle'))
    o.append(f'<rect x="10" y="76" width="220" height="32" rx="6" fill="{GS}" stroke="{G}" stroke-width="1.3"/>')
    o.append(t(120,90,'PAP 不需模板加 80–250 A',G,9.2,anchor='middle',w='600'))
    o.append(t(120,103,'不是抄 DNA poly(T)！（國考）',I,8.2,anchor='middle'))
    o.append(t(12,128,'真核：穩定＋促轉譯（胞質縮短）',A,8.4,w='600'))
    o.append(t(12,143,'細菌：poly(A) 反而促進 mRNA 降解！',B,8.4,w='600'))
    return ''.join(o)

@fig('ch26-26.3-7','Calcitonin/CGRP 選擇性加工與 SMA 三大治療藥')
def _():
    o=[]
    o.append(t(10,16,'Calcitonin 基因（組織特異剪接/加尾）',A,8.8,w='600'))
    o.append(f'<rect x="10" y="24" width="104" height="28" rx="5" fill="{AS}" stroke="{A}" stroke-width="1.2"/>')
    o.append(t(62,36,'甲狀腺：E1-2-3-4',A,8.2,anchor='middle',w='600'))
    o.append(t(62,48,'→ Calcitonin',M,8,anchor='middle'))
    o.append(f'<rect x="124" y="24" width="106" height="28" rx="5" fill="{GS}" stroke="{G}" stroke-width="1.2"/>')
    o.append(t(177,36,'腦：E1-2-3-5-6',G,8.2,anchor='middle',w='600'))
    o.append(t(177,48,'→ CGRP',M,8,anchor='middle'))
    o.append(f'<line x1="8" y1="62" x2="232" y2="62" stroke="{L}" stroke-width="1"/>')
    o.append(t(10,78,'SMA（缺 SMN1；SMN2 跳過 Exon 7）',B,8.8,w='600'))
    drugs=[(86,'Zolgensma','AAV9 靜脈補 SMN1 基因',A),(108,'Spinraza','鞘內 ASO 擋 hnRNP 保 E7',G),(130,'Evrysdi','口服小分子調 SMN2 剪接',B)]
    for y,nm,desc,col in drugs:
        o.append(t(12,y+11,nm,col,8.8,w='600'))
        o.append(t(80,y+11,desc,I,8.2))
    return ''.join(o)
