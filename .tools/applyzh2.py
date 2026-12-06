import json,re,sys,subprocess,os
CSS='.mi .zh{display:block;font-size:.78rem;color:var(--muted);margin-top:2px;font-weight:400}'
OLD='b.append(el("span","",p[0]));'
NEW=('const _s=String(p[0]).split("\\n");b.append(el("span","",_s[0]));'
     'if(_s[1])b.append(el("span","zh",_s[1]));')
def apply(path, mapfile):
    zh=json.load(open(mapfile,encoding='utf8'))
    s=open(path,encoding='utf8').read()
    m=re.search(r'const MATCH=\[[\s\S]*?\n\];',s)
    src=m.group(0)
    # rewrite p[0] strings via JS to keep exact structure
    js=f'''
const fs=require('fs');
{src}
const zh=JSON.parse(fs.readFileSync({json.dumps(mapfile)},'utf8'));
let n=0;
MATCH.forEach(r=>{{
  const skip=r.t.indexOf("\u4e2d\u82f1\u5c0d\u7167")>=0;
  r.p.forEach(p=>{{
    const base=p[0].split("\\n")[0];
    if(!skip && zh[base]){{p[0]=base+"\\n"+zh[base];n++;}} else {{p[0]=base;}}
  }});
}});
const esc=x=>JSON.stringify(x);
const out='const MATCH=[\\n'+MATCH.map(r=>'{{t:'+esc(r.t)+',p:['+r.p.map(p=>'['+p.map(esc).join(',')+']').join(',')+']}}').join(',\\n')+'\\n];';
fs.writeFileSync('/tmp/newmatch.js',out);
console.error('translated '+n);
'''
    open('/tmp/gen.js','w').write(js)
    r=subprocess.run(['node','/tmp/gen.js'],capture_output=True,text=True)
    if r.returncode: print(path,'NODE FAIL',r.stderr[:300]); return
    new=open('/tmp/newmatch.js').read()
    s=s[:m.start()]+new+s[m.end():]
    if OLD in s: s=s.replace(OLD,NEW,1)
    elif NEW not in s: print(path,'WARN: render line not found')
    if '.mi .zh{' not in s: s=s.replace('</style>',CSS+'\n</style>',1)
    open(path,'w',encoding='utf8').write(s)
    print(path, r.stderr.strip())
for ch,mf in [('ch23','ch23')]:
    apply(f'/home/claude/site/{ch}.html', f'/home/claude/zh/{mf}.json')
