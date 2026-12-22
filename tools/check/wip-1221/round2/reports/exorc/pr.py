import sys
b=sys.argv[1]; R=[l.rstrip('\n').split('\t') for l in open('/tmp/qc/out/exorc/ngram.tsv')]
for x in R:
    if x[0]==b: print('%s n%s %s%% %s'%(x[1],x[2],x[3],x[4]))
