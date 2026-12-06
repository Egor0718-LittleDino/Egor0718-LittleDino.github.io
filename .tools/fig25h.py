# -*- coding: utf-8 -*-
"""Ch25 25.5 卡片標註圖(前半)。"""
import sys; sys.path.insert(0,'/home/claude/dgm')
from cardfig import *

@fig('ch25-25.5-0','Driver 與 passenger;missense、nonsense、frameshift')
def _():
    o=[]
    o.append(f'<rect x="8" y="16" width="26" height="16" rx="4" fill="{BS}" stroke="{B}" stroke-width="1.4"/>')
    o.append(t(21,28,'1–10',B,7.5,anchor='middle',w='600'))
    o.append(f'<rect x="40" y="16" width="96" height="16" rx="4" fill="{P}" stroke="{M}" stroke-width="1.1"/>')
    o.append(t(88,28,'10 ~ 100,000+',M,7.5,anchor='middle'))
    o.append(tag(21,16,148,18,'driver',B,size=9.5,sub='真正推動癌化'))
    o.append(tag(100,32,148,56,'passenger',M,size=9.5,sub='只是搭便車'))
    o.append(f'<line x1="8" y1="62" x2="136" y2="62" stroke="{L}" stroke-width="1"/>')
    rows=[('missense','換成不同胺基酸',A),('nonsense','變成終止碼 → 截短',B),('frameshift','插入/缺失 → 讀框位移',B)]
    for i,(nm,job,col) in enumerate(rows):
        y=76+i*22
        for k in range(5):
            fl = (BS if (k==2 and i<2) else P)
            st = (col if (k==2 and i<2) else M)
            o.append(f'<rect x="{8+k*13}" y="{y-9}" width="11" height="11" rx="2" fill="{fl}" stroke="{st}" stroke-width="1"/>')
        if i==2:
            o.append(arrow(74,y-4,84,y-4,B,1.2))
        o.append(t(90 if i<2 else 90,y,nm,col,8.5,w='600'))
        o.append(t(90,y+10,job,M,7.5))
    o.append(t(8,146,'三種都是 nonsilent mutation',I,8.5,w='600'))
    return ''.join(o)

@fig('ch25-25.5-1','Ames test 與修復基因缺陷造成的癌症')
def _():
    o=[]
    o.append(f'<circle cx="34" cy="36" r="24" fill="{P}" stroke="{M}" stroke-width="1.4"/>')
    o.append(f'<circle cx="104" cy="36" r="24" fill="{P}" stroke="{B}" stroke-width="1.6"/>')
    pts0=[(28,30),(40,42)]
    pts1=[(96,26),(110,30),(100,44),(114,42),(104,34),(92,38),(116,32),(98,50)]
    for x,y in pts0: o.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{M}"/>')
    for x,y in pts1: o.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{B}"/>')
    o.append(t(34,70,'對照',M,8,anchor='middle'))
    o.append(t(104,70,'加入待測物',B,8,anchor='middle'))
    o.append(tag(118,24,146,22,'回復菌落變多',B,size=9.5,sub='= 致突變性強'))
    o.append(t(8,88,'his 突變的 Salmonella 回復了',M,8.5))
    o.append(f'<line x1="8" y1="96" x2="232" y2="96" stroke="{L}" stroke-width="1"/>')
    dis=[('XP','NER 壞掉',B),('HNPCC','MMR 壞掉',A),('BRCA1/2','雙股斷裂修復壞掉',G)]
    for i,(nm,why,col) in enumerate(dis):
        y=112+i*14
        o.append(f'<rect x="8" y="{y-9}" width="52" height="12" rx="6" fill="{BS if col==B else (AS if col==A else GS)}" stroke="{col}" stroke-width="1.1"/>')
        o.append(t(34,y,nm,col,7.5,anchor='middle',w='600'))
        o.append(t(66,y,why,M,8.5))
    return ''.join(o)

