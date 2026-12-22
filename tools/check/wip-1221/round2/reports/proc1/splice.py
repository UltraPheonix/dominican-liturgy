# build processions.html with build_proc.py, then keep the live page's head and tail (they carry play.css, play.js ...) and take only the content
import subprocess,sys
W=(sys.argv[1] if len(sys.argv)>1 else "/tmp/wt-proc1").rstrip("/")+"/"
old=subprocess.run(['git','-C',W,'show','HEAD:processions.html'],capture_output=True,text=True).stdout
print(subprocess.run(['python3',W+'tools/proc/build_proc.py'],capture_output=True,text=True))
new=open(W+'processions.html',encoding='utf8').read()
a='<div class="content">'; b='</main>'
page=old[:old.index(a)]+new[new.index(a):new.index(b)]+old[old.index(b):]
open(W+'processions.html','w',encoding='utf8').write(page); print(len(old),len(page))
