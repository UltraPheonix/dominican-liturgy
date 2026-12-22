"""frame.py OLD NEW: gives the freshly built processions.html (NEW) the frame (head, bars, foot) of the page as it stands on the site (OLD): only the style rules of build_proc.py and the content change. Writes NEW."""
import sys
o,n=[open(f,encoding='utf-8').read() for f in sys.argv[1:3]]
c='<div class="content">'; m='</main>'; s0,s1='<style>\n/* processions.html layout','</style>'
def sty(t): i=t.index(s0); return i,t.index(s1,i)
i,j=sty(o); a,b=sty(n); head=o[:i]+n[a:b]+o[j:o.index(c)]
open(sys.argv[2],'w',encoding='utf-8').write(head+n[n.index(c):n.index(m)]+o[o.index(m):])
