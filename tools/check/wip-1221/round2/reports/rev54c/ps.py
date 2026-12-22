from lib import *
import subprocess,unicodedata
pt=lambda L: psal(L)
bk=''
for n in range(2044,2063):
    bk+=' '+subprocess.run(['python3','/tmp/qc/t/q.py','page','1924',str(n)],capture_output=True,text=True).stdout
bk=re.sub(r'\[[\w-]+\]','',bk); bk=re.sub(r'-\n','',bk)
W=set(re.findall(r'[\wÀ-ÿǽœǽ]+',unicodedata.normalize('NFC',bk)))
D=day('2027-02-04'); miss=[]
txt=[]
for r in D['h']['Defunctorum']:
    for L in T(D,r[0]).split('\n'):
        if L.startswith('§'): L=pt(L); 
        txt.append(re.sub(r'<[^>]+>|⟦\w+⟧|&\w+;',' ',L))
json.dump(txt,open('dead_la.json','w'),ensure_ascii=False)
for L in txt:
    for w in re.findall(r'[\wÀ-ÿǽœǽ]+',unicodedata.normalize('NFC',L)):
        if w not in W and not w.isdigit(): miss.append(w)
print(len(txt),len(miss),sorted(set(miss)))
