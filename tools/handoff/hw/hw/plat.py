"""plat.py: Latin of the Passions: notes = text = Missal 1939 (its own text layer) = Holy Week book 1890 = Vulgate; every difference"""
import re,sys,glob,unicodedata,difflib,json,os
sys.path.insert(0,'/tmp/qc/hw'); from dd import J
W='/tmp/wt-push2/'
D={'mt':('Quad6','Matth'),'mc':('Quad6t','Marc'),'lc':('Quad6w','Luc'),'jo':('Quad6f','Jo')}
def N(w,acc=False):
    w=w.lower().replace('ǽ','aé' if acc else 'ae').replace('æ','ae').replace('œ','oe').replace('j','i').replace('v','u')
    if acc: w=unicodedata.normalize('NFC',w); return ''.join(c for c in w if c.isalpha())
    return ''.join(c for c in unicodedata.normalize('NFD',w) if c.isalpha() and ord(c)<128)
def gab(i):
    b=open(W+'gabc/%s.gabc'%i,encoding='utf-8').read().split('%%',1)[1]
    b=re.sub(r"<sp>'(ae|oe)</sp>",lambda m:{'ae':'ǽ','oe':'œ́'}[m[1]],b); b=re.sub(r'<sp>(ae|oe)</sp>',lambda m:{'ae':'æ','oe':'œ'}[m[1]],b)
    b=re.sub(r'<sc>([^<]*)</sc>',lambda m:' ⟦%s⟧ '%m[1].strip('.').upper(),b); b=b.replace('✠',' ⟦X⟧ ')
    b=re.sub(r'\([^)]*\)','',b); b=re.sub(r'<[^>]*>','',b); return b
def find(k):
    out=[]
    def w(B):
        for b in B:
            if b.get('pp'): out.append(b)
            elif b['t']=='R' and 'pausatur' in b.get('la',''): out.append(b)
            if b.get('blocks'): w(b['blocks'])
    for s in J['1939'][k]: w(s['blocks'])
    return out
def text(t):
    t=re.sub(r'\{C\}',' ⟦C⟧ ',t); t=re.sub(r'\{S\}',' ⟦S⟧ ',t); t=re.sub(r'\{✠\}|✠',' ⟦X⟧ ',t); t=t.replace('{*}','')
    return re.sub(r'[{}^]','',t)
def seq(t): return [(x if x.startswith('⟦') else N(x,1),x) for x in t.split() if x.startswith('⟦') or N(x)]
if __name__=='__main__':
    for c,(k,bk) in D.items():
        B=find(k); print('#####',c,len(B),'blocks'); i=0; allT=[]
        gs=[b for b in B if b['t']=='G']; ts=[b for b in B if b['t']=='T']; print(len(gs),'chants',len(ts),'texts'); 
        last=None
        G=' '.join(gab(b['id']) for b in gs); T=' '.join(text(b['la']) for b in ts)
        a,b=seq(G),seq(T)
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[x[0] for x in a],[x[0] for x in b],autojunk=False).get_opcodes():
            if op!='equal': print('  notes|text',' '.join(x[1] for x in a[max(0,i1-3):i1]),'[',' '.join(x[1] for x in a[i1:i2]),'|',' '.join(x[1] for x in b[j1:j2]),']')
        json.dump(b,open('/tmp/qc/hw/%s_text.json'%c,'w'))
