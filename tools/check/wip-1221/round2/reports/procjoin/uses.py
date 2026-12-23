"""where the melodies that changed stand elsewhere on the site: the notes of the live file (letters only, no strokes, no flats) looked for in every score of the repository"""
import subprocess,re,os,json,glob
W='/tmp/wt-p'; os.chdir(W)
ch=[l.split('\t')[1] for l in subprocess.check_output(['git','diff','--name-status','--diff-filter=M','origin/main','--','tools/proc/gabc','gabc'],text=True).splitlines()]
def notes(b): return re.sub(r'[^a-m]','',''.join(re.findall(r'\(([^)]*)\)',re.sub(r'\([cf]b?[1-4]\)','',b))).lower().replace('','')) if b else ''
def nt(b):
    g=re.findall(r'\(([^()]*)\)',b); g=[x for x in g if not re.fullmatch(r'[cf]b?[1-4]|::|:|,|;\d?',x.strip())]
    return re.sub(r'[^a-m]','',re.sub(r'[a-m][xy#]','',''.join(g).lower()))
old={f:nt(subprocess.check_output(['git','show','origin/main:'+f],text=True).split('%%',1)[1]) for f in ch}
hit={f:[] for f in ch}
def look(name,g):
    n=nt(g)
    for f,o in old.items():
        if len(o)>=24 and o[2:32] in n and name!=f: hit[f].append(name)
files=subprocess.check_output(['git','ls-files'],text=True).splitlines()
for f in files:
    if f.endswith('.gabc') and f not in ch: look(f,open(f,encoding='utf8').read().split('%%',1)[-1])
def walk(x,p):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,p+'/'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,p+'/%d'%i)
    elif isinstance(x,str) and x.count('(')>8 and re.search(r'\([cf]b?[1-4]\)',x[:80]): look(p,x)
for f in files:
    if f.endswith('.json') and re.match(r'data/',f) and not re.match(r'data/office(1909)?/20|data/status|data/hashes',f) and os.path.getsize(f)<3e7:
        try: walk(json.load(open(f,encoding='utf8')),f)
        except Exception as e: print('skip',f,str(e)[:60])
for f in files:
    if f.endswith('.js') and f.startswith('data/'):
        s=open(f,encoding='utf8').read()
        for m in re.finditer(r'"([^"]{0,60}?)":"((?:[^"\\]|\\.)*\([cf]b?[1-4]\)(?:[^"\\]|\\.)*)"',s): look(f+' '+m.group(1),m.group(2))
for f in ch: print(f,'|',hit[f] or '-')
