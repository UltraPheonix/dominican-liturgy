import re
def rb5(s):
    """'X, * Allelúia, allelúia. X1. V. Y. Allelúia. Glória. X1.' -> [X,, 'Allelúia, allelúia.', Y, 'Allelúia.', X1]"""
    m=re.match(r'(.+?)\s*\*\s*(Allelúia, allelúia\.)\s+(\S.*?)\s+V\.\s+(.+?)\s+(Allelúia\.)\s+Glória\.\s+(.+)$',s)
    if not m: raise ValueError(s)
    a,b,rep,v,al,rep2=m.groups()
    # b = 'Allelúia, allelúia.' ; rep = repetition incipit
    return [a, b, v, al, rep.rstrip()]
