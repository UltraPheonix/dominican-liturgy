p='/tmp/wt-f09/tools/b09/build.py'; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
rep("""    if t.startswith('Iste Conféssor') and title and re.match(r'(?:Translátio|Convérsio|Ordinátio|Impréssio|Octava|Dies Octava|Commemorátio)', title):
        alt = re.search(r'ita inchoetur:\\s*\\n\\n(.+?)\\n\\nOb sacrum', t, re.S)
        st = _st9(body); i = next((j for j, x in enumerate(st) if x.startswith('Ob sacrum')), None)
        if alt and i is not None: return '\\n\\n'.join([alt.group(1)] + st[i:])
""","""    # 'Si in aliquo die celebretur Officium alicujus Confessoris, et non sit natalis ipsius, præfatus Hymnus ita inchoetur: Iste Conféssor Dómini
    # sacrátus / Sóbrius, castus fuit et quiétus, / Vita dum præsens vegetávit ejus / Córporis artus. / Ob sacrum cujus, etc., ut supra.' (vol. 1
    # p. 68*, pdf 1374; the same p. 122*, pdf 1428). Not his natalis: a feast kept on another day than its own ('translatum'), and an Ordination,
    # Translation, Conversion. (Feasts whose own day in the Calendar is not the day of death are not settled here.)
    if t.startswith('Iste Conféssor') and title and (title.endswith('(translatum)') or re.match(r'(?:Translátio|Convérsio|Ordinátio|Impréssio|Octava|Dies Octava|Commemorátio)', title)):
        st = _st9(body); i = next((j for j, x in enumerate(st) if x.startswith('Ob sacrum')), None)
        if i is not None: return '\\n\\n'.join(['Iste Conféssor Dómini sacrátus\\nSóbrius, castus fuit et quiétus,\\nVita dum præsens vegetávit ejus\\nCórporis artus.'] + st[i:])
""")
rep("    return hyc9(h, d, E.get('_title'))\n","    return hyc9(h, d, (E.get('_title') or '') + (' (translatum)' if E.get('_transl') else ''))\n")
rep("    E['_own'] = own; E['_title'] = title; E['_rk'] = FX['rk']; E['_rank'] = FX['fe']['rank']\n","    E['_own'] = own; E['_title'] = title; E['_rk'] = FX['rk']; E['_rank'] = FX['fe']['rank']; E['_transl'] = '(translatum)' in FX['fe']['title']\n")
open(p,'w',encoding='utf-8').write(s)
