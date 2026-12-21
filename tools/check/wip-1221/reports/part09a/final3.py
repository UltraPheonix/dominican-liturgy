exec(open('/tmp/qc/out/part09a/final2.py').read().split("for d in (")[0])
for d in ('2026-12-11','2026-12-12'):
    print(d,sum(1 for x in hr(d,'Matutinum').split('\n') if 'benedictio.' in N(x)))
P=lambda d:[y[:70] for y in hr(d,'Prima').split('\n') if '<h>' in y or 'eripe me' in N(y) or 'preces' in N(y)]
for d in ('2027-01-04','2027-03-22','2027-05-15'): print(d,P(d))
