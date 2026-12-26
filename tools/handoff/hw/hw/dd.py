"""dd.py RITE KEY [full]: the data of a day, line by line, with the marks"""
import re,json,sys
s=open('/tmp/wt-push2/data/holyweek_text.js',encoding='utf-8').read(); J=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]
def cut(t,a=64,b=30): return t if len(t)<=a+b+8 else t[:a]+' … '+t[-b:]
def show(B,n=0,full=0):
    for i,b in enumerate(B):
        m=''.join('%s=%s '%(k,b[k]) for k in ('s','q','cid','pp') if k in b)
        ex={k:v for k,v in b.items() if k not in('t','la','en','blocks','s','q','cid','pp')}
        la,en=b.get('la',''),b.get('en','')
        if b['t']=='R' or full: L='%s\n%s     = %s'%(la,'  '*n,en)
        else: L=cut(la)+(' = '+cut(en) if en else ('  (NO ENGLISH)' if la and b['t'] in 'TLHF' else ''))
        print('  '*n+b['t'],m+(json.dumps(ex,ensure_ascii=False) if ex else ''),L)
        if b.get('blocks'): show(b['blocks'],n+1,full)
if __name__=='__main__':
    for sec in J[sys.argv[1]][sys.argv[2]]:
        print('#####',sec.get('la'),'=',sec.get('en'),{k:v for k,v in sec.items() if k not in('la','en','blocks')}); show(sec['blocks'],0,len(sys.argv)>3)
