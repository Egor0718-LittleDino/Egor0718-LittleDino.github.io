# -*- coding: utf-8 -*-
"""Ch26 26.5 卡片標註圖（7 張）：圖在右、關鍵詞標在圖上、拉線對應。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardfig import *

@fig('ch26-26.5-0','反轉錄酶（RT）三種活性與無校對高錯誤率')
def _():
    o=[]
    o.append(f'<rect x="12" y="16" width="54" height="24" rx="5" fill="{AS}" stroke="{A}" stroke-width="1.4"/>')
    o.append(t(39,32,'DNA',A,9.5,anchor='middle',w='600'))
    o.append(f'<rect x="12" y="72" width="54" height="24" rx="5" fill="{GS}" stroke="{G}" stroke-width="1.4"/>')
    o.append(t(39,88,'RNA',G,9.5,anchor='middle',w='600'))
    o.append(arrow(30,42,30,70,M,1.4))
    o.append(arrow(48,70,48,42,B,1.8))
    o.append(t(62,59,'RT',B,9.5,w='600'))
    o.append(f'<rect x="92" y="14" width="140" height="84" rx="6" fill="{P}" stroke="{B}" stroke-width="1.2"/>')
    o.append(t(102,32,'RT 三活性（5′→3′）',B,9,w='600'))
    o.append(t(102,50,'① RNA→DNA',I,8.6))
    o.append(t(102,66,'② 降解 RNA 模板',I,8.6))
    o.append(t(102,82,'③ DNA→DNA',I,8.6))
    o.append(t(10,120,'引子：前宿主 tRNA（無 3′→5′ 校對）',I,8.6,w='600'))
    o.append(t(10,138,'錯率 ~1/20,000 → 病毒快速演化',B,8.6))
    return ''.join(o)

@fig('ch26-26.5-1','反轉錄病毒基因體 LTR–gag–pol–env–LTR 與 9 bp 重複')
def _():
    o=[]
    segs=[(8,34,'LTR',B,BS),(42,48,'gag',A,AS),(90,62,'pol',G,GS),(152,46,'env',M,P),(198,34,'LTR',B,BS)]
    for x,w,lb,col,fl in segs:
        o.append(f'<rect x="{x}" y="24" width="{w}" height="26" rx="4" fill="{fl}" stroke="{col}" stroke-width="1.3"/>')
        o.append(t(x+w/2,41,lb,col,8.8,anchor='middle',w='600'))
    o.append(tag(25,50,12,78,'LTR 促嵌入+啟動子',B,size=8.6))
    o.append(tag(66,50,12,102,'gag 核心 · env 套膜',A,size=8.6))
    o.append(tag(121,50,124,102,'pol：PR/IN/RT',G,size=8.6))
    o.append(f'<rect x="8" y="116" width="224" height="24" rx="5" fill="{P}" stroke="{L}" stroke-width="1.1"/>')
    o.append(t(120,132,'Integrase 交錯切 → Pol I 補出兩端 9 bp 重複',M,8.2,anchor='middle'))
    return ''.join(o)

@fig('ch26-26.5-2','Rous sarcoma virus (src) 與 HIV 高突變特性')
def _():
    o=[]
    o.append(f'<rect x="8" y="14" width="224" height="54" rx="6" fill="{AS}" stroke="{A}" stroke-width="1.3"/>')
    o.append(t(18,32,'Rous sarcoma virus（腫瘤病毒）',A,9,w='600'))
    o.append(t(18,48,'帶 src 致癌基因（tyrosine kinase）',I,8.5))
    o.append(t(18,62,'過度表現 → 細胞失控增殖致癌',M,8.2))
    o.append(f'<rect x="8" y="80" width="224" height="58" rx="6" fill="{BS}" stroke="{B}" stroke-width="1.3"/>')
    o.append(t(18,98,'HIV（9.7 kb · 殺死 T 淋巴球）',B,9,w='600'))
    o.append(t(18,114,'選擇性剪接產多種蛋白',I,8.5))
    o.append(t(18,130,'RT 錯率再高 10 倍 → 疫苗難開發',B,8.4,w='600'))
    return ''.join(o)

@fig('ch26-26.5-3','AZT 缺 3′-OH 鏈終止劑與 HIV 蛋白酶抑制劑')
def _():
    o=[]
    # Top: AZT
    o.append(f'<polygon points="24,22 50,22 58,44 37,56 16,44" fill="{BS}" stroke="{B}" stroke-width="1.5"/>')
    o.append(t(37,42,'AZT',B,9,anchor='middle',w='600'))
    o.append(t(16,66,'3′-N₃',B,8.8,w='600'))
    o.append(tag(54,44,82,26,'無 3′-OH → 鏈終止',B,size=9.2,sub='親和 HIV RT >> 人類 Pol'))
    o.append(t(82,58,'過量傷骨髓致貧血（國考×5）',M,8.1))
    o.append(f'<line x1="8" y1="74" x2="232" y2="74" stroke="{L}" stroke-width="1"/>')
    # Bottom: PI + combination
    o.append(f'<rect x="10" y="84" width="220" height="54" rx="6" fill="{AS}" stroke="{A}" stroke-width="1.3"/>')
    o.append(t(20,101,'HIV 蛋白酶抑制劑（Indinavir 等）',A,9,w='600'))
    o.append(t(20,117,'–OH 模擬四面體過渡態 · benzyl 定位',I,8.4))
    o.append(t(20,131,'合併 RT 抑制劑抗突變（另有 Entecavir/TDF）',M,8))
    return ''.join(o)

@fig('ch26-26.5-4','Telomerase 自帶 ~150 nt RNA 模板延伸染色體 3′ 端')
def _():
    o=[]
    o.append(f'<line x1="10" y1="36" x2="156" y2="36" stroke="{A}" stroke-width="2.6"/>')
    o.append(f'<line x1="10" y1="54" x2="108" y2="54" stroke="{M}" stroke-width="2.4"/>')
    o.append(t(10,28,'5′',M,8.5)); o.append(t(158,39,'3′ 突出端 (TxGy)',A,8.5,w='600'))
    o.append(t(112,57,'5′ 逐代縮短',B,8.2))
    # Telomerase RNA template
    o.append(f'<rect x="102" y="66" width="126" height="32" rx="6" fill="{GS}" stroke="{G}" stroke-width="1.5"/>')
    o.append(t(165,80,'Telomerase (RNP)',G,9,anchor='middle',w='600'))
    o.append(t(165,93,'~150 nt RNA (1.5× CyAx)',I,7.8,anchor='middle'))
    o.append(arrow(156,66,156,42,G,1.5))
    o.append(t(10,120,'特化反轉錄酶：延伸 3′ 端後 Pol 補齊',I,8.5))
    o.append(t(10,138,'國考：癌細胞活性高 → 無法正常老化',B,8.6,w='600'))
    return ''.join(o)

@fig('ch26-26.5-5','哺乳類端粒 3′ 端回折入侵形成 T loop 與 TRF1/2')
def _():
    o=[]
    # T-loop curve
    o.append(f'<path d="M 10 66 L 78 66 C 98 22 162 22 162 66 C 162 110 98 110 78 66" fill="none" stroke="{A}" stroke-width="2.4"/>')
    o.append(f'<path d="M 10 72 L 74 72" fill="none" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<circle cx="118" cy="34" r="8" fill="{GS}" stroke="{G}" stroke-width="1.4"/>')
    o.append(t(118,37,'1',G,8,anchor='middle',w='600'))
    o.append(f'<circle cx="80" cy="66" r="9" fill="{BS}" stroke="{B}" stroke-width="1.5"/>')
    o.append(t(80,69,'2',B,8.5,anchor='middle',w='600'))
    o.append(tag(156,52,174,34,'T loop',A,size=9.5,sub='3′ 入侵雙股'))
    o.append(tag(88,68,174,84,'TRF2 關鍵',B,size=9.2,sub='+ TRF1 護尾'))
    o.append(t(10,128,'隱藏末端 → 不被核酸酶或 DSB 修復誤切',I,8.5,w='600'))
    return ''.join(o)

@fig('ch26-26.5-6','RNA 世界假說、Joyce 交叉複製核酶與 SELEX 篩選')
def _():
    o=[]
    o.append(f'<rect x="8" y="10" width="104" height="50" rx="6" fill="{AS}" stroke="{A}" stroke-width="1.3"/>')
    o.append(t(60,26,'RNA 世界假說',A,9,anchor='middle',w='600'))
    o.append(t(60,40,'資訊 + 催化合一',I,8.2,anchor='middle'))
    o.append(t(60,53,'早地 HCN→Adenine',M,7.8,anchor='middle'))
    o.append(f'<rect x="122" y="10" width="110" height="50" rx="6" fill="{GS}" stroke="{G}" stroke-width="1.3"/>')
    o.append(t(177,26,'Joyce 交叉核酶',G,9,anchor='middle',w='600'))
    o.append(t(177,40,'E ⇄ E′ 互相組裝',I,8.2,anchor='middle'))
    o.append(t(177,53,'無蛋白指數複製',M,7.8,anchor='middle'))
    # SELEX cycle below
    o.append(f'<rect x="8" y="72" width="224" height="68" rx="6" fill="{P}" stroke="{B}" stroke-width="1.3"/>')
    o.append(t(18,89,'SELEX（篩選高親和力 Aptamer）',B,9,w='600'))
    o.append(t(18,106,'10¹⁵ 隨機 25 nt RNA → 親和管柱結合',I,8.3))
    o.append(t(18,121,'→ 鹽洗脫 → RT-PCR 擴增 → 轉錄循環',I,8.3))
    o.append(t(18,134,'Ribozyme 靠 3D 結構（41 nt~>400 nt）',M,7.9))
    return ''.join(o)
