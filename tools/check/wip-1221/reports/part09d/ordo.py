import json,sys
def txt(y,f):
    try: J=json.load(open('/home/claude/labels/labels_ordo_%s/%s.json'%(y,f)))
    except Exception as e: return 'ERR'
    if isinstance(J,dict): J=J.get('blocks',[])
    return ' '.join(str(b[2]) if isinstance(b,list) and len(b)>2 else str(b) for b in J).replace('\n',' ')
for y in sys.argv[1].split(','):
    for d in sys.argv[2].split(','): print(y,d,txt(y,d)[:int(sys.argv[3]) if len(sys.argv)>3 else 400])
