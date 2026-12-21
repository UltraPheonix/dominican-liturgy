exec(open('/tmp/f09/edit1.py').read().split('# --- finish24')[0])
sub('tools/b09/build.py',[("""    if where == 'laud' and d.strftime('%m%d') == '1221' and any""","""    if where == 'v2' and '1217' <= d.strftime('%m%d') <= '1223': a = g9(VT9.get('adv-oant'), 'ants', str(d.day)) or a      # the antiphon O of the day (vol. 1 pp. 186-187, pdf 272-273; Ordo 1913, 23 Dec.: 'm. ... (Ana: O Emanuel)')
    if where == 'laud' and d.strftime('%m%d') == '1221' and any""")])
