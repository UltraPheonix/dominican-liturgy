# resolutions for the non-matching prayers (differs list 0-39): 'dm' = the 1959 text stands (the Latin difference is OCR or does not
# touch the English); otherwise the 1959 wording adapted to the 1939 Latin (labelled AI translation, RULINGS 28 Nov 08:45)
R1 = {
 'orations|Dec24|or': 'dm', 'orations|Dec25_2|se': 'dm', 'orations|Nat1|se': 'dm', 'orations|Epi1|or': 'dm', 'orations|Quad5t|sp': 'dm',
 'orations|Pent11|se': 'dm', 'orations|C30s|or': 'dm', 'orations|C93s|or': 'dm', 'orations|S0127|pc': 'dm',
 'orations|5a|pc': "We beseech You, almighty God, that we who have received the heavenly food may by it be strengthened against all ills: through our Lord.",
 'orations|Quad6t|se': "May these sacrifices, we beseech You, O Lord, which are begun with wholesome fasts, the more abundantly restore us: through our Lord.",
 'orations|EmbFriSept|se': "May the gifts of our fast be pleasing to You, O Lord, we pray; that their atonement may make us worthy of Your grace, and lead us to Your eternal promises: through our Lord.",
 'orations|Pent23|or': "O Lord, we beseech You, absolve Your people from their offences, that through Your bountiful goodness we may be delivered from the bands of our sins, which in our frailty we have committed: through our Lord.",
 'orations|C30s|pc': "Grant, we beseech You, almighty God, that giving thanks for Your gifts received, we may, through the prayers of blessed N., Your confessor and bishop, welcome gifts still greater: through our Lord.",
 'orations|C45s|se': "Receive, O Lord, the gifts which we offer on this the feast day of blessed N., Your virgin and martyr, in whose patronage we place our hopes of deliverance: through our Lord.",
 'orations|C48s|se': "Graciously accept, O Lord, the victim which we offer to You; and at the pleading of blessed N., Your virgin and martyr, loosen us from the bonds of our sins: through our Lord.",
 'orations|C75s|or': "O God, who instructed the hearts of the faithful by the light of the Holy Spirit; grant that by the same Holy Spirit we may always be truly wise and rejoice in His consolation: through our Lord.",
 'orations|C76s|or': "O God, who instructed the hearts of the faithful by the light of the Holy Spirit; grant that by the same Holy Spirit we may always be truly wise and rejoice in His consolation: through our Lord.",
 'orations|S0114|or': "O God, who gave to Your people blessed Hilary as a minister of eternal salvation; grant, we beseech You, that he whom we had on earth as a teacher of life, we may deserve to have as an intercessor in heaven: through our Lord.",
 'orations|S0114|se': "O almighty and eternal God, through the intercession of blessed Hilary, Your confessor and doctor, let these gifts offered to Your majesty, be profitable for our eternal salvation: through our Lord.",
 'orations|S0114|pc': "We have now received the sacraments of our salvation, almighty God; grant, we beseech You, that by the prayer of blessed Hilary, Your confessor and doctor, in whose honor we have offered them to Your majesty we may be strengthened in every place: through our Lord.",
 'orations|S0117|or': "Let the intercession of the blessed abbot Anthony, commend us, we pray You, O Lord, so that what we cannot gain by our own merits, we may obtain by his patronage: through our Lord.",
 'orations|S0117|se': "Let the holy abbot Anthony, we beseech You, O Lord, obtain, that the victims laid on this altar may further our salvation: through our Lord.",
 'orations|S0117|pc': "May we be shielded, O Lord, by receiving Your sacrament and by the intercession of the blessed abbot Anthony, so that we may realize the great deeds of his life, and obtain the help of his intercession: through our Lord.",
 'orations|S0121|or': "Almighty and everlasting God, who chooses the weak things of the world to confound the strong, mercifully grant, that we who keep the feast of blessed Agnes, Your virgin and martyr, may feel the might of her pleading before You: through our Lord.",
 'orations|S0121|se': "Graciously accept, O Lord, the victim which we offer to You; and at the pleading of blessed Agnes, Your virgin and martyr, loosen us from the bonds of our sins: through our Lord.",
 'orations|S0129|se': "O almighty and eternal God, through the intercession of blessed Francis, Your bishop and doctor, let these gifts offered to Your majesty, be profitable for our eternal salvation: through our Lord.",
 'orations|S0129|pc': "We have now received the sacraments of our salvation, almighty God; grant, we beseech You, that by the prayer of blessed Francis, Your bishop and doctor, in whose honor we have offered them to Your majesty we may be strengthened in every place: through our Lord.",
 'orations|S0208|pc': "We beseech You, almighty God, that we who have received this heavenly food may, through the intercession of blessed John, Your confessor, be shielded from all ills: through our Lord.",
 'orations|S0308|pc': "We beseech You, almighty God, that we who have received this heavenly food may, through the intercession of blessed John, Your confessor, be shielded from all ills: through our Lord.",
 'orations|S0223|se': "O almighty and eternal God, through the intercession of blessed Peter, Your confessor and doctor, let these gifts offered to Your majesty, be profitable for our eternal salvation: through our Lord.",
 'orations|S0223|pc': "We have now received the sacraments of our salvation, almighty God; grant, we beseech You, that by the prayer of blessed Peter, Your confessor and doctor, in whose honor we have offered them to Your majesty we may be strengthened in every place: through our Lord.",
 'orations|S0402|or': "O God, the exaltation of the lowly, who have crowned blessed Francis, Your confessor, with the glory of the saints; grant, we beseech You, that through his merits and example we may happily reach the rewards promised to the humble: through our Lord.",
 'orations|S0404|or': "O God, who gave to Your people blessed Isidore as a minister of eternal salvation; grant, we beseech You, that he whom we had on earth as a teacher of life, we may deserve to have as an intercessor in heaven: through our Lord.",
 'orations|S0404|se': "O almighty and eternal God, through the intercession of blessed Isidore, Your bishop and doctor, let these gifts offered to Your majesty, be profitable for our eternal salvation: through our Lord.",
 'orations|S0404|pc': "We have now received the sacraments of our salvation, almighty God; grant, we beseech You, that by the prayer of blessed Isidore, Your bishop and doctor, in whose honor we have offered them to Your majesty we may be strengthened in every place: through our Lord.",
}
def _doc(n, t):   # Common of Doctors (1959 Common No. 12): name and title for N.
    return {
     'or': f"O God, who gave to Your people blessed {n} as a minister of eternal salvation; grant, we beseech You, that he whom we had on earth as a teacher of life, we may deserve to have as an intercessor in heaven: through our Lord.",
     'se': f"O almighty and eternal God, through the intercession of blessed {n}, Your {t} and doctor, let these gifts offered to Your majesty, be profitable for our eternal salvation: through our Lord.",
     'pc': f"We have now received the sacraments of our salvation, almighty God; grant, we beseech You, that by the prayer of blessed {n}, Your {t} and doctor, in whose honor we have offered them to Your majesty we may be strengthened in every place: through our Lord."}
