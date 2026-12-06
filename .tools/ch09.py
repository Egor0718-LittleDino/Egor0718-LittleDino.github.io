# -*- coding: utf-8 -*-
import sys; sys.path.insert(0,'/home/claude/dgm')
from lib import *
import math
P="′"

# ======================================================= D1 技術決策樹
def d_tree():
    S='c9-tree'; W,H=1080,586
    o=[head(S,'我想知道什麼,就用什麼技術',
        '把 Ch9 的技術依「你想回答哪個問題」分成六條線:像誰、序列、多少、在哪、和誰、重不重要。',W,H)]
    o.append(eyebrow(28,22,'全章骨幹'))
    o.append(label(28+textw('全章骨幹',8.5,True)+16,22,
        '技術不要按名字背,按「它回答哪個問題」記 —— 這就是講義 p.75 的五條線索',MUT,10.5))
    rx,ry,rw,rh=28,44,200,60
    tx=rx+rw/2
    rows=[('它像誰?','Similarity','BLAST、comparative genomics、annotation',
           'ortholog 跨物種、paralog 同物種'),
          ('它的序列是什麼?','Sequence','Sanger(ddNTP)、Illumina 短讀、SMRT 30–40 kb 長讀',
           'depth = 平均覆蓋次數;contig = 組裝出的連續段'),
          ('它表現多少?','Amount','RT-PCR、qPCR、RNA-Seq、scRNA-Seq',
           'qPCR 的 CT 越小 → 起始量越多'),
          ('它在細胞的哪裡?','Location','GFP 融合、免疫螢光、epitope tag',
           'GFP 看活細胞;免疫螢光要固定 → 細胞會死'),
          ('它和誰結合?','Connection','免疫沉澱、TAP tag;yeast two-hybrid',
           '純化法看「既有的」複合體;two-hybrid 測「兩個特定蛋白」'),
          ('它重不重要?','Importance','CRISPR knockout / knockin、dCas9 開關、高通量篩選',
           '表型層次 → 細胞層次 → 分子層次,由粗到細')]
    bx,bw,bh,gap=176,876,60,10
    y0=116
    ys=[y0+i*(bh+gap) for i in range(len(rows))]
    o.append(vline(tx,ry+rh,ys[-1]+bh/2,MUT,None,None,1.3))
    for i,yy in enumerate(ys):
        o.append(hline(tx,bx-4,yy+bh/2,MUT,S+'-a'))
    o.append(box(rx,ry,rw,rh,'手上有一段 DNA',['或一個未知功能的蛋白'],
                 fill=ACCS,stroke=ACC,sw=1.8,nsize=12.5,ssize=9.5))
    for i,(q,en,tool,trap) in enumerate(rows):
        yy=ys[i]; foc = (i==5)
        o.append(f'<rect x="{bx}" y="{yy}" width="{bw}" height="{bh}" rx="6" fill="{PAPER}"/>')
        o.append(f'<rect x="{bx}" y="{yy}" width="{bw}" height="{bh}" rx="6" '
                 f'fill="{ACCS if foc else PAPER2}" stroke="{ACC if foc else LINE}" stroke-width="{1.5 if foc else 1}"/>')
        o.append(label(bx+16,yy+26,q,ACC if foc else INK,12.5,weight='600'))
        o.append(f'<text x="{bx+16}" y="{yy+45}" fill="{MUT}" font-size="8.5" font-family="{MONO}" letter-spacing=".1em">{en}</text>')
        o.append(f'<line x1="{bx+240}" y1="{yy+12}" x2="{bx+240}" y2="{yy+bh-12}" stroke="{INK}" stroke-opacity=".12" stroke-width=".8"/>')
        o.append(label(bx+260,yy+26,tool,INK,11))
        o.append(label(bx+260,yy+45,trap,MUT,10))
    o.append(hline(28,W-28,H-40,INK,None,None,.8))
    o.append(label(28,H-18,'藍底那一條',ACC,10.5,weight='600'))
    o.append(label(132,H-18,'「重不重要」是 9.2 的終點:前五條都只是描述,只有把它弄壞(或打開)才證明得了功能。',MUT,10.5))
    o.append(TAIL); return ''.join(o)

