import sys,re
for s in sys.argv[1:]:
    L=open('/tmp/wt-push2/tools/office/rubrics/text/1909-%s.txt'%s).read().split('\n')
    print('#####',s)
    i=0
    while i<len(L):
        if L[i].startswith('['):
            print(L[i].split('|')[0]+']',L[i+1]); i+=2
        else: i+=1
