from strips2 import *
strips([('6 May',108,'quam intravit',.03,.03)],'pic/z7.png')
S=Image.open('pic/z7.png'); a=pic('j',16,(.02,.1,.5,.2),780); T=Image.new('L',(780,S.height+a.height),255); T.paste(S.crop((0,0,780,S.height)),(0,0)); T.paste(a,(0,S.height)); T.save('pic/z7.png')
