#!/usr/bin/env python3
"""M2 (2 Dec): (1) the Lesson Eccli. 51: 1-8, 12 English (C48s, S0121, S1125, and the same Latin in C33s, S0809v) = the St Dominic
Missal 1959 (Common No. 17, pdf pp. 741-742; its Latin beside it = ours), not Douay's 'A prayer of Jesus the son of Sirach';
(2) the Lent tract of S0103b and S0808b (rubrics pp. 351, 522: 'ut in Communi nec Virg. nec Mart., pag. 36*'): Veni sponsa (p. 37*);
(3) the Commons' and votives' Paschal Alleluias as the Missal prints them ('Tempore Resurr. secundum Alleluia', 'Tempore Ascens.'),
each seen on the scan (crops /tmp/M1/tq*.png, ta.png, tb.png); (4) season.asc.al reduced to the Ascension verse alone
(js/app.js massParts uses se.asc.al[0] as the second Alleluia). State = /tmp/M2/state (every fixes file applied in memory)."""
import json
ST = '/tmp/M2/state/'; F = '/home/claude/dominican-liturgy/tools/audit/fixes/M2.json'
R = json.load(open(ST + 'readings33.json')); M = json.load(open(ST + 'masses.json'))['masses']
E = []
def add(fn, path, old, new, src, why, op=None):
    e = {'file': fn, 'path': path, 'old': old, 'new': new, 'src': src, 'why': why}
    if op: e['op'] = op
    E.append(e)
EN51 = ("I will give You thanks, O Lord, O King; I will praise You, O God my Savior! I will make known Your name; for You have been my helper and protector, "
        "and have preserved my body from destruction, from the scourge of a slanderous tongue, and from lips that went over to falsehood; and in the sight of those "
        "who stood by You have been my helper. And You have delivered me, according to the multitude of the mercy of Your name, from those who did roar, prepared to "
        "devour; from the power of those who sought my life, and from the gates of afflictions which compassed me about; from the oppression of the flames which "
        "hemmed me in on every side, and in the midst of the fire I was not burnt; from the deep belly of the nether world, and from an unclean tongue, and from "
        "lying words, from an unjust king, and from dishonest tongues. My soul shall praise the Lord even to death; because You, O Lord our God, save those who take "
        "refuge in You, and rescue them out of the hands of the nations.")
RF = 'data/readings33.js'
for k in ('C48s', 'S0121', 'S1125', 'C33s', 'S0809v'):
    e = R[k][0]; assert e['la'].startswith('Confitébor tibi') and e['ref'].startswith('Ecclesiasticus 51'), k
    add(RF, [k, 0, 'en'], e['en'], EN51, 'St Dominic Missal 1959, pdf pp. 741-742 (Common No. 17, alternative Mass: Epistle Ecclus. 51, 1-8.12); M39 p. 29* (pdf 382)',
        "the 1959 English verbatim (its Latin beside it, 'Confitebor tibi, Domine rex ... Domine Deus noster', = the Missal's; seen on the scan); "
        "Douay began 'A prayer of Jesus the son of Sirach', which the Latin does not have")
    if e.get('en_src') != 'dm':
        add(RF, [k, 0, 'en_src'], e.get('en_src'), 'dm', 'St Dominic Missal 1959, pdf p. 741', 'label: St Dominic Missal 1959', op=None if 'en_src' in e else 'add')
MF = 'data/masses.js'
for k, pg in (('S0103b', 'p. 351 (pdf 214)'), ('S0808b', 'p. 522 (pdf 300)')):
    add(MF, ['masses', k, 'season', 'lent', 'tr'], M[k]['season']['lent']['tr'], [{'id': 6032, 'm39': 'p. 37*'}], f'M39 {pg}; p. 37* (pdf 386)',
        "rubric 'Officium Gaudeamus, ut in Comm. nec Virg. nec Mart., pag. 36*' (seen on the scan); p. 37* prints 'Infra Septuag. Tractus Veni sponsa Christi' (seen): 6032, G50 p. 59*")
