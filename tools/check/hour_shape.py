"""The shape of every Hour: python3 tools/check/hour_shape.py office|office1909 6 [alone|choir]
Each part of each Hour is written as a short sign (A antiphon, A* with its star, P psalm, s or t its verses, G S Gloria, V R versicle and response, R* responsory, B short responsory,
N blessing, c citation, y strophes, a Amen, O Oremus, K Kyrie) and the forms that stand on few days (here 6 or fewer) are listed: each is to be explained or mended.  "alone" / "choir":
the same on what is really shown to one alone or in choir (js/office.js roleOk), without Full rubrics.  It ends with the psalm verses that a rubric's mark hides (there must be none).
Found with it on 25 Dec 2026: psalms hidden on 31 Oct 2027 (1954) and in the Litany after Compline (1909), a verse run into its response, three doubled ends of responsories."""
import json,re,glob,collections,sys,os
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
MODE=''
def tok(l):
    if MODE:
        m=re.match(r'⟦(\w*)⟧',l)
        if m and any(c in {'alone':'cfs','choir':'afs'}[MODE] for c in m.group(1)): return ''
    l=re.sub(r'⟨\w*⟩|⟦\w*⟧|\u2060','',l).strip()
    if not l or l.startswith('<n>'): return ''
    m=re.match(r'<h>(.*?)</h>',l)
    if m: return '#'
    m=re.match(r'<r>([^<]*)</r> ?(.*)',l)
    if m:
        k,r=m.groups()
        if k.startswith('Ant'): return 'A' + ('*' if ' * ' in r else '')
        if k.startswith(('Psalmus','Canticum')): return 'P'
        if k.startswith('℣'): return 'V'
        if k.startswith('℟.br'): return 'B'
        if k.startswith('℟'): return 'R'+('*' if ' * ' in r else '')
        if k.startswith('Benedictio'): return 'N'
        return 'c'          # a citation
    if l.startswith('§'): return 's'
    if l.startswith('Glória Patri'): return 'G'
    if l.startswith('Sicut erat'): return 'S'
    if l.startswith('Orémus'): return 'O'
    if l=='Amen.': return 'a'
    if l.startswith('Kyrie'): return 'K'
    if '<br>' in l: return 'y'
    return 't'
def run(base):
    W=ROOT+'/data/%s/'%base; C=json.load(open(W+'common.json')); C=C.get('b',C); S=collections.defaultdict(lambda:collections.defaultdict(list)); H=collections.defaultdict(lambda:collections.defaultdict(list))
    for f in sorted(glob.glob(W+'20??/*.json')):
        d=f[-15:-5]; D=json.load(open(f)); g=lambda i:D['b'].get(i) or C.get(i) or ''
        for h,R in D['h'].items():
            hd='(start)'; cur=''; seq=[]
            for r in R:
                for l in g(r[0]).split('\n'):
                    t=tok(l)
                    if t=='#':
                        S[(h,hd)][cur].append(d); seq.append(hd); hd=re.sub(r'<[^>]*>|⟦\w*⟧|⟨\w*⟩','',l).strip(); hd=re.sub(r'^Memoria.*','Memoria',hd); hd=re.sub(r'(Lectio|Responsorium) [ivxj]+$',r'\1 n',hd); cur=''
                    elif t: cur+=t if not(t in 'yt' and cur.endswith(t)) else ''
            S[(h,hd)][cur].append(d); seq.append(hd); H[h][' / '.join(seq)].append(d)
    return S,H
if __name__=='__main__':
    base=sys.argv[1]; MODE=sys.argv[3] if len(sys.argv)>3 else ''; S,H=run(base); lim=int(sys.argv[2])
    for (h,hd),v in S.items():
        tot=sum(len(x) for x in v.values())
        for s,ds in sorted(v.items(),key=lambda x:len(x[1])):
            fut=[d for d in ds if d>='2026/12-25']
            if len(ds)<=lim and tot>4*len(ds) and fut: print(h[:5],hd[:34],'|',s,'|',len(ds),'of',tot,fut[:5])
    W=ROOT+'/data/%s/'%base; C=json.load(open(W+'common.json')); C=C.get('b',C); n=0
    for f in glob.glob(W+'20??/*.json'):
        for t in json.load(open(f))['b'].values(): n+=len(re.findall(r'(?m)^⟦c?f⟧<n>\d+:\d+',t))
    n+=sum(len(re.findall(r'(?m)^⟦c?f⟧<n>\d+:\d+',t)) for t in C.values() if isinstance(t,str)); print('psalm verses hidden as rubrics:',n)
