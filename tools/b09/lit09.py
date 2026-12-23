#!/usr/bin/env python3
"""The Litanies of the Breviary of 1909 at the end of Compline, whole: of Our Lady (vol. 1 pp. 154-156, pdf 240-242), of the Saints
with Psalm 69, the Preces and Orations (pp. 156-159, pdf 242-245), and 'Ad Disciplinas' (p. 160, pdf 246). Typed from the page images,
22 Dec. 2026. The page shortens the answer from the second invocation on ('ora.', 'oráte.', 'líbera.', 'te rogámus.'): here it is
written out. English: an AI translation (Claude, 2026)."""
import re
ORA, ORT, LIB, TRO = 'ora pro nobis', 'oráte pro nobis', 'líbera nos Dómine', 'te rogámus, audi nos'
E = {ORA: 'pray for us', ORT: 'pray for us', LIB: 'deliver us, O Lord', TRO: 'we beseech thee, hear us', 'miserére nobis': 'have mercy on us'}
def _c(L_):
    """the lines for the choir (⟦c⟧); Dóminus vobíscum of a priest or deacon, Dómine exáudi of another (Breviary, p. 291)"""
    out = []
    for x in L_:
        if re.search(r'Dóminus vobíscum\.$|The Lord be with you\.$|Et cum spíritu tuo\.$|And with thy spirit\.$', x):
            out.append('⟦cs⟧' + x); y = {'Dó': 'Dómine exáudi oratiónem meam.', 'Th': 'O Lord, hear my prayer.', 'Et': 'Et clamor meus ad te véniat.', 'An': 'And let my cry come unto thee.'}[re.sub(r'<r>.*?</r> ', '', x)[:2]]
            out.append('⟦cl⟧' + re.match(r'<r>.*?</r> ', x).group(0) + y)
        else: out.append(('⟦cf⟧' if x.startswith('<n>') else '⟦c⟧') + x)
    # ℣. ℟. of the one, then ℣. ℟. of the other
    i = next((k for k, x in enumerate(out) if x.startswith('⟦cs⟧')), None)
    if i is not None and out[i + 1].startswith('⟦cl⟧'): out[i:i + 4] = [out[i], out[i + 2], out[i + 1], out[i + 3]]
    return out
_p = lambda t: t.replace('ǽ', 'æ')     # as the other texts of the 1909 Office are written
def L(s):
    """'Latin | English | answer' lines"""
    la, en = [], []
    for x in s.strip().split('\n'):
        p = [y.strip() for y in x.split('|')]; a = {'o': ORA, 'O': ORT, 'l': LIB, 't': TRO, 'm': 'miserére nobis'}.get(p[2]) if len(p) > 2 else None
        la.append(p[0] + (', %s.' % a if a else '')); en.append(p[1] + (', %s.' % E[a] if a else ''))
    return la, en
