import pickle,sys,re,collections,unicodedata
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def strip(l):
    l=re.sub(r'^⟦\w*⟧','',l); l=re.sub(r'<[^>]+>|\u2060|⟨\w+⟩','',l); return l.strip()
def nm(w): return ''.join(c for c in unicodedata.normalize('NFD',w) if unicodedata.category(c)!='Mn').replace('æ','ae').replace('œ','oe').lower()
W=set('autem enim quoniam quia ergo ejus eius eorum nobis vobis tuum tuam tuae tui tibi mihi omnes omnis populus domine dominus deus sunt erat erit esse fuit dixit dicit quod quae qui quem quos ipse ipsa ipsum nunc semper saeculorum sæculorum amen alleluia alleluja per pro super sub inter contra ante post apud propter secundum cum sine nec neque vel aut tamen igitur itaque sed atque ac ubi ibi hic haec hoc huic hujus istud sancti sancto sanctus sancta spiritus filio filius patris patri pater mater virgo virginis christi christus jesu jesum jesus ecce ora orate nostri nostra nostrum nostris vestri vestra eum eam eos eas illa illud illi illis'.split())
for rite in ('1954','1909'):
    sh=load(rite)[2]
    cnt=collections.Counter(); ex={}
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        for i,l in enumerate(en):
            if re.match(r'^(⟦\w*⟧)?<n>',l): continue
            s=strip(l)
            if 'English in prep' in s: continue
            ws=[nm(w) for w in re.findall(r"[^\W\d_]+",s)]
            bad=[w for w in ws if w in W and w not in ('per','sub','inter','post','ante','cum','ecce','pro','ac','hic','sed','sine','amen','ora','ergo','ipse','ubi','ibi','vel','aut','nec','erit','esse','sunt','secundum','ecce','nunc','qui','quod','quem','mater','pater','virgo','spiritus','nostra','eam','eum','hoc','illa','vestra','omnis')]
            if bad and i<len(la) and strip(la[i])!=s:
                cnt[tuple(sorted(set(bad)))]+=1
                ex.setdefault(tuple(sorted(set(bad))),(k,v['at'][0][:2],i,s[:120]))
    print(rite,sum(cnt.values()))
    for b,n in cnt.most_common(60): print(n,b,ex[b])
