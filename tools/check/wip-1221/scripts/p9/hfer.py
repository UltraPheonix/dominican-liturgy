exec(open('/tmp/p9/harn.py').read().split("d=datetime.date(2027,5,2)")[0])
import datetime
for ds in ('2027-08-29','2027-07-12','2027-08-02','2027-10-30','2027-04-16','2027-04-19','2027-04-22','2027-04-23','2027-04-28','2027-04-11','2027-07-04','2027-07-06','2027-08-11','2027-08-22','2026-12-09'):
    d=datetime.date.fromisoformat(ds); s,wk,n,prop=G['season'](d); w=d.isoweekday()%7
    try: f=G['fer_les9'](d,s,w)
    except Exception as e: f='ERR %s'%e
    print(ds, s, wk, n, prop, 'w',w, {k:(v[0][:50] if v else v) for k,v in f.items()} if isinstance(f,dict) else f)
