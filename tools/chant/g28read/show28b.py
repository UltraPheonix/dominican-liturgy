import sys,re,random; s=open('/tmp/qc/g28/show28.py').read().replace("if kind=='*' or (''.join(o[1]) or '-')+'|'+(''.join(z[0] for z in o[2]) or '-')==kind]","if re.fullmatch(kind,(''.join(o[1]) or '-')+'|'+(''.join(z[0] for z in o[2]) or '-'))]")
if len(sys.argv)>5: s=s.replace("print(len(L)); I=[]","print(len(L)); random.seed(1); random.shuffle(L); I=[]")
exec(s)
