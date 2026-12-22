#!/usr/bin/env python3
"""1954: the Martyrology at Prime, before the Pretiosa: python3 tools/office/martyr54.py (a second run changes nothing)
Book: Martyrologium Sacri Ordinis Fratrum Prædicatorum, Rome 1925 (Theissling). Text: mart25/mart1925.json (join25.py). The entry is the next
day's (p. xxi: "Legitur autem semper præcedenti die Lectio illa, quæ memorias Sanctorum sequentis diei continet, præponendo Kalendas, Nonas, vel
Idus, et quantitatem Lunæ ejusdem sequentis diei"); the movable feasts "post Kalendarum et Lunæ pronuntiationem immediate" (pp. xxi-xxiii);
the close "Et álibi: aliórum plurimórum ...", and the Choir "Deo grátias" (p. xxi). Also in the Triduum (Brev. 1924, rubric on those days:
"Pronuntiatis Luna et quæ de Kalendario et Martyrologio pronuntianda sunt"). The moon: tools/b09/luna1890.py, the same tables.
This copy was brought up to date by hand about 1960: ranks blotted out, so they are left out; its blotted or erased entries are left out and marked
(GAP), never supplied from another book; its additions of after 1954 (Our Lady of the Rosary on 7 Oct., Joseph the Worker, ...) are not taken."""
import datetime, glob, hashlib, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, R + '/tools/b09')
import luna1890
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]; PREP = 'English in preparation'
T = json.load(open(R + '/tools/office/mart25/mart1925.json', encoding='utf-8')); E24 = json.load(open(R + '/tools/office/b24/en24.json', encoding='utf-8'))['lines']
src = open(R + '/tools/b09/build.py', encoding='utf-8').read(); ns = {'datetime': datetime}                     # the words for the moon and the English date, as in the 1909 Office
for a, b in (('LUNAW9 = [', 'MPH9 = None'), ('_ORDEN = [', 'MARTEN9 = {}')): exec(src[src.index(a):src.index(b, src.index(a))], ns)
G1 = ('<n>(Prima commemoratio hujus diei in præparatione.)</n>', '<n>(The first entry of this day: in preparation.)</n>'); GM = ('<n>(Cetera in præparatione.)</n>', '<n>(The rest: in preparation.)</n>')
# what is blotted out or erased in this copy is LEFT OUT and marked, never supplied from another book (Joseph, 22 Dec 2026: "do not mix them up at all"); until v619 it was
# supplied from the Martyrology of 1890. mart1925.json still holds those words: {entry: {paragraph: (Latin that is read on the page, English)}}
GAP = dict({k: {0: G1} for k in ('01-01', '01-02', '01-03', '01-04', '01-05', '01-13', '01-18', '02-22', '05-03', '07-01', '07-06', '07-24', '08-01', '08-11', '08-17', '08-23', '09-04', '09-15',
                                 '09-20', '09-25', '10-27', '10-31', '11-08', '11-16', '11-29', '12-15', '12-20')}, **{
 '05-01': {0: ('Natális beatórum Philíppi et Jacóbi Apostolórum. Ex his Philíppus, cum omnem fere Scýthiam ad Christi fidem convertísset, tandem apud Hierápolim, Asiæ civitátem, cruci affíxus et lapídibus óbrutus, glorióso fine quiévit; Jacóbus vero, qui et frater Dómini légitur et primus Hierosolymórum Epíscopus, e pinna Templi ' + GM[0],
               'The birthday of the blessed Apostles Philip and James. Of these, Philip, when he had converted almost all Scythia to the faith of Christ, at last at Hierapolis, a city of Asia, fastened to a cross and overwhelmed with stones, rested by a glorious end; and James, who is also read of as the brother of the Lord, and was the first Bishop of Jerusalem, from the pinnacle of the Temple ' + GM[1])},          # p. 103 (pdf 68 R)
 '07-10': {0: ('Romæ pássio sanctórum septem Mártyrum fratrum, filiórum sanctæ Felicitátis Mártyris, id est Januárii, Felícis, Philíppi, Silváni, Alexándri, Vitális et Martiális, témpore Antoníni Imperatóris, sub Præfécto Urbis Públio. Ex ipsis vero Januárius, post virgárum vérbera et cárceris maceratiónem, plumbátis occísus; Felix et Philíppus fústibus mactáti; Silvánus præcipítio <n>(in præparatione)</n> Vitális et Martiális capitáli senténtia puníti sunt.',
               'At Rome, the passion of the seven holy Martyrs, brothers, sons of Saint Felicitas, Martyr, that is, Januarius, Felix, Philip, Silvanus, Alexander, Vitalis and Martial, in the time of the Emperor Antoninus, under Publius, Prefect of the City. Of these, Januarius, after beating with rods and wasting in prison, was killed with leaded whips; Felix and Philip were slain with clubs; Silvanus by being thrown headlong <n>(in preparation)</n> Vitalis and Martial were punished by sentence of death.')},   # p. 168 (pdf 101 L)
 '07-29': {2: ('Romæ, via Portuénsi, sanctórum Mártyrum Simplícii, Faustíni et Beatrícis, tempóribus Diocletiáni Imperatóris. ' + GM[0], 'At Rome, on the Way of Porto, the holy Martyrs Simplicius, Faustinus and Beatrice, in the times of the Emperor Diocletian. ' + GM[1])},          # p. 187 (pdf 110 R)
 '11-24': {1: ('<n>(Initium hujus commemorationis in præparatione.)</n> víncula et cárceres pro constantíssima Christi confessióne tolerátos, Aquiléjam, jubénte Diocletiáno, perdúctus, tandem, cæsus cápite et in mare projéctus, martýrium consummávit.',
               '<n>(The beginning of this entry: in preparation.)</n> chains and prisons endured for his most constant confession of Christ, was brought to Aquileia by order of Diocletian, and at last, beheaded and thrown into the sea, completed his martyrdom.')},          # p. 302 (pdf 168 L)
 '12-14': {3: ('<n>(Una commemoratio in præparatione.)</n>', '<n>(One entry: in preparation.)</n>')}})