# ======================================================= D2 cloning 五步驟
def d_clone():
    S='c9-clone'; W,H=1080,300
    o=[head(S,'DNA cloning 的五個步驟與各步的失敗點',
        '選載體、取得片段、接合、送進細胞、篩選;講義重複六次的流程,每一步都有一個固定會考的失敗點。',W,H)]
    o.append(eyebrow(28,22,'9.1 選殖'))
    o.append(label(28+textw('9.1 選殖',8.5,True)+16,22,'講義重複 6 次 —— 順序與第 4/5 步的分工最常考',MUT,10.5))
    steps=[('① 選載體','vector','plasmid / BAC / YAC','要先想好容量與篩選標記'),
           ('② 取得片段','insert','基因體 DNA、PCR、cDNA','cDNA 沒有 intron,細菌才表現得出來'),
           ('③ 接合','ligase','黏性末端 or 平滑末端','目標序列內不能有要用的切點'),
           ('④ 送進細胞','transform','熱休克 / electroporation','只負責「送進去」,不負責挑'),
           ('⑤ 篩選','select','抗生素 + 顏色','只負責「挑出來」,不負責送')]
    bw,gap=188,18; x0=28
    y,bh=52,116
    for k in range(4):
        x1=x0+(k+1)*bw+k*gap; 
        o.append(hline(x1+2,x1+gap-2,y+bh/2,MUT,S+'-a'))
    for k,(nm,en,how,trap) in enumerate(steps):
        x=x0+k*(bw+gap); foc = k>=3
        o.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="6" fill="{PAPER}"/>')
        o.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="6" fill="{ACCS if foc else PAPER2}" '
                 f'stroke="{ACC if foc else LINE}" stroke-width="{1.5 if foc else 1}"/>')
        o.append(f'<text x="{x+bw/2:.0f}" y="{y+28}" fill="{ACC if foc else INK}" font-size="13" font-weight="600" text-anchor="middle">{nm}</text>')
        o.append(f'<text x="{x+bw/2:.0f}" y="{y+45}" fill="{MUT}" font-size="8.5" font-family="{MONO}" text-anchor="middle" letter-spacing=".1em">{en}</text>')
        o.append(f'<line x1="{x+16}" y1="{y+56}" x2="{x+bw-16}" y2="{y+56}" stroke="{INK}" stroke-opacity=".12" stroke-width=".8"/>')
        for j,t in enumerate(how.split('\n')):
            o.append(f'<text x="{x+bw/2:.0f}" y="{y+74+j*14}" fill="{INK}" font-size="10" text-anchor="middle">{t}</text>')
        ww=textw(trap,9.5)
        if ww>bw-24:
            cut=trap.find(',')+1 or len(trap)//2
            o.append(f'<text x="{x+bw/2:.0f}" y="{y+94}" fill="{MUT}" font-size="9.5" text-anchor="middle">{trap[:cut]}</text>')
            o.append(f'<text x="{x+bw/2:.0f}" y="{y+107}" fill="{MUT}" font-size="9.5" text-anchor="middle">{trap[cut:]}</text>')
        else:
            o.append(f'<text x="{x+bw/2:.0f}" y="{y+100}" fill="{MUT}" font-size="9.5" text-anchor="middle">{trap}</text>')
    o.append(hline(28,W-28,206,INK,None,None,.8))
    o.append(label(28,228,'最容易混的一組',BAD,11,weight='600'))
    o.append(label(176,228,'④ transformation 是「送進去」,⑤ antibiotic selection 是「挑出來」—— 題目常把兩者對調。',MUT,10.5))
    o.append(label(28,256,'p.34 的 why',ACC,11,weight='600'))
    o.append(label(176,256,'目標序列內不能含你要用的限制酶位點,否則酶會把片段從中間切斷;解法是把切點放在 primer 的非互補尾端。',MUT,10.5))
    o.append(label(28,284,'ligase 三步',INK,11,weight='600'))
    o.append(label(176,284,'酵素腺苷化(AMP 來自 ATP 或 NAD⁺)→ 活化 5'+P+' 磷酸 → 趕走 AMP 封口。',MUT,10.5))
    o.append(TAIL); return ''.join(o)