for k, n, t, fs in (('S0421', 'Anselm', 'bishop', 'or se pc'), ('S0527', 'Bede', 'confessor', 'se pc'), ('S0618', 'Ephrem', 'confessor', 'se pc'),
                    ('S0820', 'Bernard', 'confessor', 'or se pc'), ('S1124', 'John', 'confessor', 'se pc'), ('S0714', 'Bonaventure', 'bishop', 'or')):
    for f in fs.split(): R1['orations|%s|%s' % (k, f)] = _doc(n, t)[f]
JP = "Graciously accept, O Lord, the victim offered to You through the merits of Your holy martyrs, John and Paul; and grant that it may be for us a never-failing help: through our Lord."
AND = {'or': "We beseech You, almighty God, that blessed Andrew, Your apostle, whose feast we anticipate, may implore for us Your aid; that being loosed from our sins we may also be freed from all dangers: through our Lord.",
       'se': "We offer this gift to be sacrificed to You, O Lord, whereby while recalling the feast day of the blessed Andrew, Your apostle, we also beseech the cleansing of our souls: through our Lord.",
       'pc': "Having received this sacrament, O Lord, we humbly pray that at the pleading of blessed Andrew, Your apostle, all that we do in honor of his passion may avail for our healing: through our Lord."}
STE = "Grant us, we beseech You O Lord, to imitate what we praise, that we may learn to love even our enemies; since we are keeping his feast who could pray even for his persecutors, our Lord Jesus Christ, Your Son: who lives and reigns with You."
IHM = "Almighty and everlasting God, who in the heart of the blessed virgin Mary, prepared a dwelling-place worthy of the Holy Spirit; mercifully grant, that devoutly celebrating the feast of this same immaculate heart, we may be enabled to live after Your own heart: through our Lord."
R1.update({
 'orations|Epi2|pc': "Increase within us, O Lord, we beseech You, the working of Your power, that nourished by Your divine sacraments, we may, by Your grace, be made ready to lay hold on what they promise: through our Lord.",
 'orations|S0515|pc': "We beseech You, almighty God, that we who have received this heavenly food may, through the intercession of blessed John, Your confessor, be shielded from all ills: through our Lord.",
 'orations|S1006|pc': "We beseech You, almighty God, that we who have received this heavenly food may, through the intercession of blessed Bruno, Your confessor, be shielded from all ills: through our Lord.",
 'orations|S0626|se': JP, 'orations|G499|se': JP,
 'orations|S0712|or': "Let the intercession of the blessed abbot John, commend us, we pray You, O Lord, so that what we cannot gain by our own merits, we may obtain by his patronage: through our Lord.",
 'orations|S0712|pc': "May we be shielded, O Lord, by receiving Your sacrament and by the intercession of the blessed abbot John, so that we may realize the great deeds of his life, and obtain the help of his intercession: through our Lord.",
 'orations|S0822|or': IHM, 'orations|G555|or': IHM, 'orations|S0927|se': 'dm', 'orations|S1003|pc': 'dm', 'orations|S1204|or': 'dm', 'orations|S0118|or': 'dm',
 'orations|S1130|or': "We humbly entreat Your majesty, O Lord, that even as blessed Andrew, Your apostle, was a preacher and ruler in Your Church, so he may be our constant advocate before You: through our Lord.",
 'orations|S1117|or': "Grant, we beseech You, almighty God, that the venerable solemnity of blessed Gregory, Your confessor and bishop, may further our love and salvation: through our Lord.",
 'orations|S1117|pc': "Grant, we beseech You, almighty God, that giving thanks for Your gifts, we may, through the prayers of blessed Gregory, Your confessor and bishop, welcome gifts still greater: through our Lord.",
 'orations|S1122|or': "O God, You gladden us by the yearly feast of blessed Cecilia, Your virgin and martyr; grant that while we honor her with solemn rite, we may imitate the example of her holy life: through our Lord.",
 'orations|S1213|or': "Graciously hear us, O God of our salvation, that even as the feast of the blessed Lucy Your virgin and martyr makes us happier, so the fruit of her holy devotion may make us wiser: through our Lord.",
 'orations|S1226|or': STE, 'orations|G385|or': STE,
 'orations|G369|or': AND['or'], 'orations|G369|se': AND['se'], 'orations|G369|pc': AND['pc'],
 'orations|G491|or': "O God, who, year by year, gladden us by the solemn feast of Your holy martyrs, Gervase and Protase; mercifully grant that as we rejoice in their merits, we may be enkindled by their example: through our Lord.",
 'orations|G491|se': "Hallow, O Lord, the gifts we dedicate to You, and, appeased by the same, through the intercession of Your holy martyrs, Gervase and Protase, mercifully look upon us: through our Lord.",
 'orations|G502|pc': "O God, maker and lover of peace, to know You is to live, to serve You is to reign; in all assaults be the shield of those who pray to You; that we who trust in Your safekeeping may, through the intercession of blessed Irenaeus, Your martyr and bishop, fear no weapons of the foe: through our Lord.",
 'orations|G515|se': "We offer You, O Lord, our prayers and gifts; and that they may be worthy of Your sight, may we be helped by the prayers of Your apostles Peter and Paul: through our Lord.",
 'orations|S1112|se': "We offer You, O Lord, the gifts of our devotion; may they be pleasing to You for the honor of all the just, and, by Your mercy, be made helpful to us: through our Lord.",
 'orations|S0201|pc': "Refreshed by partaking of this sacred gift, O Lord our God, we pray You that we may be sensible of its effects, by the intercession of blessed Ignatius, Your martyr and bishop, whose feast we celebrate: through our Lord.",
 'orations|S0309|se': "We offer to You, O Lord, the gifts of our devotion, that they may be made pleasing to You and helpful to us by the holy pleading of blessed Frances: through our Lord.",
 'orations|S0309|pc': "We beseech You, O almighty God, that You would, through the intercession of blessed Frances, refresh with heavenly foods those whom You have deigned to teach by these sacred mysteries: through, etc.",
 'orations|S0405|or': "O God, who granted that multitudes of the Gentiles should come to the knowledge of Your name through the wondrous preaching of blessed Vincent, Your confessor; grant, we beseech You, that him whom he foretold on earth as the judge to come, we may be worthy to have as our rewarder in heaven, our Lord Jesus Christ, Your Son: who lives and reigns with You.",
 'orations|S0405|se': "We offer to You, O Lord, these gifts of our love; and that they may be at once pleasing to You and helpful to us, may the blessed Vincent, Your confessor whom Your gifts made glorious before the world, become our devoted advocate with Your loving kindness: through our Lord.",
})
DMSET = {'orations|Epi2|pc', 'orations|S0822|or', 'orations|G555|or', 'orations|S1130|or', 'orations|S0405|se'}   # 1959 text as printed (OCR repaired from the scan)
def _cnp(n): return f"We beseech You, almighty God, that we who have received this heavenly food may, through the intercession of blessed {n}, Your confessor, be shielded from all ills: through our Lord."
def _cnp2(n): return f"We beseech You, almighty God, that we who have received this heavenly food may, through the pleading of blessed {n}, Your confessor, be shielded from all ills: through our Lord."
def _mse(n): return f"Having received our gifts and prayers, O Lord, we beseech You, through the intercession of blessed {n}, Your martyr, to cleanse us by these heavenly mysteries and mercifully to hear our cry: through our Lord."
def _mpc(n): return f"We beseech You, almighty God, that the heavenly food we have received, may, through the intercession of blessed {n}, Your martyr, strengthen us against all ills: through our Lord."
def _vir(n): return {'or': f"Graciously hear us, O God of our salvation; that even as the feast of blessed {n}, Your virgin, makes us happier, so the fruit of her holy devotion may make us wiser: through our Lord."}
def _hol(n): return {'se': f"We offer to You, O Lord, the gifts of our devotion, that they may be made pleasing to You and helpful to us by the holy pleading of blessed {n}: through our Lord.",
                     'pc': f"We beseech You, O almighty God, that You would, through the intercession of blessed {n}, refresh with heavenly foods those whom You have deigned to teach by these sacred mysteries: through, etc."}
