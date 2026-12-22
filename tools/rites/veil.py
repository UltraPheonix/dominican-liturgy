# The giving of the veil to a nun, "Officium ad ponendum velum Monialibus": Processionarium of 1913, pp. 152-162 (pdf = page + 16), read by tools/rites/build.py. 22 Dec 2026.
# Only the edition of 1913 has it: that of 1930 sends to a book of its own (p. 158, pdf 92), the Cæremoniale de Receptione ad habitum et Professione pro Monialibus et Sororibus, of which no copy is at hand.
# The Latin was read on the page images; the two psalms were compared with the Office of 1909 as well. The marks and keys are those explained in anointing.py. ⁎ = the middle of a psalm verse.
#   vir=yes / vir=no: the psalm, the antiphons and the versicles for a sister who is a virgin, and for one who is not
# The three prayers of the Mass stand at the end in the book; here they come first, in the order in which they are used.

SW = [dict(id='vir', vals=[['yes', ''], ['no', '']])]
YES, NO = {'if': 'vir=yes'}, {'if': 'vir=no'}


def src(p): return 'Processionarium 1913, p. %d (pdf %d)' % (p, p + 16) if isinstance(p, int) else 'Processionarium 1913, pp. %d–%d (pdf %d–%d)' % (p[0], p[1], p[0] + 16, p[1] + 16)
def L(k, la, en, p, **o): return dict(dict(k=k, la=la, en=en, src=src(p)), **o)
def am(p, **o): return L('A', 'Amen.', 'Amen.', p, **o)
def each(p, rows):   # short blessings, each with its Amen
    out = []
    for la, en in rows: out += [L('P', la, en, p), am(p[1] if isinstance(p, tuple) else p)]
    return out


PER = '[+nostrum Jesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus Sancti Deus, per ómnia sæcula sæculórum. Amen.]'
PERN = 'our Lord Jesus Christ thy Son, who liveth and reigneth with thee in the unity of the Holy Ghost, God, world without end. Amen.'
QUI = 'Qui cum Patre et Spíritu sancto vivit et regnat per ómnia sæcula sæculórum.'
QUIN = 'who with the Father and the Holy Ghost liveth and reigneth world without end.'
TRI = 'Qui in Trinitáte perfécta vivit et regnat per ómnia sæcula sæculórum.'
TRIN = 'who in perfect Trinity liveth and reigneth world without end.'
VENI = ('Veni, sponsa Christi, áccipe corónam quam tibi Dóminus præparávit in ætérnum.', 'Come, bride of Christ, receive the crown which the Lord hath prepared for thee for ever.')

