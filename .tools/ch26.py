# -*- coding: utf-8 -*-
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

def badge(x,y,n,col=ACC,r=10):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ACCS if col==ACC else PAPER}" stroke="{col}" stroke-width="1.4"/>'
            f'<text x="{x}" y="{y+3.6}" fill="{col}" font-size="10" font-weight="700" '
            f'text-anchor="middle" font-family="{MONO}">{n}</text>')

# ================================================== D1 26.1 原核轉錄與終止
def d_prok():
    S='c26-prok'; W,H=1080,476
    o=[head(S,'原核轉錄：啟動子定位、六步循環與兩種終止',
        '細菌 RNA 聚合酶核心酶 α₂ββ′ω 結合 σ 認出 -35 與 -10 (Pribnow box)，釋放 σ 換上 NusA 延長，最後由 ρ-independent 髮夾或 ρ-dependent 解旋終止。',W,H)]
    o.append(eyebrow(28,22,'26.1 原核轉錄全景'))
    o.append(label(28+textw('26.1 原核轉錄全景',8.5,True)+32,22,
        '上排是啟動子與全酶對應，中排是六步循環，下排是兩種終止的決定差異',MUT,10.5))

    # --- Top panel: Promoter anatomy + holoenzyme subunits ---
    o.append(f'<rect x="28" y="46" width="1024" height="122" rx="8" fill="{PAPER}" stroke="{LINE}" stroke-width="1"/>')
    o.append(eyebrow(44,66,'A · E. coli 啟動子（-70 至 +30）與全酶對位'))
    # DNA duplex line
    yD=116
    o.append(hline(60,640,yD,MUT,None,None,2.4))
    o.append(hline(60,640,yD+8,MUT,None,None,1.6))
    o.append(slabel(54,yD+5,"5′",MUT,8.5,'end'))
    o.append(slabel(646,yD+5,"3′",MUT,8.5,'start'))
    # Promoter elements
    elems=[(92,98,'UP element','-60~-40 (AT-rich)',GOOD,GOODS,'結合 α 次單元'),
           (226,104,'-35 區','TTGACA',ACC,ACCS,'σ⁷⁰ 辨識'),
           (366,116,'-10 Pribnow','TATAAT',ACC,ACCS,'σ⁷⁰ 辨識/解開'),
           (520,76,'+1 起點','RNA 5′',BAD,BADS,'不需 primer')]
    for ex,ew,nm,seq,col,fl,note in elems:
        o.append(f'<rect x="{ex}" y="{yD-12}" width="{ew}" height="32" rx="5" fill="{fl}" stroke="{col}" stroke-width="1.4"/>')
        o.append(label(ex+ew/2,yD+1,nm,col,9.5,anchor='middle',weight='600'))
        o.append(label(ex+ew/2,yD+14,seq,INK,8.5,anchor='middle',mono=True))
        o.append(label(ex+ew/2,yD+36,note,MUT,8.5,anchor='middle'))
    # Right side: Holoenzyme subunit card
    hx=680
    o.append(f'<rect x="{hx}" y="58" width="356" height="98" rx="7" fill="{PAPER2}" stroke="{ACC}" stroke-width="1.2"/>')
    o.append(label(hx+12,77,'全酶 Holoenzyme = 核心酶 (α₂ββ′ω) + σ',ACC,10.5,weight='600'))
    subs=[('α₂','組裝骨架，結合 UP element'),
          ('β / β′','β 主催化中心（Rifampin 結合）；β′ 結合 DNA'),
          ('ω','保護聚合酶免於變性'),
          ('σ（不在核心酶）','專一辨識啟動子，引導新生 RNA 出通道')]
    for i,(k,v) in enumerate(subs):
        o.append(label(hx+14,96+i*15,f'{k}：{v}',INK if i in (1,3) else MUT,9))

    # --- Middle panel: 6-step transcription cycle ---
    yM=184
    o.append(eyebrow(28,yM+12,'B · 細菌轉錄六步循環（換 σ 即可切換整批基因表現）'))
    steps=[('1','結合啟動子','σ 引導全酶結合','Closed complex',ACC),
           ('2','形成轉錄泡','−10 至 +3 解開','Open (~17 bp)',ACC),
           ('3','起始合成','5′→3′ 免 primer','構形轉變',MUT),
           ('4','Promoter clearance','σ 因子解離','脫離啟動子',GOOD),
           ('5','延長階段','NusA 取代 σ','50–90 nt/s',GOOD),
           ('6','終止與回收','NusA 離開','重接 σ 再來',BAD)]
    sw_,sg=158,15
    for i,(n,nm,l1,l2,col) in enumerate(steps):
        x=28+i*(sw_+sg)
        o.append(f'<rect x="{x}" y="{yM+22}" width="{sw_}" height="82" rx="7" fill="{PAPER}" stroke="{col}" stroke-width="1.3"/>')
        o.append(badge(x+16,yM+40,n,col,9))
        o.append(label(x+30,yM+44,nm,INK,10.5,weight='600'))
        o.append(label(x+12,yM+66,l1,MUT,9))
        o.append(label(x+12,yM+84,l2,col,9,mono=True))
        if i<5:
            o.append(hline(x+sw_+2,x+sw_+sg-2,yM+63,MUT,S+'-a'))

    # --- Bottom panel: Two termination modes ---
    yB=306
    o.append(eyebrow(28,yB+12,'C · 兩種原核終止機制對照'))
    # Left: rho-independent
    o.append(f'<rect x="28" y="{yB+22}" width="500" height="104" rx="8" fill="{PAPER}" stroke="{ACC}" stroke-width="1.4"/>')
    o.append(label(44,yB+44,'ρ-independent（內在終止，不需 ρ 蛋白）',ACC,11.5,weight='600'))
    o.append(label(44,yB+66,'① RNA 具自互補區段 → 折成穩定 hairpin（髮夾）使 Pol 停頓',INK,9.5))
    o.append(label(44,yB+86,'② 模板股含保守 3 個 A → RNA 3′ 端形成一串 U（A–U 氫鍵弱）',INK,9.5))
    o.append(label(44,yB+108,'結果：髮夾撐開 RNA–DNA hybrid，轉錄本自動脫離',MUT,9.5))
    # Right: rho-dependent
    o.append(f'<rect x="552" y="{yB+22}" width="500" height="104" rx="8" fill="{PAPER}" stroke="{BAD}" stroke-width="1.4"/>')
    o.append(label(568,yB+44,'ρ-dependent（仰賴 ρ 蛋白）',BAD,11.5,weight='600'))
    o.append(label(568,yB+66,'① 缺少模板重複 A；RNA 上具 CA-rich 的 rut (rho utilization) 元件',INK,9.5))
    o.append(label(568,yB+86,'② ρ 蛋白具 ATP 依賴性 RNA–DNA helicase 活性，沿 RNA 追趕移動',INK,9.5))
    o.append(label(568,yB+108,'結果：水解 ATP 拆開轉錄泡內的 RNA–DNA hybrid 釋放 RNA',MUT,9.5))

    fy=446
    o.append(hline(28,W-28,fy,INK,None,None,.8))
    o.append(label(28,fy+20,'怎麼記',ACC,10.5,weight='600'))
    o.append(label(100,fy+20,'細菌沒有 3′→5′ 校對（錯 1/10⁴–10⁵），轉錄泡前進時前方擠出正超螺旋靠 topoisomerase 解除；切換 σ（如 σ³² 熱休克）是原核最常用基因調控。',MUT,10))
    o.append(TAIL); return ''.join(o)

