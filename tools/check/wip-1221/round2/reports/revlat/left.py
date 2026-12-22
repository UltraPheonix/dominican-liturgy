import re
from ff import I
from load import load
F=[x for x in load() if 'old' in x and x['office']=='1909' and x['hour']=='Prima']
G={}
for d,H in I['1909'].items():
    if d<'2026-12-22': continue
    for i,t in H.get('Prima',[]):
        if t.startswith('<h>Martyrologium'):
            for x in F:
                if x['d'][5:]==d[5:]: t=t.replace(x['old'],x['new'])
            G[d]='\n'.join(l for l in t.split('\n') if not l.startswith(('⟦','<h>','<r>')))
if __name__=='__main__':
    P={'split capital':r'(?<![A-Za-zæ.])[A-ZÆ] [a-zæáéíóú]{2,}','rank no stop':r'(?:Duplex|Simplex|Solemnis|Memoria|Lectiones)[,;]? [A-ZÆ]','stop+lower':r'[a-zæ]\. [a-zæáéíóú]+','civitati':r'civitáti\b(?! )|civitáti E','odd char':r'[^\w\s.,:;()*✠Æ\-–—!?áéíóúýæœǽ⟪⟫]','digits':r'\d','caps':r'\b[A-Z]{2,}\b','colon.':r'[.,;:]\s?[.,;:]','Abbatis':r'\bAbbatis\b','capital mid':r', [A-Z]\b','double':r'\b(\w{3,}) \1\b','hyphen':r'\w- \w|\w-\w'}
    for k,r in P.items():
        L=[(d,t[max(0,m.start()-18):m.end()+14].replace('\n','/')) for d,t in sorted(G.items()) for m in re.finditer(r,t)]
        print('##',k,len(L)); [print('   ',*x) for x in L[:60]]
