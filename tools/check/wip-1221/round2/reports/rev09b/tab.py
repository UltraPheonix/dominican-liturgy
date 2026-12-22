import csv,sys,difflib,re
R=list(csv.DictReader(open('/tmp/qc/out/r09a/D2p1/table.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE))
def wd(o,n,ctx=2):
    a,b=o.split(),n.split(); m=difflib.SequenceMatcher(None,a,b,autojunk=False); out=[]
    for op,i1,i2,j1,j2 in m.get_opcodes():
        if op!='equal': out.append('%s [%s > %s]'%(' '.join(a[max(0,i1-ctx):i1]),' '.join(a[i1:i2])[:260],' '.join(b[j1:j2])[:260]))
    return ' // '.join(out)
if __name__=='__main__':
    k=sys.argv[1]; w=int(sys.argv[2])
    for i,r in enumerate(R):
        if r['kind'].startswith(k): print(i,r['days'],r['page'][:28] if 'page of' not in r['page'] else '',r['date: Hours'][:24],'|',wd(r['old'],r['new'])[:w])
