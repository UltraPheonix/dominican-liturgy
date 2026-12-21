import re,os,glob,unicodedata
from tab import load,secs
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe')
    return re.sub(r'[^a-z ]+',' ',''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower())
MO={'januarii':1,'februarii':2,'martii':3,'aprilis':4,'maii':5,'junii':6,'julii':7,'augusti':8,'septembris':9,'octobris':10,'novembris':11,'decembris':12}
cur=None; n=0; H=[]; buf=''
B=open('book.txt').read().split('@@@ ')[1:]
seq=[]
for p in B:
    n=int(p.split('\n')[0]); 
    if 1035<=n<=1900: seq.append((n,re.sub(r'-\n','',p).replace('\n',' ')))
P=re.compile(r'(\[(?:Text|Sect|Titl|List)\]\s*(?:#+\s*)?Die\s+(\d+)\s+(\w+))|(Hom[ií]l[ií]a in Evangel\w+\s+1?\s*([^,.]{6,60})[,.] )')
out=[]
for n,t in seq:
    for m in P.finditer(t):
        if m.group(1):
            mo=MO.get(na(m.group(3)).strip()); 
            if mo: cur=(mo,int(m.group(2)))
        else: out.append((n,cur,m.group(5).strip(),t[m.end()-1:m.end()+75]))
for n,c,inc,ref in (out if __name__=="__main__" else []):
    for y in (2026,2027):
        d='%d-%02d-%02d'%(y,c[0],c[1]); 
        if not os.path.exists('g/%s.txt'%d): continue
        r=load(d); g=''
        for s,b in secs(r['M']):
            for x in b:
                if 'In illo' in x or 'Et réliqua' in x: g=x; break
            if g: break
        import json
        full=open('d/%s.txt'%d).read(); M=full.split('######')[1]
        k=na(inc).split(); 
        i=na(M).replace('  ',' '); ok=' '.join(k) in re.sub(r'\s+',' ',i)
        print('%s %d %s | %s | %s | %s | %s'%('OK ' if ok else 'XX ',n,d,inc[:32],r['t'][:60],g[:60], '' if ok else ref[:40]))
