import re,sys
def comp(f,tl=70):
    out=[]
    for l in open(f,encoding='utf-8').read().split('\n'):
        l=l.rstrip()
        if not l: continue
        h=l.startswith('# '); l=l[2:] if h else l
        m=re.match(r'\[([a-z]*)\|([^\]]*)\] (.*)',l)
        if not m:
            if '♪' in l:
                q=l.split('♪')[1].strip().split(' ')[0]; out.append('♪'+q if q!='chant' else '')
            continue
        lg,c,t=m.groups()
        k='R' if 'hw-r' in c or 'rubric' in c or 'said-rub' in c or 'o-rub' in c else ('L' if 'hw-l' in c or 'hw-h' in c or 'hw-i' in c else 'T')
        if h: out.append('## '+t)
        elif k=='R': out.append('R '+t)
        else: out.append(k+('l ' if lg=='la' else 'e ')+(t if len(t)<=tl+15 else t[:tl]+' … '+t[-22:]))
    # chants on one line
    r=[]
    for x in out:
        if x=='' : continue
        if x.startswith('♪') and r and r[-1].startswith('♪'): r[-1]+=' '+x[1:]
        else: r.append(x)
    return '\n'.join(r)
if __name__=='__main__':
    for k in sys.argv[1:]: print('=================',k); print(comp('/tmp/qc/hw/%s.txt'%k))
