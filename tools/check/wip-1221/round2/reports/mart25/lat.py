import sys,re
# print Latin only: after [n | p] header, first paragraph line(s) are Latin, next are English
t=open(sys.argv[1],encoding='utf-8').read()
for blk in re.split(r'\n\s*\n',t):
    L=blk.strip().split('\n')
    if L[0].startswith('['):
        body=L[1:]; h=len(body)//2
        print(L[0], ' '.join(body[:h]) if len(body)>1 else ' '.join(body)); 
    elif L[0].startswith('##'): print(L[0].split('|')[1] if '|' in L[0] else L[0])
    else: print('??',blk[:200])
