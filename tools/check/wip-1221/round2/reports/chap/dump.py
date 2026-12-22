import json,sys
D=json.load(open(sys.argv[1])); ed=sys.argv[2]; ids=sys.argv[3].split(',')
for p in D['editions'][ed]['parts']:
    if p['id'] in ids or ids==['all']:
        print('=====',p['id'],'|',p['la'],'|',p['en'],'|',p.get('need'))
        for l in p['lines']: print(l['k'],'|',l.get('la'),'|',(l.get('sh') if l['k']=='R' else '') or '','|',l.get('if',''),l.get('fold',''),'|',l['src'].split(' (')[0][-12:], '|N:'+l['note'] if l.get('note') else '')
