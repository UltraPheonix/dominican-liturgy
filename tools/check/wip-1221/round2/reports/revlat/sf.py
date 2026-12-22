import sqlite3,sys
c=sqlite3.connect('file:/tmp/qc/out/revlat/w/src.db?mode=ro',uri=True)
def src(s,n=8): return c.execute('select f,k from s where instr(t,?)>0 limit ?',(s,n)).fetchall()
if __name__=='__main__':
    for s in sys.argv[1:]: print(repr(s)); [print('   ',*x) for x in src(s)]
