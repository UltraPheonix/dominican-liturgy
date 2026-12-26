import json,re,subprocess,difflib
s=open('data/passion_en.js',encoding='utf-8').read(); D=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]
for k,v in D.items(): print(k,' '.join(b.get('en') or b['id'][13:] for b in v['blocks']))
old=subprocess.run(['git','show','HEAD:data/passion_en.js'],capture_output=True,text=True).stdout; O=json.JSONDecoder().raw_decode(old[old.index('{'):])[0]
def flat(J,k,rd):
    t=''
    for b in J[k]['blocks']:
        t+= '\n[R]'+b['en']+' ' if b['t']=='R' else ' '+rd(b['id']).split('%%\n')[1]
    return re.sub(r'\s+',' ',re.sub(r'\([cf]b?\d\) ?','',t)).strip()
new=lambda i:open('gabc/%s.gabc'%i,encoding='utf-8').read(); oldf=lambda i:subprocess.run(['git','show','HEAD:gabc/%s.gabc'%i],capture_output=True,text=True).stdout
for k in ('mt','lc','jo'):
    a,b=flat(O,k,oldf).split(' '),flat(D,k,new).split(' ')
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op!='equal': print(k,op,'|',' '.join(a[i1:i2])[:200],'=>',' '.join(b[j1:j2])[:200])
