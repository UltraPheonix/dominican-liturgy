import sys
from two import two
a=[int(x) for x in sys.argv[1:]]
for i in range(0,len(a),2): two(a[i:i+2],'pic/P%d.png'%a[i],w=740)
