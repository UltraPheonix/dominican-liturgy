# Which picture stands on which day, and why (Joseph, 23 Dec 2026, 23:55: "art should be matched to the day the best it can and fit the theme").
# KEY: the Mass of the day (its key on the site) -> picture, reason. Then the days within weeks, then the kinds of saints, then the season.
import re
K = {}
def k(keys, pic, why):
    for x in keys.split(): K[x] = (pic, why)
# ---- Advent and Christmas
k('Adv1', 'met436794', 'The Gospel is the end of the world: “they shall see the Son of man coming in a cloud.”')
k('Adv2', 'cma142476', 'The Gospel is John the Baptist, sending from prison to ask, “Art thou he that art to come?”')
k('Adv3', 'aic105704', 'The Gospel is John the Baptist: “I am the voice of one crying in the wilderness.”')
k('Adv3w', 'cma122338', 'Ember Wednesday: the Gospel is the Annunciation.')
k('Adv3f', 'cma130650', 'Ember Friday: the Gospel is the Visitation.')
k('Adv3s Adv4', 'aic6831', 'The Gospel is the word of the Lord coming to John in the wilderness.')
k('Dec24', 'aic14448', 'The Vigil of the Nativity.')
k('Dec25_1 Dec25_2', 'cma143784', 'The shepherds at the manger.')
k('Dec25_3', 'aic184371', 'The Nativity of the Lord.')
k('S1226 G385', 'aic7579', 'Saint Stephen, stoned outside the city.')
k('S1227 S0506', 'aic68', 'Saint John, Apostle and Evangelist.')
k('S1228', 'cma130386', 'The Holy Innocents, killed by Herod in Bethlehem.')
k('Nat1', 'met466631', 'The Gospel is Simeon and Anna in the temple.')
k('Jan1 Nat2 C50nom', 'met668704', 'The Lord is circumcised, and called Jesus.')
k('Jan5a Epi', 'met437212', 'The Magi adore the Child.')
k('Epi1', 'aic16275', 'The Holy Family.')
k('EpiDom1', 'met437736', 'The Gospel is the Lord, twelve years old, among the doctors in the temple.')
k('S0113 EpiOct', 'cma127746', 'The Gospel is the baptism of the Lord in the Jordan.')
k('Epi2', 'met436801', 'The Gospel is the marriage feast at Cana.')
k('Epi3 Epi3r', 'met372541', 'The Gospel is the leper, and the centurion at Capharnaum.')
k('Epi4 Epi4r', 'met670692', 'The Gospel is the Lord stilling the storm.')
k('Epi5 Epi5r', 'met670695', 'The Gospel is the parable of the weeds among the wheat.')
k('Epi6 Epi6r', 'met670693', 'The Gospel is the parable of the mustard seed; here, the parable of the sower.')
# ---- Septuagesima to Passion Week
k('7a', 'met670694', 'The Gospel is the parable of the workers in the vineyard.')
k('6a', 'met670693', 'The Gospel is the parable of the sower.')
k('5a', 'met436572', 'The Gospel is the blind man healed near Jericho.')
k('5aw', 'aic236975', 'Ash Wednesday: “Remember, man, that thou art dust.”')
k('5ah', 'met372541', 'The Gospel is the centurion: “Lord, I am not worthy.”')
k('5af', 'aic80577', 'The Gospel is from the Sermon on the Mount: “Love your enemies.”')
k('5as', 'aic136062', 'The Gospel is the Lord walking on the water.')
k('Quad1', 'met471907', 'The Gospel is the Lord tempted by the devil.')
k('Quad1m', 'cma130954', 'The Gospel is the Last Judgment: the sheep and the goats.')
k('Quad1t', 'aic48992', 'The Gospel is the Lord driving the money changers from the temple.')
k('Quad1h', 'met670698', 'The Gospel is the woman of Canaan.')
k('Quad1f', 'met633161', 'Ember Friday: the Gospel is the sick man healed at the pool.')
k('Quad1s Quad2', 'aic27576', 'The Gospel is the Transfiguration.')
k('Quad2h', 'cma118679', 'The Gospel is Lazarus and the rich man.')
k('Quad2s', 'nga34956', 'The Gospel is the prodigal son.')
k('Quad3', 'met670700', 'The Gospel is the Lord casting out a devil.')
k('Quad3h', 'met436199', 'The Gospel is the Lord healing the sick at Capharnaum.')
k('Quad3f', 'met702752', 'The Gospel is the woman of Samaria at the well.')
k('Quad3s', 'cma97146', 'The Gospel is the woman taken in adultery.')
k('Quad4', 'met437821', 'The Gospel is the miracle of the loaves.')
k('Quad4m', 'aic48992', 'The Gospel is the Lord driving the sellers from the temple.')
k('Quad4w', 'met436572', 'The Gospel is the man born blind.')
k('Quad4h', 'aic273339', 'The Gospel is the widow’s son raised at Naim.')
k('Quad4f', 'nga1163', 'The Gospel is the raising of Lazarus.')
k('Quad5', 'aic59897', 'Passion Sunday.')
k('Quad5h', 'aic65509', 'The Gospel is the sinful woman in the house of Simon.')
k('Quad5f', 'aic16250', 'The Compassion of Our Lady at the foot of the Cross.')
k('Quad5fe', 'aic234781', 'Friday in Passion Week.')
# ---- Holy Week and Easter
k('Quad6', 'met461036', 'Palm Sunday: the Lord enters Jerusalem.')
k('Quad6m', 'aic80538', 'The Gospel is Mary anointing the Lord’s feet at Bethany.')
k('Quad6t', 'cma108995', 'The Passion according to Saint Mark: the agony in the garden.')
k('Quad6w', 'cma163805', 'The Passion according to Saint Luke: the betrayal of the Lord.')
k('Quad6h', 'aic81782', 'Maundy Thursday: the Lord’s Supper.')
k('Quad6f', 'aic25770', 'Good Friday: the Crucifixion.')
k('Quad6s', 'aic19559', 'Holy Saturday: the Lord in the tomb.')
k('Pasc0', 'cma78982', 'The Resurrection of the Lord.')
k('Pasc0m', 'met437871', 'The Gospel is the supper at Emmaus.')
k('Pasc0t', 'met387433', 'The Gospel is the risen Lord showing his disciples his hands and feet.')
k('Pasc0w', 'met466576', 'The Gospel is the miraculous draught of fishes after the Resurrection.')
k('Pasc0h', 'aic16207', 'The Gospel is the Lord appearing to Mary Magdalene.')
k('Pasc0f', 'cma129798', 'Easter week: the holy women at the empty tomb.')
k('Pasc0s', 'aic87643', 'The Gospel is Peter and John at the empty tomb.')
k('Pasc1', 'met670705', 'The Gospel is Saint Thomas touching the wounds of the Lord.')
k('Pasc2', 'met368563', 'The Gospel is the Good Shepherd.')
k('Pasc3 Pasc5', 'aic31173', 'Eastertide: the risen Lord.')
k('Pasc4', 'aic3852', 'Eastertide: the risen Christ.')
k('Pasc2w', 'aic148802', 'Saint Joseph.')
k('AscVig Asc Pasc6', 'met436835', 'The Ascension of the Lord.')
k('Pasc6s Pent0 Pent0m Pent0t Pent0w Pent0h Pent0f Pent0s', 'aic41217', 'The Holy Ghost comes down upon the Apostles.')
k('C75s', 'aic41217', 'The Holy Ghost comes down upon the Apostles.')
# ---- after Pentecost
k('Pent1 C39trin', 'cma136507', 'The Most Holy Trinity.')
k('CorpusChristi C62s Pent2', 'met437527', 'The Blessed Sacrament.')
k('SCJ C44cor', 'met337750', 'The Sacred Heart of Jesus.')
k('Pent3', 'met382277', 'The Gospel is the lost sheep.')
k('Pent4', 'met632772', 'The Gospel is the miraculous draught of fishes.')
k('Pent5', 'aic80577', 'The Gospel is from the Sermon on the Mount.')
k('Pent6', 'met437821', 'The Gospel is the seven loaves in the desert.')
k('Pent9', 'aic48992', 'The Gospel is the Lord driving the sellers from the temple.')
k('Pent11', 'met670826', 'The Gospel is the deaf-mute: “Ephpheta.”')
k('Pent12', 'met436302', 'The Gospel is the Good Samaritan.')
k('Pent13', 'met633689', 'The Gospel is the ten lepers.')
k('Pent15', 'aic273339', 'The Gospel is the widow’s son raised at Naim.')
k('Pent18', 'met633161', 'The Gospel is the man sick of the palsy.')
k('Pent19', 'met382276', 'The Gospel is the parable of the marriage feast.')
k('Pent22', 'aic29277', 'The Gospel is the tribute money: “Render to Caesar.”')
k('Pent23', 'met198906', 'The Gospel is the daughter of Jairus.')
k('Pent24', 'cma130954', 'The last Sunday: the Gospel is the end of the world.')
k('EmbWedSept', 'met670700', 'Ember Wednesday: the Gospel is the boy with the dumb spirit.')
k('EmbFriSept', 'aic65509', 'Ember Friday: the Gospel is the sinful woman in the house of Simon.')
k('EmbSatSept EmbSatSeptS Pent16 Pent20', 'met436199', 'The Gospel is the Lord healing the sick.')
k('ChristusRex', 'cma124137', 'Our Lord Jesus Christ, King.')
# ---- the saints
k('S0118_2 S0222 G502_3 S0801', 'met458955', 'Saint Peter, with the keys.')
k('S0120', 'aic111660', 'Saint Sebastian.')
k('S0121', 'met471941', 'Saint Agnes, with her lamb.')
k('S0125', 'cma131791', 'Saul, thrown to the ground on the way to Damascus.')
k('S0202', 'met437298', 'The Lord presented in the temple.')
k('S0205', 'aic35229', 'Saint Agatha.')
k('S0224', 'met437678', 'Saint Matthias, Apostle.')
k('S0307', 'met435617', 'Saint Thomas Aquinas at his desk, helped by Saints Peter and Paul.')
k('S0312', 'cma105928', 'Saint Gregory the Great.')
k('S0319 C62jos S0501', 'met459063', 'Saint Joseph with Our Lady and the Child.')
k('S0324 S0325', 'aic16327', 'The angel Gabriel is sent to Our Lady.')
k('S0405', 'met400383', 'Saint Vincent Ferrer, of the Order of Preachers.')
k('S0424', 'aic23354', 'The Crown of Thorns.')
k('S0425', 'met437913', 'Saint Mark, Evangelist.')
k('S0429', 'aic158137', 'Saint Peter Martyr, killed on the road to Milan.')
k('S0430', 'aic25778', 'Saint Catherine of Siena.')
k('S0504', 'aic273339', 'Saint Monica: the Gospel is the widow’s son given back to his mother.')
k('S0511', 'met459003', 'Saint Philip, Apostle.')
k('S0503 S0914 C51cruc', 'aic56133', 'The Holy Cross.')
k('S0508_2', 'cma140149', 'Saint Michael the Archangel.')
k('S0929', 'met437729', 'Saint Michael the Archangel.')
k('S1002 S1024 C61ang', 'cma140149', 'The holy angels: here, Saint Michael.')
k('S0524', 'met435616', 'Our holy father Dominic, raising a young man to life.')
k('S0526', 'met712539', 'Saint Philip Neri.')
k('S0531', 'cma124076', 'Our Lady, crowned Queen of heaven; painted by a friar of the Order.')
k('S0611', 'met437351', 'Saint Barnabas with Saint Paul at Lystra.')
k('G494', 'met458977', 'The angel tells Zachary of the birth of John.')
k('S0624', 'cma148301', 'The birth of John the Baptist: “His name is John.”')
k('S0629 G515 C63pp', 'aic11784', 'Saints Peter and Paul.')
k('S0630 G505', 'met437065', 'Saint Paul.')
k('S0701 C68s C47pass', 'met435760', 'The wounds of the Lord.')
k('S0702', 'cma128075', 'Our Lady visits Elizabeth.')
k('S0722', 'cma153927', 'Saint Mary Magdalene.')
k('S0725', 'cma111479', 'Saint James the Greater, Apostle.')
k('S0816', 'nga56148', 'Saint Joachim: here, Saint Anne with Our Lady and the Child.')
k('S0726', 'met436244', 'Saint Anne, with Our Lady and the Child.')
k('S0729', 'met663122', 'The Lord in the house of Martha and Mary.')
k('S0804 C64dom', 'met467417', 'Our holy father Dominic, holding up the falling church of the Lateran, as Pope Innocent saw him in a dream.')
k('S0925', 'met436054', 'Our holy father Dominic.')
k('S0806', 'aic27576', 'The Transfiguration of the Lord.')
k('S0809v S0810', 'met436990', 'Saint Lawrence on the gridiron.')
k('S0812', 'met437064', 'Saint Clare.')
k('S0814 S0815', 'aic87479', 'The Assumption of Our Lady.')
k('S0817', 'aic16434', 'Saint Hyacinth, with Saint Dominic, before Our Lady.')
k('S0820', 'cma139259', 'Our Lady appears to Saint Bernard.')
k('S0824', 'met437677', 'Saint Bartholomew, Apostle.')
k('S0828', 'cma131667', 'Our holy father Augustine.')
k('S0829', 'aic102090', 'The beheading of John the Baptist.')
k('S0830', 'aic20534', 'Roses, for Saint Rose of Lima.')
k('S0908', 'met435848', 'The birth of Our Lady; painted by a friar of the Order.')
k('S0915', 'aic110673', 'The Seven Sorrows of Our Lady.')
k('S0921', 'met436643', 'Saint Matthew, called from the counting table.')
k('S0920v', 'met436643', 'The Vigil of Saint Matthew.')
k('S0930', 'cma136680', 'Saint Jerome.')
k('S1004 S0917 G587', 'aic100342', 'Our holy father Francis.')
k('S1005', 'met436511', 'Saint Catherine of Siena, whose confessor was Blessed Raymond of Capua.')
k('S1007 C82s', 'met437216', 'The fifteen mysteries of the Rosary.')
k('S1015', 'met771092', 'Saint Teresa of Avila.')
k('S1018', 'aic190405', 'Saint Luke, Evangelist, drawing Our Lady.')
k('S1027v S1028', 'aic18170', 'Saint Simon, Apostle.')
k('S1031v S1101', 'met437607', 'All the saints before the Trinity.')
k('S1102 S1102_2 S1102_3 S1113 C114s C114o C114a C114a2 C114t', 'cma109283', 'The Mass for the Dead: “Requiem æternam.”')
k('S1111', 'aic67362', 'Saint Martin divides his cloak with a beggar.')
k('S1112', 'met232207', 'All the saints of the Order.')
k('S1119', 'met337753', 'Saint Elizabeth of Hungary.')
k('S1121', 'cma136189', 'Our Lady presented in the temple.')
k('S1122', 'met436198', 'Saint Cecilia.')
k('S1125', 'aic100346', 'Saint Catherine of Alexandria.')
k('S1130 S1129v', 'met436577', 'Saint Andrew, with his cross.')
k('S1203', 'met815768', 'Saint Francis Xavier in the Indies.')
k('S1206', 'met459258', 'Saint Nicholas.')
k('S1207', 'cma144588', 'Saint Ambrose.')
k('S1208 S1207v S0211', 'cma135659', 'The Immaculate Conception of Our Lady.')
k('S1213', 'aic35226', 'Saint Lucy.')
k('S1221', 'met387433', 'Saint Thomas, Apostle: “My Lord and my God.”')
k('S1229', 'aic80905', 'Saint Thomas of Canterbury, killed at the altar.')
k('S1231', 'aic54933', 'Pope Saint Sylvester, blessing the Emperor Constantine.')
k('Dedicatio S1109 S1118', 'cma129220', 'The dedication of a church: the Mass at the altar.')
k('C79s C1bvm PurCordisBMV', 'aic16295', 'Our Lady.')
k('C64s', 'aic81782', 'Christ, High Priest.')
k('S0212', 'aic110673', 'The seven founders of the Servants of Mary, who honoured the Sorrows of Our Lady.')
k('S0805', 'aic111456', 'A feast of Our Lady.')
k('S1031', 'met437607', 'The holy relics of the saints.')
k('C104s C76s C85s C89s C93s C110s Litaniis', 'cma129220', 'The Mass at the altar.')
# ---- Saturdays of Our Lady: another picture of her each month
SAT = ['aic16295', 'aic80530', 'aic111456', 'aic16257', 'aic80526', 'aic82511', 'aic16303']
# ---- saints named in a picture, by the name in the calendar
NAMES = [
    (r'Hilar', 'met343309', 'Saint Hilary, on his deathbed.'),
    (r'Francis[ck].{0,4} Sales|de Sales', 'met785996', 'Saint Francis de Sales.'),
    (r'Basil[ií]', 'met439120', 'Saint Basil at the altar.'),
    (r'Henr[iy]c?|Emperor', 'met471933', 'The Emperor Saint Henry.'),
    (r'Ignat\\w+ (of )?Loyola|Ignatii(?!, E|\\s+Ep)', 'nga38454', 'Saint Ignatius of Loyola.'),
    (r'Louis, King|Ludovici Reg|Ludovici, Reg|Louis IX', 'met471218', 'Saint Louis brings the Crown of Thorns to Paris.'),
    (r'Cosm', 'nga41613', 'Saints Cosmas and Damian heal the sick; painted by a friar of the Order.'),
    (r'Bruno', 'nga55244', 'Saint Bruno in the desert.'),
    (r'Birgit', 'nga3808', 'Saint Bridget of Sweden, writing.'),
    (r'Borrom|Caroli E', 'aic223806', 'Saint Charles Borromeo before the relics.'),
    (r'Albert the Great|Alberti Magni', 'met471924', 'Saint Albert the Great preaching.'),
    (r'Blaise|Blasii', 'aic111444', 'Saint Blaise, with Saints Athanasius and Agatha.'),
    (r'St\\. George|Georgii', 'nga28', 'Saint George and the dragon.'),
    (r'Tolentin', 'met458975', 'Saint Nicholas of Tolentino in glory.'),
    (r'Maurit|Mauric|Maurice', 'met439081', 'Saint Maurice, captain of the Theban legion.'),
    (r'Dionysii|Denis', 'cma164432', 'Saint Denis and his companions, killed at Paris.'),
    (r'Remig', 'met437771', 'Saint Remigius at table: the barrel of wine that did not run dry.'),
    (r'Vitus|Viti', 'nga47231', 'Saint Vitus, with Saints Cyprian, Stephen and Cornelius.'),
    (r'Cornelii|Cornelius', 'nga47231', 'Saints Cornelius and Cyprian, with Saints Vitus and Stephen.'),
    (r'St\\. Vincent$|Vincentii (et|M)|Vincentii, M', 'met466580', 'The legend of Saint Vincent of Saragossa.'),
    (r'Januari|Ianuari', 'nga112629', 'The martyrdom of Saint Januarius.'),
    (r'Clement I$|Clementis|St\\. Clement', 'aic85089', 'Saint Clement, Pope and Martyr, above Saints Sebastian and Roch.'),
    (r'Antonii Abb|Antonii, Abb|Anthony, Abbot|Anthony the Abbot|Anthony of Egypt', 'nga436', 'Saint Anthony meets Saint Paul the first hermit.'),
    (r'Pauli .*Erem|Paul the (First )?Hermit', 'nga436', 'Saint Paul the first hermit, met by Saint Anthony.'),
]
# several pictures for the kinds that come back often: another one each time (Joseph, 25 Dec 2026: "get more unique photos and paintings for everything")
POOL = {
    'conf': [('aic80906', 'Of the holy confessors and doctors.'), ('met461011', 'All the saints, praising God.'), ('met437743', 'All the saints, adoring the Trinity.')],
    'bish': [('aic60514', 'Of the holy bishops.'), ('nga41596', 'Of the holy bishops: here, one blessing his people.'), ('cma109029', 'Of the holy bishops.')],
    'virg': [('met437222', 'Of the holy virgins and holy women; here, Saint Ursula and her maidens.'), ('met459582', 'The holy virgins, received at the gate of Paradise.')],
    'opm': [('met232207', 'Martyrs of the Order; here, Our Lady with the Dominican saints.'), ('met32830', 'Martyrs of the Order; here, the first of them, Saint Peter Martyr.'), ('aic158137', 'Martyrs of the Order; here, the first of them, Saint Peter Martyr.')],
    'ops': [('aic85270', 'A holy sister of the Order.'), ('met438022', 'A holy sister of the Order; here, Saint Catherine, exchanging her heart with Christ.'), ('met438021', 'A holy sister of the Order; here, Saint Catherine, betrothed to Christ.'), ('met458974', 'A holy sister of the Order; here, Saint Catherine, receiving the stigmata.')],
    'opc': [('aic25774', 'Of the saints and blessed of the Order; here, with Our Lady and Saint Dominic.'), ('nga33268', 'Of the saints and blessed of the Order; here, six friars before the Nativity.'), ('nga47219', 'Of the saints and blessed of the Order: the tree that grew from Saint Dominic.'), ('nga894', 'Of the saints and blessed of the Order of Preachers.')],
    'pent': [('aic3852', 'The time after Pentecost: Christ teaching and blessing.'), ('met437649', 'The time after Pentecost: Christ blessing.'), ('met436243', 'The time after Pentecost: Christ, the Saviour of the world.'), ('met437061', 'The time after Pentecost: Christ, the Saviour of the world.'), ('nga46166', 'The time after Pentecost: Christ teaching his disciples.')],
    'pasc': [('aic31173', 'Eastertide: the risen Lord.'), ('nga41611', 'Eastertide: the risen Lord.'), ('nga41670', 'Eastertide: the Lord rises from the tomb.')],
    'nat': [('met459007', 'Within the octave of the Nativity.'), ('nga432', 'Within the octave of the Nativity: the shepherds at the manger.'), ('nga33268', 'Within the octave of the Nativity: six friars of the Order before the manger.')],
    'corp': [('met437527', 'The Blessed Sacrament.'), ('nga3973', 'The Blessed Sacrament.'), ('met437722', 'The Blessed Sacrament: the Lord appears to Saint Gregory at the altar.')],
    'lent': [('aic11056', 'Lent: the road to Calvary.'), ('aic234781', 'Lent: the road to Calvary.'), ('nga460', 'Lent: the Lord in his agony.')]}
