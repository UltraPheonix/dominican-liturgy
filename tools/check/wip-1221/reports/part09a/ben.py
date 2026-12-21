import sys;sys.path.insert(0,'/tmp/qc/out/part09a')
from ft import *
B=['Benedictióne perpétua','Unigénitus Dei','Spíritus Sancti grátia','Deus Pater omnípotens','Ad gáudia','Ignem sui','Ille nos benedícat','Divínum auxílium','Ad societátem']
G='Evangélica'
def code(b):
    for i,x in enumerate(B):
        if na(b).startswith(na(x)[:12]): return str(i+1)
    return 'G' if na(b).startswith('evangelica') else '['+b[:22]+']'
T=collections.OrderedDict()
for d in days():
    D=load(d);F=[(k,v) for k,v in feats(D,'Matutinum') if re.match(r'Lectio [ivxj]+$',k)]
    if not F: print(d,'no lessons',title(D)[:50]);continue
    bs=[v.split(' | ')[0] for k,v in F]
    cs=''.join(code(b) for b in bs)
    hom=any(re.search('Evang[eé]lii sec',v) for k,v in F)
    w=wd(d)
    if len(F)==9:
        T.setdefault('9:'+cs,[]).append(d)
    else:
        exp={0:'123',3:'123',1:'456',4:'456',2:'789',5:'789',6:'123'}[w]
        if hom: exp='G89'
        T.setdefault('%d:%s wd%d exp%s %s'%(len(F),cs,w,exp,'ok' if cs==exp else 'DIFF'),[]).append(d)
for k,v in T.items(): print(k,len(v),' '.join(v) if len(v)<14 else v[0]+'…')
