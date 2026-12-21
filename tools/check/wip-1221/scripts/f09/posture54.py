# posture.py 1954 with the old and the new file on two copies of data/office: byte-identical?
import subprocess,shutil,os,filecmp,hashlib,glob
W='/tmp/wt-f09'; P='/tmp/f09/p54'
def tree(p):
    h=hashlib.sha256()
    for r,ds,fs in os.walk(p):
        ds.sort()
        for f in sorted(fs): h.update(os.path.relpath(os.path.join(r,f),p).encode()); h.update(open(os.path.join(r,f),'rb').read())
    return h.hexdigest()
print('data/office (worktree, git diff):', subprocess.run(['git','-C',W,'status','--short','data/office'],capture_output=True,text=True).stdout or 'clean')