# ======================================================= D3 篩選漏斗
def d_select():
    S='c9-sel'; W,H=720,336
    o=[head(S,'兩層篩選:selectable 決定生死、screenable 決定顏色',
        '抗生素先淘汰沒有載體的菌,顏色再分出有沒有插入片段;兩個標記負責兩件事。',W,H)]
    o.append(eyebrow(28,22,'9.1 篩選'))
    o.append(label(28+textw('9.1 篩選',8.5,True)+16,22,'為什麼要兩個標記?因為要回答兩個不同的問題',MUT,10.5))
    stages=[(0,'轉形後的全部細菌',['絕大多數根本沒拿到載體'],PAPER2,LINE,560),
            (1,'加抗生素(selectable)',['AmpR、TetR、CamR —— 決定生死','活下來 = 一定有載體'],ACCS,ACC,400),
            (2,'看顏色(screenable)',['lacZ / X-gal —— 決定顏色','白色 = 插入片段打斷了 lacZ'],GOODS,GOOD,248)]
    y=52; sh=68
    for i,(k,nm,sub,f,st,w) in enumerate(stages):
        x=(W-w)/2
        if i:
            o.append(vline(W/2,y-18,y-4,MUT,S+'-a',None,1.3))
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{sh}" rx="6" fill="{f}" stroke="{st}" stroke-width="1.3"/>')
        o.append(f'<text x="{W/2:.0f}" y="{y+26}" fill="{INK}" font-size="12.5" font-weight="600" text-anchor="middle">{nm}</text>')
        for j,t in enumerate(sub):
            o.append(f'<text x="{W/2:.0f}" y="{y+44+j*14}" fill="{MUT}" font-size="9.5" text-anchor="middle">{t}</text>')
        y+=sh+32
    o.append(hline(28,W-28,236,INK,None,None,.8))
    o.append(label(28,258,'pBR322 的正負篩選',ACC,11,weight='600'))
    o.append(label(28,278,'PstI 的切點就在 AmpR 基因裡:插入成功 → AmpR 被打斷 → 只能在 Tet 盤長、不能在 Amp 盤長。',MUT,10.5))
    o.append(label(28,298,'BAC 的填空題',INK,11,weight='600'))
    o.append(label(28,318,'positive selection marker = CamR(氯黴素抗性);screenable marker = lacZ,帶插入片段的菌落是白色。',MUT,10.5))
    o.append(TAIL); return ''.join(o)

# ======================================================= D4 載體容量
def d_vec():
    S='c9-vec'; W,H=720,300
    o=[head(S,'三種載體的容量尺度',
        'plasmid、BAC、YAC 可承載的插入片段長度(對數尺度),以及 YAC 低於 100 kb 會流失的門檻。',W,H)]
    o.append(eyebrow(28,22,'9.1 載體'))
    o.append(label(28+textw('9.1 載體',8.5,True)+16,22,'數字題固定考這張 —— 注意是對數尺度',MUT,10.5))
    L,R,T=196,676,64
    AXMAX=3000.0
    def X(kb): return L+(math.log10(kb))/math.log10(AXMAX)*(R-L)
    for kb,lab in [(1,'1 kb'),(10,'10'),(100,'100'),(1000,'1,000 kb')]:
        x=X(kb)
        o.append(f'<line x1="{x:.1f}" y1="{T}" x2="{x:.1f}" y2="{T+150}" stroke="{INK}" stroke-opacity=".10" stroke-width=".8"/>')
        o.append(f'<text x="{x:.0f}" y="{T+168}" fill="{MUT}" font-size="9" font-family="{MONO}" text-anchor="middle">{lab}</text>')
    bars=[('plasmid','質體;pBR322 本身 4,361 bp',1,15,'≤ 約 15 kb',MUT,PAPER2),
          ('BAC','CamR + lacZ,單一拷貝',100,300,'100–300 kb',MUT,PAPER2),
          ('YAC','TEL–X–ori–CEN–Y–TEL',150,2000,'150 kb – 2 Mb',ACC,ACCS)]
    for i,(nm,sub,a,b,txt,col,fill) in enumerate(bars):
        yy=T+14+i*46
        o.append(f'<text x="{L-16}" y="{yy+13}" fill="{INK}" font-size="12" font-weight="600" text-anchor="end">{nm}</text>')
        o.append(f'<text x="{L-16}" y="{yy+27}" fill="{MUT}" font-size="8.8" text-anchor="end">{sub}</text>')
        x1,x2=X(a),X(b)
        o.append(f'<rect x="{x1:.1f}" y="{yy}" width="{x2-x1:.1f}" height="20" rx="4" fill="{fill}" stroke="{col}" stroke-width="1.3"/>')
        tw=textw(txt,10,True)
        if x2+10+tw < R+30:
            o.append(f'<text x="{x2+10:.0f}" y="{yy+14}" fill="{col}" font-size="10" font-family="{MONO}">{txt}</text>')
        else:
            o.append(f'<text x="{x2-10:.0f}" y="{yy+14}" fill="{col}" font-size="10" font-family="{MONO}" text-anchor="end">{txt}</text>')
    xt=X(100)
    o.append(f'<line x1="{xt:.1f}" y1="{T+6}" x2="{xt:.1f}" y2="{T+150}" stroke="{BAD}" stroke-dasharray="4,3" stroke-width="1.4"/>')
    o.append(slabel(xt+6,T+2,'< 100 kb 會流失',BAD,9,'start'))
    o.append(hline(28,W-28,254,INK,None,None,.8))
    o.append(label(28,276,'為什麼有下限',ACC,11,weight='600'))
    o.append(label(136,276,'YAC 是人工「染色體」,太短時紡錘絲拉不穩,分裂時會掉;不是裝不下,是留不住。',MUT,10.5))
    o.append(label(28,296,'轉形的上限',INK,11,weight='600'))
    o.append(label(136,296,'熱休克轉形在插入片段大於約 15 kb 後效率明顯變差,所以大片段改用 BAC/YAC 與電穿孔。',MUT,10.5))
    o.append(TAIL); return ''.join(o)

