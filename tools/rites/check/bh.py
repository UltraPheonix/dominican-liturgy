"""heights of the bars: v:pdf → per staff [(x, kind, top, bottom)] in staff steps (0 = bottom line, 6 = top line)"""
import sys; sys.path.insert(0,'/tmp/qc/bur'); sys.path.insert(0,'/tmp/qc/abl'); from pr import *
src=open('/tmp/qc/abl/bars.py').read().replace("out.append(((a+c)/2,':' if r>=108 else ';'))","out.append(((a+c)/2,':' if r>=108 else ';',r,t))").replace("out.append(((a+keep[i+1][1])/2,'::'))","out.append(((a+keep[i+1][1])/2,'::',r,t))").replace(">=52","MINR"); ns={}; exec(src.replace("MINR",">=30").replace(">=45",">=26"),ns)
def bh(v,p,n):
    s=al50.page(v,p)[n]; im=s['img']; return [(int(x),q,round((230-t)/20,1),round((230-t-r)/20,1)) for x,q,r,t in ns['bars'](im,s['x0'],s['x1'])]
if __name__=='__main__':
    for a in sys.argv[1:]:
        v,p=map(int,a.split(':')); 
        for n in range(len(al50.page(v,p))): print(a,n,bh(v,p,n))