@fig('ch25-25.5-2','五個系統按損傷型態分流')
def _():
    o=[]
    rows=[('配錯了','MMR',A),('單一鹼基壞','BER',G),('一整段扭曲','NER',B),
          ('能原地改','Direct',M),('來不及修','TLS',B)]
    for i,(dmg,sysn,col) in enumerate(rows):
        y=18+i*26
        o.append(f'<rect x="8" y="{y}" width="74" height="20" rx="5" fill="{P}" stroke="{L}" stroke-width="1"/>')
        o.append(t(45,y+14,dmg,I,8.5,anchor='middle'))
        o.append(arrow(84,y+10,100,y+10,M,1.2))
        o.append(f'<rect x="104" y="{y}" width="56" height="20" rx="5" '
                 f'fill="{AS if col==A else (GS if col==G else (BS if col==B else P))}" stroke="{col}" stroke-width="1.4"/>')
        o.append(t(132,y+14,sysn,col,9,anchor='middle',w='600'))
    o.append(t(168,32,'先看損傷',I,9,w='600'))
    o.append(t(168,46,'長什麼樣,',M,8.5))
    o.append(t(168,58,'再決定用哪一套',M,8.5))
    o.append(t(168,84,'TLS 是最後手段,',M,8.5))
    o.append(t(168,96,'會留下突變',B,8.5,w='600'))
    return ''.join(o)

@fig('ch25-25.5-3','MMR 怎麼知道哪一股是錯的:Dam 甲基化的 GATC')
def _():
    o=[]
    o.append(f'<line x1="8" y1="34" x2="150" y2="34" stroke="{M}" stroke-width="2.4"/>')
    o.append(f'<line x1="8" y1="50" x2="150" y2="50" stroke="{A}" stroke-width="2.4"/>')
    o.append(t(8,26,'親代股',M,8)); o.append(t(8,64,'新生股',A,8))
    for x in (46,104):
        o.append(f'<rect x="{x}" y="28" width="22" height="12" rx="2" fill="{P}" stroke="{M}" stroke-width="1"/>')
        o.append(t(x+11,37,'GATC',M,6.5,anchor='middle',mono=True))
        o.append(f'<circle cx="{x+11}" cy="22" r="4" fill="{GS}" stroke="{G}" stroke-width="1.2"/>')
        o.append(t(x+11,25,'M',G,6,anchor='middle',w='600'))
        o.append(f'<rect x="{x}" y="44" width="22" height="12" rx="2" fill="{P}" stroke="{A}" stroke-width="1"/>')
        o.append(t(x+11,53,'GATC',A,6.5,anchor='middle',mono=True))
    o.append(f'<circle cx="86" cy="50" r="4.4" fill="{BS}" stroke="{B}" stroke-width="1.4"/>')
    o.append(tag(57,22,150,20,'Dam 甲基化',G,size=9,sub='只有親代股有'))
    o.append(tag(86,56,150,58,'mismatch',B,size=9,sub='MutS 認出扭曲'))
    o.append(tag(115,56,150,96,'切沒甲基的那股',A,size=9,sub='MutH 動手'))
    o.append(t(8,128,'MutS 認 → MutL 連 → MutH 切',I,9,w='600'))
    o.append(t(8,142,'→ UvrD 解旋 → exo 切 → Pol III 補 → ligase 封',M,8))
    return ''.join(o)

@fig('ch25-25.5-4','MMR 壞掉 → microsatellite instability → HNPCC')
def _():
    o=[]
    o.append(t(8,16,'正常',M,8.5))
    for k in range(6):
        o.append(f'<rect x="{8+k*16}" y="22" width="14" height="12" rx="2" fill="{P}" stroke="{M}" stroke-width="1"/>')
        o.append(t(15+k*16,31,'CA',M,6.5,anchor='middle',mono=True))
    o.append(t(8,56,'MMR 壞掉',B,8.5,w='600'))
    for k in range(8):
        o.append(f'<rect x="{8+k*16}" y="62" width="14" height="12" rx="2" fill="{BS}" stroke="{B}" stroke-width="1"/>')
        o.append(t(15+k*16,71,'CA',B,6.5,anchor='middle',mono=True))
    o.append(tag(100,34,150,100,'重複單位 1–4 nt',M,size=9,sub='長度變得不穩定'))
    o.append(tag(132,62,150,126,'microsatellite',B,size=9,sub='instability'))
    o.append(f'<rect x="8" y="92" width="120" height="18" rx="9" fill="{BS}" stroke="{B}" stroke-width="1.3"/>')
    o.append(t(68,105,'HNPCC / Lynch syndrome',B,8,anchor='middle',w='600'))
    o.append(t(8,126,'約 1/250 人帶有;占大腸癌約 15%',M,8.5))
    o.append(t(8,140,'最常見:hMLH1 與 hMSH2',I,8.5,w='600'))
    return ''.join(o)