def _ath(n): return {'or': f"O God, who gave to Your people blessed {n} as a minister of eternal salvation; grant, we beseech You, that he whom we had on earth as a teacher of life, we may deserve to have as an intercessor in heaven: through our Lord.",
                     'se': f"Almighty and eternal God, through the intercession of blessed {n}, Your confessor and bishop, let these gifts offered to Your majesty, be profitable to our eternal salvation: through our Lord.",
                     'pc': f"We have now received the sacraments of our salvation, almighty God; grant, we beseech You, that by the prayer of blessed {n}, Your confessor and bishop, in whose honor we have offered them to Your majesty, we may be strengthened in every place: through our Lord."}
for k, n in (('S0718', 'Camillus'), ('S0119b', 'Andrew'), ('S0124b', 'Marcolinus'), ('S0514b', 'Giles'), ('S0811b', 'John'), ('S1103b', 'Simon'), ('S1114b', 'John')):
    R1['orations|%s|pc' % k] = _cnp(n)
for k, n in (('S0219b', 'Alvarez'), ('S1216b', 'Sebastian')): R1['orations|%s|pc' % k] = _cnp2(n)
R1['orations|S0926b|pc'] = "We beseech You, almighty God, that we who have received this heavenly food may, through the pleading of blessed Dalmatius, Your confessor, be shielded from all adversity: through our Lord."
R1['orations|S0731|pc'] = "We beseech You, almighty God, that we who have received this heavenly food may, through the pleading of blessed Ignatius, Your confessor, be shielded from all adversity: through our Lord."
for k, n in (('S1119', 'Elizabeth'), ('S1127b', 'Margaret')):
    for f, t in _hol(n).items(): R1['orations|%s|%s' % (k, f)] = t