R_ = lambda t: '<r>℟.</r> ' + t
KYR = L('''Kyrie eléison. | Lord, have mercy.
Christe eléison. | Christ, have mercy.
Kyrie eléison. | Lord, have mercy.''')
BVM = L('''Kyrie eléison. | Lord, have mercy.
Christe eléison. | Christ, have mercy.
Kyrie eléison. | Lord, have mercy.
Christe audi nos. | Christ, hear us.
Christe exáudi nos. | Christ, graciously hear us.
Pater de cælis Deus | God the Father of heaven | m
Fili Redémptor mundi Deus | God the Son, Redeemer of the world | m
Spíritus sancte Deus | God the Holy Ghost | m
Sancta Trínitas unus Deus | Holy Trinity, one God | m
Sancta María | Holy Mary | o
Sancta Dei Génitrix | Holy Mother of God | o
Sancta Virgo vírginum | Holy Virgin of virgins | o
Mater Christi | Mother of Christ | o
Mater divínæ grátiæ | Mother of divine grace | o
Mater puríssima | Mother most pure | o
Mater castíssima | Mother most chaste | o
Mater invioláta | Mother inviolate | o
Mater intemeráta | Mother undefiled | o
Mater amábilis | Mother most amiable | o
Mater admirábilis | Mother most admirable | o
Mater boni consílii | Mother of good counsel | o
Mater Creatóris | Mother of the Creator | o
Mater Salvatóris | Mother of the Saviour | o
Virgo prudentíssima | Virgin most prudent | o
Virgo veneránda | Virgin most venerable | o
Virgo prædicánda | Virgin most renowned | o
Virgo potens | Virgin most powerful | o
Virgo clemens | Virgin most merciful | o
Virgo fidélis | Virgin most faithful | o
Spéculum justítiæ | Mirror of justice | o
Sedes sapiéntiæ | Seat of wisdom | o
Causa nostræ lætítiæ | Cause of our joy | o
Vas spirituále | Spiritual vessel | o
Vas honorábile | Vessel of honour | o
Vas insígne devotiónis | Singular vessel of devotion | o
Rosa mystica | Mystical rose | o
Turris Davídica | Tower of David | o
Turris ebúrnea | Tower of ivory | o
Domus áurea | House of gold | o
Fœderis arca | Ark of the covenant | o
Jánua cæli | Gate of heaven | o
Stella matutína | Morning star | o
Salus infirmórum | Health of the sick | o
Refúgium peccatórum | Refuge of sinners | o
Consolátrix afflictórum | Comforter of the afflicted | o
Auxílium Christianórum | Help of Christians | o
Regína Angelórum | Queen of Angels | o
Regína Patriarchárum | Queen of Patriarchs | o
Regína Prophetárum | Queen of Prophets | o
Regína Apostolórum | Queen of Apostles | o
Regína Mártyrum | Queen of Martyrs | o
Regína Confessórum | Queen of Confessors | o
Regína Vírginum | Queen of Virgins | o
Regína Sanctórum ómnium | Queen of all Saints | o
Regína sine labe origináli concépta | Queen conceived without original sin | o
Regína sacratíssimi Rosárii | Queen of the most holy Rosary | o''')
AGN = L('''Agnus Dei, qui tollis peccáta mundi. <r>℟.</r> Parce nobis Dómine. | Lamb of God, who takest away the sins of the world. <r>℟.</r> Spare us, O Lord.
Agnus Dei, qui tollis peccáta mundi. <r>℟.</r> Exáudi nos Dómine. | Lamb of God, who takest away the sins of the world. <r>℟.</r> Graciously hear us, O Lord.
Agnus Dei, qui tollis peccáta mundi. <r>℟.</r> Miserére nobis. | Lamb of God, who takest away the sins of the world. <r>℟.</r> Have mercy on us.''')
REG = ('<r>Ant.</r> Regína cæli lætáre, allelúia: quia quem meruísti portáre, allelúia, resurréxit sicut dixit, allelúia: ora pro nobis Deum, allelúia.',
       '<r>Ant.</r> Queen of heaven, rejoice, alleluia: for he whom thou wast worthy to bear, alleluia, is risen as he said, alleluia: pray for us to God, alleluia.')
