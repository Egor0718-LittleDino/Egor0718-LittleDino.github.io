# -*- coding: utf-8 -*-
"""Ch26 26.2 卡片標註圖（7 張）：圖在右、關鍵詞標在圖上、拉線對應。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardfig import *

@fig('ch26-26.2-0','真核三種核內 RNA 聚合酶分工')
def _():
    o=[]
    rows=[(14,'Pol I','核仁','18S/5.8S/28S rRNA',M,P),
          (60,'Pol II','核質','hnRNA / mRNA / ncRNA',A,AS),
          (106,'Pol III','核質','tRNA · 5S rRNA · U6',G,GS)]
    for y,nm,loc,prod,col,fl in rows:
        o.append(f'<rect x="8" y="{y}" width="54" height="32" rx="6" fill="{fl}" stroke="{col}" stroke-width="1.5"/>')
        o.append(t(35,y+15,nm,col,10,anchor='middle',w='600'))
        o.append(t(35,y+27,loc,M,8,anchor='middle'))
        o.append(arrow(64,y+16,84,y+16,col,1.4))
        o.append(f'<rect x="86" y="{y}" width="146" height="32" rx="6" fill="{P}" stroke="{col}" stroke-width="1.1"/>')
        o.append(t(159,y+20,prod,I,9.2,anchor='middle',w='600'))
    return ''.join(o)

@fig('ch26-26.2-1','Pol II 12 次單元與 RBP1 CTD 尾巴')
def _():
    o=[]
    o.append(f'<ellipse cx="56" cy="54" rx="44" ry="32" fill="{AS}" stroke="{A}" stroke-width="1.8"/>')
    o.append(t(56,48,'Pol II',A,11,anchor='middle',w='600'))
    o.append(t(56,63,'12 次單元 >510k',M,8,anchor='middle'))
    o.append(t(56,75,'RBP1≈β′ · RBP2≈β',M,7.6,anchor='middle'))
    # CTD tail
    o.append(f'<path d="M 96 68 Q 134 94 176 74 T 226 88" fill="none" stroke="{B}" stroke-width="3"/>')
    for cx,cy in ((130,82),(162,78),(194,76)):
        o.append(f'<circle cx="{cx}" cy="{cy-10}" r="6" fill="{BS}" stroke="{B}" stroke-width="1.2"/>')
        o.append(t(cx,cy-7,'P',B,8,anchor='middle',w='600'))
    o.append(tag(162,78,128,24,'CTD 尾巴',B,size=10,sub='—YSPTSPS—'))
    o.append(t(12,118,'重複次數：酵母 26 次、人類/小鼠 52 次',I,8.8,w='600'))
    o.append(t(12,134,'Ser 磷酸化協調轉錄延長與 RNA 加工',M,8.5))
    return ''.join(o)

@fig('ch26-26.2-2','真核 Pol II 啟動子元件（無 Pribnow box）')
def _():
    o=[]
    o.append(ds(8,232,54,M,4,2.0,.5))
    boxes=[(12,44,'GC/CAAT',M,P),(70,58,'TATA -30',A,AS),(150,58,'Inr +1',G,GS)]
    for x,w,lb,col,fl in boxes:
        o.append(f'<rect x="{x}" y="42" width="{w}" height="28" rx="5" fill="{fl}" stroke="{col}" stroke-width="1.4"/>')
        o.append(t(x+w/2,60,lb,col,8.8,anchor='middle',w='600'))
    o.append(t(99,84,'TATAAA',A,8.5,anchor='middle',mono=True))
    o.append(t(179,84,'YYAN(T/A)YY',G,8,anchor='middle',mono=True))
    o.append(t(12,106,'~80% 人類啟動子缺 TATA，仍由 TFIID 定位',I,8.6))
    o.append(f'<rect x="12" y="118" width="216" height="24" rx="5" fill="{BS}" stroke="{B}" stroke-width="1.2"/>')
    o.append(t(120,134,'× 不含 Pribnow box（那是原核！）',B,9,anchor='middle',w='600'))
    return ''.join(o)

@fig('ch26-26.2-3','PIC 組裝順序與 GTF 分工')
def _():
    o=[]
    o.append(ds(8,232,114,M,4,2.0,.5))
    o.append(f'<rect x="26" y="96" width="44" height="20" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.4"/>')
    o.append(t(48,110,'TFIID/TBP',A,7.6,anchor='middle',w='600'))
    o.append(f'<rect x="74" y="88" width="40" height="24" rx="4" fill="{P}" stroke="{M}" stroke-width="1.3"/>')
    o.append(t(94,104,'IIA/B',I,8.2,anchor='middle',w='600'))
    o.append(f'<ellipse cx="144" cy="86" rx="28" ry="20" fill="{GS}" stroke="{G}" stroke-width="1.5"/>')
    o.append(t(144,84,'Pol II',G,9,anchor='middle',w='600'))
    o.append(t(144,96,'+ TFIIF',G,7.6,anchor='middle'))
    o.append(f'<rect x="178" y="84" width="46" height="26" rx="4" fill="{BS}" stroke="{B}" stroke-width="1.4"/>')
    o.append(t(201,101,'IIE / IIH',B,8.2,anchor='middle',w='600'))
    o.append(tag(48,96,12,24,'① TBP/D 認啟動子',A,size=8.8))
    o.append(tag(144,66,12,48,'② IIB/A 穩 → Pol II+IIF 護送',G,size=8.6))
    o.append(tag(201,84,228,48,'③ IIH 解旋',B,anchor='end',size=8.8))
    o.append(t(12,138,'完整活性 PIC 逾 50 條多肽',M,8.6))
    return ''.join(o)

@fig('ch26-26.2-4','TFIIH 磷酸化 CTD 啟動延長並偶聯 NER 修復')
def _():
    o=[]
    o.append(f'<rect x="10" y="18" width="66" height="36" rx="6" fill="{BS}" stroke="{B}" stroke-width="1.5"/>')
    o.append(t(43,35,'TFIIH',B,10,anchor='middle',w='600'))
    o.append(t(43,48,'+ CDK9',M,8,anchor='middle'))
    o.append(arrow(78,30,114,30,G,1.5))
    o.append(f'<rect x="116" y="14" width="116" height="34" rx="6" fill="{GS}" stroke="{G}" stroke-width="1.4"/>')
    o.append(t(174,29,'磷酸化 CTD Ser',G,9.2,anchor='middle',w='600'))
    o.append(t(174,42,'→ 啟動 Elongation',I,8.5,anchor='middle'))
    o.append(arrow(43,56,43,86,A,1.5))
    o.append(f'<rect x="10" y="88" width="106" height="44" rx="6" fill="{AS}" stroke="{A}" stroke-width="1.4"/>')
    o.append(t(63,106,'遇 DNA 損傷停滯',A,8.8,anchor='middle',w='600'))
    o.append(t(63,122,'招募 NER 修復',I,8.8,anchor='middle'))
    o.append(f'<rect x="126" y="72" width="106" height="60" rx="6" fill="{P}" stroke="{L}" stroke-width="1.2"/>')
    o.append(t(179,90,'60–70 nt 後',I,8.8,anchor='middle',w='600'))
    o.append(t(179,106,'釋放 IIE、IIH',M,8.4,anchor='middle'))
    o.append(t(179,122,'TFIIF 留任伴隨',G,8.4,anchor='middle',w='600'))
    return ''.join(o)

@fig('ch26-26.2-5','Actinomycin D 夾 G≡C 與 Rifampin 鎖死細菌 β 次單元')
def _():
    o=[]
    # Top: Actinomycin D
    o.append(ds(12,102,28,M,10,2.2,.8))
    o.append(f'<rect x="46" y="20" width="20" height="26" rx="3" fill="{BS}" stroke="{B}" stroke-width="1.4"/>')
    o.append(t(56,37,'ActD',B,7.5,anchor='middle',w='600'))
    o.append(tag(66,33,116,28,'Actinomycin D',B,size=9.5,sub='嵌入 G≡C · 原/真核通殺'))
    o.append(f'<line x1="8" y1="68" x2="232" y2="68" stroke="{L}" stroke-width="1"/>')
    # Bottom: Rifampin
    o.append(f'<rect x="12" y="84" width="72" height="40" rx="8" fill="{AS}" stroke="{A}" stroke-width="1.5"/>')
    o.append(t(48,102,'細菌 β 次單元',A,8.8,anchor='middle',w='600'))
    o.append(t(48,116,'516/526/531',M,7.8,anchor='middle',mono=True))
    o.append(f'<circle cx="80" cy="96" r="9" fill="{GS}" stroke="{G}" stroke-width="1.5"/>')
    o.append(t(80,99,'Rif',G,7.5,anchor='middle',w='600'))
    o.append(tag(89,96,116,96,'Rifampin (TB)',G,size=9.5,sub='只抑細菌 · 卡 2–3 nt'))
    o.append(t(12,142,'阻斷 promoter clearance；突變 β 致抗藥',M,8.4))
    return ''.join(o)

@fig('ch26-26.2-6','α-Amanitin 對三種真核 RNA 聚合酶的敏感度差異')
def _():
    o=[]
    o.append(t(12,18,'毒鵝膏 α-amanitin（只抑真核）',B,9.5,w='600'))
    bars=[(34,'Pol II (mRNA)',132,'極敏感',B,BS),
          (70,'Pol III (tRNA)',64,'高濃度抑',A,AS),
          (106,'Pol I (rRNA)',12,'不敏感',M,P)]
    for y,lb,bw,st,col,fl in bars:
        o.append(t(10,y+14,lb,I,8.8,w='600'))
        o.append(f'<rect x="92" y="{y}" width="{bw}" height="20" rx="4" fill="{fl}" stroke="{col}" stroke-width="1.3"/>')
        o.append(t(92+bw+6,y+14,st,col,8.8,w='600'))
    o.append(t(10,144,'48h 猛爆肝衰竭；致死量一粒米',M,8.4))
    return ''.join(o)
