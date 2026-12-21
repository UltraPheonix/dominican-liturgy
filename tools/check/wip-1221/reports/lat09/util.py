import re,unicodedata
def na(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe').replace('j','i').replace('J','I').replace('v','u').replace('V','U')
    return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
WR=re.compile(r"[A-Za-zÀ-ÿĀ-ſǼǽ]+")
def latlines(t):
    out=[]
    for ln in t.split('\n'):
        ln=re.sub(r'^(⟦[a-z]*⟧)+','',ln)
        ln=re.sub(r'⟨\d+⟩','',ln)
        if re.match(r'\s*<h>',ln) or re.match(r'\s*<n>',ln) or ln.startswith('§'): continue
        ln=re.sub(r'<r>.*?</r>','',ln); ln=re.sub(r'<n>.*?</n>','',ln)
        for p in ln.split('<br>'):
            p=re.sub(r'<[^>]+>','',p).strip()
            if p: out.append(p)
    return out
