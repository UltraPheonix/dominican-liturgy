# the burial's changes to js/rites.js, to be run in the root of the site AFTER viat/rites_js.patch (the original js-patch.py stops there: both change the same line)
p='js/rites.js'; s=open(p,encoding='utf-8').read(); n=0
def r(a,b):
    global s,n
    assert s.count(a)>=1,a[:80]; s=s.replace(a,b,1); n+=1
r("""ed: '1913'}];   // (1930""","""ed: '1913'},
    {id: 'burial', file: 'burial', tab: 'Burial', la: 'De Officio Sepulturæ', en: 'The Burial of the Dead'}];   // (1930""")
r("var SHORT = {","var SHORT = {del: 'To the church', vig: 'The watch', 'burial-mis': 'Mass and Office', 'burial-rec': 'Reception', 'burial-abs': 'Absolutions', 'burial-pro': 'To the grave', sep: 'At the grave', cle: 'Last prayers', red: 'The return', exa: 'The Office', par: 'Burial of a child', suf: 'Eight days', exs: '7th, 30th day, anniversary', ")
r("var DEF = {","var DEF = {dead: 'rel', dig: 'no', fill: 'no', recv: 'nave', pra: 'a', conf: 'yes', aft: 'd', ")
r("if (t.file === 'profession' || t.file === 'veiling') return 0;","if (t.file === 'profession' || t.file === 'veiling') return 0; if (t.file === 'burial') return o.sex === 'f' ? 1 : 0;")
r("|| t.file === 'commendation') ids = partsOf","|| t.file === 'commendation' || t.file === 'burial') ids = partsOf")
r("    } else if (t.id === 'veil') {","""    } else if (t.id === 'burial') {
      add(row('dead', 'Who is buried', [['rel', 'A friar or a sister'], ['ext', 'A lay person'], ['extf', 'A lay person, as the friars are'], ['chi', 'A child']]));
      add(row('sex', 'The dead is', S.dead === 'rel' ? [['m', 'A friar'], ['f', 'A sister']] : S.dead === 'chi' ? [['m', 'A boy'], ['f', 'A girl']] : [['m', 'A man'], ['f', 'A woman']]));
      if (S.sex === 'm' && S.dead !== 'chi') add(row('dig', 'He was', [['no', 'Not a priest'], ['priest', 'A priest'], ['bishop', 'A bishop']])); else S.dig = 'no';
      if (/^ext/.test(S.dead)) add(row('recv', 'The body is', [['nave', 'Met in procession, set down in the church'], ['choir', 'Met in procession, carried into the choir'], ['noproc', 'Received without a procession']]));
      if (S.dead === 'ext') add(row('pra', 'Prayer at the absolution', [['a', 'Deus, cui ómnia vivunt'], ['b', 'Fac, quǽsumus'], ['c', S.sex === 'f' ? 'Quǽsumus, Dómine' : S.dig === 'no' ? 'Inclína, Dómine' : 'Deus, qui inter Apostólicos']]));
      if (S.dead === 'rel' || S.dead === 'extf') add(row('fill', 'After the psalms', [['no', 'The grave still being filled'], ['yes', 'The grave already filled']]));
      if (S.dead === 'chi') add(row('conf', 'Psalm 137 and its prayer', [['yes', 'With Psalm 137'], ['no', 'Without Psalm 137']]));
      else add(row('aft', 'The later exequies are', [['d', 'On the 7th or 30th day'], ['ann', 'On the anniversary'], ['anns', 'On the anniversary of several']]));
    } else if (t.id === 'veil') {""")
r("'veiling', 'viaticum', 'commendation'];","'veiling', 'viaticum', 'commendation', 'burial'];")
open(p,'w',encoding='utf-8').write(s); print(n)
