import re,html
# (slug, label, English, desc, pairs, questions, storage key, group)
CH=[
 ("ch10","Ch10","Lipids","脂質結構、膜脂、eicosanoid、脂溶性維生素",48,38,"biochem-ch10-quiz-v1","生化"),
 ("ch11","Ch11","Membranes &amp; Transport","膜組成與動態、GLUT、各類 ATPase、通道",48,41,"biochem-ch11-quiz-v1","生化"),
 ("ch12","Ch12","Signaling","GPCR、cAMP、RTK、離子通道、細胞週期與癌症",66,50,"biochem-ch12-quiz-v1","生化"),
 ("ch17-18","Ch17–18","FA &amp; AA Catabolism","β 氧化、酮體、urea cycle、胺基酸分解",54,62,"biochem-ch1718-quiz-v1","生化"),
 ("ch21","Ch21","Lipid Biosynthesis","脂肪酸合成、膽固醇、脂蛋白與他汀",48,60,"biochem-ch21-all-quiz-v1","生化"),
 ("ch22","Ch22","AA &amp; Nucleotide Metabolism","固氮、胺基酸合成、核苷酸從頭與回收",60,64,"biochem-ch22-quiz-v1","生化"),
 ("ch23","Ch23","Hormonal Regulation","內分泌軸、胰島素與升糖素、脂肪組織、代謝整合",102,55,"biochem-ch23-quiz-v1","生化"),
 ("ch08","Ch8","Nucleotides &amp; Nucleic Acids","核苷酸命名、DNA/RNA 結構、變性與損傷、PCR 與定序",54,63,"molbio-ch08-quiz-v1","分生"),
 ("ch09","Ch9","DNA-Based Technologies","選殖五步驟、限制酶、vector 與篩選、CRISPR、人類基因體",66,69,"molbio-ch09-quiz-v1","分生"),
 ("ch24","Ch24","Genes &amp; Chromosomes","染色體元件、超螺旋與 Lk、topoisomerase、nucleosome",54,59,"molbio-ch24-quiz-v1","分生"),
 ("ch25","Ch25","DNA Replication &amp; Repair","複製四大規則與化學、聚合酶與保真度、E. coli 三階段、真核與 telomerase、五大修復系統",72,94,"molbio-ch25-quiz-v1","分生"),
 ("ch26","Ch26","RNA Metabolism","原核與真核轉錄、Pol II CTD 與藥物、mRNA 三大加工、rRNA/tRNA/miRNA 與降解、反轉錄與 RNA 世界",72,95,"molbio-ch26-quiz-v1","分生"),
 ("natexam","國考題","National Exam Bank","民國 95–113 年醫師、牙醫師國考生化試題全收錄,可依類別、年度、章節、關鍵字篩選",0,1018,"natexam-quiz-v1","題庫"),
]
# ---- nav bar ----
def nav(cur):
    out=['<nav class="site" aria-label="章節"><a class="home" href="index.html">← 總覽</a>']
    g=None
    for slug,lab,_,_,_,_,_,grp in CH:
        if grp!=g: out.append(f'<span class="grp">{grp}</span>'); g=grp
        cp=' aria-current="page"' if slug==cur else ''
        out.append(f'<a href="{slug}.html"{cp}>{lab}</a>')
    out.append('</nav>')
    return ''.join(out)
NAVCSS='.site .grp{color:var(--muted);font-size:.78rem;padding:0 2px 0 6px}'
FISH='<script src="biochem-fish.js"></script>'
def add_fish(s):
    """魚堡 App 同步列:每頁在 </body> 前載入一次(手動加在 repo 的腳本,重建時要保留)。"""
    if FISH in s: return s
    return s.replace('</body>', FISH+'\n</body>', 1)

def put_nav(path,slug):
    s=open(path,encoding='utf8').read()
    s=re.sub(r'<nav class="site".*?</nav>','',s,flags=re.S)
    i=s.index('<h1'); s=s[:i]+nav(slug)+'\n'+s[i:]
    if '.site .grp{' not in s:
        s=s.replace('</style>',NAVCSS+'\n</style>',1)
    s=add_fish(s)
    open(path,'w',encoding='utf8').write(s)
import shutil,os
for slug,*_ ,grp in [(c[0],c[-1]) for c in CH]:
    src=f"/home/claude/{slug.replace('-','')}/index.html" if slug=='ch17-18' else f'/home/claude/{slug}/index.html'
    dst=f'/home/claude/site/{slug}.html'
    if slug=='natexam':
        shutil.copy('/home/claude/natexam/natexam.html',dst)
    elif slug in ('ch08','ch09','ch24','ch25','ch26'):
        shutil.copy(src,dst)
    put_nav(dst,slug)
# ---- hub ----
cards=[];g=None
for slug,lab,en,desc,pairs,qs,key,grp in CH:
    if grp!=g:
        if g is not None: cards.append('</div>')
        cards.append(f'<h2 class="grp">{grp}</h2><div class="grid">')
        g=grp
    meta = (f'<div class="meta"><span>作答模式</span><span>看答案模式</span><span>共 {qs} 題</span></div>'
            if pairs==0 else
            f'<div class="meta"><span>考點速記</span><span>連連看 {pairs} 對</span><span>單選 {qs} 題</span>'
            + ('<span>流程圖 + 大綱</span>' if slug in ('ch08','ch09','ch24','ch25','ch26') else '')
            + '</div>')
    cards.append(f'<a class="card" href="{slug}.html"><div class="ct"><span class="num">{lab}</span><span class="en">{en}</span></div>\n'
      + f'<p class="desc">{desc}</p>\n'
      + meta + '\n'
      + f'<div class="prog"><i></i></div><p class="pt" data-key="{key}" data-n="{qs}">尚未作答</p></a>')
t=open('/home/claude/site_index_template.html',encoding='utf8').read()
t=t.replace('{{TM}}',str(sum(c[4] for c in CH))).replace('{{TQ}}',str(sum(c[5] for c in CH)))
t=t.replace('單元 <b>7</b>','單元 <b>%d</b>'%len(CH))
t=t.replace('七個單元,每章都有考點速記、連連看(配對成功附解釋)與英文單選題(附詳解與講義頁碼)。',
  '生化七章、分生五章,每章都有考點速記、連連看(配對成功附解釋)與英文單選題(附詳解與講義頁碼);另附歷年國考題庫 1018 題。')
# grid wrapper: CARDS already opens its own grid
t=t.replace('<div class="grid">\n{{CARDS}}</div>','{{CARDS}}'.join(['','']) )
t=t.replace('{{CARDS}}','\n'.join(cards)+'</div>')
t=t.replace('</style>','.grp{font-size:1.05rem;margin:26px 0 10px;padding-bottom:5px;border-bottom:2px solid var(--accent)}\n.grp:first-of-type{margin-top:18px}\n</style>',1)
open('/home/claude/site/index.html','w',encoding='utf8').write(add_fish(t))
print('hub ok  totals',sum(c[4] for c in CH),sum(c[5] for c in CH))
