"""the English half of the St Dominic Missal (1959), pages A..B, line by line from its text layer"""
import gzip,pickle,sys,re,pymupdf
if __name__=='__main__':
    d=pymupdf.open('/tmp/en_sources/dm.pdf'); a,b=int(sys.argv[1]),int(sys.argv[2])
    for n in range(a,b+1): print('=== pdf',n); print(d[n-1].get_text()[:int(sys.argv[3]) if len(sys.argv)>3 else 99999])