R1['orations|S1119|or'] = "Enlighten the hearts of Your faithful, God of mercy; and by the glorious pleadings of blessed Elizabeth make us scorn the good things of earth, and ever rejoice in heavenly consolation: through our Lord."
for k, n in (('S0620b', 'Hosanna'), ('S0729', 'Martha')): R1['orations|%s|or' % k] = _vir(n)['or']
for k, n, fs in (('S0509', 'Gregory', 'or se pc'), ('S1207', 'Ambrose', 'or se pc')):
    for f in fs.split(): R1['orations|%s|%s' % (k, f)] = _ath(n)[f]
for f in ('or', 'se', 'pc'): R1['orations|S0411|%s' % f] = _doc('Leo', 'confessor')[f]
R1.update({
 'orations|S0405|pc': "Filled with Your divine gifts, O Lord, we pray you, that through the glorious merits of blessed Vincent, Your confessor, we may feel the desired effect of the saving victim: through our Lord.",
 'orations|S0420|pc': "Now that we are hallowed by the sacrifice of Your most holy body and blood, O Lord, grant that, our course in this life being joyfully ended, we may, at the prayers of the blessed Agnes, a virgin most cherished to You, be worthy to taste eternal gladness: through our Lord.",
 'orations|S0709|se': 'dm', 'orations|S0830|se': 'dm', 'orations|S0921|or': 'dm', 'orations|S1005|or': 'dm', 'orations|S0130b|or': 'dm', 'orations|S0216b|or': 'dm',
 'orations|S0409b|se': 'dm', 'orations|S0520b|or': 'dm', 'orations|S0115|se': 'dm',
 'orations|S1105|pc': "Nourished by this heavenly food, we humbly beseech You, O Lord our God, that through the prayers of blessed Martin, Your confessor, in our behalf, we may always be enabled to keep Your commandments: through our Lord.",
 'orations|S0414b|pc': "Enlighten our hearts, we beseech You, O Lord, with the brightness of Your shining; that being taught by the life-giving word, we may, through the intercession of the blessed Peter, Your confessor, avoid all that is harmful, and do all that is righteous: through our Lord.",
 'orations|S0919|se': "Be appeased, O Lord, by these consecrated gifts, and at the intercession of Your holy martyrs, Januarius and his companions, defend us from all dangers: through our Lord.",
 'orations|S0921|pc': "Having taken Your sacraments, O Lord, we beseech You by the intercession of blessed Matthew, Your apostle and evangelist, that what we celebrate to his honor may avail to our healing: through our Lord.",
 'orations|S1018|pc': "Refreshed by Your heavenly blessing, we humbly beseech You, O Lord, that what we celebrate with our imperfect devotion, we may feel to be worthy through the help of blessed Luke, Your evangelist: through our Lord.",
 'orations|S1106|pc': "We pray You, almighty God, that the solemnity of Your blessed martyrs, Jerome, Valentine, Francis, Hyacinth and their companions, hallowed by this heavenly mystery, may obtain for us the pardon of Your mercy: through our Lord.",
 'orations|S0122|or': "Be near to our prayers, O Lord, that we who know that by our sins we deserve punishment, may be freed through the pleading of blessed Vincent, Your martyr: through our Lord.",
 'orations|S0122|se': _mse('Vincent'), 'orations|S0122|pc': _mpc('Vincent'), 'orations|S0410b|se': _mse('Anthony'), 'orations|S0410b|pc': _mpc('Anthony'),
 'orations|S1211|or': "Grant, we beseech You, almighty God, that the venerable solemnity of blessed Damasus, Your confessor and bishop, may further our love and salvation: through our Lord.",
 'orations|S1211|pc': "Grant, we beseech You, almighty God, that giving thanks for Your gifts, we may, through the prayers of blessed Damasus, Your confessor and bishop, welcome gifts still greater: through our Lord.",
 'orations|S0805|or': "Mercifully hear, O God, the prayers of Your servants, that we who are gathered together on the feast of the virgin mother of God, may through her intercession be delivered by You from the dangers that threaten us: through the same Lord.",
 'orations|S0225b|or': "O God, who made blessed Constantius, Your confessor, glorious among the people by the exercise of prayer and zeal for peace; grant, at his intercession, that walking always in the paths of justice we may reach everlasting peace and glory: through our Lord.",
 'orations|S0703|pc': R1['orations|G502|pc'],
 'orations|S1202|or': "We beseech You, O Lord, that we may obtain forgiveness through blessed Bibiana, Your virgin and martyr, who was ever pleasing to You by the merit of her chastity and the confession of Your power: through our Lord.",
})
DMSET |= {'orations|S1105|pc', 'orations|S0414b|pc'}
def _abb(n): return {'or': f"Let the intercession of the blessed abbot {n}, commend us, we pray You, O Lord, so that what we cannot gain by our own merits, we may obtain by his patronage: through our Lord.",
                     'se': f"Let the holy abbot {n}, we beseech You, O Lord, obtain, that the victims laid on this altar may further our salvation: through our Lord.",
                     'pc': f"May we be shielded, O Lord, by receiving Your sacrament and by the intercession of the blessed abbot {n}, so that we may realize the great deeds of his life, and obtain the help of his intercession: through our Lord."}
