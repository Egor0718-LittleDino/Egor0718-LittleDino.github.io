# -*- coding: utf-8 -*-
"""Rebuild the three molecular-biology pages.
measure=True : cards without illustrations, auto row height (to read natural sizes)
measure=False: fixed rows, span-2 for long cards, illustrations in the leftover space"""
import sys, subprocess
sys.path.insert(0,'/home/claude/dgm')
import importlib, inject, outline, ch08, ch09, ch24, ch25, ch26, text08, text09, text24, text25, text26
def run(measure=False):
    importlib.reload(outline)
    for c,st,sx,fg,pl in (
      ('ch08',text08.STORY,text08.SX,ch08.figures(),{'8.1':['nt','dir'],'8.2':['abz'],'8.3':['tm','t'],'8.4':['job']}),
      ('ch09',text09.STORY,text09.SX,ch09.figures(),{'9.0':[],'9.1':['clone','sel','vec'],'9.2':['tree','cri'],'9.3':['gen']}),
      ('ch24',text24.STORY,text24.SX,ch24.figures(),{'24.1':['pack'],'24.2':['lk','cyc','topo','chg'],'24.3':['smc']}),
      ('ch25',text25.STORY,text25.SX,ch25.figures(),{'25.1':['chem'],'25.2':['fid'],'25.3':['fork'],'25.4':['stage'],'25.5':['rep']}),
      ('ch26',text26.STORY,text26.SX,ch26.figures(),{'26.1':['prok'],'26.2':['euk'],'26.3':['proc'],'26.4':['ncrna'],'26.5':['rt']})):
        inject.apply(c,st,sx,fg,pl,outline.build(c,measure))
    for cmd in ('mksite.py','applyzh.py','applyzh2.py'):
        subprocess.run([sys.executable,'-I',cmd],cwd='/home/claude',check=True,capture_output=True)
if __name__=='__main__':
    run(len(sys.argv)>1 and sys.argv[1]=='measure')