def bvm(pasch):
    """the row 'Litaniæ beatæ Mariæ Virginis', every Saturday after the Salve Regína with its versicle and prayer"""
    A, B = (' Allelúia.', ' Alleluia.') if pasch else ('', '')
    la = ['<h>Litaniæ beatæ Mariæ Virginis</h>', '⟦f⟧<n>Omni Sabbato per totum annum, finita Antiphona Salve Regína. cum ℣. Dignáre. et Oratióne Concéde nos., dicuntur Litaniæ beatæ Virginis.</n>'] + BVM[0] + AGN[0] + [
        '⟦f⟧<n>Deinde dicatur Prosa:</n>',
        '<c>I</c>nvioláta, intácta et casta es María,<br> Quæ es effécta fúlgida cæli porta.<br> O mater alma Christi caríssima,<br> Súscipe pia laudum præcónia.<br> Nostra ut pura péctora sint et córpora,<br> Te nunc flágitant devóta corda et ora.<br> Tua per precáta dulcísona,<br> Nobis concédas véniam per sǽcula,<br> O benígna, quæ sola invioláta permansísti.' + A] + ([
        '⟦f⟧<n>Poterit etiam, Tempore Paschali, ubi usus obtinuerit, loco Prosæ Invioláta. dici sequens Antiphona:</n>', REG[0], '⟦f⟧<n>Post Prosam Invioláta. vel Añam Regína cæli. dicatur</n>'] if pasch else []) + [
        '<r>℣.</r> Ora pro nobis sancta Dei Génitrix.' + A, '<r>℟.</r> Ut digni efficiámur promissiónibus Christi.' + A, 'Orémus.',
        '<c>G</c>rátiam tuam, quǽsumus Dómine, méntibus nostris infúnde: ut qui, Angelo nuntiánte, Christi Fílii tui Incarnatiónem cognóvimus, per Passiónem ejus et Crucem ad resurrectiónis glóriam perducámur. Per eúmdem Christum Dóminum nostrum.', '<r>℟.</r> Amen.',
        '⟦f⟧<n>Ubi consuetum fuerit, ℣. Ora pro nobis. et Oratio Grátiam tuam. dicantur immediate post Litanias beatæ Mariæ V. Post Prosam vero Invioláta., vel post Añam Regína cæli., dicatur ℣. Post partum Virgo. cum Oratione Prótege., ut pag. 147:</n>',
        '⟦f⟧<r>℣.</r> Post partum Virgo invioláta permansísti.' + A, '⟦f⟧<r>℟.</r> Dei Génitrix intercéde pro nobis.' + A, '⟦f⟧Orémus.',
        '⟦f⟧Prótege Dómine fámulos tuos subsídiis pacis: et beátæ Maríæ semper Vírginis patrocíniis confidéntes a cunctis hóstibus redde secúros. Per Christum Dóminum nostrum.', '⟦f⟧<r>℟.</r> Amen.',
        '⟦f⟧<n>Postea dicatur Antiphona cum ℣. et Oratione de S. P. Dominico, aut de alio Sancto, et terminetur Completorium more solito.</n>',
        ]
    en = ['<h>Litany of the Blessed Virgin Mary</h>', '⟦f⟧<n>Every Saturday throughout the year, when the antiphon Salve Regína with the ℣. Dignáre and the prayer Concéde nos is ended, the Litany of the Blessed Virgin is said.</n>'] + BVM[1] + AGN[1] + [
        '⟦f⟧<n>Then is said the Prose:</n>',
        'Inviolate, untouched and chaste art thou, Mary,<br> who art become the shining gate of heaven.<br> O kindly Mother, most dear to Christ,<br> receive our loving songs of praise.<br> That our breasts and bodies may be pure,<br> our devoted hearts and mouths now implore thee.<br> By thy sweet-sounding prayers<br> grant us pardon for ever,<br> O gracious one, who alone hast remained inviolate.' + B] + ([
        '⟦f⟧<n>In Paschal time, where the custom has obtained, the following antiphon may be said in place of the Prose Invioláta:</n>', REG[1], '⟦f⟧<n>After the Prose Invioláta or the antiphon Regína cæli is said</n>'] if pasch else []) + [
        '<r>℣.</r> Pray for us, O holy Mother of God.' + B, '<r>℟.</r> That we may be made worthy of the promises of Christ.' + B, 'Let us pray.',
        'Pour forth, we beseech thee, O Lord, thy grace into our hearts: that we, to whom the Incarnation of Christ thy Son was made known by the message of an Angel, may by his Passion and Cross be brought to the glory of the resurrection. Through the same Christ our Lord.', '<r>℟.</r> Amen.',
        '⟦f⟧<n>Where it is the custom, the ℣. Ora pro nobis and the prayer Grátiam tuam are said immediately after the Litany of the Blessed Virgin Mary. But after the Prose Invioláta, or after the antiphon Regína cæli, is said the ℣. Post partum Virgo with the prayer Prótege, as on p. 147:</n>',
        '⟦f⟧<r>℣.</r> After childbirth thou didst remain a virgin inviolate.' + B, '⟦f⟧<r>℟.</r> O Mother of God, intercede for us.' + B, '⟦f⟧Let us pray.',
        '⟦f⟧Protect, O Lord, thy servants with the helps of peace: and as they trust in the patronage of blessed Mary ever Virgin, make them secure from all enemies. Through Christ our Lord.', '⟦f⟧<r>℟.</r> Amen.',
        '⟦f⟧<n>Afterwards is said the antiphon with its ℣. and the prayer of our holy Father Dominic, or of another Saint, and Compline is ended in the usual way.</n>',
        ]
    return _p('\n'.join(la)), '\n'.join(en)