def _mb(n): return {'or': f"Grant, we beseech You, almighty God, that we who keep the feast of blessed {n}, Your martyr and bishop, may be aided by his prayers to You: through our Lord.",
                    'pc': f"Refreshed by partaking of this sacred gift, O Lord our God, we pray You that we may be sensible of its effects, by the intercession of blessed {n}, Your martyr and bishop, whose feast we celebrate: through our Lord."}
for k, n, fs in (('S1220', 'Dominic', 'se pc'), ('S0321', 'Benedict', 'or se pc'), ('S0901', 'Giles', 'or se pc')):
    for f in fs.split(): R1['orations|%s|%s' % (k, f)] = _abb(n)[f]
for k, n, fs in (('S0203', 'Blaise', 'or pc'), ('S0525', 'Urban', 'or pc')):
    for f in fs.split(): R1['orations|%s|%s' % (k, f)] = _mb(n)[f]
for f in ('or', 'se', 'pc'): R1['orations|S1129v|%s' % f] = AND[f]
R1['orations|S0721|or'] = _vir('Praxedes')['or']
R1['orations|S0717b|pc'] = _cnp2('Ceslaus')
IHM2 = IHM.replace('immaculate heart', 'most pure heart')
R1.update({
 'orations|S1202|se': "Receive, O Lord, the gifts which we offer on this the feast day of blessed Bibiana, Your virgin and martyr, in whose patronage we place our hopes of deliverance: through our Lord.",
 'orations|S1202|pc': "May the mysteries received, O Lord, be a help to us; and may they, through the intercession of blessed Bibiana, Your virgin and martyr, strengthen us with unfailing protection: through our Lord.",
 'orations|S0910|or': "O God, who give us joy in the triumph of blessed Alphonsus and his companions; grant us, we pray You, through their merits and intercession, the same steadfastness in faith and fruitfulness in works.",
 'orations|C114s|se': "O God, of whose mercy there is no end, favorably receive our humble prayers, and by means of this sacrament of our salvation, grant to the souls of our brethren, sisters, relatives and benefactors, who by Your grace confessed Your holy name, remission of all their sins: through our Lord.",
 'orations|S1113|or': "O God, the Lord of mercies, grant to the souls of Your servants and handmaidens, whose anniversary we are keeping, a place of refreshment, the happiness of rest and the brightness of Your light: through our Lord.",
 'orations|S1113|se': "O Lord, mercifully incline to our supplications for the souls of Your servants and handmaidens, whose anniversary is kept today, for whom we offer to You this sacrifice of praise; that You would be pleased to number them in the fellowship of Your saints: through our Lord.",
 'orations|S1113|pc': "Grant, we beseech You, O Lord, that purified by this sacrifice, the souls of Your servants and handmaidens whose anniversary we keep, may obtain pardon and everlasting rest: through our Lord.",
 'orations|G475|se': 'dm', 'orations|S0513b|se': 'dm', 'orations|S0717b|or': 'dm', 'orations|S0318|or': 'dm', 'orations|C82s|se': 'dm',
 'orations|S0522|or': "Graciously hear, we beseech You, O Lord, the prayer we make on the feast of blessed Servatius, Your confessor and bishop; that by the pleading worth of him who merited to serve You, You may free us from all sins: through our Lord.",
 'orations|S0813|or': "Grant, we beseech You, almighty God, that the venerable solemnity of blessed Hippolytus, Your martyr, and his companions, may further our love and salvation: through our Lord.",
 'orations|S0910_2|or': 'dm',
 'orations|S0922|pc': "Refreshed with Your saving mysteries and joys, we humbly pray You, almighty God, that we may be shielded by the strength of those at whose victories we rejoice: through our Lord.",
 'orations|S1210|se': "Graciously receive the offerings made in this holy house, we beseech You, O Lord, and grant that the merits of the blessed virgin Mary pleading for us, may prove a help to our salvation: through our Lord.",
 'orations|S1207v|pc': "Bestow, O merciful God, strength upon our weakness, that we who anticipate the feast of the Immaculate Conception of the mother of Your Only-begotten Son, may, by the help of her intercession, arise from our iniquities: through the same Lord.",
 'orations|PurCordisBMV|or': IHM2,
 'orations|PurCordisBMV|pc': "Filled with divine gifts, we humbly pray You, O Lord, that as we keep the feast of the most pure heart of the blessed virgin Mary, we may, by her intercession, be withdrawn from present dangers, and drawn to the joys of life everlasting: through our Lord.",
 'memoriae|1104|SS. Vitalis et Agricolæ MM.|pc': 'dm',
 'memoriae|1109|S. Theodori Mart.|pc': "Grant, we beseech You, O Lord, through the intercession of blessed Theodore, Your martyr, that what we have touched with our lips, we may receive with a pure heart: through our Lord.",
 'memoriae|1114|S. Britii Ep. et Conf.|pc': "Grant, we beseech You, almighty God, that giving thanks for Your gifts received we may through the prayers of blessed Brice, Your confessor and bishop, welcome gifts still greater: through our Lord.",
})
DMSET |= {'orations|S0910|or'}
M = 'memoriae|'
def _ger(n): return f"Graciously hear, we beseech You, O Lord, the prayer we make on the feast of blessed {n}, Your confessor and bishop; that by the pleading worth of him who merited to serve You, You may free us from all sins: through our Lord."
def _vmpc(n): return f"May the mysteries received, O Lord, be a help to us; and may they, through the intercession of blessed {n}, Your virgin and martyr, strengthen us with unfailing protection: through our Lord."
R1.update({
 M+'1124|S. Chrysogoni Mart.|or': "Be near to our prayers, O Lord, that we who know that by our sins we deserve punishment, may be freed through the pleading of blessed Chrysogonus, Your martyr: through our Lord.",
 M+'1124|S. Chrysogoni Mart.|se': "Be appeased, O Lord, by these consecrated gifts, and at the intercession of blessed Chrysogonus, Your martyr, defend us from all dangers: through our Lord.",
 M+'0102|Octava S. Stephani Protomartyris|or': "Grant us, we beseech You O Lord, to imitate what we praise, that we may learn to love even our enemies; since we are keeping his feast who could pray even for his persecutors: through our Lord.",
 M+'0114|S. Felicis Presb. et Mart.|se': "Graciously accept, O Lord, the victim offered to You, through the merits of blessed Felix, Your martyr; and grant that it may be for us a never failing support: through our Lord.",
 M+'0114|S. Felicis Presb. et Mart.|pc': "Refreshed by these sacred mysteries of salvation, we beseech You, O Lord, that we may be helped by the prayers of blessed Felix, Your martyr, whose feast we are keeping: through our Lord.",
 M+'0123|S. Emerentianæ Virg. et Mart.|pc': _vmpc('Emerentiana'), M+'0724|S. Christinæ Virg. et Mart.|pc': _vmpc('Christina'),
 M+'0126|S. Polycarpi Ep. et Mart.|pc': "Grant, we beseech You, almighty God, that giving thanks for Your gifts, we may, through the prayers of blessed Polycarp, Your martyr and bishop, welcome gifts still greater: through our Lord.",
 M+'0127|S. Juliani Ep. et Conf.|or': _ger('Julian'), M+'0608|S. Medardi Ep. et Conf.|or': _ger('Medard'),
 M+'0130|S. Martinæ Virg. et Mart.|pc': 'dm', M+'0428|S. Vitalis Mart.|se': 'dm', M+'0822|SS. Timothei et Symphoriani MM.|or': 'dm', M+'0915|S. Nicomedis Mart.|se': 'dm',
 M+'0301|S. Albini Ep. et Conf.|or': "Grant, we beseech You, almighty God, that the venerable solemnity of blessed Albinus, Your confessor and bishop, may further our love and salvation: through our Lord.",
 M+'0428|S. Vitalis Mart.|pc': "Refreshed by partaking of this sacred gift, O Lord our God, we pray that we may be sensible of its effects by the intercession of blessed Vitalis, Your martyr, whose feast we are celebrating: through our Lord.",
 M+'0519|S. Pudentianæ Virg.|or': _vir('Pudentiana')['or'],
 M+'0803|Inventio Corporis S. Stephani Protomartyris|or': "Grant us, we beseech You, O Lord, to imitate what we praise, that we may learn to love even our enemies, since we are keeping the feast of the finding of his body who could pray even for his persecutors, our Lord Jesus Christ, Your Son: who lives and reigns with You.",
 M+'0829|S. Sabinæ Mart.|pc': "Refreshed with the bounty of Your divine gift, we humbly beseech You, O Lord our God, that through the intercession of blessed Sabina, Your martyr, we may ever be quickened by this participation: through our Lord.",
 M+'0916|S. Euphemiæ Virg. et Mart.|or': "Almighty and everlasting God, who chooses the weak things of the world to confound the strong, mercifully grant, that we who keep the feast of blessed Euphemia, Your virgin and martyr, may feel the might of her pleading before You: through our Lord.",
 M+'0916|S. Euphemiæ Virg. et Mart.|se': "Graciously accept, O Lord, the victim which we offer to You; and at the pleading of blessed Euphemia, Your virgin and martyr, loosen us from the bonds of our sins: through our Lord.",
 'addiv|d3|or': "Grant, we beseech You, almighty God, that the examples of Your saints of our Order may spur us onward to a better life; that while we keep their memory we may copy their good deeds: through our Lord.",
 'addiv|d3|se': "We offer to You, O Lord, the gifts of our devotion; may they be pleasing to You for the honor of Your saints of our Order, and may they, by Your mercy, be made to help us: through our Lord.",
 'addiv|d3|pc': "Grant, we beseech You, O Lord, through the intercession of Your saints of our Order, that what we have touched with our lips, we may receive with a pure heart: through our Lord.",
 'addiv|d16|or': "Stretch forth over Your faithful, O Lord, the right hand of Your heavenly help, that seeking You with all their heart they may obtain all they worthily seek: through our Lord.",
 'addiv|d19|se': "Look favorably on these sacrifices, we beseech You, O Lord, that we who pray to be delivered from our own offences, may not be burdened by the offences of others: through our Lord.",
 'addiv|d34|se': "Grant, O most merciful God, that this salutary offering may ever set us free from our own guilt, and make us acceptable to You for obtaining what we ask: through our Lord.",
 'addiv|d36|se': "Grant, we beseech You, almighty and merciful God, that this salutary offering may ever set Your servants free from their own guilt, and preserve them from all adversities: through our Lord.",
 'addiv|d38|or': 'dm',
 'addiv|bvmNat|se': "Having received our gifts and prayers, O Lord, we beseech You, through the intercession of the blessed Mary, Mother of God, to cleanse us by these heavenly mysteries and mercifully to hear our cry: through our Lord.",
 'addiv|defFr|se': R1['orations|C114s|se'],
})
