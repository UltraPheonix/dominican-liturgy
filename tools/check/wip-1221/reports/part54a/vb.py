# very brief: rows for reading rubrics: antiphon starts, psalm numbers, memoriae
import sys
from feat import *
def one(x,h):
    o=[]
    for r in x.h[h]:
        hd=head(r); t=T(r)
        rr=[clean(l)[:150] for f,l in lines(r) if l.startswith('<n>') and '⟨' not in l and f!='f' and 'c' not in f]
        rf=[f+':'+clean(l)[:110] for f,l in lines(r) if l.startswith('<n>') and '⟨' not in l and f=='f']
        if hd in('Incipit','Confiteor','Conclusio','Commemoratio Defunctorum','Salve Regina','Martyrologium','Ad Pretiosa','Canticum Te Deum'):
            o.append('('+hd+')' + (' '.join(l[:30] for l in t[-3:]) if hd=='Conclusio' else '') ); continue
        if hd.startswith('Lectio') and h=='Matutinum':
            b=[l for l in t if l.startswith('Benedictio.')]; 
            body=[l for l in t[1:] if not re.match(r'[℣℟]\.|Benedictio\.',l)]
            o.append(hd+' {'+(b[0][12:40] if b else '-')+'} '+' / '.join(l[:38] for l in body)+' …'+(body[-1][-34:] if body else '')); continue
        if hd.startswith('Psalmus 116') : o.append('(116)'); continue
        if hd=='Hymnus': o.append('Hymnus: '+t[1][:30]+' … ['+str(len(t)-2)+' st.] '+(t[-2][:60] if len(t)>2 else '')); continue
        if t and t[0].startswith('℣. Osténde') : continue
        o.append(' | '.join([l[:46] for l in t if not re.match(r'(℣\. Dóminus vobíscum|℟\. Et cum sp|℣\. Dómine exáudi|℟\. Et clamor|Orémus|Glória Patri|Sicut erat|§|Ant\.)',l) or l.startswith('Ant.')])+((' RUB:'+' ¦ '.join(rr)) if rr else '')+((' {'+' ¦ '.join(rf)+'}') if rf else ''))
    return o
if __name__=='__main__':
    a=sys.argv[1:]
    for ds in a[0].split(','):
        x=day(D.date.fromisoformat(ds)); print('#####',ds,' / '.join(x.t))
        for h in (a[1].split(',') if len(a)>1 and a[1]!='all' else HRS):
            print('==',h)
            for r in one(x,h): print('  ',r[:int(a[2]) if len(a)>2 else 420])
