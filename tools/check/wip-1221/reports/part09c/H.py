# last two strophes and first line of the hymn at every Hour
import sys; from L import *; from C import hymn
for d in dates(sys.argv[1],sys.argv[2]):
    D=day(d); print(d,(D.get('t') or [''])[0][:50])
    for h in HR:
        s=hymn(D,h)
        if s: print('   ',h[:4],s[0][:34],'..',' | '.join(x[:40] for x in s[-2:]))
        else: print('   ',h[:4],'-')
