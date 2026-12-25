#!/usr/bin/env python3
"""1954: the Martyrology at Prime, before the Pretiosa: python3 tools/office/martyr54.py (a second run changes nothing)
Book: Martyrologium Sacri Ordinis Fratrum Prædicatorum, Rome 1925 (Theissling). Text: mart25/mart1925.json (join25.py). The entry is the next
day's (p. xxi: "Legitur autem semper præcedenti die Lectio illa, quæ memorias Sanctorum sequentis diei continet, præponendo Kalendas, Nonas, vel
Idus, et quantitatem Lunæ ejusdem sequentis diei"); the movable feasts "post Kalendarum et Lunæ pronuntiationem immediate" (pp. xxi-xxiii);
the close "Et álibi: aliórum plurimórum ...", and the Choir "Deo grátias" (p. xxi). Also in the Triduum (Brev. 1924, rubric on those days:
"Pronuntiatis Luna et quæ de Kalendario et Martyrologio pronuntianda sunt"). The moon: tools/b09/luna1890.py, the same tables.
This copy was brought up to date by hand about 1960: ranks blotted out, so they are left out; its blotted or erased entries are supplied from
the Martyrology of 1890, the one the 1909 Office reads (SUP; Joseph, 22 Dec 2026, 08:29: "Just use the 1909 those days"), and the source line says so; its additions of after 1954 (Our Lady of the Rosary on 7 Oct., Joseph the Worker, ...) are not taken."""
import datetime, glob, hashlib, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, R + '/tools/b09')
import luna1890
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]; PREP = 'English in preparation'
T = json.load(open(R + '/tools/office/mart25/mart1925.json', encoding='utf-8')); E24 = json.load(open(R + '/tools/office/b24/en24.json', encoding='utf-8'))['lines']
src = open(R + '/tools/b09/build.py', encoding='utf-8').read(); ns = {'datetime': datetime}                     # the words for the moon and the English date, as in the 1909 Office
for a, b in (('LUNAW9 = [', 'MPH9 = None'), ('_ORDEN = [', 'MARTEN9 = {}')): exec(src[src.index(a):src.index(b, src.index(a))], ns)
# misprints of the book corrected, with what the page prints (the entry's own day; read on the page, 22 Dec 2026, wip-qc-1221 reports/revlat)
NOTE = {'03-22': 'the page prints "Narbóne. in Gállia"', '05-16': 'the page prints "Brendáni. Presbýteri" and "virtútibus. in pace"', '08-20': 'the slip prints "fidei integritate"',
        '12-04': 'the page prints "civitátis Epíscopi. ex Ordine"',
        '07-22': 'the words "et Summus Pontifex Ioannes ... declaravit" stand on a typed slip of 1959, pasted into the copy used'}
SUP = dict({k: 'the first entry' for k in ('01-01', '01-05', '01-18', '02-22', '05-03', '08-01', '07-24', '08-23', '09-20', '10-27', '10-31', '11-29', '12-20',
                                              '01-02', '01-03', '01-04', '01-13', '07-01', '07-06', '08-11', '08-17', '09-04', '09-15', '09-25', '11-08', '11-16', '12-15')}, **{'05-01': 'the end of the entry of Saint James',
       '07-10': 'one word of the first entry', '07-29': 'the end of the entry of Saints Simplicius, Faustinus and Beatrice', '11-24': 'the beginning of the entry of Saint Chrysogonus', '12-14': 'the entry of Saint Nicasius', '01-18': 'the first entry and the entry of Saint Prisca'})