# (3) Paschal Alleluias: [first = the Mass's own Alleluia, second = the Missal's Tempore Resurr. verse]; Ascension verse alone
TP = {  # key: (second Paschal Alleluia, Ascension verse or None, M39 page (pdf), verse)
 'C30s': (6824, 5526, 'p. 17* (pdf 377)', 'Angelus Domini descendit; Eph. 4 Ascendens'),
 'C32s': (6824, 5526, 'p. 19* (pdf 377)', 'Angelus Domini descendit; Eph. 4 Ascendens'),
 'C35s': (6824, 5526, 'p. 21* (pdf 378)', 'Angelus Domini descendit; Eph. 4 Ascendens'),
 'C39s': (6824, 5526, 'p. 22* (pdf 379)', 'Angelus Domini descendit; Eph. 4 Ascendens'),
 'C42s': (6824, 5352, 'p. 24* (pdf 380)', 'Angelus Domini descendit; Ps. 46 Ascendit Deus'),
 'C45s': (5130, 5352, 'p. 27* (pdf 381)', 'Surrexit Dominus, et occurrens; Ps. 46 Ascendit Deus'),
 'C48s': (5130, 5352, 'p. 29* (pdf 382)', 'Surrexit Dominus, et occurrens; Ps. 46 Ascendit Deus'),
 'C51s': (5130, 5526, 'p. 30* (pdf 383)', 'Surrexit Dominus, et occurrens; Eph. 4 Ascendens'),
 'C55s': (5130, 5526, 'p. 32* (pdf 384)', 'Surrexit Dominus, et occurrens; Eph. 4 Ascendens'),
 'C62s': (6350, 5526, 'p. 41* (pdf 388)', 'Surrexit Christus, et illuxit; Eph. 4 Ascendens'),
 'C68s': (6350, 5526, 'p. 47* (pdf 391)', 'Surrexit Christus, et illuxit; Eph. 4 Ascendens'),
 'C82s': (5130, 5526, 'p. 57* (pdf 398)', 'Surrexit Dominus, et occurrens; Eph. 4 Ascendens'),
 'C85s': (7120, None, 'p. 66* (pdf 401)', 'Joan. 10 Ego sum pastor bonus (no Ascension verse printed)'),
 'C89s': (7120, None, 'p. 67* (pdf 402)', 'Joan. 10 Ego sum pastor bonus (no Ascension verse printed)'),
 'C110s': (5811, None, 'p. 94* (pdf 415)', 'Ps. 133 Benedicat vobis Dominus ex Sion (no Ascension verse printed)'),
}
for k, (second, asc, pg, verse) in TP.items():
    m = M[k]; first = m['parts']['al'][0]['id']; se = m.get('season') or {}
    assert not se.get('pasch'), k
    new = {'al': [{'id': first, 'm39': pg}, {'id': second, 'm39': pg}]}
    why = (f"'Tempore Resurr. secundum Alleluia' / 'Temp. Pasch. secundum Alleluia' {verse} (seen on the scan): in Paschaltide the Responsorium gives way to "
           f"the Mass's Alleluia ({first}) and this second one ({second}); chants of the Graduale O.P. 1950")
    if 'season' not in m: add(MF, ['masses', k, 'season'], None, {'pasch': new}, 'M39 ' + pg, why, op='add')
    else: add(MF, ['masses', k, 'season', 'pasch'], None, new, 'M39 ' + pg, why, op='add')
    if asc:
        a = {'al': [{'id': asc, 'm39': pg}]}
        if 'season' not in m: E[-1]['new']['asc'] = a
        else: add(MF, ['masses', k, 'season', 'asc'], None, a, 'M39 ' + pg, "'Tempore Ascens. secundum Alleluia' (seen on the scan)", op='add')
# C75s De Spiritu Sancto, p. 51* (pdf 394): 'Tempore Paschali Alleluia, alleluia. V. Ps. 103 Emitte Spiritum ... Alleluia. V. Veni Sancte Spiritus'
add(MF, ['masses', 'C75s', 'season', 'pasch'] if M['C75s'].get('season') is not None else ['masses', 'C75s', 'season'], None,
    {'al': [{'id': 6596, 'm39': 'p. 51*'}, {'id': 6443, 'm39': 'p. 51*'}]} if M['C75s'].get('season') is not None else {'pasch': {'al': [{'id': 6596, 'm39': 'p. 51*'}, {'id': 6443, 'm39': 'p. 51*'}]}},
    'M39 p. 51* (pdf 394)', "'Tempore Paschali Alleluia, alleluia. V. Ps. 103 Emitte Spiritum ... Alleluia. V. VENI SANCTE SPIRITUS' (seen on the scan): 6596 (G50 p. 249), 6443", op='add')
# (4) Ascension sets with two items -> the Ascension verse alone (massParts takes se.asc.al[0])
for k, m in M.items():
    a = ((m.get('season') or {}).get('asc') or {}).get('al') or []
    if len(a) > 1:
        assert a[-1]['id'] in (5526, 5352), k
        add(MF, ['masses', k, 'season', 'asc', 'al'], a, [a[-1]], 'js/app.js massParts (Tempore Ascensionis)',
            "the second Alleluia from the Ascension to Pentecost is se.asc.al[0]: with [first, Ascension verse] the Mass's own Alleluia was sung twice; keep the Ascension verse alone (same chant, form only)")
json.dump(E, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(E), 'entries')
