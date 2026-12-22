import sys
from PIL import Image
D='/tmp/qc/out/chap/img/'
def pair(a,b,o):
    A,B=Image.open(D+a),Image.open(D+b); im=Image.new('L',(A.width+B.width+10,max(A.height,B.height)),255); im.paste(A.convert('L'),(0,0)); im.paste(B.convert('L'),(A.width+10,0)); im.save(D+o)
a=sys.argv[1:]
while a: pair(a[0],a[1],a[2]); a=a[3:]
