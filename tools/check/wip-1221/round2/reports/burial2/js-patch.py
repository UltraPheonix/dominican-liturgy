"""The words "a lay person" in js/rites.js become the book's: Extraneus, one from outside. Run in the root of the site: python3 js-patch.py (made on origin/main 8be41cbd; stops if a place is gone)."""
p='js/rites.js'; s=open(p,encoding='utf-8').read()
for a,b in (
 ("['ext', 'A lay person'], ['extf', 'A lay person, as the friars are']","['ext', 'One from outside'], ['extf', 'One from outside, as the friars are']"),
 ("ext: 'A lay person', extf: 'A lay person, as the friars are'","ext: 'One from outside', extf: 'One from outside, as the friars are'"),
 ("return 'The Burial of a ' + (S.dead === 'chi' ? 'Child' : /^ext/.test(S.dead) ? 'Lay Person' : S.sex === 'f' ? 'Sister' : 'Friar');","return 'The Burial of ' + (S.dead === 'chi' ? 'a Child' : /^ext/.test(S.dead) ? 'One from Outside' : S.sex === 'f' ? 'a Sister' : 'a Friar');"),
 ("'Of a friar or sister, a lay person or a child: from the church to the grave.'","'Of a friar or sister, of one from outside, or of a child: from the church to the grave.'")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s); print('4 changes')
