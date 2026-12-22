import sys,re
for f in sys.argv[1:]:
    print('=====',f)
    for l in open('/tmp/wt-push2/tools/office/rubrics/text/1909-%s.txt'%f):
        l=l.rstrip('\n')
        if not l: continue
        w=l.split(); en=sum(x in('the','is','of','are','on','which','and','to') for x in w)
        if en>2: continue
        print(l)
