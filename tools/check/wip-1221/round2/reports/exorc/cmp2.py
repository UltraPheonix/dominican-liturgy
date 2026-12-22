import json,re,difflib,sys
sys.argv=['x']; exec(open('/tmp/qc/out/exorc/cmp1.py').read().split("for b,A in")[0])
t='\n'.join(open('/tmp/qc/out/exorc/img/t%d.txt'%p,encoding='utf-8').read() for p in range(110,116))
t=norm(t); i=t.index('Dominus Noster'); j=t.index('Et aspergatur')
import unicodedata
na=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.replace('æ','ae').replace('œ','oe')) if not unicodedata.combining(c)).lower()
cmp(na(mine('exsat')),na(t[i:j]),'form')