# ======================================================= D5 CRISPR 三條路
def d_crispr():
    S='c9-cri'; W,H=1080,356
    o=[head(S,'CRISPR 的三條路:knockout、knockin、轉錄開關',
        '同一組 Cas9 + sgRNA 定位後,接什麼決定結果:NHEJ 得到剔除、給模板走 HDR 得到置換、失活的 Cas9 只當開關。',W,H)]
    o.append(eyebrow(28,22,'9.2 功能驗證'))
    o.append(label(28+textw('9.2 功能驗證',8.5,True)+16,22,'定位與結果是兩件事 —— 考題問的多半是「結果由什麼決定」',MUT,10.5))
    hx,hw,hy,hh=28,236,124,84
    o.append(box(hx,hy,hw,hh,'Cas9 + sgRNA',['天然有三組件(gRNA、tracrRNA、Cas),','現行系統簡化成兩個','功能:定位 + 切雙股'],
                 fill=ACCS,stroke=ACC,sw=1.8,nsize=13,ssize=9.5))
    paths=[(52,'走 NHEJ 修復','knockout','插入或刪除少數鹼基 → 讀框位移','基因失去功能',BADS,BAD),
           (136,'給 donor 模板 → HDR','knockin','精準置換成你設計的序列','改寫而不是破壞',GOODS,GOOD),
           (220,'用失活的 dCas9','CRISPRi / CRISPRa','不切,只停在那裡或帶上調控域','轉錄 OFF / ON',PAPER2,MUT)]
    px,pw=380,236; qx,qw=656,396; busx=320
    o.append(hline(hx+hw+4,busx,hy+hh/2,MUT))
    o.append(vline(busx,paths[0][0]+30,paths[-1][0]+30,MUT,None,None,1.3))
    for yy,how,nm,detail,res,f,st in paths:
        o.append(hline(busx,px-4,yy+30,MUT,S+'-a'))
        o.append(hline(px+pw+4,qx-4,yy+30,MUT,S+'-a'))
    for yy,how,nm,detail,res,f,st in paths:
        o.append(box(px,yy,pw,60,how,None,fill=PAPER2,stroke=LINE,nsize=12))
        o.append(f'<rect x="{qx}" y="{yy}" width="{qw}" height="60" rx="6" fill="{f}" stroke="{LINE if st==MUT else st}" stroke-width="1.3"/>')
        o.append(label(qx+16,yy+25,nm,INK,12.5,weight='600'))
        o.append(label(qx+16,yy+43,detail,MUT,10))
        o.append(f'<text x="{qx+qw-16}" y="{yy+36}" fill="{st}" font-size="10.5" font-weight="600" text-anchor="end">{res}</text>')
    o.append(hline(28,W-28,306,INK,None,None,.8))
    o.append(label(28,330,'規模化',ACC,11,weight='600'))
    o.append(label(104,330,'把 sgRNA 做成文庫就是高通量正負篩選:一次問「哪些基因是這個表型必需的」,而不是一次問一個。',MUT,10.5))
    o.append(TAIL); return ''.join(o)