SS = L('''Kyrie eléison. <r>℟.</r> Kyrie eléison. | Lord, have mercy. <r>℟.</r> Lord, have mercy.
Christe eléison. <r>℟.</r> Christe eléison. | Christ, have mercy. <r>℟.</r> Christ, have mercy.
Kyrie eléison. <r>℟.</r> Kyrie eléison. | Lord, have mercy. <r>℟.</r> Lord, have mercy.
Christe audi nos. <r>℟.</r> Christe exáudi nos. | Christ, hear us. <r>℟.</r> Christ, graciously hear us.
Pater de cælis Deus | God the Father of heaven | m
<n>Repetatur a Choro:</n> Pater de cælis Deus | <n>The choir repeats:</n> God the Father of heaven | m
Fili Redémptor mundi Deus, miserére nobis. <r>℟.</r> Fili Redémptor mundi Deus | God the Son, Redeemer of the world, have mercy on us. <r>℟.</r> God the Son, Redeemer of the world | m
Spíritus sancte Deus, miserére nobis. <r>℟.</r> Spíritus sancte Deus | God the Holy Ghost, have mercy on us. <r>℟.</r> God the Holy Ghost | m
Sancta Trínitas unus Deus, miserére nobis. <r>℟.</r> Sancta Trínitas unus Deus | Holy Trinity, one God, have mercy on us. <r>℟.</r> Holy Trinity, one God | m
Sancta María, <r>℟.</r> Ora pro nobis. | Holy Mary, <r>℟.</r> Pray for us.
Sancta Dei Génitrix | Holy Mother of God | o
Sancta Virgo vírginum | Holy Virgin of virgins | o
Sancte Míchael | Saint Michael | o
Sancte Gábriel | Saint Gabriel | o
Sancte Ráphael | Saint Raphael | o
Omnes sancti Angeli, et Archángeli | All ye holy Angels and Archangels | O
Omnes sancti beatórum Spirítuum órdines | All ye holy orders of blessed Spirits | O
Sancte Joánnes Baptísta | Saint John the Baptist | o
Sancte Joseph | Saint Joseph | o
Omnes sancti Patriárchæ et Prophétæ | All ye holy Patriarchs and Prophets | O
Sancte Petre | Saint Peter | o
Sancte Paule | Saint Paul | o
Sancte Andréa | Saint Andrew | o
Sancte Jacóbe | Saint James | o
Sancte Joánnes | Saint John | o
Sancte Thoma | Saint Thomas | o
Sancte Jacóbe | Saint James | o
Sancte Philíppe | Saint Philip | o
Sancte Bartholomæe | Saint Bartholomew | o
Sancte Matthæe | Saint Matthew | o
Sancte Simon | Saint Simon | o
Sancte Thaddæe | Saint Thaddeus | o
Sancte Mathía | Saint Matthias | o
Sancte Bárnaba | Saint Barnabas | o
Sancte Marce | Saint Mark | o
Sancte Luca | Saint Luke | o
Omnes sancti Discípuli Dómini | All ye holy Disciples of the Lord | O
Omnes sancti Innocéntes | All ye holy Innocents | O
Sancte Stéphane | Saint Stephen | o
Sancte Clemens | Saint Clement | o
Sancte Cornéli | Saint Cornelius | o
Sancte Cypriáne | Saint Cyprian | o
Sancte Laurénti | Saint Lawrence | o
Sancte Vincénti | Saint Vincent | o
Sancte Dionysi cum Sóciis tuis | Saint Denis with thy Companions | o
Sancte Mauríti cum Sóciis tuis | Saint Maurice with thy Companions | o
Sancte Januári cum Sóciis tuis | Saint Januarius with thy Companions | o
Sancti Fabiáne et Sebastiáne | Saints Fabian and Sebastian | O
Sancti Cosma et Damiáne | Saints Cosmas and Damian | O
Sancte Thoma | Saint Thomas | o
Sancte Petre | Saint Peter | o
Sancte Joánnes cum Sóciis tuis | Saint John with thy Companions | o
Omnes sancti Mártyres | All ye holy Martyrs | O
Sancte Silvéster | Saint Silvester | o
Sancte Gregóri | Saint Gregory | o
Sancte Pie | Saint Pius | o
Sancte Ambrósi | Saint Ambrose | o
Sancte Augustíne | Saint Augustine | o
Sancte Hierónyme | Saint Jerome | o
Sancte Hilári | Saint Hilary | o
Sancte Martíne | Saint Martin | o
Sancte Nicoláe | Saint Nicholas | o
Sancte Antoníne | Saint Antoninus | o
Sancte Pater Domínice | Holy Father Dominic | o
Sancte Pater Domínice | Holy Father Dominic | o
Sancte Thoma | Saint Thomas | o
Sancte Vincénti | Saint Vincent | o
Sancte Hyacínthe | Saint Hyacinth | o
Sancte Raymúnde | Saint Raymund | o
Sancte Ludovíce | Saint Louis | o
Sancte Antóni | Saint Antony | o
Sancte Benedícte | Saint Benedict | o
Sancte Bernárde | Saint Bernard | o
Sancte Francísce | Saint Francis | o
Omnes sancti Confessóres | All ye holy Confessors | O
Sancta Anna | Saint Anne | o
Sancta María Magdaléna | Saint Mary Magdalen | o
Sancta Martha | Saint Martha | o
Sancta Felícitas | Saint Felicity | o
Sancta Perpétua | Saint Perpetua | o
Sancta Agatha | Saint Agatha | o
Sancta Lucía | Saint Lucy | o
Sancta Agnes | Saint Agnes | o
Sancta Cæcília | Saint Cecilia | o
Sancta Catharína | Saint Catherine | o
Sancta Margaríta | Saint Margaret | o
Sancta Ursula cum Sodálibus tuis | Saint Ursula with thy Companions | o
Sancta Catharína | Saint Catherine | o
Sancta Rosa | Saint Rose | o
Sancta Agnes | Saint Agnes | o
Sancta Catharína | Saint Catherine | o
Omnes sanctæ Vírgines et Víduæ | All ye holy Virgins and Widows | O
Omnes Sancti | All ye Saints | O
Propítius esto. <r>℟.</r> Parce nobis Dómine. | Be merciful. <r>℟.</r> Spare us, O Lord.
Propítius esto. <r>℟.</r> Exáudi nos Dómine. | Be merciful. <r>℟.</r> Graciously hear us, O Lord.
A damnatióne perpétua. <r>℟.</r> Líbera nos Dómine. | From everlasting damnation. <r>℟.</r> Deliver us, O Lord.
A subitánea et improvísa morte | From sudden and unlooked-for death | l
Ab imminéntibus peccatórum nostrórum perículis | From the threatening dangers of our sins | l
Ab infestatiónibus dæmonum | From the assaults of devils | l
Ab omni immundítia mentis et córporis | From all uncleanness of mind and body | l
Ab ira, et ódio, et omni mala voluntáte | From anger, and hatred, and all ill will | l
Ab immúndis cogitatiónibus | From unclean thoughts | l
A cæcitáte cordis | From blindness of heart | l
A fúlgure et tempestáte | From lightning and tempest | l
A peste, fame et bello | From plague, famine and war | l
A flagéllo terræmótus | From the scourge of earthquake | l
Ab omni malo | From all evil | l
Per mystérium sanctæ Incarnatiónis tuæ | Through the mystery of thy holy Incarnation | l
Per Passiónem et Crucem tuam | Through thy Passion and Cross | l
Per gloriósam Resurrectiónem tuam | Through thy glorious Resurrection | l
Per admirábilem Ascensiónem tuam | Through thy wonderful Ascension | l
Per grátiam sancti Spíritus Parácliti | Through the grace of the Holy Ghost the Paraclete | l
In die Judícii | In the day of judgment | l
Peccatóres, <r>℟.</r> Te rogámus, audi nos. | We sinners, <r>℟.</r> We beseech thee, hear us.
Ut pacem nobis dones | That thou give us peace | t
Ut misericórdia et píetas tua nos custódiat | That thy mercy and loving-kindness keep us | t
Ut Ecclésiam tuam sanctam régere et conserváre dignéris | That thou vouchsafe to govern and preserve thy holy Church | t
Ut Domnum Apostólicum, et omnes gradus Ecclésiæ in sancta religióne conserváre dignéris | That thou vouchsafe to preserve the lord Apostolic, and all degrees of the Church, in holy religion | t
Ut Epíscopos et Prælátos nostros et cunctas congregatiónes illis commíssas in tuo sancto servítio conserváre dignéris | That thou vouchsafe to preserve our Bishops and Prelates, and all the congregations committed to them, in thy holy service | t
Ut inimícos sanctæ Ecclésiæ humiliáre dignéris | That thou vouchsafe to humble the enemies of holy Church | t
Ut Régibus et Princípibus nostris pacem et veram concórdiam atque victóriam donáre dignéris | That thou vouchsafe to give our Kings and Princes peace and true concord and victory | t
Ut cunctum pópulum christiánum pretióso Sánguine tuo redémptum conserváre dignéris | That thou vouchsafe to preserve all the Christian people, redeemed by thy precious Blood | t
Ut ómnibus benefactóribus nostris sempitérna bona retríbuas | That thou render everlasting good things to all our benefactors | t
Ut ánimas nostras et paréntum nostrórum ab ætérna damnatióne erípias | That thou snatch our souls and those of our parents from eternal damnation | t
Ut fructus terræ dare, et conserváre dignéris | That thou vouchsafe to give and preserve the fruits of the earth | t
Ut óculos misericórdiæ tuæ super nos redúcere dignéris | That thou vouchsafe to turn the eyes of thy mercy again upon us | t
Ut obséquium servitútis nostræ rationábile fácias | That thou make the homage of our service reasonable | t
Ut mentes nostras ad cæléstia desidéria érigas | That thou lift up our minds to heavenly desires | t
Ut misérias páuperum et captivórum intuéri et releváre dignéris | That thou vouchsafe to look upon and relieve the miseries of the poor and of captives | t
Ut loca nostra et omnes habitántes in eis visitáre et consolári dignéris | That thou vouchsafe to visit and console our dwellings and all who live in them | t
Ut civitátem istam et omnem pópulum ejus protégere et conserváre dignéris | That thou vouchsafe to protect and preserve this city and all its people | t
Ut omnes fidéles navigántes et itinerántes ad portum salútis perdúcere dignéris | That thou vouchsafe to bring all the faithful who sail and who journey to the haven of safety | t
Ut reguláribus disciplínis nos instrúere dignéris | That thou vouchsafe to instruct us in the disciplines of the rule | t
Ut ómnibus fidélibus defúnctis réquiem ætérnam dones | That thou give eternal rest to all the faithful departed | t
Ut nos exaudíre dignéris | That thou vouchsafe graciously to hear us | t
Fili Dei | Son of God | t''')
VV = [('Post partum Virgo invioláta permansísti.', 'Dei Génitrix intercéde pro nobis.', 'After childbirth thou didst remain a virgin inviolate.', 'O Mother of God, intercede for us.'),
      ('Ora pro nobis beáte Pater Domínice.', 'Ut digni efficiámur promissiónibus Christi.', 'Pray for us, blessed Father Dominic.', 'That we may be made worthy of the promises of Christ.'),
      ('Sapiéntiam Sanctórum narrent pópuli.', 'Et laudem eórum núntiet ecclésia.', 'Let the peoples tell the wisdom of the Saints.', 'And let the Church declare their praise.'),
      ('Memor esto congregatiónis tuæ.', 'Quam possedísti ab inítio.', 'Remember thy congregation.', 'Which thou hast possessed from the beginning.'),
      ('Salvos fac servos tuos et ancíllas tuas.', 'Deus meus, sperántes in te.', 'Save thy servants and thy handmaids.', 'Who hope in thee, O my God.'),
      ('Esto nobis Dómine turris fortitúdinis.', 'A fácie inimíci.', 'Be unto us, O Lord, a tower of strength.', 'Against the face of the enemy.'),
      ('Fiat pax in virtúte tua.', 'Et abundántia in túrribus tuis.', 'Let peace be in thy strength.', 'And abundance in thy towers.')]