# ================================================== D2 26.2 真核轉錄與藥物標靶
def d_euk():
    S='c26-euk'; W,H=1080,478
    o=[head(S,'真核 Pol II PIC 組裝、CTD 開關與三大藥物抑制點',
        'TFIID/TBP 定位啟動子後依序招募 TFIIB/A、Pol II–TFIIF、TFIIE/H 形成 PIC；TFIIH 磷酸化 CTD 切入延長並可招來 NER；三種藥物各自阻斷不同對象。',W,H)]
    o.append(eyebrow(28,22,'26.2 真核轉錄與藥物'))
    o.append(label(28+textw('26.2 真核轉錄與藥物',8.5,True)+32,22,
        '上排看 Pol II 從組裝到回收的 CTD 磷酸化開關；下排看三大藥物的專一性',MUT,10.5))

    # --- Top: PIC -> Elongation -> Termination ---
    y0=48; bh=174; bw=192; gap=16
    cols=[('① PIC 組裝','閉合複合體',
           ['TFIID (TBP) 認 TATA/Inr','TFIIB + TFIIA 穩定','Pol II + TFIIF 進場',
            'TFIIE + TFIIH 加入','總計逾 50 條多肽'],ACC),
          ('② 解旋起始','開放複合體',
           ['TFIIH 具 helicase 活性','在 +1 Inr 處解開 DNA','開始合成最初 RNA',
            '若遇 DNA 損傷停滯：','TFIIH 招募 NER 修復'],ACC),
          ('③ CTD 磷酸化','切換進延長！',
           ['RBP1 尾端 —YSPTSPS—','酵母 26 次、人 52 次','TFIIH + CDK9 (pTEFb)',
            '磷酸化 CTD 的 Ser','引發構形改變啟動延長'],GOOD),
          ('④ 延長與共轉錄','加工同時上線',
           ['合成 60–70 nt 後：','先釋放 TFIIE 再釋放 TFIIH','TFIIF 全程伴隨 Pol II',
            '延長因子抑制停頓','CTD 動態磷酸化招加工酶'],MUT),
          ('⑤ 終止與回收','去磷酸化重設',
           ['終止因子去磷酸化 CTD','延長因子解離脫落','Pol II 釋放離開 DNA',
            '轉錄機器回收再利用','準備啟動下一輪轉錄'],BAD)]
    for i,(hd,sub,items,col) in enumerate(cols):
        x=28+i*(bw+gap)
        o.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="{bh}" rx="8" fill="{PAPER}" stroke="{col}" stroke-width="1.4"/>')
        o.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="40" rx="8" fill="{ACCS if col==ACC else (GOODS if col==GOOD else (BADS if col==BAD else PAPER2))}"/>')
        o.append(label(x+12,y0+18,hd,col,11,weight='600'))
        o.append(label(x+12,y0+33,sub,MUT,8.5,mono=True))
        for j,it in enumerate(items):
            o.append(label(x+12,y0+60+j*21,it,INK if j in (0,3) else MUT,9.2))
        if i<4:
            o.append(hline(x+bw+2,x+bw+gap-2,y0+bh/2,MUT,S+'-a'))

    # --- Bottom: 3 Drug targets ---
    yD=244
    o.append(hline(28,W-28,yD-8,INK,None,None,.8))
    o.append(eyebrow(28,yD+10,'三大轉錄抑制藥物（國考超高頻）'))
    drugs=[('Actinomycin D / Acridine','原核 + 真核 通殺',
            ['平面結構嵌入雙股 DNA','插在相鄰 G≡C 鹼基對之間',
             '物理擋住 RNA 聚合酶前進','用途：鑑定依賴 RNA 合成的過程'],MUT,PAPER2),
           ('Rifampin（Rifampicin）','只抑細菌 · 肺結核用藥',
            ['結合細菌 RNA pol 活性位附近','阻斷 RNA 延伸超過 2–3 nt',
             '卡死 promoter clearance 步驟','抗藥突變：β 次單元 Asp516/His526/Ser531'],GOOD,GOODS),
           ('α-Amanitin（毒鵝膏）','只抑真核 · 48h 猛爆肝衰竭',
            ['Pol II（mRNA/snRNA）：極度敏感（強抑）','Pol III（tRNA/5S rRNA）：高濃度受抑',
             'Pol I（18S/5.8S/28S rRNA）：不敏感','致死量僅一粒米；只能支持療法或換肝'],BAD,BADS)]
    dw=328; dgap=20
    for i,(nm,tag,lns,col,fl) in enumerate(drugs):
        x=28+i*(dw+dgap)
        o.append(f'<rect x="{x}" y="{yD+24}" width="{dw}" height="148" rx="8" fill="{PAPER}" stroke="{col}" stroke-width="1.5"/>')
        o.append(f'<rect x="{x}" y="{yD+24}" width="{dw}" height="32" rx="8" fill="{fl}"/>')
        o.append(label(x+14,yD+44,nm,col,11.5,weight='600'))
        o.append(label(x+14,yD+74,tag,col,9.5,weight='600',mono=True))
        for j,ln in enumerate(lns):
            o.append(label(x+14,yD+96+j*19,ln,INK if j<2 else MUT,9.5))

    fy=448
    o.append(hline(28,W-28,fy,INK,None,None,.8))
    o.append(label(28,fy+20,'必考陷阱',BAD,10.5,weight='600'))
    o.append(label(108,fy+20,'真核啟動子含 TATA box (-30)、Inr (+1)、CAAT、GC box，但「不含」原核的 Pribnow box；約 80% 人類啟動子沒有 TATA box，仍靠 TFIID 定位。',MUT,10))
    o.append(TAIL); return ''.join(o)

