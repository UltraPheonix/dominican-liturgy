"""cues.py: in the middle of a rite stands only what is done or said at that moment (Joseph, 25 Dec 2026: "only ritual rubrics should be in the middle, rubrics that prove stuff
should be in a citation section. Give the priest only what he needs during the rites"). Run by build.py after plain.py.
 F  a rule, a proof, a custom or something to prepare: to the list "Rules and sources" at the foot of the rite (l['gk'])
 X  only a join ("Then he says:", "Afterwards is said:"): not shown in the short view (l['no'])
 J  belongs to the direction before it: stands in its tap (l['ab'])
 'words' the direction in fewer words;  '+words' the same, and the longer one opens with a tap;  ('a', 'b') replaces a by b in the direction as it stands
Who is meant: in a rite that one priest gives (ONE) the direction speaks to him ("Sprinkle it with holy water"); in a rite of the community it names the one who acts ("The Prior:").
"Rubrics: in full" still gives every rubric of the book in its own words."""
import re
from plain import norm, parts
F, X, J = 'F', 'X', 'J'
ONE = set('anointing viaticum penance blessings child confrat excom imelda nuptial rosary tertiaries third visit'.split())
IND = [('The book notes here an indulgence', F)]
R = {
 '*': IND,
 'angustia': [('In time of affliction it is the custom', F)],
 'anointing': [('Ring the Chapter bell', F), ('The Sacristan names who', F), ('On coming in, the priest says, in', 'On coming in, in a somewhat raised voice:'), ('Turned towards the', (', the priest says the antiphon:', ':')),
  ('He asks pardon of all present', '{sick friar|sick sister|sick friars|sick sisters}'), ('Then the sick friar says:', 'The {sick friar|sick sister|sick friars|sick sisters}:'),
  ('The Prelate says, or the priest if he is away:', '+The Prelate, or the priest if he is away:'), ('The priest offers the cross', ('The priest offers', 'Offer')), ('When it has been given back, he begins the antiphon:', 'Then begin the antiphon:'),
  ('Meanwhile the priest dips his right thumb', [('the priest dips his right thumb', 'dip the right thumb'), ('and anoints each', 'and anoint each')]), ('The priest cleans his thumb', '+Clean the thumb with salt and bread, and wash the hands.'),
  ('When the psalms are ended, the antiphon is added:', 'After the psalms, the antiphon:'), ('The priest says it aloud', 'Aloud, without singing; the community silently:'), ('Then the priest says aloud, and the community', 'Aloud, the community answering:'),
  ('Then the priest gives the', X), ('This Blessing is given by a priest who', F), ('Death is very near.', 'Death is very near:'), ('The priest holds the Eucharist', [('The priest holds', 'Hold'), ('and asks:', 'and ask:')]),
  ('The sick friar answers Credo', ('The priest gives', 'Give')), ('He washes and dries his fingers', [('He washes and dries his fingers, and gives', 'Wash and dry the fingers, and give')]), ('On entering the room, the priest says:', 'On entering the room:'),
  ('In necessity it is enough', 'In necessity this is enough:'), ('He sprinkles the sick friar and the room', [('He sprinkles', 'Sprinkle'), ('Then he says:', 'Then say:')])],
 'benediction': [('After the last strophe the cantors', 'The cantors or the acolytes:'), ('The celebrant stands, the deacon holding', '+The celebrant stands; the others still kneel:'), ('To make the cross:', J)],
 'benefits': [('Friars keep the guest company', F), ('When the friars and the Prior are in the Chapter', ('When the friars and the Prior are in the Chapter, a friar who has been told to do so leads {him|her|them|them} in.', 'A friar leads {him|her|them|them} into the Chapter.')),
  ('In rising the community follows', F), ('Then the Prior says to the one received:', 'The Prior, to the one received:'), ('Then:', 'The Prior:')],
 'burial': [('Then the priest, in a raised voice:', 'The priest, in a raised voice:'), ('Put two lighted candles beside the cross', J), ('They sit in the choir and go on', F), ('They stop for each Hour', F), ('Bury him the same day', F), ('Until the burial no friar', F),
  ('Mass is said for him before', F), ('The whole Office of the Dead is said', F), ('All stay until the responsory is finished, and the priest says:', 'After the responsory, the priest:'),
  ('When the responsory and the verse with the repeat', 'The priest:'), ('A signal calls the friars to the choir', F), ('The four who carry the body, in albs', J), ('The priest, in a moderate voice, without', '+The priest, in a moderate voice:'),
  ('The cantors begin. The priest sprinkles the body, then', '+The cantors begin. The priest sprinkles the body, then incenses it:'), ('After the repeat the cantors begin', 'The cantors begin, and the community goes on:'),
  ('Then the priest says, in the same way as above', 'The priest, in the same voice:'), ('The next responsory. The priest', '+The priest sprinkles and incenses the body:'), ('The priest says, in the same way as above:', 'The priest, in the same voice:'),
  ('When the prayer is finished, the priest says in a raised voice', 'The priest, in a raised voice:'), ('When they hear this, all say it in silence:', 'All, in silence:'), ('When it is finished, the priest adds:', 'The priest:'),
  ('When the prayer is finished, the priest begins the antiphon aloud', 'The priest, aloud, without a note:'), ('Then the antiphon is added, read in a low voice:', 'The antiphon, read in a low voice:'), ('The priest reads the prayers and psalms', J),
  ('Those without books say', F), ('When the antiphon Aperíte is finished', 'The priest:'), ('He says the psalm:', 'The psalm:'), ('He says the antiphon and the psalm:', 'The antiphon and the psalm:'), ('When the psalm is finished, the antiphon is said:', 'The antiphon:'),
  ('Afterwards the priest says the prayer:', 'The priest:'), ('When this antiphon is finished, the priest adds:', 'The priest:'), ('When it is finished, the priest adds in a raised voice:', 'The priest, in a raised voice:'), ('It is sung only for those', '+The Cantor begins:'),
  ('When it is finished, the priest, rising up alone', 'The priest rises alone, and says in a raised voice:'), ('Then the priest prostrates as before', 'The priest prostrates again. All, in silence:'), ('When the responsory is finished, the cantors begin', 'The cantors begin, and the community goes on:'),
  ('When Amen has been answered', 'The priest begins the antiphon:'), ('Afterwards he says:', 'The priest:'), ('Afterwards they return to the sacristy', 'All go back to the sacristy.'), ('The Hebdomadarian, in a moderate voice, without', '+The Hebdomadarian, in a moderate voice:'),
  ('The cantors begin, and the community goes on, as above:', 'The cantors begin, and the community goes on:'), ('When this has been said in silence, he adds:', 'The Hebdomadarian:'), ('Then he adds:', 'The priest:'), ('When it is finished, he adds:', 'The Hebdomadarian:'),
  ('Then the prayers are said, in this order:', X), ('The whole chapter of the book, in its own order:', F), ('Then the priest says in a raised voice', 'The priest, in a raised voice:'), ('All say it in silence:', 'All, in silence:'), ('The prayers are said in this order:', X)],
 'chapter': [('The choir bows to the knees. He says, without', '+The choir bows to the knees. The Hebdomadary:'), ('Without Dóminus vobíscum or Orémus:', X), ('The one who read the Calendar says:', 'The one who read the Calendar:'), ('In the Chapter of faults the prayers', '+The Prelate:'),
  ('Then this Psalm, said in the same way', '+Then this Psalm, in the same way:'), ('Then these three prayers', '+Three prayers, under one *Orémus* and one ending:'), ('While the Apostolic See is vacant', F), ('Joined with the Pretiosa', F),
  ('When the faults have been heard', '+The Psalm:'), ('The Hebdomadary adds the versicles', 'The Hebdomadary:'), ('At the end the Prior says this', 'The Prior dismisses the Chapter:'), ('He who presides says:', 'The one who presides:')],
 'child': [('The priest, wearing a stole, goes to the altar', ('The priest, wearing a stole, goes to the altar, the {boy|girl|boy|girl} standing by, and blesses the clothes:', 'At the altar, the {boy|girl|boy|girl} standing by, bless the clothes:')),
  ('He sprinkles the clothes', [('He sprinkles', 'Sprinkle'), ('Then he takes off', 'Then take off')]), ('He puts the', [('He puts', 'Put'), (', and says:', ':')]), ('He girds', [('He girds', 'Gird'), (', saying:', ':')]),
  ('He puts a lighted candle in his hands, and says Psalm 112', [('He puts', 'Put'), ('and says Psalm 112', 'and say Psalm 112')]), ('When this prayer is ended he offers', [('When this prayer is ended he offers', 'Offer'), (', and says:', ':')]),
  ('He may add the prayers of our Lady', '+Prayers of our Lady and of St Dominic may be added:'), ('He blesses those standing about', 'Bless those standing about:'), ('The priest, in a stole, receives the child', '+Receive the child from the parents, and take off the habit:'),
  ('He says the whole of Psalm 116:', 'Psalm 116:'), ('He says Psalm 116:', 'Psalm 116:'), ('He lays the habit on the altar', 'Lay the habit on the altar, or give it to the parents if you wish:'), ('Then he blesses all, saying:', 'Bless all:'),
  ('He sprinkles them with holy water, and they go', 'Sprinkle them with holy water. They go in peace.'), ('He sprinkles them with holy water, and sends', 'Sprinkle them with holy water, and send them away in peace.')],
 'commendation': [('At night, light candles on the way', F), ('The Sacristan brings the stole', F), ('First, as they enter the room', 'On entering the room:'), ('Then they go up to', ('Then they go up', 'Go up')), ('Then this is said by all together:', 'All together:'),
  ('afterwards, silently:', 'Silently:'), ('silently:', 'Silently:'), ('When it is ended, the priest says:', 'The priest:'), ('When someone is in the agony of death', 'In the agony of death:'), ('First of all is said:', X),
  ('Then:', X), ('When this has been said, the antiphon is said:', 'The antiphon:'), ('He is buried in the whole habit', F), ('He has a bier of his own', F), ('The Sacristan makes ready the thurible', F), ('When the antiphon after the psalm has been said', 'The priest:'),
  ('The friars may sit while', J), ('When the psalms are ended, the friars stand', 'The friars stand. The antiphon:'), ('Afterwards is said:', X)],
 'confrat': [('This rite may be used for a solemn reception', F), ('They kneel, each with a lighted candle', '+They kneel, each with a lighted candle. Before the altar:'), ('Then he turns to those to be received', 'Turn to those to be received:'),
  ('The cincture of Saint Thomas', F), ('The names of those received are written', 'Write the names of those received in the book kept for this.')],
 'convent': [('The others who come with them', F), ('When it is ended two friars', '+Two friars sing:'), ('The Prior, or one he has named, says, without', '+The Prior, or one he has named:'), ('The same two sing the versicle, and the same priest', '+The same two sing the versicle, and the same priest says the prayer:'),
  ('After the repeats the same two sing:', 'The same two:'), ('The same priest says, without', '+The same priest:')],
 'excom': [('The priest must first have the power', '+The penitent swears to obey what the Church will command him.'), ('The penitent kneels, his shoulders bared', ('the priest strikes him once with a discipline', 'strike him once with a discipline')),
  ('After the Glória Patri he rises', 'After the *Glória Patri* rise, and with head uncovered go on:'), ('The priest sits, his head covered:', '+Sit, with head covered:'), ('He strikes him until the last Amen', ('He strikes', 'Strike')),
  ('The penitent kneels. The priest, sitting, strikes', ('The priest, sitting, strikes', 'Sitting, strike')), ('He rises, and with head uncovered says:', 'Rise, and with head uncovered:'), ('Then he sits, and with his head covered says:', 'Sit, with head covered:')],
 'gencap': [('Then this antiphon:', 'The antiphon:'), ('The two prayers have one ending', F), ('Where this procession can be held', F), ('The friars are listed by rank', F), ('The church for the Mass, the hymns', F), ('The Provincial explains the procession', F),
  ('When the letters have been read, the living', 'The living are recommended, and this is said for them:'), ('In a Provincial Chapter the same is kept', F)],
 'habit': [('All may be done in the Chapter, without', F), ('When the hymn is ended, these are said:', 'After the hymn:'), ('The one who received the novice says:', 'The one who received the novice:'), ('He says two prayers under one ending', '+Two prayers, under one ending:'), ('Then he says:', X),
  ('Then he says to them all:', 'To them all:'), ('At the end the Prior says:', 'The Prior:')],
 'imelda': [('The one to be received kneels', '+The one to be received kneels. Bless the medal:'), ('He sprinkles the medal', 'Sprinkle the medal, give it to be kissed, and put it into the hands of the new member:'), ('Then he gives the new member', 'Give the new member the sheet which attests the enrolment.')],
 'legate': [('If he gives the blessing, the versicles', F)],
 'litany': [('The friars say this in choir after Compline', F), ('When it is said for some need', F), ('Said on 25 April and on', F)],
 'lodominicus': [('At the end of all the Hours is said', 'At the end of all the Hours:')],
 'losapientia': [('The book names the Magnificat here', F)],
 'magister': [('He humbly answers:', 'He answers:'), ('Then the letters of institution', 'The letters of institution from the Master of the Order may be read. Then the Promoter:')],
 'mane': [('Then, with hands joined before the breast', 'With hands joined before the breast:'), ('When the bell is rung for the Angelic', 'When the bell rings, in the morning, at noon and in the evening:')],
 'master': [('Private prayers are asked', F), ('The electors are shut in. The other friars', F), ('The Our Father is said. Then the same', 'The *Our Father* is said. Then the same Prior Provincial:'), ('At once after the Te Deum the first', 'The first of those two Priors:'),
  ('The prayer is said as the prayers at', '+The prayer, as at the Hours of the day:'), ('As soon as the Te Deum is ended', 'The first of the two Provincials:'), ('Then he says this prayer in the way', '+The prayer, as at the Hours:'),
  ('The same Provincials raise him up', 'The same Provincials raise him, lead him to the choir, and set him in his seat.'), ('Then the two Provincials raise him up', 'The two Provincials raise him, lead him to the choir, and set him in his seat.')],
 'nuptial': [('After the Pater noster the priest stands', ('the priest stands', 'stand')), ('He goes on with the Mass', 'Go on with the Mass, and give them Communion after receiving the Blood.'), ('He exhorts them gravely', ('He exhorts', 'Exhort')),
  ('He sprinkles them with holy water, says', 'Sprinkle them with holy water, say *Pláceat*, bless the people, and read the last Gospel.')],
 'penance': [('The Misereátur may be left out', '+This is enough:'), ('Then he says, as in the common form:', X), ('First, when he has the faculty', '+Name the cause where the text says *talem causam*:'), ('Then he absolves from sins', 'Then absolve from sins:'),
  ('Afterwards he gives a penance', '+Then the Prelate gives a penance.'), ('Then he gives the absolution:', 'The absolution:'), ('Then he goes on:', X), ('The one who presides says:', 'The one who presides:'), ('The one who presides answers:', 'The one who presides:')],
 'penitential': [('After None the friars prostrate on the forms. Those', '+After None the friars prostrate on the forms.'), ('After None the friars prostrate on the forms. The Glória', '+After None the friars prostrate on the forms. The *Glória Patri* is left out.'), ('The clerical friars said them thirty', F),
  ('After the antiphon the choir adds:', 'The choir:'), ('Then he gives the absolution, without', '+The absolution:'), ('What follows is sung in the tone', 'In the tone of the prayers at the Hours:')],
 'prelate': [('Then he says:', 'The Pontiff:'), ('After this he goes where he wishes', F), ('Then two cantors say:', 'Two cantors:')],
 'prince': [('The cantor provides the ministers', F), ('When the last repeat is ended the Prior says:', 'The Prior:')],
 'prior': [('Private prayers are asked', F), ('The Our Father is said. Then he who holds', 'The *Our Father* is said. Then the one who holds the first place:'), ('Then he who holds the Chapter says:', 'The one who holds the Chapter:'),
  ('Then the one who holds the Chapter says:', 'The one who holds the Chapter:'), ('Then he says:', X)],
 'refectory': [('He makes only one cross over', J), ('Without Dóminus vobíscum and without', X), ('On Maundy Thursday and Good Friday neither', F), ('Then the priest who celebrated', '+The priest who celebrated the conventual Mass, facing the image:'), ('He who presides says:', 'The one who presides:')],
 'rosary': [('They come to the altar with a rosary', '+They come to the altar with a rosary and a candle, and kneel. Turn to them:'), ('Then the priest says:', X), ('If the candles or the rosaries have not been', 'If the candles or the rosaries have not been blessed yet, bless them now. Then:'),
  ('He sprinkles them with holy water, and puts', 'Sprinkle them with holy water, and put the blessed rosary into the hands of each, saying:'), ('Each kisses the end of his stole', '+Each kisses the end of the stole or scapular. Then turn to the altar:'),
  ('The names of those received are written', 'Write the names of those received in the book kept for this.'), ('At the altar of the new Confraternity', '+At the altar of the new Confraternity, intone:'), ('While the choir sings, he goes', '+While the choir sings, go to the pulpit, and preach on the Rosary.'),
  ('In a white stole, from the footpace', '+From the footpace, facing the people, declare aloud:'), ('The Confraternity is erected by this declaration', F), ('He adds:', X), ('When the Confraternity has been erected', 'Then receive its first members solemnly, as follows.'),
  ('When all this has been done, the Te Deum', 'The *Te Deum* may be sung, with this versicle and prayer:'), ('He signs each page of the register', '+Sign each page of the register, or write some of the names yourself.'), ('On the same day, if possible', 'On the same day, if possible, draw up a written record of the erection.'),
  ('A signed copy is kept', '+Keep a signed copy in the archives with the letters of faculty.'), ('The delegated priest sends another', 'Send another copy, signed in the same way, to the Master General.')],
 'tertiaries': [('The Confiteor is said, and the priest answers', ('is said, and the priest answers with', 'is said. Answer with')), ('Then the priest goes on:', X), ('In the confessional any confessor', '+In the confessional:'), ('Without servers, in the cappa', '+Without servers, kneel before the altar:'),
  ('Then he goes to the Epistle side', 'Go to the Epistle side. Making the sign of the cross once only, say aloud:')],
 'third': [('This form is for a clothing or a profession in private', F), ('In the cappa and a stole, the priest goes', '+Go to the altar with the server.'), ('The one to be received kneels. The priest says', 'The one to be received kneels. Say, in the common tongue if you wish:'),
  ('He may give an exhortation', '+An exhortation may be given.'), ('He blesses the habit:', 'Bless the habit:'), ('He sprinkles the habit with holy water', 'Sprinkle the habit with holy water, and then the one to be received, saying:'),
  ('A lighted candle is given. The priest says the hymn', '+Give a lighted candle. Say the hymn with the server, kneeling at the first strophe:'), ('Four prayers are said, the two in the middle', F), ('The priest girds the novice, saying:', 'Gird the novice, saying:'),
  ('The priest stands before the novice', 'Stand before the novice, who makes the profession:'), ('The priest gives the kiss of peace', '+Give the kiss of peace, turn to the altar, and say with the server by turns:'), ('He may give a new name', '+A new name and an exhortation may be given. Then, turned to the altar:'),
  ('The profession is written in the book', '+Write the profession in the book, and give a document of it to the newly professed.'), ('The priest says the hymn with those present', '+Say the hymn with those present. All kneel at the first strophe:'),
  ('The priest girds the novice, or puts', [('The priest girds', 'Gird'), ('or puts', 'or put')]), ('While he girds', [('he girds', 'you gird'), (' he says:', ':')]), ('While he puts', [('he puts', 'you put'), (' he says:', ':')]),
  ('The novice kneels before the priest', ('kneels before the priest, with', 'kneels, with')), ('He may add an exhortation', '+An exhortation may be added. Then, turned to the altar:')],
 'viaticum': [('Ring the Chapter bell', F), ('The Sacristan makes ready', F), ('One server is enough', F), ('The priest, in surplice and stole, goes', '+Go to the church with the community, candles before you.'), ('At the altar he kneels', '+At the altar kneel, take the Body of Christ, and put it in the covered pyx.'),
  ('With the long veil on his shoulders', '+With the long veil on the shoulders and the head uncovered, carry the pyx under the canopy to the sickroom.'), ('On coming in, the priest says, in', 'On coming in, in a somewhat raised voice:'),
  ('He sets the pyx on the corporal', '+Set the pyx on the corporal, between two candles and before the crucifix, and genuflect. Turned to the bed:'), ('And he sprinkles', ('And he sprinkles', 'Sprinkle')), ('Then he says:', X), ('He asks pardon of all present', '{sick friar|sick sister|sick friars|sick sisters}'),
  ('The Prelate says, or the priest if he is away:', '+The Prelate, or the priest if he is away:'), ('He holds up the Eucharist', [('He holds up', 'Hold up'), (' and asks', ' and ask')]), ('He gives', ('He gives', 'Give')),
  ('He washes and dries his fingers', ('He washes and dries his fingers, and gives', 'Wash and dry the fingers, and give')), ('When this has been done, he says:', X), ('On the way he says by turns', ('he says', 'say'))],
 'visit': [('On entering the house, or the room', 'On entering the house, or the room of the sick:'), ('To pray over him, the eldest friar', F), ('When he promises', (', the priest says:', ':')), ('He signs himself on the forehead', [('He signs himself', 'Sign yourself')]), ('The shorter form of the Order’s book', F),
  ('The priest puts both hands', [('The priest puts', 'Put'), (', and says:', ':')]), ('He puts both hands', [('He puts', 'Put'), ('and says the prayer', 'and say the prayer')]), ('Then:', X), ('Then the priest adds:', X)],
 'blessings': [('It is sprinkled with holy water', 'Sprinkle it with holy water.'), ('They are sprinkled with holy water', 'Sprinkle them with holy water.'), ('The priest kneels before the cross', 'Kneel before the cross, venerate it and kiss it; so do all who wish.'), ('He puts salt', ('He puts', 'Put')),
  ('He touches the vessel', [('He touches', 'Touch'), ('and makes', 'and make')]), ('The priest says the antiphon:', 'The antiphon:'), ('On entering the house he says:', 'On entering the house:'), ('Sprinkling the rooms, he says:', 'Sprinkle the rooms, saying:'),
  ('The antiphon Aspérges me is repeated', 'The antiphon *Aspérges me* is repeated. Then:'), ('In surplice and white stole. A server', '+On coming in:'), ('Sprinkling the chief rooms', '+Sprinkle the chief rooms and those who live there, with the antiphon:'), ('The antiphon Vidi aquam is repeated', 'The antiphon *Vidi aquam* is repeated. Then:'),
  ('Psalm 50 is said:', 'Psalm 50:'), ('Without Dóminus vobíscum and Orémus, this', '+At once this prayer:'), ('He sprinkles the oil', ('He sprinkles', 'Sprinkle')), ('She kneels at the door of the church', '+She kneels at the door of the church with a lighted candle. Sprinkle her, and say:'),
  ('He gives the end of his stole', 'Give the end of the stole into her hand, and lead her into the church, saying:'), ('She kneels before the altar', 'She kneels before the altar and gives thanks to God. Say:'), ('He sprinkles her again', ('He sprinkles', 'Sprinkle')), ('He sprinkles the infant', ('He sprinkles', 'Sprinkle')),
  ('The children come to the church', '+First say a few simple words to the children.'), ('Standing and facing them, he says:', 'Standing, facing them:'), ('The priest says:', X), ('Making the sign of the cross over', 'Make the sign of the cross over the children with the right hand, saying:'),
  ('In the stole, without chasuble', '+Hold two lighted candles, joined as a cross, under the chin of each one:'), ('They can also say other prayers', F), ('On entering any house they can', '+On entering any house, these words may be said:'), ('He sprinkles with holy water, saying:', 'Sprinkle with holy water, saying:'),
  ('Then the canticle of the three young', 'The canticle of the three young men:'), ('Put a blessed image of St Vincent', '+Put a blessed image of St Vincent up in sight of the field.'), ('Lastly the infested places', 'Lastly sprinkle the infested places with holy water.'), ('The veil is sprinkled', 'Sprinkle the veil with holy water.'),
  ('The garment is sprinkled', 'Sprinkle the garment with holy water.'), ('The girdle is sprinkled', 'Sprinkle the girdle with holy water.'), ('He sprinkles them with holy water, and, making', 'Sprinkle them with holy water, and say, making the sign of the cross:'), ('After sacramental absolution, any', '+After sacramental absolution:'),
  ('In the Chapter, when no strangers', '+The one who presides, after *Benedícite*:'), ('The letters of the indulgence are read', '+The letters of the indulgence are read out, and a short sermon follows. Then kneel before the altar:'), ('He stands and says:', 'Stand:'),
  ('He goes to the Epistle side and blesses', 'Go to the Epistle side, and bless the people with a single sign of the cross, saying aloud:'), ('The place is sprinkled', 'Sprinkle the place with holy water.'), ('Then he turns towards the clouds', 'Turn towards the clouds, and sign them with the sign of the Cross, saying:'),
  ('Then he holds up the Cross', 'Hold up the Cross in the air, saying:'), ('Then holy water is sprinkled', 'Sprinkle holy water in the form of a cross ✠ on the four sides.'), ('This blessing can be used for all things', F)],
}
SICK = '{sick friar|sick sister|sick friars|sick sisters}'
WHO = r'(Prior|Prelate|community|Hebdomadary|Hebdomadarian|Promoter|priest|Reader|cantors|Cantor|friars|Superior|Provincial|Master)'
def tidy(one, s):
    """what holds for every rite: a direction that only says who speaks is his name; to the one priest it speaks in the second person"""
    m = re.fullmatch(r'(?:(?:Then|And|Afterwards),? )?[Tt]he ' + WHO + r' (?:says|say|answers|answer|adds|begins)(?: then)?:', s)
    if m: return X if one and m[1] == 'priest' else 'The %s:' % m[1]
    if one and re.fullmatch(r'(?:Then |Afterwards )?[Hh]e (?:says|adds|goes on)(?: then)?:', s): return X
    if one: s = re.sub(r'^(?:Then |Lastly |Afterwards )?(?:He|he|The priest|the priest) sprinkles\b', 'Sprinkle', s)
    return s