MOV = [  # (the title of the day in the Office, the announcement, its English, page)
 (r'^SS\. Nominis Jesu', 'Solémnitas sanctíssimi Nóminis Jesu.', 'The Solemnity of the Most Holy Name of Jesus.', '1890'),
 (r'^Sanctae Familiae', 'Sanctæ Famíliæ Jesu, Maríæ, Joseph: ex qua Christiánis famíliis sanctíssima proponúntur exémpla, et opportúna invocántur auxília.', 'The Holy Family, Jesus, Mary and Joseph: from which the most holy examples are set before Christian families, and fitting help is invoked.', 'xxi'),
 (r'in Septuagesima', 'Domínica Septuagésimæ, in qua depónitur Cánticum Dómini, Allelúia.', 'Septuagesima Sunday, on which the Song of the Lord, Alleluia, is laid aside.', 'xxii'),
 (r'^Feria IV Cinerum', 'Dies Cínerum et inítium jejúnii sacratíssimæ Quadragésimæ.', 'The Day of Ashes, and the beginning of the fast of most holy Lent.', 'xxii'),
 (r'^Compassio', 'Festum Compassiónis beatíssimæ Vírginis Maríæ. Festum Totum Duplex.', 'The Feast of the Compassion of the most blessed Virgin Mary. A wholly double feast.', 'xxii'),
 (r'^Dominica in Ramis', 'Domínica Palmárum, quando Dóminus noster Jesus Christus, juxta Zacharíæ prophetíam, sedens super pullum ásinæ, Jerosólymam intrávit: cui turba cum ramis óbviam venit.', 'Palm Sunday, when our Lord Jesus Christ, according to the prophecy of Zacharias, entered Jerusalem sitting upon the foal of an ass: and the multitude with branches went out to meet him.', 'xxii'),
 (r'^Feria V in Cena', 'Cœna Domínica, quando Christus Jesus, prídie quam pro nostra salúte crucifigerétur, mystéria Córporis et Sánguinis sui discípulis trádidit celebránda.', "The Lord's Supper, when Christ Jesus, the day before he was crucified for our salvation, delivered to his disciples the mysteries of his Body and Blood to be celebrated.", 'xxii'),
 (r'^Ascensio Domini', 'In Monte Olivéti Ascénsio Dómini nostri Jesu Christi.', 'On Mount Olivet, the Ascension of our Lord Jesus Christ.', 'xxiii'),
 (r'^Dominica Pentecostes', 'Dies Pentecóstes, quando Spíritus Sanctus Jerosólymis super discípulos ígneis linguis advénit.', 'The day of Pentecost, when the Holy Ghost came upon the disciples at Jerusalem in tongues of fire.', 'xxiii'),
 (r'^Festum SS\. Trinitatis', 'Festum sanctíssimæ et indivíduæ Trinitátis.', 'The Feast of the most holy and undivided Trinity.', 'xxiii'),
 (r'^Festum SS\. Corporis', 'Festum sanctíssimi Córporis Christi, ab Urbáno Quarto institútum.', 'The Feast of the most holy Body of Christ, instituted by Urban the Fourth.', 'xxiii'),
 (r'^Festum SS\. Cordis', 'Festum sanctíssimi Cordis Jesu.', 'The Feast of the most Sacred Heart of Jesus.', 'xxiii'),
 (r'^SS\. Rosarii', 'Commemorátio sanctæ Maríæ de Victória; quam sanctus Pius Quintus Póntifex Máximus ob insígnem victóriam a Christiánis bello naváli, ejúsdem Dei Genitrícis auxílio, hac ipsa die de Turcis reportátam, quotánnis fíeri instítuit. Gregórius vero Tertiusdécimus ánnuam solemnitátem Rosárii ejúsdem beatíssimæ Vírginis Domínica prima hujus mensis ob eámdem causam celebrándam decrévit.',
  'The Commemoration of Saint Mary of Victory; which Saint Pius the Fifth, Supreme Pontiff, instituted to be made every year on account of the famous victory won this very day over the Turks by the Christians in a naval battle, by the help of the same Mother of God. And Gregory the Thirteenth decreed that for the same cause the yearly solemnity of the Rosary of the same most blessed Virgin be celebrated on the first Sunday of this month.', 'xxiii'),
 (r'Jesu Christi Regis', 'Festum Dómini nostri Jesu Christi Regis.', 'The Feast of our Lord Jesus Christ the King.', 'xxiii')]
PASCH = ('Hac die, quam fecit Dóminus, Solémnitas solemnitátum, et Pascha nostrum: Resurréctio Salvatóris nostri Jesu Christi secúndum carnem.',
         'On this day, which the Lord hath made, the Solemnity of solemnities, and our Pasch: the Resurrection of our Saviour Jesus Christ according to the flesh.')
C = lambda n, la, en, f='c': ('⟦%s⟧<n>%s ⟨%s⟩</n>' % (f, la, n), '⟦%s⟧<n>%s ⟨%s⟩</n>' % (f, en, n))
def key(x):
    import unicodedata
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', ''.join(c for c in unicodedata.normalize('NFD', x.lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe').replace('j', 'i')) if not unicodedata.combining(c)))).strip()
def en(p): e = E24.get('t|' + key(p)); return e['en'] if e else PREP
def title(d):
    f = R + '/data/office/%d/%s.json' % (d.year, d.strftime('%m-%d'))
    return json.load(open(f, encoding='utf-8'))['t'][0] if os.path.exists(f) else ''