OR = [('Prótege Dómine fámulos tuos subsídiis pacis, et beátæ Maríæ semper Vírginis patrocíniis confidéntes a cunctis hóstibus redde secúros.',
       'Protect, O Lord, thy servants with the helps of peace, and as they trust in the patronage of blessed Mary ever Virgin, make them secure from all enemies.'),
      ('Concéde, quǽsumus omnípotens Deus: ut qui peccatórum nostrórum póndere prémimur, beáti Domínici Confessóris tui, Patris nostri, patrocínio sublevémur.',
       'Grant, we beseech thee, almighty God: that we who are pressed down by the weight of our sins may be lifted up by the patronage of blessed Dominic thy Confessor, our Father.'),
      ('Concéde, quǽsumus omnípotens Deus: ut ad meliórem vitam Sanctórum Ordinis nostri exémpla nos próvocent; quátenus quorum memóriam ágimus étiam actus imitémur.',
       'Grant, we beseech thee, almighty God: that the examples of the Saints of our Order may stir us up to a better life; that we may imitate also the deeds of those whose memory we keep.'),
      ('Ineffábilem misericórdiam tuam Dómine nobis cleménter osténde: ut simul nos et a peccátis ómnibus éxuas, et a pœnis quas pro his merémur erípias.',
       'Show us in thy clemency, O Lord, thy unspeakable mercy: that thou mayest at once strip us of all our sins, and snatch us from the punishments which we deserve for them.'),
      ('Præténde Dómine fámulis et famulábus tuis déxteram cæléstis auxílii: ut te toto corde perquírant, et quæ digne póstulant assequántur.',
       'Stretch forth, O Lord, to thy servants and handmaids the right hand of heavenly help: that they may seek thee with their whole heart, and obtain what they worthily ask.'),
      ('Ecclésiæ tuæ, quǽsumus Dómine, preces placátus admítte: ut destrúctis adversitátibus et erróribus univérsis, secúra tibi sérviat libertáte.',
       'Graciously receive, we beseech thee, O Lord, the prayers of thy Church: that, all adversities and errors being destroyed, she may serve thee in secure liberty.'),
      ('Deus, a quo sancta desidéria, recta consília, et justa sunt ópera: da servis tuis illam, quam mundus dare non potest, pacem: ut et corda nostra mandátis tuis dédita, et hóstium subláta formídine, témpora sint tua protectióne tranquílla. Per Christum Dóminum nostrum.',
       'O God, from whom are holy desires, right counsels and just works: give to thy servants that peace which the world cannot give: that both our hearts may be given to thy commandments, and, the fear of enemies being taken away, our times may be peaceful under thy protection. Through Christ our Lord.')]
