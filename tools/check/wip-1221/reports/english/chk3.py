import pickle,sys,re,collections,json
sys.path.insert(0,'/tmp/qc/out/english')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def strip(l):
    l=re.sub(r'^⟦\w*⟧','',l); l=re.sub(r'<[^>]+>|\u2060|⟨\w+⟩','',l); return l.strip()
LAW=set('et est qui quae quod ad in non cum sed ut autem enim super per tuum tua tuo eum eos eis ejus suum sunt sit nos vos mihi tibi nobis vobis omnis omnes ipse ipsum dixit dicit quia quoniam ergo nec neque ab ex de pro sicut erat principio nunc semper saecula sæcula amen deus dominus domine dómine deo domino jesus jesu christi christus filium fílium patri patris spiritui spíritui sancto'.split())
ENW=set('the and of to with thee thy thou shall unto is are was were his her that this for from which who whom they their them be by not but have has had will shall our your you he she it we i my me lord god'.split())
def words(s): return re.findall(r"[A-Za-zÀ-ž']+",s.lower())
def norm(w): 
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD',w) if unicodedata.category(c)!='Mn').replace('æ','ae').replace('œ','oe')
LAW={norm(w) for w in LAW}
ACC=re.compile('[áéíóúýǽÁÉÍÓÚǼ]')
res=[]
for rite in ('1954','1909'):
    base,common,sh=load(rite)
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        n=min(len(la),len(en))
        for i in range(len(en)):
            e=strip(en[i]); 
            if not e or e.startswith('English in prep'): continue
            ws=words(e)
            if not ws: continue
            acc=len(ACC.findall(e))
            lat=sum(1 for w in ws if norm(w) in LAW and norm(w) not in ('in','a','i','de','me','no','ex','ad','per','sit','nos','sed','ut','amen','pro','est','non','nunc','sunt','super','semper'))
            ratio=lat/len(ws)
            if acc>0 or ratio>0.3 and len(ws)>3:
                res.append((rite,k,'EN-has-Latin',i,round(ratio,2),acc,e[:110]))
        for i in range(len(la)):
            l=strip(la[i]); ws=words(l)
            if len(ws)<4: continue
            en_=sum(1 for w in ws if w in ENW and w not in ('i','he','she','is','are','was','for','will','not','we','by','me','my','our','no','had','ut','it','sit'))
            if en_/len(ws)>0.2: res.append((rite,k,'LA-has-English',i,round(en_/len(ws),2),0,l[:110]))
pickle.dump(res,open('c3.pkl','wb'))
print(collections.Counter((r[0],r[2]) for r in res))
