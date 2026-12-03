# Summarise tools/check/out/year2027_<cal>.jsonl: one line per day (date dow key office-rank kind | #or gl cr pref color dismiss | commems)
import json, sys, datetime
cal = sys.argv[1] if len(sys.argv) > 1 else '1939'
for l in open('/home/claude/dominican-liturgy/tools/check/out/year2027_%s.jsonl' % cal):
    d = json.loads(l); c = d.get('computed', {}); lo = d.get('low', {})
    dt = datetime.date.fromisoformat(d['date']); o = c.get('office', {}); r = c.get('rub', {})
    nor = sum(1 for x in lo.get('orations', []) if x == 'or')
    print(d['date'], 'MTWTFSS'[dt.weekday()], c.get('key'), '|', o.get('key'), o.get('rank') or o.get('kind'), o.get('cls',''), '|',
          'or=%d' % nor, 'G' if r.get('gloria') else '-', 'C' if r.get('credo') else '-', c.get('preface'), c.get('color'), r.get('dismiss'),
          '| ky=' + str(c.get('autoKyriale')), '|', ','.join(c.get('commems', [])), '| alts=' + ';'.join(c.get('alts', [])))
