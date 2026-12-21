exec(open('/tmp/f54/crops.py').read())
def f(k,rx):
    for pg in range(k-1,k+3):
        if any(re.search(rx,na(x['text'])) for x in json.load(open('/tmp/m25/vision_martyrologium_1925/p%04d.json'%pg))): return pg
its=[('05-10',73,'leontinos',1.6,2),('05-22',79,'aquinum',1.6,2),('06-17',91,'hypatii',1.6,2),('06-22',93,'apud nolam',1.8,2),('09-09',132,'cluanensi',1.6,2),('09-11',133,'legione',1.6,2),('09-17',136,'leodium',1.6,2),('09-22',139,'glonna',1.6,2),('10-21',152,'laudunensi',1.6,2),('10-26',155,'salernum',1.6,2),('11-10',162,'milleduno',1.6,2),('11-15',164,'apud arcum',1.6,2),('12-13',177,'pontivo',1.6,2),('01-16',23,'gundis',1.0,4),('01-16b',24,'via salaria',1.6,2.4),('10-06',145,'squillac',1.6,2),('10-04',143,'umbria',2,3)]
L=[(f(p,rx),rx,k,u,d_) for k,p,rx,u,d_ in its]; print([x[0] for x in L])
run([x for x in L if x[0]],'/tmp/f54/ms4.png')
