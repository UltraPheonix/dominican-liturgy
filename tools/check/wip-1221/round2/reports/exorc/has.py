import sys,re,glob
sys.argv0=0
exec(open('/tmp/qc/out/exorc/ngram.py',encoding='utf-8').read().split("books={}")[0])
def has(q):
    k=' '+' '.join(words(q))+' '; r=[]
    for f in sorted(glob.glob(O+'corp/*.txt')):
        n=[l.split('\t',1)[0] for l in open(f) if k in ' '+l.split('\t',1)[1].rstrip('\n')+' ']
        if n: r.append('%s(%d: %s)'%(f.split('/')[-1][:-4],len(n),n[0]))
    return ', '.join(r) or 'NOWHERE'
if __name__=='__main__':
    for q in sys.stdin.read().strip().split('\n'): print(q[:70],'=>',has(q))