def reading(d):
    """Prime of the day d -> [(Latin, English)]"""
    t = d + datetime.timedelta(1); k = t.strftime('%m-%d'); e = T[k]; age = luna1890.age(t); L = [('<h>Martyrologium</h>', '<h>Martyrology</h>')]; P = list(e['paras']); w = []; here, tt = title(d), title(t)
    if here.startswith('Dominica Resurrectionis'): L += [C('1546', 'Stant detecto capite.', 'All stand with heads uncovered.'), PASCH, ('⟦c⟧<n>Deinde pronuntiantur Kalendæ, et Martyrologium sequentis diei.</n>', '⟦c⟧<n>Then the Kalends are announced, and the Martyrology of the following day.</n>'), C('1546', 'Sedent.', 'All sit.')]
    if k == '12-25': L.append(C('1347', 'Ad signum Prælati surgunt; Cantor lectionem cantat.', 'At a sign from the Prelate all rise; the Cantor sings the lesson.'))
    L.append(('%s. Luna %s.' % (e['date_line'], ns['lunaw9'](age)), '%s. The %s day of the moon.' % (ns['mart_date_en9'](t), ns['_ORDEN'][age - 1])))
    for rx, la, eng, pg in MOV:
        if re.search(rx, tt): L.append((la, eng)); w.append('the movable feast, %s' % ('from the Martyrology of 1890, where this copy is erased' if pg == '1890' else 'p. ' + pg))
    if d.year == 2027 and k == '03-25': P = P[1:]; w.append('the Annunciation is announced on the day before the feast is kept, 5 April (Cæremoniale, n. 1633, p. 481)')
    if (d.year, d.month, d.day) == (2027, 4, 5): L += [(T['03-25']['paras'][0], en(T['03-25']['paras'][0])), VENIA]          # "tunc prædicta Lectio Martyrologii cum solemnitate pridie hujus diei erit transferenda" (Cæremoniale, n. 1633, p. 481, image 22 Dec 2026): the 1954 Office keeps the feast on Tuesday 6 April (5 April is S. Vincent Ferrer's)
    for i, p in enumerate(P):
        for q in re.split(r'(⟪.*?⟫)', p):
            q = q.strip()
            if not q: continue
            if q == '⟪Prosternant se fratres et, facto signo a Prælato, surgant.⟫': L.append(('⟦c⟧<n>Prosternant se Fratres et, facto signo a Prælato, surgant. ⟨1347⟩</n>', '⟦c⟧<n>Let the Friars prostrate, and, when the Prelate has given the sign, let them rise. ⟨1347⟩</n>')); L.append(C('1347', 'Sedent, dum Cantor lectionem prosequitur.', 'All sit while the Cantor continues the lesson.'))
            elif q.startswith('⟪'): L.append(('⟦c⟧<n>%s</n>' % q[1:-1], '⟦c⟧<n>Here in a higher voice, but in the same tone of the lesson, is said:</n>'))
            else: L.append((q, en(q)))
        if k == '03-25' and d.year != 2027 and i == 0: L.append(VENIA)
    L.append(('Et álibi: aliórum plurimórum sanctórum Mártyrum et Confessórum, atque sanctárum Vírginum.', 'And elsewhere, very many other holy Martyrs and Confessors, and holy Virgins.')); L.append(('<r>℟.</r> Deo grátias.', '<r>℟.</r> Thanks be to God.'))
    n = NOTE.get(t.strftime('%m-%d')); return L, 'Martyrologium O.P. 1925, %s%s%s' % (t.strftime('%-d %B'), ('; ' + '; '.join(w) if w else '') + ('; ' + n if n else ''), '; %s supplied from the Martyrology of 1890, where this copy is blotted out' % SUP[k] if k in SUP else '')
VENIA = C('792', 'Omnes veniam faciunt, donec Prior signum fecerit.', 'All make the venia, stretched on the ground on the right side, until the Prior gives the sign.')
def main():
    n = 0; no = []
    for f in sorted(glob.glob(R + '/data/office/20??/*.json')):
        d = json.load(open(f, encoding='utf-8'))
        if not d.get('fin'): continue
        B, rows = d['b'], d['h'].get('Prima') or []; day = datetime.date(int(f[-15:-11]), int(f[-10:-8]), int(f[-7:-5]))
        old = [i for i, r in enumerate(rows) if B.get(r[0], '').startswith('<h>Martyrologium</h>')]
        L, src_ = reading(day); la, eng = '\n'.join(a for a, _ in L), '\n'.join(b for _, b in L); i, j = hid(la), hid('en' + eng)
        if len(old) == 1 and rows[old[0]] == [i, j] and (d.get('k') or {}).get(i) == src_: continue
        for i_ in reversed(old): d.get('k', {}).pop(rows[i_][0], None); del rows[i_]
        at = next((i for i, r in enumerate(rows) if B.get(r[0], '').startswith(('<h>Ad Pretiosa', '<n>Pronuntiatis Luna')) or re.match(r'^<r>℣\.</r> Pretiósa', B.get(r[0], ''))), None)
        if at is None: no.append(f[-15:-5]); continue
        B[i] = la; B[j] = eng; rows.insert(at, [i, j]); d.setdefault('k', {})[i] = src_
        use = {x for rs in d['h'].values() for r in rs for x in r if x}; d['b'] = {a: b for a, b in B.items() if a in use}; s = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        if s != open(f, encoding='utf-8').read(): open(f, 'w', encoding='utf-8').write(s); n += 1
    print('martyr54:', n, 'days changed; no place found', no)
if __name__ == '__main__': main()
