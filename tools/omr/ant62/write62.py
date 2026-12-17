"""write62.py: the good pieces of prod.json -> data/chant/op/J<tome>-<page>-<row>.gabc and data/chant/office.json"""
import json,re,sys,os; sys.path.insert(0,'/tmp/omr36')
from prod62 import KJ
W='/tmp/wt-push2/'; R=json.load(open('/tmp/r3/prod.json')); p=W+'data/chant/office.json'; raw=open(p).read(); m=json.loads(raw); t=m.get('map',m); n=st=0; seen={}; new=[]
def cue(g):
    """the repetition after the verse, by its first word, as the book prints it"""
    i=g.find('*('); j=g.find(')',i)+1; a=g[j:].lstrip(); w=re.match(r'((?:[^()\s]+(?:\([^()]*\))+)+)',a)
    if not w: return ''
    x=re.sub(r'\((?:::|:|;|,)\)','',w[1]); x=re.sub(r'[.,:;!?]+(?=\([^()]*\)$)','',x); k=x.rfind('('); return ' *(::) '+x[:k]+'.'+x[k:]+' (::)'
for k,r in R.items():
    if not r['good'] or (k in t and r['kind']!='re' and not str(t[k][0]).startswith('J')): continue
    b=r['best']; g=b['g']; g=re.sub(r'\s*\((?:::|:|;)\)\s*$','',g).strip()+' (::)'
    if r['kind']=='re' and r['part']=='all' and '*(' in g and '<sp>V/' in g: g=g[:-5]+cue(g)
    if not re.match(r'^\([cf]b?\d\) ',g) or re.search(r'\([^)]*[n-wz?][^)]*\)',re.sub(r'\([cf]b?\d\)|<[^>]*>','',g)): print('BAD',k[:40],g[:80]); continue
    i='J%d-%d-%d'%tuple(b['at'])
    if i in seen and seen[i]!=g: i+='abcdefgh'[sum(x.startswith(i) for x in seen)]
    seen[i]=g; open(W+'data/chant/op/%s.gabc'%i,'w').write(g+'\n'); new.append(i)
    if r['kind'] in('re','rb'):
        v=r['txt'].split('℣'); vk=KJ(v[1]) if len(v)>1 else ''
        e=[i,b['mode'],0,1,'',0,0,vk if r['part']=='all' else '']
        if r['part']=='all' and vk: t[k+'_'+vk[:24]]=e
        t[k]=e if str(t.get(k,['J'])[0]).startswith('J') else t[k]
    else: t[k]=[i,b['mode'],0]
    n+=1; st+=r['kind']=='re' and '*()' in g
s=json.dumps(m,ensure_ascii=False,separators=(',',':')); open(p,'w').write(s+('\n' if raw.endswith('\n') else '')); json.dump(sorted(set(new)),open('/tmp/r3/newids.json','w')); print(st,'with the star at no bar;',n,'pieces',len(set(new)),'files')