def other(c): return bool(re.match(r'(The|One of|He|She|They|All|Answer)\b', c) and c.endswith(':') and not re.search(r'\. (Say|Turn|Answer|Bless|Sprinkle|Sitting|Before)\b', c) and c not in ('The priest:',) and not re.match(r'The (antiphon|psalm|absolution|Te Deum|canticle|Our Father|Misere)', c))
def run(done):
    n = {'F': 0, 'X': 0, 'J': 0, 'short': 0}; used = set()
    for r in done:
        T = R.get(r['id'], []) + R['*']; one = r['id'] in ONE
        for ed, p in parts(r):
            last = ''
            for l in p['lines']:
                if l['k'] != 'R' or not l.get('sh') or l.get('gk') or l.get('ab') or l.get('top') or r['id'] == 'rules': continue
                s = l.get('dir') or l['sh']; t = norm(s); h = [x for x in T if t.startswith(x[0])]; tap = False
                if h:
                    x = max(h, key=lambda x: len(x[0])); a = x[1]; used.add((r['id'] if x in R.get(r['id'], []) else '*', x[0]))
                    if a == X and one and other(last): l['dir' if l.get('dir') else 'sh'] = last = 'The priest:'; n['short'] += 1; continue
                    if a in ('F', 'X', 'J'): l[{'F': 'gk', 'X': 'no', 'J': 'ab'}[a]] = 1; n[a] += 1; continue
                    if a == SICK:   # "He asks pardon ... The priest answers that all is forgiven."
                        q = re.search(r'\{He asks\|She asks\|They ask\|They ask\} pardon of all present\. The priest answers', s); assert q, s
                        new = s.replace(q[0], 'The ' + SICK + ' {asks|asks|ask|ask} pardon of all present. Answer')
                    elif isinstance(a, str): tap = a[0] == '+'; new = a.lstrip('+')
                    else:
                        new = s
                        for u, v in (a if isinstance(a, list) else [a]): assert u in new, (r['id'], u, new); new = new.replace(u, v, 1)
                else: new = tidy(one, s)
                if new == X:
                    if not (one and other(last)): l['no'] = 1; n['X'] += 1; continue
                    new = 'The priest:'   # (another has spoken before him)
                last = norm(new)
                if new == s: continue
                assert new.count('[[') == new.count(']]') and new.count('*') % 2 == 0, new; n['short'] += 1
                if l.get('dir') or tap: l['dir'] = new
                else: l['sh'] = new
    dead = [(k, x[0]) for k, v in R.items() for x in v if (k, x[0]) not in used]
    print('directions (cues.py):', n, '| lines that fit nothing:', dead or 'none')