# ======================================================= D6 人類基因體組成
def d_genome():
    S='c9-gen'; W,H=720,286
    o=[head(S,'人類基因體由什麼組成',
        '轉錄成蛋白質的序列只佔 1.5%,內含子與重複序列佔掉大半,功能不明者仍有三成七。',W,H)]
    o.append(eyebrow(28,22,'9.3 基因體學'))
    o.append(label(28+textw('9.3 基因體學',8.5,True)+16,22,'最常考的一個數字:protein-coding 只有 1.5%',MUT,10.5))
    segs=[('introns',25.9,PAPER2,LINE),('LINEs',20.4,PAPER2,LINE),('SINEs',13.1,PAPER2,LINE),
          ('其他重複與間隔序列',39.1,PAPER2,LINE),('protein-coding',1.5,ACCS,ACC)]
    L,R,y,bh=28,692,64,42
    x=L
    for nm,pct,f,st in segs:
        w=(R-L)*pct/100
        o.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{bh}" rx="3" fill="{f}" stroke="{st}" '
                 f'stroke-width="{1.6 if st==ACC else 1}"/>')
        if w>70:
            o.append(f'<text x="{x+w/2:.0f}" y="{y+20}" fill="{INK}" font-size="10.5" font-weight="600" text-anchor="middle">{nm}</text>')
            o.append(f'<text x="{x+w/2:.0f}" y="{y+34}" fill="{MUT}" font-size="9.5" font-family="{MONO}" text-anchor="middle">{pct}%</text>')
        x+=w
    ax=L+(R-L)*(100-1.5/2)/100
    o.append(vline(ax,y+bh+4,y+bh+26,ACC,None,None,1.3))
    o.append(slabel(R,y+bh+42,'protein-coding 1.5%',ACC,10,'end'))
    o.append(hline(28,W-28,152,INK,None,None,.8))
    facts=[('ENCODE','超過 80% 的 DNA 會被轉錄或參與染色質功能 —— 「不轉錄」不等於「沒功能」。',ACC),
           ('功能分類','unknown 仍佔 37.4%;基因體讀完不等於看懂。',INK),
           ('SSR','短串聯重複 <10 bp、約佔 3%,集中在 centromere 與 telomere,是鑑識用的 STR。',INK),
           ('SNP 與單倍型','tag SNP 代表整段 haplotype;連鎖分析與人類遷徙追溯都靠它。',INK)]
    yy=176
    for k,(t,d,c) in enumerate(facts):
        o.append(label(28,yy,t,c,10.5,weight='600'))
        o.append(label(136,yy,d,MUT,10.5)); yy+=26
    o.append(TAIL); return ''.join(o)

FIGS=[('tree','我想知道什麼,就用什麼技術','Ch9 的骨幹:六個問題各自對應一組技術。先問「我要回答哪個問題」,再選工具。',d_tree,True),
      ('clone','DNA cloning 的五個步驟與各步的失敗點','講義重複六次的流程。藍底的第 4、5 步是最常被對調的一組。',d_clone,True),
      ('sel','兩層篩選:生死與顏色','抗生素回答「有沒有載體」,顏色回答「有沒有插入片段」。',d_select,False),
      ('vec','三種載體的容量尺度','對數尺度。紅線是 YAC 的 100 kb 流失門檻 —— 它是留不住,不是裝不下。',d_vec,False),
      ('cri','CRISPR 的三條路','定位靠同一組 Cas9 + sgRNA;結果由「切完之後接什麼」決定。',d_crispr,True),
      ('gen','人類基因體由什麼組成','1.5% 這個數字要配著 ENCODE 的 80% 一起記,兩者不衝突。',d_genome,False)]

def figures():
    from lib import figure
    pre={'ch08':'c8','ch09':'c9','ch24':'c24'}['ch09']
    return {k: figure(pre+'-'+k, cap, note, fn(), wide) for k,cap,note,fn,wide in FIGS}