# ================================================== D3 26.3 真核 mRNA 三大加工
def d_proc():
    S='c26-proc'; W,H=1080,476
    o=[head(S,'真核 mRNA 三大加工：全部掛在磷酸化 CTD 上同步進行',
        '5′ Cap（7-mG 5′,5′-三磷酸反接）、Intron 剪接（四類機制，以 Spliceosome 套繩最大宗）與 3′ Poly(A) Tail（認 AAUAAA、PAP 免模板）由 CTD 協調。',W,H)]
    o.append(eyebrow(28,22,'26.3 共轉錄 mRNA 加工'))
    o.append(label(28+textw('26.3 共轉錄 mRNA 加工',8.5,True)+36,22,
        '三大事件由磷酸化 Pol II CTD 協調，不必等 poly(A) 完成才做 splicing',MUT,10.5))

    # Top banner: CTD coordinator bar + pre-mRNA schematic
    o.append(f'<rect x="28" y="46" width="1024" height="84" rx="8" fill="{ACCS}" stroke="{ACC}" stroke-width="1.4"/>')
    o.append(label(540,68,'磷酸化 Pol II CTD（—YSPTSPS—）＝ 共轉錄加工總指揮台',ACC,12,anchor='middle',weight='600'))
    # mRNA schematic inside banner
    ym=102
    o.append(f'<rect x="64" y="{ym-12}" width="92" height="24" rx="12" fill="{GOODS}" stroke="{GOOD}" stroke-width="1.5"/>')
    o.append(label(110,ym+4,'5′ m⁷G Cap',GOOD,9.5,anchor='middle',weight='600'))
    o.append(hline(156,190,ym,INK,None,None,2))
    segs=[(190,110,'Exon 1',PAPER,INK),(300,120,'GU — Intron — AG',BADS,BAD),
          (420,110,'Exon 2',PAPER,INK),(530,120,'GU — Intron — AG',BADS,BAD),
          (650,110,'Exon 3',PAPER,INK),(760,96,'AAUAAA',ACCS,ACC)]
    for sx,sw,txt,fl,col in segs:
        o.append(f'<rect x="{sx}" y="{ym-12}" width="{sw}" height="24" rx="4" fill="{fl}" stroke="{col}" stroke-width="1.2"/>')
        o.append(label(sx+sw/2,ym+4,txt,col,9,anchor='middle',weight='600' if col!=INK else None))
    o.append(hline(856,884,ym,INK,None,None,2))
    o.append(f'<rect x="884" y="{ym-12}" width="132" height="24" rx="12" fill="{GOODS}" stroke="{GOOD}" stroke-width="1.5"/>')
    o.append(label(950,ym+4,'3′ Poly(A)₈₀–₂₅₀',GOOD,9.5,anchor='middle',weight='600'))

    # Three columns below
    y1=148; chh=274; cw=328; gap=20
    # Col 1: 5' Cap
    x=28
    o.append(f'<rect x="{x}" y="{y1}" width="{cw}" height="{chh}" rx="8" fill="{PAPER}" stroke="{GOOD}" stroke-width="1.4"/>')
    o.append(label(x+14,y1+24,'① 5′ Cap（轉錄 20–30 nt 即加）',GOOD,11.5,weight='600'))
    c1=[('結構','7-methylguanosine 以 5′,5′-三磷酸反接'),
        ('國考亮點','使真核 mRNA 5′ 與 3′ 端同時具自由 3′-OH'),
        ('步驟 1','Phosphohydrolase 切掉 1 個 Pi'),
        ('步驟 2','Guanylyl transferase 接 GTP 至 β-磷酸'),
        ('步驟 3','Guanine-7-MTase 甲基化 G 的 N7'),
        ('步驟 4','2′-O-MTase 甲基化第 1、2 核苷酸 2′-OH'),
        ('功能','防 5′-exo、CBC 辨識、促轉譯與出核')]
    for i,(k,v) in enumerate(c1):
        o.append(label(x+14,y1+52+i*30,k,GOOD if i==1 else INK,9.5,weight='600'))
        o.append(label(x+14,y1+66+i*30,v,MUT,9))

    # Col 2: Splicing (4 classes)
    x=28+cw+gap
    o.append(f'<rect x="{x}" y="{y1}" width="{cw}" height="{chh}" rx="8" fill="{PAPER}" stroke="{BAD}" stroke-width="1.4"/>')
    o.append(label(x+14,y1+24,'② 四類 Intron 剪接比較',BAD,11.5,weight='600'))
    c2=[('Group I（自剪接 ribozyme）','外來 Guanosine 3′-OH 攻擊，無套繩（四膜蟲）'),
        ('Group II（自剪接 ribozyme）','內部 A 的 2′-OH 攻擊 → 形成 lariat 套繩'),
        ('Spliceosomal（最大類，GU–AG）','同 Group II 套繩機制；U1/U2/U4/U5/U6 + NTC'),
        ('   snRNP 分工','U1 認 5′(後換 U5)、U2 認 A、U4 鎖 U6、U6 催化'),
        ('   Minor（~1%，AU–AC）','U11 / U12 / U4atac / U6atac + U5'),
        ('Protein-catalyzed','tRNA 與 XBP-1：剪接內切酶 + 連接酶'),
        ('臨床：SMA 剪接調控','Spinraza (ASO 擋 hnRNP) / Evrysdi 救 SMN2 Exon 7')]
    for i,(k,v) in enumerate(c2):
        o.append(label(x+14,y1+52+i*30,k,BAD if i in (0,2,6) else INK,9.2,weight='600'))
        o.append(label(x+14,y1+66+i*30,v,MUT,8.8))

    # Col 3: 3' Poly(A) Tail
    x=28+2*(cw+gap)
    o.append(f'<rect x="{x}" y="{y1}" width="{cw}" height="{chh}" rx="8" fill="{PAPER}" stroke="{ACC}" stroke-width="1.4"/>')
    o.append(label(x+14,y1+24,'③ 3′ Poly(A) Tail（免模板）',ACC,11.5,weight='600'))
    c3=[('上游訊號','5′-AAUAAA-3′（切點上游 10–30 nt，突變失能）'),
        ('下游訊號','G/U-rich 區（切點下游 20–40 nt）'),
        ('切割與加尾','CTD 內切酶切出 3′-OH → PAP 不需模板加 80–250 A'),
        ('長度動態','核內加長 → 出核後胞質縮短（酵母 ~30、動物 50–100）'),
        ('例外基因','Histone mRNA 既無 intron 也無 3′ poly(A)'),
        ('原核相反！','細菌加 poly(A) 反而是「促降解」訊號'),
        ('選擇性加尾','Calcitonin（甲狀腺 E1–4）vs CGRP（腦 E1–3,5,6）')]
    for i,(k,v) in enumerate(c3):
        o.append(label(x+14,y1+52+i*30,k,ACC if i in (0,2,5) else INK,9.5,weight='600'))
        o.append(label(x+14,y1+66+i*30,v,MUT,8.8))

    fy=444
    o.append(hline(28,W-28,fy,INK,None,None,.8))
    o.append(label(28,fy+20,'國考提醒',BAD,10.5,weight='600'))
    o.append(label(108,fy+20,'E. coli 無法移除真核 intron，直接塞入含 intron 的真核基因無法表現出正確蛋白；Poly(A) 不是抄 DNA 上的 poly(T) 而來！',MUT,10))
    o.append(TAIL); return ''.join(o)

