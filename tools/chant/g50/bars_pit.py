"""pit.py OLD_DIR: every changed chant: the notes with their flats as sung, before and after (only the strokes may differ)"""
import re,sys,subprocess,glob,os
def sung(b):
    """[(letter, flat?)]: a flat holds to a stroke or a new word (gabc)"""
    out=[]; fl={}; i=0
    for m in re.finditer(r'([^()]*)\(([^()]*)\)',b):
        if re.search(r'\s',m[1]) and out: 
            if re.search(r'[A-Za-zÀ-ÿ]',m[1]): fl={}
        t=re.sub(r'\[[^\]]*\]','',m[2])
        for q in re.finditer(r'z0::[cf]b?[1-4]|[cf]b?[1-4]|::|:|;\d?|,\d?|`|([a-m])([xy#])|([a-mA-M])',t):
            if q[1]: fl[q[1]]=q[2]
            elif q[3]: out.append((q[3].lower(),fl.get(q[3].lower(),'')=='x'))
            else: fl={}
    return out
old=sys.argv[1]; bad=0; n=0
for f in subprocess.run(['git','diff','--name-only','--','gabc'],cwd='/tmp/wt-push2',capture_output=True,text=True).stdout.split():
    a=open(old+'/'+os.path.basename(f),encoding='utf-8').read().partition('%%')[2]; b=open('/tmp/wt-push2/'+f,encoding='utf-8').read().partition('%%')[2]; A,B=sung(a),sung(b); n+=1
    if A!=B:
        k=next((i for i,(x,y) in enumerate(zip(A,B)) if x!=y),min(len(A),len(B))); bad+=1; print(f,len(A),len(B),k,A[k:k+3],B[k:k+3])
print(n,'files',bad,'with other notes')