P44 = [(153, [
  ('Eructávit cor meum verbum bonum: ⁎ dico ego ópera mea regi.', 'My heart hath uttered a good word: ⁎ I speak my works to the king.'),
  ('Lingua mea cálamus scribæ, ⁎ velóciter scribéntis.', 'My tongue is the pen of a scrivener, ⁎ that writeth swiftly.'),
  ('Speciósus forma præ fíliis hóminum, diffúsa est grátia in lábiis tuis: ⁎ proptérea benedíxit te Deus in ætérnum.', 'Thou art beautiful above the sons of men, grace is poured abroad in thy lips: ⁎ therefore hath God blessed thee for ever.'),
  ('Accíngere gládio tuo super femur tuum, ⁎ Potentíssime.', 'Gird thy sword upon thy thigh, ⁎ O thou most mighty.'),
  ('Spécie tua et pulchritúdine tua ⁎ inténde, próspere procéde, et regna.', 'With thy comeliness and thy beauty ⁎ set out, proceed prosperously, and reign.'),
  ('Propter veritátem, et mansuetúdinem, et justítiam: ⁎ et dedúcet te mirabíliter déxtera tua.', 'Because of truth, and meekness, and justice: ⁎ and thy right hand shall conduct thee wonderfully.'),
  ('Sagíttæ tuæ acútæ, † pópuli sub te cadent, ⁎ in corda inimicórum regis.', 'Thy arrows are sharp, † under thee shall people fall, ⁎ into the hearts of the king’s enemies.'),
  ('Sedes tua, Deus, in sæculum sæculi: ⁎ virga directiónis virga regni tui.', 'Thy throne, O God, is for ever and ever: ⁎ the sceptre of thy kingdom is a sceptre of uprightness.'),
  ('Dilexísti justítiam, et odísti iniquitátem: ⁎ proptérea unxit te Deus, Deus tuus, óleo lætítiæ præ consórtibus tuis.', 'Thou hast loved justice, and hated iniquity: ⁎ therefore God, thy God, hath anointed thee with the oil of gladness above thy fellows.'),
  ('Myrrha, et gutta, et cásia a vestiméntis tuis, a dómibus ebúrneis: ⁎ ex quibus delectavérunt te fíliæ regum in honóre tuo.', 'Myrrh and stacte and cassia perfume thy garments, from the ivory houses: ⁎ out of which the daughters of kings have delighted thee in thy glory.')]),
 (154, [
  ('Astitit regína a dextris tuis in vestítu deauráto: ⁎ circúmdata varietáte.', 'The queen stood on thy right hand, in gilded clothing: ⁎ surrounded with variety.'),
  ('Audi, fília, et vide, et inclína aurem tuam: ⁎ et oblivíscere pópulum tuum, et domum patris tui.', 'Hearken, O daughter, and see, and incline thy ear: ⁎ and forget thy people and thy father’s house.'),
  ('Et concupíscet rex decórem tuum: ⁎ quóniam ipse est Dóminus Deus tuus, et adorábunt eum.', 'And the king shall greatly desire thy beauty: ⁎ for he is the Lord thy God, and him they shall adore.'),
  ('Et fíliæ Tyri in munéribus ⁎ vultum tuum deprecabúntur: omnes dívites plebis.', 'And the daughters of Tyre with gifts, ⁎ yea, all the rich among the people, shall entreat thy countenance.'),
  ('Omnis glória ejus fíliæ regis ab intus, ⁎ in fímbriis áureis circumamícta varietátibus.', 'All the glory of the king’s daughter is within, ⁎ in golden borders, clothed round about with varieties.'),
  ('Adducéntur regi vírgines post eam: ⁎ próximæ ejus afferéntur tibi.', 'After her shall virgins be brought to the king: ⁎ her neighbours shall be brought to thee.'),
  ('Afferéntur in lætítia, et exsultatióne: ⁎ adducéntur in templum regis.', 'They shall be brought with gladness and rejoicing: ⁎ they shall be brought into the temple of the king.'),
  ('Pro pátribus tuis nati sunt tibi fílii: ⁎ constítues eos príncipes super omnem terram.', 'Instead of thy fathers, sons are born to thee: ⁎ thou shalt make them princes over all the earth.'),
  ('Mémores erunt nóminis tui ⁎ in omni generatióne et generatiónem.', 'They shall remember thy name ⁎ throughout all generations.'),
  ('Proptérea pópuli confitebúntur tibi in ætérnum: ⁎ et in sæculum sæculi.', 'Therefore shall people praise thee for ever: ⁎ yea, for ever and ever.')])]
P84 = [(154, [
  ('Benedixísti, Dómine, terram tuam: ⁎ avertísti captivitátem Jacob.', 'Lord, thou hast blessed thy land: ⁎ thou hast turned away the captivity of Jacob.'),
  ('Remisísti iniquitátem plebis tuæ: ⁎ operuísti ómnia peccáta eórum.', 'Thou hast forgiven the iniquity of thy people: ⁎ thou hast covered all their sins.'),
  ('Mitigásti omnem iram tuam: ⁎ avertísti ab ira indignatiónis tuæ.', 'Thou hast mitigated all thy anger: ⁎ thou hast turned away from the wrath of thy indignation.'),
  ('Convérte nos, Deus salutáris noster: ⁎ et avérte iram tuam a nobis.', 'Convert us, O God our saviour: ⁎ and turn off thy anger from us.'),
  ('Numquid in ætérnum irascéris nobis? ⁎ aut exténdes iram tuam a generatióne in generatiónem?', 'Wilt thou be angry with us for ever? ⁎ or wilt thou extend thy wrath from generation to generation?'),
  ('Deus, tu convérsus vivificábis nos: ⁎ et plebs tua lætábitur in te.', 'Thou wilt turn, O God, and bring us to life: ⁎ and thy people shall rejoice in thee.')]),
 (155, [
  ('Osténde nobis, Dómine, misericórdiam tuam: ⁎ et salutáre tuum da nobis.', 'Show us, O Lord, thy mercy: ⁎ and grant us thy salvation.'),
  ('Audiam quid loquátur in me Dóminus Deus: ⁎ quóniam loquétur pacem in plebem suam.', 'I will hear what the Lord God will speak in me: ⁎ for he will speak peace unto his people.'),
  ('Et super sanctos suos: ⁎ et in eos qui convertúntur ad cor.', 'And unto his saints: ⁎ and unto them that are converted to the heart.'),
  ('Verúmtamen prope timéntes eum salutáre ipsíus: ⁎ ut inhábitet glória in terra nostra.', 'Surely his salvation is near to them that fear him: ⁎ that glory may dwell in our land.'),
  ('Misericórdia et véritas obviavérunt sibi: ⁎ justítia et pax osculátæ sunt.', 'Mercy and truth have met each other: ⁎ justice and peace have kissed.'),
  ('Véritas de terra orta est: ⁎ et justítia de cælo prospéxit.', 'Truth is sprung out of the earth: ⁎ and justice hath looked down from heaven.'),
  ('Etenim Dóminus dabit benignitátem: ⁎ et terra nostra dabit fructum suum.', 'For the Lord will give goodness: ⁎ and our earth shall yield her fruit.'),
  ('Justítia ante eum ambulábit: ⁎ et ponet in via gressus suos.', 'Justice shall walk before him: ⁎ and shall set his steps in the way.')])]
