import json,re,difflib,sys
sys.path.insert(0,'/tmp/qc/w50'); W='/tmp/wt-push2/data/chant/op/'
D=json.load(open('/tmp/qc/w50/dec/diff.json')); SKIP={'Ta3-374','Ta2b-930','Ta4-109','Ta3-211','Ta3-399'}
def spans(b):
    """ends of the tokens of cmp.toks in the text"""
    o=[]
    for m in re.finditer(r'(?:<[^>]*>[^<]*</[^>]*>|\*|[^()<*])*\(([^)]*)\)',b): 
        g=m[1].strip()
        if re.match(r'^[cf]b?\d$',g): continue
        t=re.sub(r"<sp>.?(ae|æ).?</sp>",'æ',m[0].split('(')[0]); t=re.sub(r'<[^>]*>[^<]*</[^>]*>|\*','',t)
        if re.match(r'^[:;,`]+\d?$',g): o.append(('|',m.end())); continue
        if not re.sub(r'[/ ]','',g): continue
        x=re.sub('[^A-Za-zÀ-ÿæœǽ]','',t)
        if not x and o and o[-1][0]!='|': o[-1]=(o[-1][0],m.end()); continue
        o.append((x or '~',m.end()))
    return o
for i,(k,bars,A,B,few,co) in D.items():
    if i in SKIP: continue
    key=(lambda x: tuple(x)) if k=='bars' else (lambda x: tuple(x) if x[0]=='|' else (x[0] and x[1]))
    q=difflib.SequenceMatcher(None,[key(x) for x in A],[key(x) for x in B],autojunk=False)
    ins=[x1 for op,x1,x2,y1,y2 in q.get_opcodes() if op=='insert' and all(z[0]=='|' for z in B[y1:y2])]
    if not ins: continue
    f=W+i+'.gabc'; s=open(f,encoding='utf-8').read(); h=s.find('%%')+2 if '%%' in s else 0; b=s[h:]; S=spans(b)
    if len([x for x in S])<len(A): print(i,'spans',len(S),len(A)); continue
    for x1 in reversed(ins):
        if x1==0 or x1>=len(A) or A[x1-1][0]=='|' or A[x1][0]=='|': print(i,'skip at',x1,A[max(0,x1-2):x1+2]); continue
        e=S[x1-1][1]; b=b[:e]+' (;)'+(' ' if b[e]!=' ' else '')+b[e:]
        print(i,k,'|',b[max(0,e-40):e+30].replace('\n',' '))
    if '-w' in sys.argv: open(f,'w',encoding='utf-8').write(s[:h]+b)