# ================================================== D4 26.4 非編碼 RNA 加工與 mRNA 降解
def d_ncrna():
    S='c26-ncrna'; W,H=1080,470
    o=[head(S,'rRNA、tRNA、miRNA 加工路線與 mRNA 降解比較',
        '比較細菌 30S pre-rRNA、真核 snoRNP 修飾、tRNA 3′-CCA、miRNA 的 Drosha→Dicer→RISC，以及原核 PNPase 與真核 Exosome 的 mRNA 降解。',W,H)]
    o.append(eyebrow(28,22,'26.4 非編碼 RNA 與降解'))
    o.append(label(28+textw('26.4 非編碼 RNA 與降解',8.5,True)+36,22,
        '四條獨立但結構清楚的加工與降解管線，考題集中考酵素名字與數字',MUT,10.5))

    # Row 1: rRNA & tRNA
    y1=48; h1=180
    # rRNA box
    o.append(f'<rect x="28" y="{y1}" width="500" height="{h1}" rx="8" fill="{PAPER}" stroke="{ACC}" stroke-width="1.4"/>')
    o.append(label(44,y1+24,'rRNA 加工（共 30 種修飾）',ACC,11.5,weight='600'))
    o.append(label(44,y1+48,'E. coli 30S Pre-rRNA（~6,500 nt）→ 16S + tRNA(4S) + 23S + 5S',INK,9.5,weight='600'))
    o.append(label(44,y1+68,'• 三種修飾：SAM 甲基化、假尿苷 (ΨU)、二氫尿苷 (diHU)',MUT,9.2))
    o.append(label(44,y1+86,'• 三種切割：1. RNase III　2. RNase P (ribozyme)　3. RNase E',MUT,9.2))
    o.append(hline(44,512,y1+104,LINE,None,None,1))
    o.append(label(44,y1+124,'真核 rRNA 修飾 — snoRNP（60–300 nt snoRNA 含 10–21 nt 互補導引）',INK,9.5,weight='600'))
    o.append(f'<rect x="44" y="{y1+136}" width="218" height="32" rx="5" fill="{ACCS}" stroke="{ACC}" stroke-width="1.1"/>')
    o.append(label(153,y1+156,'Box H/ACA → 假尿苷 (Ψ)',ACC,9.5,anchor='middle',weight='600'))
    o.append(f'<rect x="278" y="{y1+136}" width="234" height="32" rx="5" fill="{GOODS}" stroke="{GOOD}" stroke-width="1.1"/>')
    o.append(label(395,y1+156,'Box C/D → 2′-O-甲基化 (adoMet)',GOOD,9.5,anchor='middle',weight='600'))

    # tRNA box
    o.append(f'<rect x="552" y="{y1}" width="500" height="{h1}" rx="8" fill="{PAPER}" stroke="{GOOD}" stroke-width="1.4"/>')
    o.append(label(568,y1+24,'tRNA 加工（最多修飾：81 種！國考）',GOOD,11.5,weight='600'))
    o.append(label(568,y1+50,'① 5′ 端切除：RNase P（含催化 RNA 的 ribozyme 內切酶）',INK,9.5))
    o.append(label(568,y1+72,'② 3′ 端切除：RNase D 內切修整',INK,9.5))
    o.append(label(568,y1+94,'③ 補上 3′-CCA-OH（所有 tRNA 共同末端，國考）：',GOOD,9.5,weight='600'))
    o.append(label(584,y1+112,'tRNA nucleotidyltransferase 以自身結合位作模板（無核酸模板）',MUT,9))
    o.append(label(568,y1+134,'④ 少數真核 tRNA 含 intron → 蛋白酵素（內切酶 + 連接酶）剪接',MUT,9))
    o.append(label(568,y1+158,'延伸：mRNA 疫苗用假尿苷 (Ψ) 取代 U → 不觸發發炎、提升免疫蛋白產量',ACC,9,weight='600'))

    # Row 2: miRNA + mRNA Degradation
    y2=244; h2=184
    # miRNA pipeline
    o.append(f'<rect x="28" y="{y2}" width="500" height="{h2}" rx="8" fill="{PAPER}" stroke="{ACC}" stroke-width="1.4"/>')
    o.append(label(44,y2+24,'miRNA 生成與基因靜默（~22 nt，人類 ~1,500 基因）',ACC,11.5,weight='600'))
    msteps=[('pri-miRNA','核內 Drosha','70–80 nt pre-miRNA'),
            ('出核','Exportin-5','+ Ran-GTPase'),
            ('胞質切割','Dicer','成熟 ~22 nt miRNA'),
            ('載入 RISC','配對目標 mRNA','全配切斷 / 部分抑轉譯')]
    mw=108; mg=12
    for i,(a,b,c) in enumerate(msteps):
        mx=44+i*(mw+mg)
        o.append(f'<rect x="{mx}" y="{y2+44}" width="{mw}" height="100" rx="6" fill="{PAPER2}" stroke="{ACC if i==3 else LINE}" stroke-width="{1.4 if i==3 else 1}"/>')
        o.append(label(mx+mw/2,y2+66,a,INK,9.8,anchor='middle',weight='600'))
        o.append(label(mx+mw/2,y2+92,b,ACC,9.2,anchor='middle',weight='600'))
        o.append(label(mx+mw/2,y2+114,c[:9],MUT,8.5,anchor='middle'))
        if len(c)>9:
            o.append(label(mx+mw/2,y2+128,c[9:],MUT,8.5,anchor='middle'))
        if i<3:
            o.append(hline(mx+mw+1,mx+mw+mg-1,y2+94,MUT,S+'-a'))
    o.append(label(44,y2+168,'微調大多數蛋白編碼基因表現：近完全互補 → 切割 mRNA；部分互補 → 阻斷轉譯',MUT,8.8))

    # mRNA Degradation
    o.append(f'<rect x="552" y="{y2}" width="500" height="{h2}" rx="8" fill="{PAPER}" stroke="{BAD}" stroke-width="1.4"/>')
    o.append(label(568,y2+24,'mRNA 壽命與降解機器（真核 ~3 hr vs 原核 ~1.5 min）',BAD,11.5,weight='600'))
    o.append(label(568,y2+50,'細菌降解：5′ cap / 3′ hairpin 保護 → RNase E 或 Y 內切啟動',INK,9.5,weight='600'))
    o.append(label(568,y2+70,'• 外切：3′→5′ RNase E (E. coli) 或 5′→3′ RNase J (B. subtilis)',MUT,9.2))
    o.append(label(568,y2+90,'• PNPase（3′→5′ 外切）：用無機磷酸 (Pi) 做「可逆磷酸解」',BAD,9.2,weight='600'))
    o.append(label(580,y2+108,'可逆反應也能在 3′ 端補加核苷酸，暫時延長壽命或反覆拉鋸解掉髮夾',MUT,8.8))
    o.append(hline(568,1036,y2+122,LINE,None,None,1))
    o.append(label(568,y2+142,'真核降解：Exosome（約 10 個次單元的桶狀複合體）',INK,9.5,weight='600'))
    o.append(label(568,y2+162,'• 具 ATPase 與 RNA helicase 解開二級結構，導引進入 3′→5′ 外切/內切酶',MUT,9.0))

    fy=442
    o.append(hline(28,W-28,fy,INK,None,None,.8))
    o.append(label(28,fy+20,'快記口訣',ACC,10.5,weight='600'))
    o.append(label(108,fy+20,'修飾最多＝tRNA (81 種)；H/ACA＝假尿苷、C/D＝2′-O-Me；PNPase 用 Pi（不是水）可逆磷酸解；真核降解交給 Exosome 桶子。',MUT,10))
    o.append(TAIL); return ''.join(o)