MOV = [  # (the title of the day in the Office, the announcement, its English, page)
 (r'^SS\. Nominis Jesu', '<n>(Nuntiatio festi sanctissimi Nominis Jesu in præparatione.)</n>', '<n>(The announcement of the feast of the most holy Name of Jesus: in preparation.)</n>', 'erased'),
 (r'^Sanctae Familiae', 'Sanctæ Famíliæ Jesu, Maríæ, Joseph: ex qua Christiánis famíliis sanctíssima proponúntur exémpla, et opportúna invocántur auxília.', 'The Holy Family, Jesus, Mary and Joseph: from which the most holy examples are set before Christian families, and fitting help is invoked.', 'xxi'),
 (r'in Septuagesima', 'Domínica Septuagésimæ, in qua depónitur Cánticum Dómini, Allelúia.', 'Septuagesima Sunday, on which the Song of the Lord, Alleluia, is laid aside.', 'xxii'),
 (r'^Feria IV Cinerum', 'Dies Cínerum et inítium jejúnii sacratíssimæ Quadragésimæ.', 'The Day of Ashes, and the beginning of the fast of most holy Lent.', 'xxii'),
 (r'^Compassio', 'Festum Compassiónis beatíssimæ Vírginis Maríæ.', 'The Feast of the Compassion of the most blessed Virgin Mary.', 'xxii'),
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
    if here.startswith('Dominica Resurrectionis'): L += [C('1546', 'Stant detecto capite.', 'All stand with heads uncovered.'), PASCH, C('1546', 'Sedent.', 'All sit.')]
    if k == '12-25': L.append(C('1347', 'Ad signum Prælati surgunt; Cantor lectionem cantat.', 'At a sign from the Prelate all rise; the Cantor sings the lesson.'))
    L.append(('%s. Luna %s.' % (e['date_line'], ns['lunaw9'](age)), '%s. The %s day of the moon.' % (ns['mart_date_en9'](t), ns['_ORDEN'][age - 1])))
    for rx, la, eng, pg in MOV:
        if re.search(rx, tt): L.append((la, eng)); w.append('the movable feast, %s' % ('erased in our copy' if pg == 'erased' else 'p. ' + pg))
    if d.year == 2027 and k == '03-25': P = P[1:]; w.append('the Annunciation is announced on the day before the feast is kept, 4 April (Cæremoniale, n. 1633)')
    if (d.year, d.month, d.day) == (2027, 4, 4): L += [(T['03-25']['paras'][0], en(T['03-25']['paras'][0])), VENIA]
    for i, p in enumerate(P):
        if i in GAP.get(k, {}): L.append(GAP[k][i]); continue
        for q in re.split(r'(⟪.*?⟫)', p):
            q = q.strip()
            if not q: continue
            if q == '⟪Prosternant se fratres et, facto signo a Prælato, surgant.⟫': L.append(('⟦c⟧<n>Prosternant se Fratres et, facto signo a Prælato, surgant. ⟨1347⟩</n>', '⟦c⟧<n>Let the Friars prostrate, and, when the Prelate has given the sign, let them rise. ⟨1347⟩</n>')); L.append(C('1347', 'Sedent, dum Cantor lectionem prosequitur.', 'All sit while the Cantor continues the lesson.'))
            elif q.startswith('⟪'): L.append(('⟦c⟧<n>%s</n>' % q[1:-1], '⟦c⟧<n>Here in a higher voice, but in the same tone of the lesson, is said:</n>'))
            else: L.append((q, en(q)))
        if k == '03-25' and d.year != 2027 and i == 0: L.append(VENIA)
    L.append(('Et álibi: aliórum plurimórum sanctórum Mártyrum et Confessórum, atque sanctárum Vírginum.', 'And elsewhere, many other holy Martyrs and Confessors, and holy Virgins.')); L.append(('<r>℟.</r> Deo grátias.', '<r>℟.</r> Thanks be to God.'))
    return L, 'Martyrologium O.P. 1925, %s%s%s' % (t.strftime('%-d %B'), '; ' + '; '.join(w) if w else '', '; what is marked is blotted out in our copy' if k in GAP else '')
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
