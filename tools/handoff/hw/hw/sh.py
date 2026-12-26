import re,json,collections,sys
s=open('/tmp/wt-push2/data/passion_en.js',encoding='utf-8').read(); D=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]
T={('c','c3'):'h',('x','c3'):'e',('s','c2'):'i',('x','c2'):'g',('c','c4'):'h'}
def members(k):
    clef='c3'; voice='c'; cur=[]
    for b in D[k]['blocks']:
        if b['t']=='R': continue
        t=open('/tmp/wt-push2/gabc/%s.gabc'%b['id'],encoding='utf-8').read().split('%%\n')[1]
        first=True
        for m in re.finditer(r'(<sc>(.)\.</sc>|✠)|([^()✠<]*)\(([^)]*)\)',t):
            if m[1]: voice=m[2] or 'x'; first=True
            else:
                n=m[4]
                if re.fullmatch(r'c\d|cb\d',n): clef=n; continue
                if re.fullmatch(r'[,;:]+\d?',n):
                    yield b['id'][13:],voice,clef,n,cur,first; cur=[]; first=False; continue
                cur.append((m[3],re.sub(r'[xy]','',re.sub(r'[a-m][xy]','',n))))
        if cur: yield b['id'][13:],voice,clef,'END',cur,first; cur=[]
def tail(v,cl,cur):
    ten=T.get((v,cl)); seq=[n for _,n in cur]
    i=len(seq); 
    while i>0 and seq[i-1]==ten: i-=1
    j=i
    # back to the last reciting run of 2 or the start
    while j>0 and not (seq[j-1]==ten and (j<2 or seq[j-2]==ten)): j-=1
    return j
if __name__=='__main__':
    for k in sys.argv[2:]:
        C=collections.defaultdict(list)
        for id,v,cl,bar,cur,f in members(k):
            if v!=sys.argv[1]: continue
            j=tail(v,cl,cur); C[(cl,bar,' '.join(n for _,n in cur[j:]))].append(''.join(a for a,_ in cur[max(0,j-3):]).strip())
        print('==',k)
        for (cl,bar,sh),L in sorted(C.items(),key=lambda x:(x[0][0],x[0][1],-len(x[1]))): print(cl,'%-3s'%bar,len(L),'%-30s'%sh,' / '.join(x[-34:] for x in L[:4]))