def psalm(n, P, c):
    last = P[-1][0]
    return ([L('H2', 'Psalmus %d.' % n, 'Psalm %d' % n, P[0][0], **c)] + [L('T', la, en, p, ve=1, **c) for p, vs in P for la, en in vs]
            + [L('T', 'Glória Patri, [+et Fílio, et Spirítui sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.]',
                 'Glory be to the Father, and to the Son, and to the Holy Ghost. As it was in the beginning, is now, and ever shall be, world without end. Amen.', last, ve=1, **c)])


PARTS = [
 dict(id='mis', la='', en='At the Mass', lines=[
  L('R', 'Ad Missam, quando velatur Soror, secunda Oratio erit ista, quæ sequitur.', 'At the Mass, when a sister is veiled, the second prayer shall be the one that follows.', 162,
    sh='The veil is given after the Mass, which is sung of the Holy Ghost if votive Masses are allowed that day. At the Mass this is the second prayer:', note='The book prints the three prayers of the Mass at the end of the rite.'),
  L('R', 'Oratio.', 'Prayer.', 162, sh='', x='full'),
  L('P', 'Quæsumus, Dómine, fámulam tuam placábili pietáte réspice, et cor ejus tui amóris igne succénde: ut tibi toto corde devóta, a præséntibus liberétur adversitátibus, et optátis gáudeat prosperitátibus: Per Dóminum ' + PER,
    'We beseech thee, O Lord, look upon thy handmaid with merciful kindness, and kindle her heart with the fire of thy love: that, devoted to thee with her whole heart, she may be delivered from present adversities, and rejoice in the prosperity she desires. Through ' + PERN, 162),
  L('R', 'Oratio secreta.', 'The secret prayer.', 162, sh='The second Secret:'),
  L('P', 'Cæléstem medicínam, quæsumus, Dómine, præbeant fámulæ tuæ hæc mystéria, et vítia cordis ejus expúrgent. Per Dóminum ' + PER,
    'Let these mysteries, we beseech thee, O Lord, afford thy handmaid a heavenly medicine, and cleanse away the vices of her heart. Through ' + PERN, 162),
  L('R', 'Postcommunio.', 'Postcommunion.', 162, sh='The second Postcommunion:'),
  L('P', 'Auxiliáre, Dómine, fámulæ tuæ: ut córpore et ánimo piis actiónibus inténta, dona tuæ grátiæ consequátur: Per Dóminum ' + PER,
    'Help thy handmaid, O Lord: that, intent in body and soul upon works of piety, she may obtain the gifts of thy grace. Through ' + PERN, 162)]),
 dict(id='call', la='', en='The antiphon Veni, sponsa Christi', lines=[
  L('R', 'Finita Missa (quæ de Spiritu sancto cantari debet, si Missæ votivæ non prohibentur, cum Oratione secunda *Quæsumus, Dómine.* in fine Officii posita, pag. 162), Cantorissa dicat semel incipiendo Antiphonam *Veni, sponsa Christi.*, et Sacerdos in medio super gradus Presbyterii, verso vultu ad Conventum, '
         'similiter incipiat eamdem Antiphonam *Veni, sponsa Christi.*, et deinde vadat ad medium Ecclesiæ, et repetat iterum *Veni, sponsa Christi.* Si vero Crates stent prope Altare, repetat eam pariter super gradus Presbyterii, ex ea parte Altaris quæ est versus Crates. '
         'Deinde accedat ad Crates, et similiter tertio dicat *Veni, sponsa Christi.*, sicut prius; et Conventus eam prosequatur.',
    'When the Mass is ended (which should be sung of the Holy Ghost, if votive Masses are not forbidden, with the second prayer *We beseech thee, O Lord,* placed at the end of this Office, p. 162), let the chantress say once, beginning it, the antiphon *Come, bride of Christ*; and let the priest, in the middle, upon the steps of the sanctuary, '
    'his face turned to the convent, in like manner begin the same antiphon *Come, bride of Christ*, and then go to the middle of the church, and repeat again *Come, bride of Christ.* But if the grille stands near the altar, let him repeat it likewise upon the steps of the sanctuary, on that side of the altar which is toward the grille. '
    'Then let him go up to the grille, and in like manner say a third time *Come, bride of Christ*, as before; and let the convent go on with it.', 152,
    sh='After the Mass the chantress begins *Veni, sponsa Christi.* The priest, facing the convent from the middle of the sanctuary steps, begins it too; then he begins it again in the middle of the church, and a third time at the grille. The convent then sings it through:',
    note='If the grille is close to the altar, he begins it the second time from the sanctuary steps as well, on the side of the altar toward the grille.',
    fix='The book opens a bracket before “quæ de Spiritu sancto” and does not close it; it is closed here after “pag. 162”.'),
  L('T', VENI[0], VENI[1], (152, 153), ch='veni')]),
 dict(id='psal', la='', en='The procession and the psalm', lines=[
  L('R', 'Dum cantatur Antiphona, exeat Conventus processionaliter, præcedentibus Ceroferariis; et Soror, cui debet imponi velum, cum duabus Sororibus immediate post Ceroferarias, quæ deferentes Cereos accensos, veniant ad Altare; et Conventus stent processionaliter in Ecclesia interiori, '
         'et ipsa flectat genua coram altari super aliquo pulvinari a Sacrista præparato; et Chorus dicat super ipsam genua flectentem, si virgo fuerit, sequentem Psalmum.',
    'While the antiphon is sung, let the convent go out in procession, the candle-bearers going first; and let the sister on whom the veil is to be placed, with two sisters, come immediately after the candle-bearers, carrying lighted candles, to the altar; and let the convent stand in procession in the inner church, '
    'and let her kneel before the altar upon a cushion prepared by the sacristan; and let the choir say over her as she kneels, if she is a virgin, the following psalm.', 153,
    sh='Meanwhile the convent goes out in procession, the candle-bearers first. Behind them the sister who is to be veiled comes to the altar with two sisters, carrying lighted candles. The convent stands in procession in the inner church. She kneels before the altar on a cushion, and the choir says over her:'),
  L('R', 'Si non fuerit virgo, dicatur:', 'If she is not a virgin, let this be said:', 154, sh='', x='full', **NO)]
  + psalm(44, P44, YES) + psalm(84, P84, NO) + [
  L('R', 'Finito Psalmo reincipiat Sacerdos Antiphonam *Veni, sponsa Christi.*, Cantorissa ei deferente; et Chorus prosequatur.',
    'When the psalm is ended, let the priest begin again the antiphon *Come, bride of Christ*, the chantress bringing it to him; and let the choir go on with it.', 155,
    sh='When the psalm is ended the chantress gives the priest the antiphon, he begins it again, and the choir goes on with it:'),
  L('T', VENI[0], VENI[1], 155, ch='veni', note='The book gives only the first words here; the antiphon is the one on pp. 152–153.')]),
 dict(id='pre', la='', en='The prayers over her', lines=[
  L('R', 'Finita Antiphona Sacerdos dicat hos Versiculos:', 'When the antiphon is ended, let the priest say these versicles:', 155, sh='Then the priest says:'),
  L('V', 'Audi, fília, et vide, et inclína aurem tuam.', 'Hearken, O daughter, and see, and incline thy ear.', 155), L('A', 'Et oblivíscere pópulum tuum, et domum patris tui.', 'And forget thy people, and thy father’s house.', 155),
  L('V', 'Et concupíscet rex decórem tuum.', 'And the king shall greatly desire thy beauty.', 155), L('A', 'Quóniam ipse est Dóminus Deus tuus.', 'For he is the Lord thy God.', 155),
  L('V', 'Ipse illúminet óculos tuos, ne unquam obdórmias in morte.', 'May he enlighten thine eyes, that thou never sleep in death.', 155), L('A', 'Nequándo dicat inimícus tuus: Præválui advérsus eam.', 'Lest at any time thine enemy say: I have prevailed against her.', 155),
  L('V', 'Dómine, exáudi oratiónem meam.', 'O Lord, hear my prayer.', 155), L('A', 'Et clamor [+meus ad te véniat.]', 'And let my cry come unto thee.', 155),
  L('V', 'Dóminus vobíscum.', 'The Lord be with you.', 155), L('A', 'Et cum spíritu tuo.', 'And with thy spirit.', 155), L('O', 'Orémus.', 'Let us pray.', 155)]
  + each(155, [('Dóminus Jesus Christus sit tibi adjútor, et protéctor, atque ómnium factórum tuórum adjútor.', 'May the Lord Jesus Christ be thy helper and protector, and the helper of all thy deeds.')])
  + each((155, 156), [('Et Deus pietátis ac misericórdiæ det tibi correctiónem peccáminum, et concédat locum pœniténtiæ, tríbuat tibi digne acta mala deflére, gaudiáque vitæ perénnis affluénter obtinére: Per Christum Dóminum nostrum.',
     'And may the God of pity and mercy give thee amendment of thy sins, and grant thee room for penance; may he give thee to bewail worthily the evil thou hast done, and to obtain abundantly the joys of everlasting life: Through Christ our Lord.')])
  + [L('R', 'Oratio.', 'Prayer.', 156, sh='', x='full')]
  + each(156, [('Dóminus Jesus Christus apud te sit, ut te deféndat.', 'May the Lord Jesus Christ be beside thee, to defend thee.'), ('Post te sit, ut te custódiat.', 'May he be behind thee, to guard thee.'),
     ('Intra te sit, ut te dedúcat.', 'May he be within thee, to lead thee.'), ('Super te sit, ut te benedícat: ' + QUI, 'May he be above thee, to bless thee: ' + QUIN)])
  + [L('R', 'Oratio.', 'Prayer.', 156, sh='', x='full')]
  + each(156, [('Benedícat te Deus cæli.', 'May the God of heaven bless thee.'), ('Adjuvet te Christus Fílius Dei.', 'May Christ, the Son of God, help thee.'), ('Corpus tuum in servítio suo custodíri et conservári fáciat.', 'May he cause thy body to be guarded and kept in his service.'),
     ('Sensum tuum custódiat.', 'May he guard thy understanding.'), ('Grátiam suam ad proféctum ánimæ tuæ juste áugeat.', 'May he justly increase his grace for the progress of thy soul.'), ('Ab omni malo te líberet.', 'May he deliver thee from all evil.'),
     ('Déxtera sua te deféndat.', 'May he defend thee with his right hand.'), ('Qui sanctos suos semper ádjuvat, ipse te adjuváre et convocáre dignétur: ' + QUI, 'May he who ever helpeth his saints vouchsafe himself to help thee and to call thee: ' + QUIN)])
  + [L('R', 'Oratio.', 'Prayer.', 156, sh='', x='full')]
  + each(156, [('Benedícat te Deus Pater.', 'May God the Father bless thee.'), ('Sanet te Fílius Dei.', 'May the Son of God heal thee.'), ('Illúminet te Spíritus sanctus.', 'May the Holy Ghost enlighten thee.'), ('Corpus tuum custódiat.', 'May he guard thy body.'),
     ('Animam tuam salvet.', 'May he save thy soul.'), ('Cor tuum irrádiet.', 'May he shine upon thy heart.'), ('Sensum tuum dírigat, et ad supérnam veritátem perdúcat: ' + TRI, 'May he direct thy understanding, and bring it to the truth which is above: ' + TRIN)])),
 dict(id='vel', la='Benedictio veli', en='The blessing of the veil', lines=[
  L('R', '-', '-', 157, x='short', sh='The priest blesses the veil:'),
  L('V', 'Adjutórium nostrum in nómine Dómini.', 'Our help is in the name of the Lord.', 157), L('A', 'Qui fecit cælum et terram.', 'Who made heaven and earth.', 157),
  L('V', 'Dóminus vobíscum.', 'The Lord be with you.', 157), L('A', '[+Et cum spíritu tuo.]', 'And with thy spirit.', 157), L('O', 'Orémus.', 'Let us pray.', 157),
  L('P', 'Caput ómnium fidélium Deus, et totíus córporis Salvátor, hoc operiméntum veláminis, quod fámula tua, propter tuum tuæque beatíssimæ Genitrícis semper Vírginis Maríæ amórem, suo cápiti impositúra est, tua déxtera béne ✠ dic: et hoc, quod per illud mystice datur intélligi, tua semper custódia córpore et ánimo incontamináto custódiat, '
         'ut quando ad perpétuam Sanctórum remuneratiónem vénerit, cum prudéntibus et ipsa Virgínibus præparáta, te perducénte, ad perpétuæ felicitátis núptias intráre mereátur: Per Christum Dóminum nostrum.',
    'O God, Head of all the faithful, and Saviour of the whole body, bless ✠ with thy right hand this covering of the veil, which thy handmaid, for love of thee and of thy most blessed Mother Mary, ever Virgin, is about to place upon her head: and that which is mystically given to be understood by it, may she ever keep by thy guarding, with body and soul undefiled; '
    'that, when she shall come to the everlasting reward of the Saints, she too, made ready with the prudent virgins, may be found worthy, under thy leading, to enter in to the marriage of unending happiness: Through Christ our Lord.', 157), am(157)]),
 dict(id='imp', la='', en='The veiling', lines=[
  L('R', 'Hic veletur Soror, dicendo hanc Orationem:', 'Here let the sister be veiled, while this prayer is said:', 157, sh='Here the sister is veiled, with this prayer:'),
  L('R', 'Oratio.', 'Prayer.', 157, sh='', x='full'),
  L('F', 'Accipe velámen, puélla, quod pérferas sine mácula ante tribúnal Dómini nostri Jesu Christi, cui fléctitur omne genu, cæléstium, terréstrium, et infernórum, in sæcula sæculórum. Amen.',
    'Receive the veil, maiden, to bear it without stain before the judgment seat of our Lord Jesus Christ, to whom every knee is bent, of those that are in heaven, on earth, and under the earth, world without end. Amen.', 157),
  L('R', 'Dum velatur Soror, a Choro cantetur sequens:', 'While the sister is being veiled, let the following be sung by the choir:', 157, sh='While she is being veiled the choir sings:'),
  L('T', 'Pósuit signum in fáciem meam, ut nullum, præter eum, amatórem admíttam.', 'He hath set a sign upon my face, that I may admit no lover but him.', 157, ch='posuit'),
  L('R', 'Deinde Sacerdos dicat Orationem:', 'Then let the priest say the prayer:', 157, sh='Then the priest says:')]
  + each(157, [('Benedícat te Deus Pater: ✠ qui in princípio cuncta creávit.', 'May God the Father ✠ bless thee, who in the beginning created all things.')])
  + each(158, [('Benedícat te Deus Fílius: ✠ qui de supérnis sédibus nobis Salvátor descéndit, et Crucem subíre non recusávit.', 'May God the Son ✠ bless thee, who from the heights of heaven came down to us as Saviour, and did not refuse to undergo the Cross.'),
     ('Benedícat te Spíritus sanctus: ✠ qui in similitúdinem colúmbæ requiévit in Christo.', 'May the Holy Ghost ✠ bless thee, who in the likeness of a dove rested upon Christ.'),
     ('Ipse te in Trinitáte sanctíficet, et custódiat ómnibus diébus vitæ tuæ, quem ventúrum exspectámus ad judícium: ' + QUI, 'May he himself, in the Trinity, sanctify thee and keep thee all the days of thy life, whose coming to judgment we await: ' + QUIN)])
  + [L('O', 'Orémus.', 'Let us pray.', 158)]
  + each(158, [('Propitiétur Dóminus cunctis infirmitátibus tuis, et sanet omnes languóres tuos, rédimat de intéritu vitam tuam, et corróboret, ac sanet in bonis desidérium tuum: ' + TRI,
     'May the Lord be merciful to all thine infirmities, and heal all thy diseases; may he redeem thy life from destruction, and strengthen and heal thy desire with good things: ' + TRIN)])),
 dict(id='amo', la='', en='The responsory Amo Christum', lines=[
  L('R', 'His terminatis, Cantorissæ incipiant Responsorium sequens; et Conventus ipsum prosequatur ex integro cum Versu, et resumptione.',
    'These being finished, let the chantresses begin the following responsory; and let the convent go on with it entire, with its verse and the repetition.', 158,
    sh='The chantresses begin this responsory, and the convent sings it whole, with its verse and the repetition. Meanwhile the newly veiled sister lies prostrate before the altar on the cushion, and the two sisters who came with her kneel beside her:'),
  L('T', 'Amo Christum, in cujus thálamum introíbo, cujus Mater Virgo est, cujus Pater féminam nescit, cujus mihi órgana modulátis vócibus cantant: ⁎ Quem cum amávero casta sum: cum tetígero munda sum: cum accépero virgo sum.',
    'I love Christ, into whose bridal chamber I shall enter, whose Mother is a Virgin, whose Father knoweth not woman, whose instruments sound for me with harmonious voices: ⁎ Whom when I love, I am chaste; when I touch, I am clean; when I receive, I am a virgin.', (158, 159), ch='amo'),
  L('V', 'Anulo suo subarrhávit me, et imménsis monílibus ornávit me. ⁎ Quem.', 'With his ring he hath betrothed me, and hath adorned me with jewels beyond price. ⁎ Whom.', 159, ch='amo'),
  L('R', '-', '-', 159, x='short', sh='All repeat *Quem cum amávero* to the end.'),
  L('R', 'Dum R. cantatur, noviter Velata jacebit prostrata coram Altari super pulvinar: Sorores, quæ cum ea venerunt, ex utraque parte prope eam flectant genua, et finito R. elevantes eam, flectant genua sicut prius; tunc Sacerdos dicat:',
    'While the responsory is sung, the newly veiled sister shall lie prostrate before the altar upon the cushion: let the sisters who came with her kneel close to her on either side, and, when the responsory is ended, raising her up, let them kneel as before; then let the priest say:', 159,
    sh='When it is ended the two sisters raise her, and kneel as before. The priest says:'),
  L('V', 'Salvam fac ancíllam tuam.', 'Save thy handmaid.', 159), L('A', 'Deus meus, sperántem in te.', 'Who hopeth in thee, O my God.', 159),
  L('V', 'Mitte ei, Dómine, auxílium de sancto.', 'Send her help, O Lord, from the sanctuary.', 159), L('A', 'Et de Sion tuére eam.', 'And defend her out of Sion.', 159),
  L('V', 'Dómine, exáudi oratiónem meam.', 'O Lord, hear my prayer.', 159), L('A', '[+Et clamor meus ad te véniat.]', 'And let my cry come unto thee.', 159),
  L('V', 'Dóminus vobíscum.', 'The Lord be with you.', 159), L('A', '[+Et cum spíritu tuo.]', 'And with thy spirit.', 159), L('O', 'Orémus.', 'Let us pray.', 159),
  L('P', 'Adésto, Dómine, supplicatiónibus nostris, et hanc fámulam tuam benedícere dignéris, cui in sancto nómine velámen sanctæ religiónis impónimus: ut te largiénte illud in die judícii ante tribúnal tuum sine mácula pérferat, desque ei pacem et tranquillitátem in sæcula sæculórum.',
    'Hearken, O Lord, to our supplications, and vouchsafe to bless this thy handmaid, upon whom in the holy name we place the veil of holy religion: that by thy gift she may bear it without stain before thy judgment seat on the day of judgment, and do thou give her peace and tranquillity, world without end.', 159), am(159),
  L('R', 'Oratio.', 'Prayer.', 160, sh='', x='full'),
  L('P', 'Benedíctio Dei omnipoténtis, Patris, ✠ et Fílii, ✠ et Spíritus sancti, ✠ descéndat et máneat super hanc fámulam Dei.',
    'May the blessing of almighty God, the Father, ✠ and the Son, ✠ and the Holy Ghost, ✠ descend and remain upon this handmaid of God.', 160), am(160)]),
 dict(id='red', la='', en='The return to the choir', lines=[
  L('R', 'Dicta benedictione, Cantorissa incipiat, si noviter Velata fuerit virgo, sequentem:', 'When the blessing has been said, let the chantress begin, if the newly veiled sister is a virgin, the following:', 160, sh='After the blessing the chantress begins this antiphon:', **YES),
  L('R', 'Si autem noviter Velata non fuerit virgo, loco Antiphonæ *Ista est virgo.*, dicantur Antiphonæ sequentes, cum V. *Diffúsa est.* et Oratione *Fámulam.*',
    'But if the newly veiled sister is not a virgin, in place of the antiphon *This is a wise virgin* let the following antiphons be said, with the versicle *Grace is poured abroad* and the prayer *Thy handmaid.*', 161, sh='After the blessing these antiphons are sung:', **NO),
  L('T', 'Ista est virgo sápiens, quam Dóminus vigilántem invénit: quæ accépta lámpade sumpsit secum óleum, et veniénte Dómino introívit cum eo ad núptias.',
    'This is a wise virgin, whom the Lord found watching: who, when she took her lamp, took oil with her, and when the Lord came entered in with him to the marriage.', 160, ch='ista', **YES),
  L('T', 'Ipsi sum desponsáta, cui Angeli sérviunt, cujus pulchritúdinem sol et luna mirántur.', 'To him am I espoused whom the Angels serve, at whose beauty the sun and the moon marvel.', 161, ch='ipsi', **NO),
  L('T', 'Anulo suo subarrhávit me Dóminus meus Jesus Christus, et tanquam sponsam decorávit me coróna.', 'With his ring my Lord Jesus Christ hath betrothed me, and as a bride he hath adorned me with a crown.', 161, ch='anulo', **NO),
  L('T', 'Induit me Dóminus cyclade auro texta, et imménsis monílibus ornávit me.', 'The Lord hath clothed me with a robe woven of gold, and hath adorned me with jewels beyond price.', (161, 162), ch='induit', **NO),
  L('R', 'Dum cantatur Antiphona, Sacerdos cum Ministris revertatur ad Altare, et noviter Velata cum Sororibus prædictis, præcedentibus Ceroferariis, revertatur ad Chorum.',
    'While the antiphon is sung, let the priest with the ministers return to the altar, and let the newly veiled sister, with the sisters named above, the candle-bearers going first, return to the choir.', 160,
    sh='Meanwhile the priest and his ministers go back to the altar, and the newly veiled sister goes back to the choir with the two sisters, the candle-bearers going first.'),
  L('R', 'Si necesse fuerit, repetantur Antiphonæ, quousque Sorores collocentur in locis suis.', 'If need be, let the antiphons be repeated until the sisters are settled in their places.', 162, sh='The antiphons are repeated, if need be, until the sisters are in their places.', **NO),
  L('R', 'Finita Antiphona, a Ceroferariis, vel ab aliis quibus Cantorissa injunxerit, coram Altari beatæ Mariæ Virginis stantibus, dicatur:',
    'When the antiphon is ended, let there be said by the candle-bearers, or by others whom the chantress has appointed, standing before the altar of the blessed Virgin Mary:', 160, sh='When the antiphon is ended the candle-bearers, or others whom the chantress has appointed, stand before the altar of the Blessed Virgin Mary and say:', **YES),
  L('V', 'Ab occúltis meis munda me, Dómine.', 'From my secret ones cleanse me, O Lord.', 160, **YES), L('A', 'Et ab aliénis parce ancíllæ tuæ.', 'And from those of others spare thy handmaid.', 160, **YES),
  L('V', 'Afferéntur Regi vírgines post eam.', 'After her shall virgins be brought to the King.', 160, **YES), L('A', 'Próximæ ejus afferéntur tibi in lætítia et exsultatióne.', 'Her neighbours shall be brought to thee with gladness and rejoicing.', 160, **YES),
  L('R', 'Tunc Ceroferariæ stantes ante Altare usque ad finem Missæ, dicant:', 'Then let the candle-bearers, standing before the altar until the end of the Mass, say:', 162, sh='Then the candle-bearers, who stand before the altar until the end of the Mass, say:',
    note='The rite begins “when the Mass is ended” (p. 152), and yet the book says here “until the end of the Mass”.', **NO),
  L('V', 'Diffúsa est grátia in lábiis tuis.', 'Grace is poured abroad in thy lips.', 162, **NO), L('A', 'Proptérea benedíxit te Deus in ætérnum.', 'Therefore hath God blessed thee for ever.', 162, **NO),
  L('R', 'Et Sacerdos versus ad Chorum, præmisso *Orémus,* sine *Dóminus vobíscum.*, dicat Orationem sequentem:', 'And let the priest, turned toward the choir, having first said *Let us pray,* without *The Lord be with you,* say the following prayer:', 161, sh='The priest, turned toward the choir, says, without *Dóminus vobíscum:*', **YES),
  L('R', 'Et Sacerdos dicat Orationem: *Fámulam tuam.*, ut supra, pag. 161.', 'And let the priest say the prayer *Thy handmaid,* as above, p. 161.', 162, sh='And the priest says:', **NO),
  L('O', 'Orémus.', 'Let us pray.', 161),
  L('P', 'Fámulam tuam, Dómine, custódia tuæ múniat pietátis: et continéntiæ sanctæ propósitum, quod te inspiránte suscépit, te protegénte illæsum custódiat: Per Christum Dóminum nostrum.',
    'May the guard of thy fatherly love protect thy handmaid, O Lord: and may she keep unharmed, under thy protection, the resolve of holy continence which by thy inspiration she hath taken upon her: Through Christ our Lord.', 161), am(161)])]

RITE = dict(id='veiling', title=dict(la='Officium ad ponendum velum Monialibus', en='The Giving of the Veil to a Nun'), sw=SW, editions={
  '1913': dict(label='1913', era='old', book='Processionarium juxta ritum S. Ordinis Prædicatorum, Master Hyacinth Cormier, 1913', parts=PARTS)})
