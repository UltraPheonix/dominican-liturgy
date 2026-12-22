import sys,re,glob,json,os
# mt.py 13|30 regex [a b]   machine text search by book page; mt.py 13 -p N prints a page
D={'13':'/home/claude/rites/vision/vision_1913_Processionarium_Cormier','30':'/home/claude/rites/vision/vision_1930_Processionarium'}
def files(ed): return sorted(glob.glob(D[ed]+'/*'))
def num(f): return int(re.findall(r'(\d+)',os.path.basename(f))[-1])
if __name__=='__main__':
    ed=sys.argv[1]
    if sys.argv[2]=='-p':
        n=int(sys.argv[3]); k=n+16 if ed=='13' else (n-n%2+26)//2
        for f in files(ed):
            if num(f)==k: print(open(f).read())
    else:
        for f in files(ed):
            t=open(f).read()
            for m in re.finditer(sys.argv[2],t,re.I): print(num(f),(num(f)-16) if ed=='13' else (2*num(f)-26,2*num(f)-25), t[max(0,m.start()-70):m.end()+90].replace('\n',' '))
