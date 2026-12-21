# rubric lines of pages A-B of the 1924 machine text
import sys,json,re,importlib.util
sys.path.insert(0,'/tmp/qc/t')
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
RX=re.compile(r'¶|dicatur|dicantur|dicitur (?!enim)|dicuntur|dicendum erit|fiat|fiant|\bfit\b|Memori|\bpag\.|\bp\. \d|ut supra|ut infra|ut in |notat|omittatur|omittitur|non repetatur|repetatur|sumuntur|legatur|legantur|terminantur|Psalmi|Invitatorium|^Ad |^AD |^IN |Vesperis|Laudibus|Commun|Octava|Feria ')
def pr(a,b,w=520):
    for n in range(a,b+1):
        p='/home/claude/b1924/breviarium_1924/p%04d.json'%n
        try: L=lj(p)
        except FileNotFoundError: print('== no page',n); continue
        print('==',n)
        for x in L:
            t=re.sub(r'-\n','',x.get('text') or '').replace('\n',' ')
            if x.get('category')=='Page-header': continue
            if x.get('category')=='Section-header': print('  #',t[:90]); continue
            if RX.search(t):
                print('  ',t if len(t)<=w else t[:w-160]+' … '+t[-150:])
if __name__=='__main__': pr(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 520)
