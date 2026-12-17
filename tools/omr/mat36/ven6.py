"""Veníte, tones VI A and VI B, read by eye from the Antiphonarium of 1862 (Jandel), tome I, pp. 15-19 (pdf 20-24): one group of notes per syllable"""
A=["g i i i i i i i h h ; g i i i i i h g h g f g : h g i i i i i i i i h g h g g f ; f g h g g g g h g f",
"g i i i i i i i h h ; g i i i h g h g f g : h g i i i i i i i i i i i h ; g i i i i i i i h g h g g f ; f f f fg g g h g g g h g f f",
"g i i i i i i i i i i i i i i h ; g i i i i i h g h g f g : h g i i i i i ; i i i i i i i i h ; g i i i i i i i i i i h ; g i i i i i h g h g g f : f fg g g g g h g ; f g g g g h g f",
"g i i i i i i i i i i h h ; g i i i i h g h g f g : h g i i i i i i i i i i i i h ; g i i i i i i i h ; g i i i i h g h g g f ; f f fg g g g h g g g h g f",
"g i i i i i i i i i i i i i i i i i h ; g i i ; i h g h g f g : h g i i i i i i i i i i h ; g i i i h g h g g f ; f f g h g g g g h g f",
"g i i i i i i h h ; i h g h g f g : h g i i i i i h h g h g g f ; f g h g g g g g h g f"]
B=["fh j j j j j hg i h h ; f g h h h h h gh ih gf g f : f h j j j j j hg i h ; h gh ih gf g f : d f fg f ; f g fe f gi hig/gf",
"fh j j j j j hg i h h ; f g h h h gh ih gf g f : fh j j j j j j j j j j hg i h ; f g h h h h h h h gh ih gf g f : d f f f f f fg f f ; g fe fgi h hig/gf",
"fh j j j j j j j j ; j j j j hg i h ; f g h h h h h gh ih gf g f : fh j j j j j j ; j j j j j j hg i h ; f g h h h h h h g i hg h ; f g h h h h h gh ih gf g f : d f f f f f f f f fg f ; gf e f gi hig/gf",
"fh j j j j j j j j hg i h h ; f g h h h h gh ih gf g f : fh j j j j j j j j j j j hg i h ; f g h h h h g i h ; f g h h h h gh ih gf g f : d f f f f f fg f ; gf e f gi hig/gf",
"fh j j j j j j j j j j j j j j j hg i h ; f g h ; h h gh ih gf g f : fh j j j j j j j j j hg i h ; f g h h h gh ih gf g f : d f f fg f ; f gf e f gi hig/gf",
"fh j j j j hg i h h ; h gh i h gf g f : fh j j j j hg i h h ; gh ih gf g f : d f fg f f ; f g fe f gi hig/gf"]
J=' ; +hjgefe/ede'
C=["jji hi iHG ; h i j i hi h h ; h h h i i h h g h j ij ji : j i j kl k ; k k i jk ji ; h g h j ij ji : hg hj ij j ; j jhiji hg ghj ; jhijIHG g"+J,
"jjIH i iHG ; h i j i hi h h ; h i i h h g h j ij ji : j j j i j kl k ; k k k k i jk ji ; h h h h i i h i h g h j ij ji : hg hj j j j j ij j j ; jhijIHG ghj ; jhijIH g g"+J,
"jjIH i iHG ; h i j i hi h ; h h h h i i h ; h i h h i i h g h j ij ji : j j j i j kl k ; k k k k k k i jk ji : h h h h h h h h i i h h ; h h h h i i h g h j ij ji : hg hj j j j j j j j ij j ; jhijIH g ghj ; jhijIHG g"+J,
"jjIH i iHG ; h i j j j j i hi h h ; h i h h i h g h j ij ji : j j j j j j i j kl k ; k k i jk ji ; h h h h h h i i h ; h h h i i h g h j ij ji : hg hj j j j j ij j ; jhijIH g ghj ; jhijIHG g"+J,
"j ji hi iHG hj j ; j j j j j j j j j j i hi h ; h i h ; i h g h j ij ji : i j kl k ; k k k k k k i jk ji ; h h i i h g h j ij ji : hg hj j ij j ; j jhijIH g ghj ; jhijIHG g"+J,
"jjIH i iHG ; hi j i hi h h ; i h g h j ij ji : i j kl k ; k i jk j ji ; hg h j ij ji : hg hj ij j j ; j jhiji hg ghj ; jhijIHG g"+J]
import asm
def build(T):
    vt=[x.strip() for x in asm.VEN.split('\n') if x.strip()]; o=[]
    for i,(t,n) in enumerate(zip(vt,T)):
        sy=[(q,j==0) for w in t.split() for j,q in enumerate(asm.syl(w))]; n=n.split(); k=sum(x not in ';:' and x[0]!='+' for x in n)
        if k!=len(sy): print('COUNT',i+1,k,len(sy))
        g='';j=0
        for x in n:
            if x in ';:': g+=' (%s)'%x; continue
            if x[0]=='+': g+=' (%s)'%x[1:]; continue
            if j>=len(sy): break
            q,f=sy[j]; g+=(' ' if f and g else '')+q+'('+x+')'; j+=1
        o.append(g)
    return o
if __name__=='__main__':
    for T in (A,B,C):
        for x in build(T): print(x)
