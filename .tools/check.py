# -*- coding: utf-8 -*-
"""Run the diagram-design skill's self_check + verify_geometry on every inline SVG
of a chapter page by wrapping each one in a minimal standalone HTML file."""
import sys,re,os,subprocess,glob,shutil
SK=os.path.expanduser('~/.cache/claude-skills/diagram-design/skills/diagram-design')
TOK={'var(--ink)':'#18242b','var(--muted)':'#5b6b74','var(--line)':'#d5dde1',
     'var(--surface)':'#ffffff','var(--bg)':'#f4f6f7','var(--accent)':'#1f6f8b',
     'var(--accent-soft)':'#e3f0f4','var(--good)':'#1d7a4f','var(--good-soft)':'#e2f3ea',
     'var(--bad)':'#b3402f','var(--bad-soft)':'#f9e7e3',
     'var(--font-mono)':"'IBM Plex Mono',monospace"}
def run(page, out='/tmp/dgcheck'):
    s=open(page,encoding='utf8').read()
    shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
    svgs=re.findall(r'<svg viewBox.*?</svg>',s,re.S)
    bad=0
    skipped=[]
    for k,sv in enumerate(svgs):
        m=re.search(r'aria-labelledby="([a-z0-9\-]+)-title',sv)
        if not m:
            skipped.append(k); continue
        slug=m.group(1)
        flat=sv
        for a,b in TOK.items(): flat=flat.replace(a,b)
        f=f'{out}/{slug}.html'
        open(f,'w',encoding='utf8').write(
          '<!DOCTYPE html>\n<html lang="zh-Hant"><head><meta charset="utf-8">'
          f'<title>{slug}</title><style>body{{margin:0;background:#f4f6f7;'
          "font-family:'IBM Plex Sans','Noto Sans TC',sans-serif}"
          '.dgw{overflow-x:auto}svg{display:block;width:100%;height:auto}</style></head>'
          f'<body><div class="dgw">{flat}</div></body></html>')
        for script in ('self_check.py','verify_geometry.py'):
            r=subprocess.run([sys.executable,'-I',f'{SK}/scripts/{script}',f],
                             capture_output=True,text=True,cwd=SK)
            ok = r.returncode==0
            if not ok:
                bad+=1
                print(f'\n### {slug}  [{script}]  rc={r.returncode}')
                print((r.stdout+r.stderr).strip()[:2600])
    print(f'\n{len(svgs)-len(skipped)} SVG checked, {bad} failing script runs'
          + (f' ({len(skipped)} pre-existing SVG without the accessible contract skipped)' if skipped else ''))
    return bad
if __name__=='__main__': sys.exit(1 if run(sys.argv[1])else 0)
