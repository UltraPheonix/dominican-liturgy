"""cmp.py: the site's scores from Fr Thompson's book against the new reading of it: notes, bars, syllables"""
import json,re,sys,os,glob,collections,unicodedata
O=json.load(open('/tmp/wt-push2/data/chant/office.json')); use=sorted({str(v[0]).split('~')[0].split('!')[0] for v in O.values() if str(v[0]).startswith('Ta')})
W='/tmp/wt-push2/data/chant/op/'
PP={b:json.load(open('/tmp/qc/w50/dec/dp_%s.json'%b)) for b in ('a1','a2a','a2b','a3','a4')}
nz=lambda t:re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('j','i').replace('y','i')) if not unicodedata.combining(c)))
def toks(s):
    s=re.sub(r"<sp>.?(ae|æ).?</sp>",'æ',s.split('%%')[-1]); s=re.sub(r"<sp>.?(oe|œ).?</sp>",'œ',s); s=re.sub(r'<[^>]*>[^<]*</[^>]*>|\*','',s); o=[]
    for t,g in re.findall(r'([^()]*)\(([^)]*)\)',s):
        g=g.strip()
        if re.match(r'^[cf]b?\d$',g): continue
        if re.match(r'^[:;,`]+\d?$',g): o.append(('|','',g)); continue
        n=re.sub(r'[/ ]','',g)
        if not n: continue
        x=nz(t)
        if not x and o and o[-1][0]!='|' : o[-1]=(o[-1][0],o[-1][1]+n,''); continue
        if not x and len(o)>1 and o[-1][0]=='|' and o[-2][0]!='|': o.append(('~',n,'')); continue
        o.append((x,n,''))
    return o
canon=lambda n: re.sub(r'[vwr\']','',re.sub(r'[a-m][xy]','',n)).lower()
def get(i):
    b,n=re.match(r'Ta(\w+?)-(\d+)',i).groups(); return PP['a'+b][int(n)]
if __name__=='__main__':
    import difflib
    C=collections.Counter(); out={}
    for i in use:
        s=open(W+i+'.gabc',encoding='utf-8').read(); a=toks(s); b=toks(get(i)['gabc'])
        la=''.join(x[0] for x in a if x[0] not in'|~'); b=[x for x in b]; 
        # the new reading runs on into the psalm: cut where the words end
        k=0;acc=''
        for k,x in enumerate(b):
            if x[0] not in '|~': acc+=x[0]
            if len(acc)>=len(la): break
        b=b[:k+1]; 
        if a and a[-1][0]=='|': a=a[:-1]
        A=[(x[0],canon(x[1])) if x[0]!='|' else ('|',) for x in a]; B=[(x[0],canon(x[1])) if x[0]!='|' else ('|',) for x in b]
        if A==B: C['same']+=1; continue
        na=''.join(x[1] for x in A if len(x)>1); nb=''.join(x[1] for x in B if len(x)>1); bars=sum(1 for x in A if x==('|',)),sum(1 for x in B if x==('|',))
        k='notes' if na!=nb else 'syllables' if [x for x in A if len(x)>1]!=[x for x in B if len(x)>1] else 'bars'; C[k]+=1; out[i]=(k,bars,A,B,get(i)['few'],get(i)['cost'][:3])
    print(C)
    json.dump(out,open('/tmp/qc/w50/dec/diff.json','w'),ensure_ascii=False)
    for i,(k,bars,A,B,few,co) in out.items():
        q=difflib.SequenceMatcher(None,A,B,autojunk=False); d=[]
        for op,x1,x2,y1,y2 in q.get_opcodes():
            if op!='equal': d.append(' '.join('|' if len(z)==1 else z[0]+':'+z[1] for z in A[x1:x2])+' => '+' '.join('|' if len(z)==1 else z[0]+':'+z[1] for z in B[y1:y2]))
        print(i,k,bars,'few' if few else '','; '.join(d)[:330])
