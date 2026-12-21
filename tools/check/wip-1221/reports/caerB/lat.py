import re,sys
def paras(f):
    out=[];cur=None;sec=''
    for l in open('/tmp/wt-qc/tools/caer/text/%s.txt'%f,encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('### '): sec=l[4:].split('|')[1].strip(); out.append(('S',sec,'',''));continue
        m=re.match(r'^\[(\w+) \| (\w+)\]',l)
        if m: cur=[m.group(1),m.group(2),[]];out.append(cur);continue
        if l.startswith('#'):continue
        if cur is not None and l.strip(): cur[2].append(l)
    return out
if __name__=='__main__':
    for f in sys.argv[1:]:
        for p in paras(f):
            if p[0]=='S': print('\n###',p[1]);continue
            n=len(p[2]); la=p[2][:n//2] if n%2==0 else p[2][:(n+1)//2]
            print('[%s|%s]%s'%(p[0],p[1],'' if n==2 else '(%d lines)'%n),' / '.join(la))