# ================================================== D5 26.5 反轉錄、端粒與 RNA 世界
def d_rt():
    S='c26-rt'; W,H=1080,486
    o=[head(S,'反轉錄病毒、抗 HIV 藥物、端粒酶與 RNA 世界假說',
        '比較反轉錄酶三活性與病毒基因體、AZT 與蛋白酶抑制劑機轉、細胞內特化反轉錄酶 Telomerase 與 T loop 護尾，以及 RNA 世界與 SELEX。',W,H)]
    o.append(eyebrow(28,22,'26.5 RNA 依賴性合成與 RNA 世界'))
    o.append(label(28+textw('26.5 RNA 依賴性合成與 RNA 世界',8.5,True)+44,22,
        '同一個「RNA → DNA」引擎，在病毒裡致病、在人類染色體末端延壽',MUT,10.5))

    # Top: Retrovirus genome + RT 3 activities + HIV drugs
    y1=48; h1=196
    # Left: RT + Retrovirus
    o.append(f'<rect x="28" y="{y1}" width="500" height="{h1}" rx="8" fill="{PAPER}" stroke="{ACC}" stroke-width="1.4"/>')
    o.append(label(44,y1+24,'反轉錄酶 (RT) 與反轉錄病毒基因體（Temin &amp; Baltimore）',ACC,11,weight='600'))
    # Genome bar: LTR - gag - pol - env - LTR
    gy=y1+42
    gsegs=[(44,58,'LTR',BADS,BAD),(102,102,'gag (核心)',PAPER2,INK),
           (204,152,'pol (蛋白酶·整合酶·RT)',ACCS,ACC),(356,98,'env (套膜)',PAPER2,INK),
           (454,58,'LTR',BADS,BAD)]
    for gx,gw,gt,gf,gc in gsegs:
        o.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="24" rx="4" fill="{gf}" stroke="{gc}" stroke-width="1.2"/>')
        o.append(label(gx+gw/2,gy+16,gt,gc,8.8,anchor='middle',weight='600' if gc!=INK else None))
    o.append(label(44,y1+88,'• RT 三種活性：① RNA→DNA　② 降解 RNA 模板　③ DNA→DNA',INK,9.3,weight='600'))
    o.append(label(44,y1+108,'• 引子：攜帶前宿主細胞的 tRNA；合成方向 5′→3′',MUT,9.2))
    o.append(label(44,y1+126,'• 無 3′→5′ 校對 → 錯 ~1/20,000（HIV 再高 10 倍，疫苗難產）',BAD,9.2,weight='600'))
    o.append(label(44,y1+146,'• Integrase 交錯切開宿主 DNA 嵌入 → Pol I 補齊形成兩端 9 bp 短重複',MUT,9.0))
    o.append(label(44,y1+166,'• Rous sarcoma virus 帶 src 致癌基因 (tyrosine kinase)；HIV 殺 T 細胞',MUT,9.0))
    o.append(label(44,y1+184,'• LTR 含病毒啟動子且重複出現於嵌入點兩端（國考）',ACC,9.0,weight='600'))

    # Right: Anti-HIV drugs
    o.append(f'<rect x="552" y="{y1}" width="500" height="{h1}" rx="8" fill="{PAPER}" stroke="{BAD}" stroke-width="1.4"/>')
    o.append(label(568,y1+24,'抗 HIV 合併療法（國考連考 5 次 AZT！）',BAD,11,weight='600'))
    o.append(f'<rect x="568" y="{y1+38}" width="468" height="76" rx="6" fill="{BADS}" stroke="{BAD}" stroke-width="1.2"/>')
    o.append(label(580,y1+56,'1. 反轉錄酶抑制劑：AZT（3′-azido-2′,3′-dideoxythymidine）',BAD,10,weight='600'))
    o.append(label(580,y1+74,'• 轉為 AZT-TP 競爭 dTTP；對 HIV RT 親和力遠高於人類 DNA pol',INK,9.2))
    o.append(label(580,y1+92,'• 缺乏 3′-OH → 造成 DNA 鏈提早終止（chain terminator）；傷骨髓致貧血',INK,9.2))
    o.append(label(580,y1+108,'• Entecavir、Tenofovir disoproxil：同時用於 HIV 與 HBV',MUT,8.8))
    o.append(f'<rect x="568" y="{y1+122}" width="468" height="62" rx="6" fill="{PAPER2}" stroke="{ACC}" stroke-width="1.2"/>')
    o.append(label(580,y1+140,'2. HIV 蛋白酶抑制劑（Indinavir、Lopinavir、Nelfinavir、Saquinavir）',ACC,9.8,weight='600'))
    o.append(label(580,y1+158,'• 羥基 (–OH) 作為四面體過渡態類似物（transition-state analog）',INK,9.2))
    o.append(label(580,y1+175,'• 相鄰 benzyl 基幫助藥物精準定位於 Asp²⁵ 活性位；與 RT 抑制劑並用抗突變',MUT,8.8))

    # Bottom: Telomerase + RNA World / SELEX
    y2=260; h2=178
    # Left: Telomerase & T loop
    o.append(f'<rect x="28" y="{y2}" width="500" height="{h2}" rx="8" fill="{PAPER}" stroke="{GOOD}" stroke-width="1.4"/>')
    o.append(label(44,y2+24,'細胞內特化 RT：Telomerase 與 T loop（Blackburn &amp; Greider）',GOOD,11,weight='600'))
    o.append(label(44,y2+48,'• 末端難題：lagging 股 5′ 端移除最後 primer 後無法填補 → 每次複製縮短',MUT,9.2))
    o.append(label(44,y2+68,'• Telomerase = RNP 特化反轉錄酶；人類自備 ~150 nt RNA 含 1.5× CyAx',INK,9.2,weight='600'))
    o.append(label(44,y2+88,'• 延長染色體 3′ 突出端 (TxGy) → 互補股再由 DNA pol + ligase 補齊',MUT,9.2))
    o.append(label(44,y2+108,'• 國考：癌細胞端粒酶活性高 → 端粒不縮短，無法正常老化',GOOD,9.2,weight='600'))
    o.append(label(44,y2+128,'• 哺乳類保護：3′ 單股回折入侵雙股成 T loop；TRF1 / TRF2 結合護尾',INK,9.2))
    o.append(label(44,y2+148,'  （TRF2 是形成 T loop 關鍵），避免被核酸酶或 DSB 修復系統誤切',MUT,9.0))

    # Right: RNA World & SELEX
    o.append(f'<rect x="552" y="{y2}" width="500" height="{h2}" rx="8" fill="{PAPER}" stroke="{ACC}" stroke-width="1.4"/>')
    o.append(label(568,y2+24,'RNA 世界假說、Ribozyme 與 SELEX',ACC,11,weight='600'))
    o.append(label(568,y2+48,'• 假說（Woese/Crick/Orgel）：RNA 同時載資訊＋催化，解開雞生蛋難題',INK,9.2))
    o.append(label(568,y2+68,'• 前生物化學：CH₄/NH₃/H₂O/H₂ 放電 → HCN → 合成 Adenine（輔酶核心）',MUT,9.2))
    o.append(label(568,y2+88,'• 自複製核酶（Joyce 2009）：E 與 E′ 互相組裝 A/B 片段 → 指數自我複製',MUT,9.2))
    o.append(label(568,y2+108,'• 核酶特性：>400 nt 四膜蟲 Group I 至 41 nt hammerhead；靠 3D 結構催化',INK,9.2))
    o.append(label(568,y2+128,'• SELEX 篩選 Aptamer：10¹⁵ 隨機 25 nt RNA 池 → 親和管柱結合 → 鹽洗脫',ACC,9.2,weight='600'))
    o.append(label(580,y2+148,'→ 反轉錄擴增再轉錄回 RNA → 反覆循環富集出高親和力目標結合子',MUT,9.0))

    fy=454
    o.append(hline(28,W-28,fy,INK,None,None,.8))
    o.append(label(28,fy+20,'怎麼連',ACC,10.5,weight='600'))
    o.append(label(100,fy+20,'記住三組對比：HIV RT（抄整條病毒 RNA，錯誤率高）vs Telomerase（只抄自帶 RNA 小段）；AZT（缺 3′-OH 終止鏈）vs PI（OH 模擬過渡態）。',MUT,10))
    o.append(TAIL); return ''.join(o)

