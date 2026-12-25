"""titles62.py: the English of the titles of lessons, and the places of Scripture written in one way (Latin as in the book of 1962: Hebr. 1; English after the Douay names).
t_en('De libro Génesis') -> 'From the Book of Genesis'; None where the table does not know the title."""
import re, unicodedata
f = lambda t: re.sub(' +', ' ', re.sub('[^a-z ]', ' ', ''.join(c for c in unicodedata.normalize('NFD', t.lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe')) if not unicodedata.combining(c)).replace('j', 'i'))).strip()
BOOK = {'genesis': 'Genesis', 'exodi': 'Exodus', 'levitici': 'Leviticus', 'numeri': 'Numbers', 'iosue': 'Josue', 'iob': 'Job', 'iudith': 'Judith', 'tobiae': 'Tobias', 'sapientiae': 'Wisdom', 'ecclesiastici': 'Ecclesiasticus', 'ecclesiastae': 'Ecclesiastes', 'ecclesiastes': 'Ecclesiastes', 'apocalypsis beati ioannis apostoli': 'the Apocalypse of St. John the Apostle'}
PROPH = {'isaia': 'Isaias', 'isaiae': 'Isaias', 'ieremia': 'Jeremias', 'ieremiae': 'Jeremias', 'ezechiele': 'Ezechiel', 'ezechielis': 'Ezechiel', 'daniele': 'Daniel', 'danielis': 'Daniel', 'osee': 'Osee', 'ioele': 'Joel', 'ioel': 'Joel', 'amos': 'Amos', 'abdias': 'Abdias', 'ionas': 'Jonas', 'michaeas': 'Micheas', 'nahum': 'Nahum', 'habacuc': 'Habacuc', 'sophonias': 'Sophonias', 'aggaeus': 'Aggeus', 'zacharias': 'Zacharias', 'zacharia': 'Zacharias', 'malachias': 'Malachias'}
NUM = {'primo': 'First', 'primus': 'First', 'prima': 'First', 'secundo': 'Second', 'secundus': 'Second', 'secunda': 'Second', 'tertio': 'Third', 'tertius': 'Third', 'quarto': 'Fourth', 'quartus': 'Fourth'}
TO = {'romanos': 'Romans', 'corinthios': 'Corinthians', 'galatas': 'Galatians', 'ephesios': 'Ephesians', 'philippenses': 'Philippians', 'colossenses': 'Colossians', 'thessalonicenses': 'Thessalonians', 'hebraeos': 'Hebrews'}
ONE = {'timotheum': 'Timothy', 'titum': 'Titus', 'philemonem': 'Philemon'}
EV = {'matthaeum': 'Matthew', 'marcum': 'Mark', 'lucam': 'Luke', 'ioannem': 'John'}
ST = {'augustini episcopi': 'St. Augustine, Bishop', 'hieronymi presbyteri': 'St. Jerome, Priest', 'ambrosii episcopi': 'St. Ambrose, Bishop', 'gregorii papae': 'St. Gregory, Pope', 'leonis papae': 'St. Leo, Pope', 'leonis papa': 'St. Leo, Pope', 'bernardi abbatis': 'St. Bernard, Abbot', 'bedae venerabilis presbyteri': 'St. Bede the Venerable, Priest', 'venerabilis bedae presbyteri': 'the Venerable Bede, Priest',
      'ioannis chrysostomi': 'St. John Chrysostom', 'ioannis damasceni': 'St. John Damascene', 'fulgentii episcopi': 'St. Fulgentius, Bishop', 'gregorii nazianzeni': 'St. Gregory Nazianzen', 'hilarii episcopi': 'St. Hilary, Bishop', 'maximi episcopi': 'St. Maximus, Bishop', 'petri chrysologi': 'St. Peter Chrysologus', 'petri canisii presbyteri': 'St. Peter Canisius, Priest', 'epiphanii episcopi': 'St. Epiphanius, Bishop',
      'cyrilli episcopi alexandrini': 'St. Cyril, Bishop of Alexandria', 'germani episcopi': 'St. Germanus, Bishop', 'bonaventurae episcopi': 'St. Bonaventure, Bishop', 'alberti magni episcopi': 'St. Albert the Great, Bishop', 'thomae aquinatis': 'St. Thomas Aquinas', 'basilii episcopi': 'St. Basil, Bishop'}
def t_en(la):
    t = f(la)
    m = re.match(r'(de|incipit liber) actibus apostolorum$|incipit liber actuum apostolorum$', t)
    if m: return ('Here beginneth' if t.startswith('inc') else 'From') + ' the Book of the Acts of the Apostles' if t.startswith('inc') else 'From the Acts of the Apostles'
    if re.match(r'(de|incipiunt) canticis canticorum|incipiunt cantica', t): return 'From the Canticle of Canticles'
    if t == 'de parabolis salomonis': return 'From the Proverbs of Solomon'
    if re.match(r'(de|incipit) lamentatio', t): return ('Here beginneth' if t.startswith('inc') else 'From') + ' the Lamentation of the Prophet Jeremias'
    m = re.match(r'(de libro|incipit liber) (.+)$', t)
    if m:
        a = 'From the ' if m[1] == 'de libro' else 'Here beginneth the '; q = m[2]
        if q in BOOK: return a + ('Book of ' if not BOOK[q].startswith('the Apoc') else 'Book of ') + BOOK[q]
        k = re.match(r'(\w+) (regum|machabaeorum)$', q)
        if k and k[1] in NUM: return a + NUM[k[1]] + ' Book of ' + {'regum': 'Kings', 'machabaeorum': 'Machabees'}[k[2]]
        k = re.match(r'(\w+) prophetae$', q)
        if k and k[1] in PROPH: return a + 'Book of the Prophet ' + PROPH[k[1]]
    m = re.match(r'(de|incipit) (\w+) propheta$', t)
    if m and m[2] in PROPH: return ('From' if m[1] == 'de' else 'Here beginneth') + ' the Prophet ' + PROPH[m[2]]
    m = re.match(r'(de|incipit) epistola (catholica )?(prima |secunda |tertia )?(?:beati (\w+) apostoli ?)?(?:ad (\w+))?$', t)
    if m and (m[4] or m[5]):
        w = {'pauli': 'Paul', 'petri': 'Peter', 'ioannis': 'John', 'iacobi': 'James', 'iudae': 'Jude', None: None}.get(m[4]); n = {'prima ': 'First ', 'secunda ': 'Second ', 'tertia ': 'Third ', None: ''}[m[3]]
        if m[5] and not (m[5] in TO or m[5] in ONE): return None
        return ('From' if m[1] == 'de' else 'Here beginneth') + ' the %s%sEpistle%s%s' % (n, 'Catholic ' if m[2] else '', ' of blessed %s the Apostle' % w if w else '', (' to the ' + TO[m[5]] if m[5] in TO else ' to ' + ONE[m[5]]) if m[5] else '')
    m = re.match(r'lectio sancti evangelii secundum (\w+)$', t)
    if m and m[1] in EV: return 'Lesson from the holy Gospel according to ' + EV[m[1]]
    m = re.match(r'(sermo|homilia|de homilia|de sermone|ex homilia) (?:sancti|s) (.+)$', t)
    if m and m[2] in ST: return {'sermo': 'Sermon of ', 'homilia': 'Homily of ', 'de homilia': 'From a Homily of ', 'ex homilia': 'From a Homily of ', 'de sermone': 'From a Sermon of '}[m[1]] + ST[m[2]]
    return None
# places of Scripture: abbreviation met in the draft -> (Latin of the book, English)
RF = {'Heb': ('Hebr.', 'Heb.'), 'Hebr': ('Hebr.', 'Heb.'), 'Apo': ('Apoc.', 'Apoc.'), 'Ap': ('Apoc.', 'Apoc.'), 'Apoc': ('Apoc.', 'Apoc.'), 'Matt': ('Matth.', 'Matt.'), 'Matth': ('Matth.', 'Matt.'), 'Mc': ('Marc.', 'Mark'), 'Marc': ('Marc.', 'Mark'), 'Luc': ('Luc.', 'Luke'), 'Ioannes': ('Ioann.', 'John'), 'Ioann': ('Ioann.', 'John'), 'Act': ('Act.', 'Acts'), 'Rom': ('Rom.', 'Rom.'),
      '1 Cor': ('1 Cor.', '1 Cor.'), '2 Cor': ('2 Cor.', '2 Cor.'), 'Gal': ('Gal.', 'Gal.'), 'Eph': ('Ephes.', 'Eph.'), 'Phil': ('Philipp.', 'Phil.'), 'Philipp': ('Philipp.', 'Phil.'), 'Col': ('Coloss.', 'Col.'), 'Coloss': ('Coloss.', 'Col.'), '2 Thess': ('2 Thess.', '2 Thess.'), '1 Thess': ('1 Thess.', '1 Thess.'), '1 Tim': ('1 Tim.', '1 Tim.'), '2 Tim': ('2 Tim.', '2 Tim.'), 'Tit': ('Tit.', 'Tit.'), 'Titus': ('Tit.', 'Tit.'),
      '1 Petri': ('1 Petr.', '1 Pet.'), '1 Ioann': ('1 Ioann.', '1 John'), 'Iac': ('Iac.', 'James'), 'Sir': ('Eccli.', 'Ecclus.'), 'Eccli': ('Eccli.', 'Ecclus.'), 'Isa': ('Is.', 'Is.'), 'Is': ('Is.', 'Is.'), 'Ier': ('Ier.', 'Jer.'), 'Lam': ('Lam.', 'Lam.'), 'Ezec': ('Ezech.', 'Ezech.'), 'Dan': ('Dan.', 'Dan.'), 'Zach': ('Zach.', 'Zach.'), 'Mal': ('Malach.', 'Mal.'), 'Hab': ('Habac.', 'Hab.'), 'Sap': ('Sap.', 'Wis.'), 'Prov': ('Prov.', 'Prov.'), 'Cant': ('Cant.', 'Cant.'),
      'Iudith': ('Iudith', 'Judith'), 'Tob': ('Tob.', 'Tob.'), 'Gen': ('Gen.', 'Gen.'), 'Exod': ('Exod.', 'Ex.'), 'Deut': ('Deut.', 'Deut.'), '1 Par': ('1 Par.', '1 Par.'), '3 Reg': ('3 Reg.', '3 Kings')}
RP = re.compile(r'^<r>((?:\d )?[A-Z][a-zæ]+)\.? (\d+)(?:[:,] ?([\d, -]+))?</r>$')
def ref(la):
    """a place of Scripture that stands alone in a line: (Latin, English) or None"""
    m = RP.match(la)
    if not m or m[1] not in RF: return None
    a, e = RF[m[1]]; v = (m[3] or '').strip().replace(' ', '')
    return '<r>%s %s%s</r>' % (a, m[2], ', ' + v if v else ''), '<r>%s %s%s</r>' % (e, m[2], ':' + v if v else '')
