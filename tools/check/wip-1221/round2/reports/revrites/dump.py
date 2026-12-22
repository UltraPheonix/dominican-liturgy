# dump.py rite ed [part,part] : the built rite as a flat text for reading
import sys,os,importlib
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/t/tools/rites')
import build
def rite(n):
    m=importlib.import_module(n); return m.RITE
if __name__=='__main__':
    n,ed=sys.argv[1:3]; ps=sys.argv[3].split(',') if len(sys.argv)>3 and sys.argv[3]!='-' else None; nofold='nofold' in sys.argv; noen='noen' in sys.argv
    r=rite(n); 
    for p in r['editions'][ed]['parts']:
        if ps and p['id'] not in ps: continue
        print('\n######',p['id'],p['en'],{k:v for k,v in p.items() if k not in('id','en','lines')} or '')
        fo=None
        for l in p['lines']:
            if l.get('fold')!=fo:
                fo=l.get('fold'); print('   --- fold:',fo)
            if nofold and fo: continue
            s=l['src'].replace('Processionarium ','').replace('Breviarium ','B'); ex={k:v for k,v in l.items() if k not in('k','la','en','src','sh','note','fix','fold','ve','v','lab')}
            print('%s%s [%s]%s %s'%(l['k'],' '+l['v'] if 'v' in l else '',s,' '+str(ex) if ex else '',l.get('la','(S: seven penitential psalms)')))
            if not noen: print('     EN',l.get('en'))
            if 'sh' in l: print('     SH',l['sh'])
            for k in('note','fix'):
                if k in l: print('     '+k.upper(),l[k])