PATER = (['<n>Pater noster. secreto.</n>', '<r>℣.</r> Et ne nos indúcas in tentatiónem.', '<r>℟.</r> Sed líbera nos a malo.'], ['<n>Our Father, silently.</n>', '<r>℣.</r> And lead us not into temptation.', '<r>℟.</r> But deliver us from evil.'])
def cap(t): return '<c>%s</c>%s' % (t[0], t[1:])
def saints(psalm, vigil=False, kneel='genuflexis'):
    """after Compline in choir, the evening before a feria: Psalm 69, the Litany of the Saints, the Preces and Orations; vigil: the form without the Litany
    ('In tribus diebus Rogationum (si fiat de Feria) et in Vigilia Pentecostes, in sero præcedenti', p. 159). psalm(lang) = the lines of Psalm 69."""
    G = ('Glória Patri, et Fílio, * et Spirítui Sancto.', 'Sicut erat in princípio, et nunc, et semper, * et in sǽcula sæculórum. Amen.'), ('Glory be to the Father, and to the Son, * and to the Holy Ghost.', 'As it was in the beginning, is now, * and ever shall be, world without end. Amen.')
    if vigil:
        rub = ('In tribus diebus Rogationum (si fiat de Feria) et in Vigilia Pentecostes, in sero præcedenti post Completorium dicitur Psalmus Deus in adjutórium. et statim subditur: Kyrie eléison. Christe eléison. Kyrie eléison., Pater noster. secreto. Et ne nos. ℣. Post partum., cum ceteris ℣℣. et Orationibus ut supra, absque Litaniis, quæ ante Missam sunt cantandæ. (p. 159)',
               'On the three Rogation days (if the Office is of the feria) and on the Vigil of Pentecost, on the evening before, after Compline, the psalm Deus in adjutórium is said, and at once is added: Kyrie eléison. Christe eléison. Kyrie eléison., Our Father, silently. Et ne nos. ℣. Post partum, with the other ℣℣. and the prayers as above, without the Litany, which is to be sung before the Mass. (p. 159)')
    else:
        rub = ('Post Completorium, quantumvis ea die solemne festum fuerit, si nihilominus die sequenti fiat Officium de Feria, legantur in Choro Litaniæ Sanctorum cum Psalmo Deus in adjutórium., Precibus, ℣℣. et Orationibus, exceptis diebus in Rubrica generali § xxxviij. notatis. (p. 156)',
               'After Compline, however solemn a feast that day may have been, if none the less the Office of the following day is of the feria, the Litany of the Saints is read in choir with the psalm Deus in adjutórium, the Preces, ℣℣. and prayers, except on the days noted in the general rubric § XXXVIII. (p. 156)')
    r2 = ('Dum Litaniæ post Completorium recitantur in choro, fratres debent esse genuflexi, aut (si fuerint factæ prostrationes in Vesperis) prostrati, a principio usque ad ultimam Orationem inclusive. Qui autem tunc non fuerint in choro, ad eas recitandas minime teneantur. (§ XXXVIII n. 2)',
          'While the Litany is recited in choir after Compline, the friars must be kneeling, or (if there were prostrations at Vespers) prostrate, from the beginning to the last prayer inclusive. Those who are not then in choir are not at all bound to recite it. (§ XXXVIII n. 2)')
    out = []
    for i, lg in enumerate(('la', 'en')):
        H = [('<h>Litaniæ Sanctorum</h>', '<h>Litany of the Saints</h>'), ('<h>Psalmus Deus in adjutórium cum Precibus</h>', '<h>The psalm Deus in adjutórium with the Preces</h>')][bool(vigil)][i]
        b = ['<n>%s</n>' % rub[i], '<n>%s</n>' % r2[i], '<r>%s</r>' % (('Psalmus 69', 'Psalm 69')[i] if vigil else ('Psalmus 69. dicendus ante Litanias.', 'Psalm 69, to be said before the Litany.')[i])] + psalm(lg) + list(G[i])
        if not vigil: b += SS[i] + AGN[i]
        b += KYR[i] + PATER[i]
        for v in VV: b += ['<r>℣.</r> ' + v[2 * i], '<r>℟.</r> ' + v[2 * i + 1]]
        b += [('<r>℣.</r> Dóminus vobíscum.', '<r>℣.</r> The Lord be with you.')[i], ('<r>℟.</r> Et cum spíritu tuo.', '<r>℟.</r> And with thy spirit.')[i], ('Orémus.', 'Let us pray.')[i]]
        b += [cap(o[0]) if i == 0 else o[1] for o in OR] + ['<r>℟.</r> Amen.']
        out.append('\n'.join([H] + _c(b) + ['⟦af⟧<n>%s</n>' % rub[i], '⟦af⟧<n>%s</n>' % r2[i]]))
    return _p(out[0]), out[1]
