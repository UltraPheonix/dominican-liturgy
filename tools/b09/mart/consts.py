import re,os,json
SRC='/tmp/mf/final'
pages=[f[:-4] for f in sorted(os.listdir(SRC)) if 'mart-0147L'<=f<'mart-0172L']
L=[]
for p in pages:
    for l in open(f'{SRC}/{p}.txt',encoding='utf-8').read().split('\n'):
        s=re.sub(r'^#+\s*','',l.strip()).strip('*').strip()
        if not s or re.fullmatch(r'[\d\s]+',s) or re.fullmatch(r'(\d+\s+)?Dist\.\s*[I1]+\.?.{0,70}?(\s+\d+)?',s) and len(s)<80 and not s.endswith(':'): continue
        L.append((s,p))
ORDN=['primum','secundum','tertium','quartum','quintum','sextum','septimum','octavum','nonum','decimum','undecimum','duodecimum','tertium decimum','decimum quartum','quintumdecimum','sextum decimum','decimumseptimum','decimumoctavum','decimumnonum','vigesimum']
def ordn(w):
    w=w.replace(' ','').lower()
    for i,o in enumerate(ORDN):
        if w==o.replace(' ',''): return i+1
    return {'quartumdecimum':14,'sextumdecimum':16,'decimumquartum':14,'decimumquintum':15,'decimumsextum':16,'tertiumdecimum':13,'decimumtertium':13}.get(w)
units=[]; cur={'dist':0,'ch':0,'title':'Prologus','paras':[],'pages':[]}; dist=0; started=False
for s,p in L:
    if s.startswith('INCIPIT PROLOGUS'): started=True; continue
    if not started: continue
    if re.match(r'(FRATRUM SACRI|IN LIBRUM CONSTITUTIONUM)',s): continue
    if s in ('DISTINCTIO PRIMA.','INCIPIT SECUNDA DISTINCTIO.'): dist=1 if 'PRIMA' in s else 2; continue
    m=re.match(r'^(.{3,90}?)\s*[:;]\s*([a-z ]+?)\s*Capitulum\.$',s)
    if m and ordn(m.group(2)):
        units.append(cur); cur={'dist':dist,'ch':ordn(m.group(2)),'title':m.group(1).strip(),'heading':s,'paras':[],'pages':[p]}; continue
    m2=re.match(r'^([a-z ]+?)\s*Capitulum\.$',s)
    if m2 and ordn(m2.group(1)) and cur['paras']:
        t=cur['paras'].pop(); units.append(cur); cur={'dist':dist,'ch':ordn(m2.group(1)),'title':t.rstrip(' :;'),'heading':t+' '+s,'paras':[],'pages':[p]}; continue
    if s.startswith('Orémus. ACTIONES'): break
    cur['paras'].append(s)
    if p not in cur['pages']: cur['pages'].append(p)
units.append(cur)
for u in units:
    txt=''
    for s in u['paras']:
        txt = txt[:-1]+s if txt.endswith('-') else (txt+'\n'+s if txt else s)
    u['text']=txt; del u['paras']
json.dump(units,open('/home/claude/martb/constitutions.json','w'),ensure_ascii=False,indent=1)
for u in units: print(u['dist'],u['ch'],u['title'][:50],len(u['text']),u['pages'][0][5:])
