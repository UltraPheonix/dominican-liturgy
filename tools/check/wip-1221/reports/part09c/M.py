# M.py FROM TO [L|V|LV] : compact table of the end of Lauds / Vespers: Ben/Magn ant, hymn versicle, prayer (start … end), every Memoria
import sys; from L import *
def cl(s): return re.sub(r'<[^>]+>|⟦[^⟧]*⟧','',s).strip()
def parse(D,H):
    t=[l for l in hour(D,H).split('\n') if not re.match(r'(⟦[^⟧]*⟧)?<n>',l) or 'Memoria' in l]
    out=[];cur=None
    for l in t:
        m=re.match(r'(?:⟦[^⟧]*⟧)?<h>(.*?)</h>',l)
        if m: cur=[m.group(1),[]]; out.append(cur); continue
        if cur: cur[1].append(l)
    return out
def short(p,a=34,b=46): return p if len(p)<a+b+3 else p[:a]+'…'+p[-b:]
def table(D,H):
    r=[]
    for h,ls in parse(D,H):
        c=[cl(x) for x in ls]
        if h.startswith('Canticum: ') or h.startswith('Hymnus') or h.startswith('Oratio') or h.startswith('Memoria') or h.startswith('Vers'):
            k=dict(h=h); 
            for x in c:
                if x.startswith('Ant.'): k.setdefault('ant',x[5:])
                elif x.startswith('℣.') and not re.match(r'℣\. D[óo]mi',x): k.setdefault('v',x[3:])
                elif x.startswith('℟.') and not re.match(r'℟\. (Amen|Et cum|Et clamor)',x): k.setdefault('r',x[3:])
                elif x.startswith('Orémus'): k['o']=1
                elif k.get('o')==1 and len(x)>30: k['o']=x
            r.append(k)
    return r
if __name__=='__main__':
    hs={'L':['Laudes'],'V':['Vespera'],'LV':['Laudes','Vespera']}[sys.argv[3] if len(sys.argv)>3 else 'LV']
    for d in dates(sys.argv[1],sys.argv[2]):
        D=day(d); print('==',d,datetime.date.fromisoformat(d).strftime('%a'),' / '.join(D.get('t')))
        for H in hs:
            print(' --',H)
            for k in table(D,H):
                if k['h'].startswith('Hymnus') and not k.get('v'): continue
                print('   ',k['h'][:48],'| A:',(k.get('ant') or '')[:75],'| V:',(k.get('v') or '')[:45],'/',(k.get('r') or '')[:30],'| O:',short(re.sub(r'(tecum|vivis) (vivit )?et regnat?s?.*',r'\1…',str(k.get('o') or ''))))
