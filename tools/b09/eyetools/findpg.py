import glob,re,sys,unicodedata
def b(s):
    s=unicodedata.normalize('NFD',s); return ''.join(c for c in s if unicodedata.category(c)!='Mn').upper().replace('Æ','AE').replace('Œ','OE')
T=[l.split('|') for l in sys.argv[1:]]
files=sorted(glob.glob('/tmp/b09/ocr/v*-*.txt'))
txt={f:open(f).read() for f in files}
for md,stem in T:
    hits=[]
    for f,t in txt.items():
        for line in t.split('\n'):
            L=b(line)
            if stem in L and sum(ch.isupper() for ch in line)>=0.6*sum(ch.isalpha() for ch in line) and len(line.strip())>3:
                hits.append(f[-11:-4]); break
    print(md,stem,hits[:8])