def pool(k, date, step=1): return POOL[k][(date.toordinal() // step) % len(POOL[k])] if date else POOL[k][0]
def kind(la, en='', date=None):
    """the kind of saint, from the letters after the name in the calendar (M. martyr, V. virgin, E. bishop, C. confessor, D. doctor)"""
    t = la or ''
    for rx, pic, why in NAMES:
        if re.search(rx, t) or re.search(rx, en or ''): return (pic, why)
    op = 'O.P' in t
    if re.search(r'Mariæ Virg|Mariae Virg|B\. ?M\. ?V|Mariæ V\.|Nominis B\. Mariæ', t): return ('aic111456', 'A feast of Our Lady.')
    if op and re.search(r'\bV\.|Vid\.|Matron|Virg', t): return pool('ops', date)
    if op or 'S. P. N. Dominici' in t: return pool('opm' if re.search(r'Mm?\.|Mart', t) else 'opc', date)
    if re.search(r'Virginis|Virginum|Mulieris', t) and 'non Virginis' not in t: return pool('virg', date)
    if re.search(r'\bMm\.|Martyr', t) or re.search(r'\bM\.', t) and not re.search(r'\bV\.', t): return ('met436414', 'Of the holy martyrs.')
    if re.search(r'\bV\.|Virginis|Virginum|Vid\.|Mulieris|Matron', t): return pool('virg', date)
    if re.search(r'\bD\.|Doctor', t): return pool('conf', date)
    if re.search(r'\bE\.|\bP\.|Pontif|Ep\.', t): return pool('bish', date)
    if re.search(r'Abb', t): return ('aic236975', 'Of the holy abbots; here, Saint Jerome in his cell.')
    if re.search(r'Apost', t): return ('aic11784', 'Of the holy Apostles; here, Saints Peter and Paul.')
    if re.search(r'\bC\.|Conf', t): return pool('conf', date)
    return None
def pick(key, la, en, date=None):
    """date: a datetime.date, or None for the Mass by itself"""
    wd = (date.weekday() + 1) % 7 if date else 0     # Sunday 0
    if date and date.month == 12 and 17 <= date.day <= 23 and key.startswith('Adv') and wd and not re.match('Adv3[wfs]', key):
        return ('aic45447', 'From 17 December the O antiphons are sung at Vespers.')
    if date and wd and key == 'Adv1': return ('cma126808', 'Advent: the tree of Jesse, in the first letter of “Aspiciens a longe,” the first responsory of the season.')
    if date and wd and key in ('Adv2', 'Adv3'): return ('aic71543', 'Advent: the prophets foretell his coming.')
    if date and key == 'Dec25_3' and date.day != 25: return pool('nat', date)
    if date and wd and key == 'Dec24' and date.day != 24: return ('aic45447', 'The last days of Advent.')
    if key == 'C79s' and date: return (SAT[(date.month + date.year) % len(SAT)], 'Saturday, the day of Our Lady.')
    if date and wd and key in ('Pasc3', 'Pasc4', 'Pasc5'): return pool('pasc', date)
    if date and key in ('CorpusChristi', 'C62s') and wd != 4: return pool('corp', date)
    if key in K: return K[key]
    if re.match(r'S\d{4}|G\d', key or '') or re.match(r'C\d', key or ''):
        q = kind(la, en, date)
        if q: return q
    if re.match(r'Quad[1-4]', key or ''): return pool('lent', date)
    if re.match(r'Quad[56]', key or ''): return ('aic105719', 'Passiontide.')
    if re.match(r'[567]a', key or ''): return ('aic236975', 'The time before Lent.')
    if re.match(r'Adv', key or ''): return ('aic71543', 'Advent: the prophets foretell his coming.')
    if re.match(r'Nat|Epi|Dec|Jan', key or ''): return ('met459007', 'Christmastide.') if not date else (pool('nat', date)[0], 'Christmastide.')
    if re.match(r'Pasc|Asc', key or ''): return pool('pasc', date)
    if re.match(r'Pent', key or ''): return pool('pent', date)
    return ('aic14691', 'The Mass of the day.')
