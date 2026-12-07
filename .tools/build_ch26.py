# -*- coding: utf-8 -*-
"""Build ch26.html and synchronize nav bar, 5-chapter trail, index.html, and biochem-fish.js."""
import os, sys, re, json

TOOLS = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)

import common, outline, ch26, text26
from ch26map import gen as ch26map_gen
from glyphs import ANIM_CSS

BEG = '<!--SYS:'
END = '<!--/SYS-->'
def wrap(tag, html): return f'{BEG}{tag}-->{html}{END}'

CH_LIST = [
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

def build_nav(cur):
    out = ['<nav class="site" aria-label="章節"><a class="home" href="index.html">← 總覽</a>']
    g = None
    for slug, lab, _, _, _, _, _, grp in CH_LIST:
        if grp != g:
            out.append(f'<span class="grp">{grp}</span>')
            g = grp
        cp = ' aria-current="page"' if slug == cur else ''
        out.append(f'<a href="{slug}.html"{cp}>{lab}</a>')
    out.append('</nav>')
    return ''.join(out)

def build_ch26():
    # 1. Start from ch25.html as exact visual & interactive template
    tpl = open(os.path.join(SITE, 'ch25.html'), encoding='utf8').read()

    # 2. Build view-notes for Ch26
    notes = open(os.path.join(TOOLS, 'ch26src', 'notes_body.html'), encoding='utf8').read()
    cmap_svg = ch26map_gen.build_svg()
    open(os.path.join(TOOLS, 'ch26map', 'svg.txt'), 'w', encoding='utf8').write(cmap_svg)
    notes = notes.replace('{{CONCEPT_MAP_SVG}}', cmap_svg)

    # Inject CSS (common + outline + glyphs) inside <style> of .cmap
    notes = notes.replace('</style>', common.CSS + outline.CSS + ANIM_CSS + '</style>', 1)

    # Inject 5-chapter trail before .cmap
    i = notes.index('<div class="cmap">')
    notes = notes[:i] + wrap('trail', common.trail('ch26')) + '\n' + notes[i:]

    # Inject chapter story before <h2>整章大綱</h2>
    j = notes.index('<h2>整章大綱</h2>')
    notes = notes[:j] + wrap('story', text26.STORY) + '\n' + notes[j:]

    # Inject weight tree + 35 annotated outline cards
    ol_html = outline.build('ch26', measure=False)
    notes = notes.replace('{{OUTLINE_PLACEHOLDER}}', wrap('ol', ol_html))

    # Inject per-section lead-ins + 5 wide teaching diagrams
    figs = ch26.figures()
    place = {'26.1': ['prok'], '26.2': ['euk'], '26.3': ['proc'], '26.4': ['ncrna'], '26.5': ['rt']}
    for sec, lead in text26.SX.items():
        m = re.search(r'(<h2[^>]*>' + re.escape(sec) + r'[^<]*</h2>)', notes)
        assert m, f'Missing section heading {sec}'
        blk = lead + ''.join(figs[k] for k in place.get(sec, []))
        notes = notes[:m.end()] + wrap('sx' + sec, blk) + '\n' + notes[m.end():]

    # 3. Splice notes into template
    a = tpl.index('<section id="view-notes"')
    b = tpl.index('</section>', a) + len('</section>')
    h = tpl[:a] + notes.rstrip() + tpl[b:]

    # 4. Splice QUIZ & MATCH
    quiz_js = open(os.path.join(TOOLS, 'ch26src', 'data.js'), encoding='utf8').read().rstrip() + '\n'
    match_js = open(os.path.join(TOOLS, 'ch26src', 'match.js'), encoding='utf8').read().rstrip() + '\n'
    qa = h.index('const QUIZ=[')
    qb = h.index('const KEY=')
    h = h[:qa] + quiz_js + match_js + h[qb:]

    q_count = quiz_js.count('{c:"26.')
    m_groups = match_js.count('{t:"')
    print(f'Ch26: {q_count} quiz questions, {m_groups} match groups')
    assert q_count == 95, f'Expected 95 questions, got {q_count}'
    assert m_groups == 12, f'Expected 12 match groups, got {m_groups}'

    # 5. Replace page metadata, tabs, counts, storage key, bilingual match rendering
    h = h.replace('<title>Ch25 DNA 複製與修復</title>', '<title>Ch26 RNA 代謝</title>', 1)
    h = h.replace('<h1>Ch25 DNA 複製與修復</h1>', '<h1>Ch26 RNA 代謝</h1>', 1)
    li = h.index('<p class="lede">')
    lj = h.index('</p>', li) + 4
    lede = '原核轉錄與兩種終止、真核三種 RNA 聚合酶與 Pol II CTD、轉錄抑制藥物、真核 mRNA 三大加工與 SMA、rRNA/tRNA/miRNA 與降解、反轉錄病毒、端粒酶與 RNA 世界假說。附整章流程圖、大綱、講義國考題與考點解析。'
    h = h[:li] + f'<p class="lede">{lede}</p>' + h[lj:]

    h = re.sub(r'題目練習\(\d+ 題\)', f'題目練習({q_count} 題)', h)
    h = re.sub(r'id="s-total">\d+', f'id="s-total">{q_count}', h)
    h = re.sub(r'\d+ 組全部重來', f'{m_groups} 組全部重來', h)
    h = h.replace('molbio-ch25-quiz-v1', 'molbio-ch26-quiz-v1')

    tabs = [
        ("26.1", "26.1 原核轉錄"),
        ("26.2", "26.2 真核與藥物"),
        ("26.3", "26.3 mRNA 加工"),
        ("26.4", "26.4 其他 RNA 與降解"),
        ("26.5", "26.5 反轉錄與 RNA 世界"),
    ]
    ti = h.index('<button class="tab" id="tab-all"')
    tj = h.index('</div>', ti)
    t_html = f'<button class="tab" id="tab-all" data-f="" aria-pressed="true">全部 {q_count} 題</button>\n'
    for idx, (f, lab) in enumerate(tabs, 1):
        t_html += f'    <button class="tab" id="tab-{idx}" data-f="{f}" aria-pressed="false">{lab}</button>\n'
    h = h[:ti] + t_html + '  ' + h[tj:]

    # Bilingual match button rendering (.mi .zh)
    if '.mi .zh{' not in h:
        h = h.replace('</style>', '.mi .zh{display:block;font-size:.78rem;color:var(--muted);margin-top:2px;font-weight:400}\n</style>', 1)
    old_m = 'b.append(el("span","",p[0]));'
    new_m = 'const _s=String(p[0]).split("\\n");b.append(el("span","",_s[0]));if(_s[1])b.append(el("span","zh",_s[1]));'
    assert old_m in h, 'Match render line not found'
    h = h.replace(old_m, new_m, 1)
    h = h.replace('head.append(el("b","",p[0]),', 'head.append(el("b","",String(p[0]).replace(/\\n/g," ")),', 1)

    # Update nav bar for ch26
    h = re.sub(r'<nav class="site".*?</nav>', build_nav('ch26'), h, count=1, flags=re.S)

    out_path = os.path.join(SITE, 'ch26.html')
    open(out_path, 'w', encoding='utf8').write(h)
    print(f'Wrote {out_path} ({len(h):,} bytes)')

def sync_all_pages():
    # Update nav bar on all chapter + natexam pages, and 5-chapter trail on molbio pages
    for slug, *_ in CH_LIST:
        path = os.path.join(SITE, f'{slug}.html')
        s = open(path, encoding='utf8').read()
        s = re.sub(r'<nav class="site".*?</nav>', build_nav(slug), s, count=1, flags=re.S)
        if slug in ('ch08', 'ch09', 'ch24', 'ch25'):
            s = re.sub(r'<!--SYS:trail-->.*?<!--/SYS-->', wrap('trail', common.trail(slug)), s, count=1, flags=re.S)
            s = s.replace('.trail{margin:14px 0 4px}', '.trail{margin:14px 0 4px;width:min(940px,calc(100vw - 24px));position:relative;left:50%;transform:translateX(-50%)}')
        open(path, 'w', encoding='utf8').write(s)
    print('Updated nav bars (all 13 pages) and 5-chapter trails (ch08/ch09/ch24/ch25/ch26)')

def update_index():
    idx_path = os.path.join(SITE, 'index.html')
    s = open(idx_path, encoding='utf8').read()
    total_units = len(CH_LIST)
    total_pairs = sum(c[4] for c in CH_LIST)
    total_qs = sum(c[5] for c in CH_LIST)

    s = s.replace('生化七章、分生四章', '生化七章、分生五章')
    s = re.sub(r'<span>單元 <b>\d+</b></span>', f'<span>單元 <b>{total_units}</b></span>', s)
    s = re.sub(r'<span>連連看 <b>\d+</b> 對</span>', f'<span>連連看 <b>{total_pairs}</b> 對</span>', s)
    s = re.sub(r'<span>單選題 <b>\d+</b> 題</span>', f'<span>單選題 <b>{total_qs}</b> 題</span>', s)

    ch26_card = (
        '<a class="card" href="ch26.html"><div class="ct"><span class="num">Ch26</span><span class="en">RNA Metabolism</span></div>\n'
        '<p class="desc">原核與真核轉錄、Pol II CTD 與藥物、mRNA 三大加工、rRNA/tRNA/miRNA 與降解、反轉錄與 RNA 世界</p>\n'
        '<div class="meta"><span>考點速記</span><span>連連看 72 對</span><span>單選 95 題</span><span>流程圖 + 大綱</span></div>\n'
        '<div class="prog"><i></i></div><p class="pt" data-key="molbio-ch26-quiz-v1" data-n="95">尚未作答</p></a>'
    )
    if 'href="ch26.html"' in s:
        s = re.sub(r'<a class="card" href="ch26\.html">.*?</a>', ch26_card, s, flags=re.S)
    else:
        anchor = '<p class="pt" data-key="molbio-ch25-quiz-v1" data-n="94">尚未作答</p></a>'
        assert anchor in s, 'Could not find Ch25 card in index.html'
        s = s.replace(anchor, anchor + '\n' + ch26_card, 1)

    open(idx_path, 'w', encoding='utf8').write(s)
    print(f'Updated index.html: units={total_units}, pairs={total_pairs}, qs={total_qs}')

if __name__ == '__main__':
    build_ch26()
    sync_all_pages()
    update_index()
