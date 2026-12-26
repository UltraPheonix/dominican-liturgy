import re,json,collections,sys
sys.path.insert(0,'/tmp/qc/hw')
import sh
W='/tmp/wt-push2/'
E={}
for f in ('data/en_stress_ps.js','data/en_stress_of.js','data/en_stress.js'):
    s=open(W+f,encoding='utf-8').read()
    for m in re.finditer(r'\{[^{}]*\}',s):
        try: E.update(json.loads(m[0]))
        except Exception as e: pass
UN=re.search(r'var UNSTR = /\^\((.*?)\)\$/',open(W+'js/entone.js',encoding='utf-8').read())[1].split('|')
key=lambda w:re.sub(r"^'+|'+$",'',re.sub(r"[^a-z']",'',w.lower().replace('’',"'")))
def words(cur):
    """[(word, [syllables index])]"""
    out=[]; w=[]; 
    for i,(t,n) in enumerate(cur):
        if t.startswith(' ') and w: out.append(w); w=[]
        w.append(i)
        if t.endswith(' '): out.append(w); w=[]
    if w: out.append(w)
    return out
if __name__=='__main__':
    print(len(E),len(UN),UN)
    miss=collections.Counter(); seen={}
    for k in ('mt','mc','lc','jo'):
        for id,v,cl,bar,cur,f in sh.members(k):
            for w in words(cur):
                sy=[cur[i][0].strip() for i in w]; t=''.join(sy); q=key(t); 
                if len(w)==1: continue
                for part in [q]:
                    e=E.get(part) or E.get(re.sub("'s$|s'$","",part)); n=len(e.split('|')[0].split('-')) if isinstance(e,str) else 1 if e==1 else 0
                    if n!=len(w): miss[('-'.join(key(x) for x in sy),e)]+=1
    print(len(miss)); print(' '.join('%s[%s]'%k for k in sorted(miss,key=str)))
