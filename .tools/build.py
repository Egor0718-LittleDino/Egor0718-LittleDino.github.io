import sys,json,re
d,title,lede,tabs,key=sys.argv[1],sys.argv[2],sys.argv[3],json.loads(sys.argv[4]),sys.argv[5]
h=open('/home/claude/ch1718/index.html',encoding='utf8').read()
a=h.index('<section id="view-notes"'); b=h.index('</section>',a)+len('</section>')
h=h[:a]+open(d+'/notes.html',encoding='utf8').read().rstrip()+h[b:]
a=h.index('const QUIZ='); b=h.index('const KEY=')
h=h[:a]+open(d+'/data.js',encoding='utf8').read()+open(d+'/match.js',encoding='utf8').read()+h[b:]
old_t=re.search(r'<title>(.*?)</title>',h).group(1)
h=h.replace('<title>'+old_t+'</title>','<title>'+title+'</title>').replace('<h1>'+old_t+'</h1>','<h1>'+title+'</h1>')
i=h.index('<p class="lede">'); j=h.index('</p>',i)+4
h=h[:i]+'<p class="lede">'+lede+'</p>'+h[j:]
Q=open(d+'/data.js',encoding='utf8').read().count('{c:"'); M=open(d+'/match.js',encoding='utf8').read().count('{t:"')
h=re.sub(r'題目練習\(\d+ 題\)','題目練習('+str(Q)+' 題)',h)
i=h.index('<button class="tab" id="tab-all"'); j=h.index('</div>',i)
t='<button class="tab" id="tab-all" data-f="" aria-pressed="true">全部 %d 題</button>\n'%Q
for k,(f,lab) in enumerate(tabs): t+='    <button class="tab" id="tab-%d" data-f="%s" aria-pressed="false">%s</button>\n'%(k+1,f,lab)
h=h[:i]+t+'  '+h[j:]
h=h.replace('biochem-ch1718-quiz-v1',key)
h=re.sub(r'id="s-total">\d+','id="s-total">%d'%Q,h)
h=re.sub(r'\d+ 組全部重來','%d 組全部重來'%M,h)
open(d+'/index.html','w',encoding='utf8').write(h)
print(Q,M)