def figures():
    return {
        'prok': figure('c26-prok','原核轉錄全景：啟動子、六步循環與兩種終止',
            '上排看啟動子與全酶次單元對位，中排背六步順序，下排比較 ρ-independent 與 ρ-dependent 終止。',d_prok(),wide=True),
        'euk': figure('c26-euk','真核 Pol II PIC、CTD 磷酸化與三大轉錄藥物',
            'CTD 磷酸化是從起始切入延長的開關；下排三大藥物是國考常客，請記死各自抑制對象。',d_euk(),wide=True),
        'proc': figure('c26-proc','真核 mRNA 共轉錄三大加工',
            '5′ Cap、四類 Intron 剪接與 3′ Poly(A) Tail 全掛在磷酸化 CTD 上協調進行。',d_proc(),wide=True),
        'ncrna': figure('c26-ncrna','rRNA、tRNA、miRNA 加工與 mRNA 降解',
            '把 snoRNP（H/ACA vs C/D）、tRNA 3′-CCA、miRNA 管線與 PNPase / Exosome 一次收齊。',d_ncrna(),wide=True),
        'rt': figure('c26-rt','反轉錄病毒、抗 HIV 藥物、端粒酶與 RNA 世界',
            '同一套 RNA→DNA 機制串起 HIV 治療（AZT + PI）、癌細胞端粒酶與生命起源。',d_rt(),wide=True),
    }