def discipline(psalm50):
    """'Ad Disciplinas' (p. 160), in choir, on the evening of a feria"""
    la = ['<n>Quando Disciplinæ recipiendæ fuerint, terminatis Orationibus post Litanias, vel, si hæ dicendæ non sint, terminatis Orationibus post Psalmum Deus in adjutórium., dicatur a Conventu:</n>',
          '<c>C</c>onfíteor Deo omnipoténti, et beátæ Maríæ semper Vírgini, et beáto Domínico Patri nostro, et ómnibus Sanctis, et tibi Pater: quia peccávi nimis cogitatióne, locutióne, ópere et omissióne, mea culpa: precor te oráre pro me.',
          '<n>Subjungat Hebdomadarius:</n>', '<c>M</c>isereátur vestri omnípotens Deus, et dimíttat vobis ómnia peccáta vestra: líberet vos ab omni malo, salvet, et confírmet in omni ópere bono, et perdúcat vos ad vitam ætérnam. <r>℟.</r> Amen.',
          '<n>Deinde Hebdomadarius incipiat Psalmum 50. Miserére mei Deus., pag. 81., qui dicatur alternatim, ita quod Hebdomadarius solus dicat unum Versum, et Conventus alium.</n>', '<r>Psalmus 50</r>'] + psalm50('la') + [
          '<n>Post Psalmum, dicto Glória Patri., subjungatur communiter ab omnibus:</n>', 'Glória Patri, et Fílio, * et Spirítui Sancto.', 'Sicut erat in princípio, et nunc, et semper, * et in sǽcula sæculórum. Amen.', 'Kyrie eléison. Christe eléison. Kyrie eléison.', '<n>Pater noster. secreto. Quo finito, dicat Hebdomadarius:</n>',
          '<r>℣.</r> Et ne nos indúcas in tentatiónem.', '<r>℟.</r> Sed líbera nos a malo.', '<r>℣.</r> Salvos fac servos tuos.', '<r>℟.</r> Deus meus sperántes in te.', '<r>℣.</r> Dóminus vobíscum.', '<r>℟.</r> Et cum spíritu tuo.', 'Orémus.',
          '<c>D</c>eus, cui próprium est miseréri semper et párcere, súscipe deprecatiónem nostram: ut quos delictórum caténa constríngit miserátio tuæ pietátis cleménter absólvat. Per Christum Dóminum nostrum.', '<r>℟.</r> Amen.',
          '<n>Quod si post Completorium Disciplinæ in Choro dari non possint, propter sæculares, dentur in Sacristia vel in Capitulo, aut si tunc fuerit grave impedimentum, relinquantur post Matutinas.</n>',
          '<n>Fratres vero qui Disciplinis non intersunt tenentur recitare Psalmum Miserére. cum Oratione.</n>']
    en = ['<n>When the Discipline is to be received, the prayers after the Litany being ended, or, if this is not to be said, the prayers after the psalm Deus in adjutórium, the Convent says:</n>',
          'I confess to almighty God, and to blessed Mary ever Virgin, and to blessed Dominic our Father, and to all the Saints, and to thee, Father: that I have sinned exceedingly in thought, word, deed and omission, through my fault: I beseech thee to pray for me.',
          '<n>The Hebdomadarian adds:</n>', 'May almighty God have mercy on you, and forgive you all your sins: may he deliver you from all evil, save and confirm you in every good work, and bring you to everlasting life. <r>℟.</r> Amen.',
          '<n>Then the Hebdomadarian begins Psalm 50, Miserére mei Deus, p. 81, which is said alternately, the Hebdomadarian alone saying one verse and the Convent the other.</n>', '<r>Psalm 50</r>'] + psalm50('en') + [
          '<n>After the psalm, when Glory be to the Father has been said, all add together:</n>', 'Glory be to the Father, and to the Son, * and to the Holy Ghost.', 'As it was in the beginning, is now, * and ever shall be, world without end. Amen.', 'Lord, have mercy. Christ, have mercy. Lord, have mercy.', '<n>Our Father, silently. When it is ended, the Hebdomadarian says:</n>',
          '<r>℣.</r> And lead us not into temptation.', '<r>℟.</r> But deliver us from evil.', '<r>℣.</r> Save thy servants.', '<r>℟.</r> Who hope in thee, O my God.', '<r>℣.</r> The Lord be with you.', '<r>℟.</r> And with thy spirit.', 'Let us pray.',
          'O God, whose property is always to have mercy and to spare, receive our petition: that the compassion of thy loving-kindness may in clemency absolve us whom the chain of sins bindeth. Through Christ our Lord.', '<r>℟.</r> Amen.',
          '<n>But if the Discipline cannot be given in choir after Compline on account of seculars, it is given in the Sacristy or in the Chapter-room, or, if there is then a grave hindrance, it is left until after Matins.</n>',
          '<n>The friars who are not present at the Discipline are bound to recite the psalm Miserére with the prayer.</n>']
    last = '⟦af⟧'
    return (_p('\n'.join(['<h>Ad Disciplinas</h>'] + _c(la) + [last + la[0], last + la[-1]])), '\n'.join(['<h>At the Discipline</h>'] + _c(en) + [last + en[0], last + en[-1]]))

HEADS = ('<h>Litaniæ beatæ Mariæ Virginis</h>', '<h>Litaniæ Sanctorum</h>', '<h>Psalmus Deus in adjutórium cum Precibus</h>', '<h>Ad Disciplinas</h>')      # pieces that finish09.py leaves as they stand here, Latin and English
