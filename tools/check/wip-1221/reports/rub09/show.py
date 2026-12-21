"""show.py DATE... : one screen per day"""
import json,sys
A=json.load(open('/tmp/qc/out/rub09/facts.json'))
def s(x,n=70): return (x or '')[:n]
def p(d):
    o=A[d];print('=====',d,o['t'])
    for h in ['Vespera','Completorium','Matutinum','Laudes','Prima','Tertia','Sexta','Nona']:
        x=o[h]
        print('--',h,'| ps',' '.join(x['ps']),'| ants',[s(a[0],45) if a else None for a in x['psant'] ] if len(x['psant'])<12 else len(x['psant']))
        if h=='Matutinum':
            print('   inv',x.get('inv'),'noct',x['noct'],'les',x['nles'],'TD',x['TD'])
            for k in x:
                if k[0]=='L' and k[1] in 'ivx': print('   ',k,[s(l,70) for l in x[k]  if not l.startswith('℣. Jube') and not l.startswith('Benedictio') and not l.startswith('℟. Amen') and not l.startswith('Tu autem') and 'Deo gr' not in l][:3])
        print('   hym',x.get('hym'),'| dox',x.get('dox')); 
        if x.get('cap'):print('   cap',s(x['cap'],90))
        if len(x.get('caplines',[]))>3: print('   resp',s(x['caplines'][3] if len(x['caplines'])>3 else '',90),'/',s(x['caplines'][-1],60))
        if x.get('rb'):print('   rb',x['rb'][0][:90],'/',x['rb'][-1][:60])
        print('   vers',[[s(b,50) for b in a] for a in x['vers']])
        if x.get('canant'): print('   cant.ant',[s(a,90) for a in x['canant'][:1]])
        if x.get('prayer'): print('   prayer',[s(a,60)+' … '+a[-60:] for a in x['prayer'][:2]],'PRECES' if x.get('preces') or x.get('preces_fer') else '')
        for m in x['mem']: print('   MEM',m['h'],'|',[s(a,60) for a in m['ant'][:1]],[s(a,45) for a in m['v'][:1]],[s(a,50) for a in m['pr'][:1]])
        if x['prep']: print('   PRÆP',x['prep'])
if __name__=='__main__':
    for d in sys.argv[1:]: p(d)
