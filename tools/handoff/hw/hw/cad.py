"""the endings and beginnings in Fr Smith's Mark that he uses nowhere else (Luke, John): to be looked at one by one"""
import re,json,collections
s=open('/tmp/wt-push2/data/passion_en.js',encoding='utf-8').read(); D=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]
def members(k):
    clef='c3'; voice='c'
    for b in D[k]['blocks']:
        if b['t']=='R': continue
        t=open('/tmp/wt-push2/gabc/%s.gabc'%b['id'],encoding='utf-8').read().split('%%\n')[1]
        cur=[]
        for m in re.finditer(r'(<sc>(.)\.</sc>|✠)|([^()✠<]*)\(([^)]*)\)',t):
            if m[1]: voice=m[2] or 'x'; 
            else:
                n=m[4]
                if re.fullmatch(r'c\d|cb\d',n): clef=n; continue
                if re.fullmatch(r'[,;:]+\d?',n):
                    yield b['id'][13:],voice,clef,n,cur; cur=[]; continue
                cur.append((m[3].strip(),re.sub(r'[xy]','',re.sub(r'[a-m][xy]','',n))))
        if cur: yield b['id'][13:],voice,clef,'END',cur
T={'c':'h','x':'e','s':'k'}
def shape(v,cl,cur):
    ten={'c3':T[v],'c2':{'s':'i','c':'f','x':'g'}[v],'c4':'h'}[cl]
    seq=[n for _,n in cur]
    # from the last run of the reciting note
    i=len(seq)
    j=len(seq)-1
    while j>=0 and seq[j]==ten: j-=1
    tail=seq[max(0,j-4):]
    while tail and tail[0]==ten: tail=tail[1:]
    return ' '.join(tail)
C=collections.defaultdict(list)
for k in ('lc','jo','mt','mc'):
    for id,v,cl,bar,cur in members(k):
        C[(v,cl,shape(v,cl,cur))].append((k,id,bar,' '.join('%s[%s]'%x for x in cur[-7:])))
if __name__=='__main__':
    n=0
    for key,L in sorted(C.items()):
        if any(x[0]=='mc' for x in L) and len({x[1] for x in L})<=1 and not any(x[0] in('lc','jo','mt') for x in L):
            for x in L: n+=1; print(key,x[1],x[2],'|',x[3])
    print(n)
