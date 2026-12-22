#!/usr/bin/env python3
"""names.py: English names with their Latin, for the name boxes of the rites (Joseph, 22 Dec 2026: "Convert the english name to latin automatically"). Writes data/rites/names.json.
Each name stands here with its Latin as the Order's books on this site have it (Breviaries, Martyrologies); the other cases follow the ordinary declensions. A name none of whose forms is found in those
books is left out (python3 tools/rites/names.py COUNTS lists them), and the page asks for its Latin instead of guessing.
Kinds: -a first declension; -as (Thomas, Andréas); -us second; 3:stem third declension with that stem; i the same in every case."""
import json, os, re, sys, collections
W = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
M = '''
Aaron=Aaron:i; Abraham=Abraham:i; Adalbert=Adalbértus; Adam=Adam:i; Adrian,Hadrian=Adriánus; Aidan=Aidánus; Alan,Allan,Allen=Alánus; Alban=Albánus; Albert,Bert=Albértus; Alexander,Alex=Alexánder:2:Alexándr; Alexis,Alexius=Aléxius;
Aloysius=Aloísius; Alphonsus,Alfonso,Alphonse=Alphónsus; Ambrose=Ambrósius; Andrew,Andre,Andrea=Andréas; Angelus,Angelo=Ángelus; Anselm=Ansélmus; Anthony,Antony,Antonio,Anton,Tony=Antónius; Antoninus,Antonin,Antonino=Antonínus; Apollinaris=Apollináris:3:Apollinár; Arnold=Arnáldus; Athanasius=Athanásius; Augustine,Austin,Augustin=Augustínus;
Barnabas,Barnaby=Bárnabas; Bartholomew=Bartholomǽus|Bartholomæus; Basil=Basilíus; Bede=Beda; Benedict,Benedetto=Benedíctus; Benjamin,Ben=Bénjamin:i; Bernard=Bernárdus; Bernardine,Bernardin,Bernardino=Bernardínus; Bertrand=Bertrándus; Blaise,Blase=Blásius; Bonaventure=Bonaventúra; Boniface=Bonifátius|Bonifácius; Brendan=Brendánus; Bruno=Bruno:3:Brunón;
Cajetan=Cajetánus; Callistus,Callixtus=Callístus; Camillus=Camíllus; Casimir=Casimírus; Celestine=Cælestínus; Ceslaus,Ceslas=Cesláus; Charles,Carl,Carlo,Carlos=Cárolus; Christian=Christiánus; Christopher,Chris=Christóphorus; Clement=Clemens:3:Clemént; Columba=Colúmba; Columban=Columbánus; Conrad=Conrádus; Constantine=Constantínus; Cornelius=Cornélius; Cosmas=Cosmas; Crispin=Crispínus; Cuthbert=Cuthbértus; Cyprian=Cypriánus; Cyriacus=Cyríacus; Cyril=Cyríllus;
Damasus=Dámasus; Damian,Damien=Damiánus; Daniel,Dan=Dániel:3:Daniél; David,Dave=David:i; Declan=Declánus; Denis,Dennis,Dionysius=Dionýsius|Dionysius; Dominic,Dominick,Domingo,Domenico=Domínicus; Donald=Donáldus; Donatus=Donátus; Dunstan=Dunstánus;
Edgar=Edgárus; Edmund,Edmond=Edmúndus; Edward,Ed=Eduárdus; Edwin=Edwínus; Elias,Elijah=Elías; Emeric,Emerich=Emerícus; Emmanuel,Immanuel=Emmánuel:3:Emmanuél; Ephraem,Ephrem,Ephraim=Ephræm:i; Eric,Erik=Erícus; Eugene=Eugénius; Eusebius=Eusébius; Eustace,Eustachius=Eustáchius; Ezechiel,Ezekiel=Ezéchiel:3:Ezechiél;
Fabian=Fabiánus; Faustinus=Faustínus; Felician=Feliciánus; Felix=Felix:3:Felíc; Ferdinand,Fernando=Ferdinándus; Fidelis=Fidélis:3:Fidél; Finnian,Finian=Finiánus; Flavian=Flaviánus; Florian=Floriánus; Francis,Francisco,Francesco,Frank=Francíscus; Frederick,Frederic,Fred=Fridericus|Friderícus; Fulgentius=Fulgéntius;
Gabriel=Gábriel:3:Gabriél; Gaspar,Jasper,Caspar=Gaspar:3:Gáspar; Gelasius=Gelásius; George,Jorge=Geórgius; Gerald=Geráldus; Gerard=Gerárdus; Germanus,Germain=Germánus; Gervase=Gervásius; Gilbert=Gilbértus; Giles=Ægídius; Godfrey,Geoffrey,Jeffrey=Godefrídus; Gonzalo,Gundisalvus=Gundisálvus; Gregory,Greg=Gregórius; Guy=Guido:3:Guidón;
Henry,Henri,Harry=Henrícus; Herbert=Heribértus; Herman=Hermánnus; Hermenegild=Hermenegíldus; Hilarion=Hilárion:3:Hilarión; Hilary=Hilárius; Hippolytus=Hippólytus; Hubert=Hubértus; Hugh,Hugo=Hugo:3:Hugón; Humbert=Humbértus; Hyacinth,Jacek=Hyacínthus;
Ignatius,Ignacio=Ignátius; Innocent=Innocéntius; Irenaeus,Ireneus=Irenǽus|Irenæus; Isaac=Isaac:i; Isaias,Isaiah=Isaías; Isidore=Isidórus; Ivo,Yves=Ivo:3:Ivón;
James,Jacob,Jim,Santiago=Jacóbus; Didacus,Diego=Dídacus; Januarius=Januárius; Jeremias,Jeremiah,Jeremy=Jeremías; Jerome=Hierónymus; Joachim=Jóachim:i; Joel=Joel:3:Joél; John,Juan,Jean,Giovanni,Jan,Ian,Sean,Shane,Jack=Joánnes:3:Joánn; Jonas,Jonah=Jonas; Jordan=Jordánus; Josaphat=Jósaphat:i; Joseph,Jose,Giuseppe,Joe=Joseph:i; Joshua,Josue=Jósue:i; Jude,Judas,Thaddeus-Jude=Judas; Julian=Juliánus; Julius=Július; Justin=Justínus; Justus=Justus;
Kenneth=Kennéthus; Kevin=Coemgénus; Kilian=Chiliánus; Lambert=Lambértus; Laurence,Lawrence,Lorenzo=Lauréntius; Lazarus=Lázarus; Leander=Leánder:2:Leándr; Leo,Leon=Leo:3:León; Leonard=Leonárdus; Leopold=Leopóldus; Linus=Linus; Louis,Lewis,Luis,Luigi=Ludovícus; Lucian=Luciánus; Lucius=Lúcius; Luke,Lucas=Lucas;
Magnus=Magnus; Malachy=Malachías; Marcellinus=Marcellínus; Marcellus=Marcéllus; Marian=Mariánus; Marius,Mario=Márius; Mark,Marcus,Marco=Marcus; Martial=Martiális:3:Martiál; Martin=Martínus; Matthew,Matt,Mateo=Matthǽus|Matthæus; Matthias=Matthías; Maurice=Maurítius; Maurus=Maurus; Maximilian,Max=Maximiliánus; Maximus=Máximus; Melchior=Mélchior:3:Melchiór; Mercurius=Mercúrius; Methodius=Methódius; Michael,Mike,Miguel,Michele=Míchael:3:Michaél; Moses=Móyses:3:Móys;
Nazarius=Nazárius; Nicholas,Nicolas,Nick=Nicoláus; Nicodemus=Nicodémus; Norbert=Norbértus; Odo=Odo:3:Odón; Oliver=Olivérius; Osmund=Osmúndus; Oswald=Oswáldus; Otto=Otto:3:Ottón;
Pancras=Pancrátius; Pantaleon=Pantáleon:3:Pantaleón; Paschal,Pascal=Paschális:3:Paschál; Patrick=Patrícius; Paul,Pablo,Paolo=Paulus; Paulinus=Paulínus; Perpetuus=Perpétuus; Peter,Pedro,Pierre,Pietro=Petrus; Philip,Phillip,Felipe=Philíppus; Pius,Pio=Pius; Placid=Plácidus; Polycarp=Polycárpus; Pontian=Pontiánus; Procopius=Procópius; Prosper=Prosper:2:Próspr;
Quentin=Quintínus; Raphael,Rafael=Ráphael:3:Raphaél; Ralph,Rudolph,Rudolf=Rodúlphus; Raymond,Ramon=Raymúndus; Reginald=Reginaldus|Regináldus; Remigius,Remy=Remígius; René,Rene,Renatus=Renátus; Richard,Rick=Richárdus; Robert,Rob,Bob=Robértus; Roch,Rocco=Rochus; Roger=Rogérius; Romanus,Roman=Románus; Romuald=Romuáldus; Rufinus=Rufínus; Rupert=Rupértus;
Samson=Samson:3:Samsón; Samuel,Sam=Sámuel:3:Samuél; Sebastian=Sebastiánus; Seraphim=Séraphim:i; Sergius=Sérgius; Severinus=Severínus; Sigismund=Sigismúndus; Silas=Silas; Silvanus=Silvánus; Silverius=Silvérius; Silvester,Sylvester=Silvéster:2:Silvéstr; Simeon=Símeon:3:Simeón; Simon=Simon:3:Simón; Sixtus=Xystus; Stanislaus,Stanislas=Stanisláus; Stephen,Steven,Stefan,Esteban=Stéphanus;
Thaddeus,Tadeusz=Thaddǽus|Thaddæus; Theodore=Theodórus; Theodosius=Theodósius; Theophilus=Theóphilus; Thomas,Tom,Tomas=Thomas; Timothy,Tim=Timótheus; Titus=Titus; Tobias,Toby=Tobías; Turibius=Turíbius; Urban=Urbánus; Valentine=Valentínus; Valerian=Valeriánus; Valerius=Valérius; Victor=Victor:3:Victór; Vincent,Vicente,Vincenzo=Vincéntius; Vitalis=Vitális:3:Vitál; Vitus=Vitus; Vladimir=Vladimírus;
Walter=Walthérus|Gualtérus; Wenceslaus,Wenceslas=Wenceslaus|Wencesláus; Wilfrid,Wilfred=Wilfrídus; William,Will,Bill,Guillaume,Guillermo=Guilélmus|Guillélmus|Gulielmus|Willélmus; Willibrord=Willibrórdus; Zachary,Zacharias,Zachariah=Zacharías; Zeno=Zeno:3:Zenón
'''
F = '''
Adelaide=Adeláides:3:Adeláid; Agatha=Agatha|Ágatha; Agnes,Ines=Agnes:3:Agnét; Alice=Alícia; Anastasia=Anastásia; Angela=Angela|Ángela; Anne,Anna,Ann,Hannah,Ana=Anna; Antonia=Antónia; Apollonia=Apollónia; Barbara=Bárbara; Beatrice,Beatrix,Beatriz=Beátrix:3:Beatríc; Benedicta=Benedícta; Benvenuta=Benvenúta; Bernadette=Bernárda; Bibiana,Viviana,Vivian=Bibiána; Blanche,Blanca,Bianca=Blanca; Bridget,Brigid,Brigitte,Brigida=Birgítta|Brígida|Brigida; Cecilia,Cecily,Celia=Cæcília; Catherine,Catharine,Katherine,Kathryn,Katharine,Catalina,Caterina,Kate,Katie=Catharína; Christina,Christine,Kristina=Christína; Clara,Clare,Claire,Chiara=Clara; Columba=Colúmba; Cunegunda,Kinga=Cunegúndis:3:Cunegúnd; Diana=Diána; Dominica=Domínica; Dorothy,Dorothea=Doróthea; Elizabeth,Isabel,Isabella,Isabelle,Elisabeth,Lisa=Elísabeth:i; Emily,Emilia=Æmília; Emmanuela,Manuela=Emmanuéla; Eugenia=Eugénia; Eulalia=Eulália; Euphemia=Euphémia; Euphrasia=Euphrásia; Eva,Eve=Heva; Felicity,Felicitas=Felícitas:3:Felicitát; Flora=Flora; Frances,Francesca,Francisca=Francísca; Gemma=Gemma; Genevieve=Genovéfa; Gertrude=Gertrúdis:3:Gertrúd; Hedwig=Hedwígis:3:Hedwíg; Helen,Helena,Ellen,Elena=Hélena; Hildegard=Hildegárdis:3:Hildegárd; Imelda=Imélda; Irene=Iréne:3:Irén; Jane,Joan,Joanna,Joanne,Juana,Jeanne=Joánna; Josephine=Josephína; Judith=Judith:i; Julia,Julie=Júlia; Juliana,Gillian=Juliána; Justina=Justína; Laura=Laura; Leocadia=Leocádia; Lucy,Lucia=Lúcia; Louise,Louisa,Luisa=Ludovíca; Magdalen,Magdalene,Madeleine,Magdalena=Magdaléna; Margaret,Margarita,Marguerite,Margherita,Greta=Margaríta; Mary,Maria,Marie,Miriam=María; Marina=Marína; Martha=Martha; Martina=Martína; Matilda=Mathíldis:3:Mathíld; Melania,Melanie=Melánia; Monica=Mónica; Natalia,Natalie=Natália; Osanna,Hosanna=Osánna; Paula=Paula; Pauline,Paulina=Paulína; Perpetua=Perpétua; Petronilla=Petronílla; Philomena=Philoména; Praxedes=Praxédes:3:Praxéd; Prisca=Prisca; Priscilla=Priscílla; Pudentiana=Pudentiána; Rebecca=Rebécca; Regina=Regína; Rita=Rita; Rose,Rosa=Rosa; Ruth=Ruth:i; Sabina,Sabine=Sabína; Sarah,Sara=Sara; Scholastica=Scholástica; Sophia,Sophie,Sofia=Sophía|Sóphia; Stephanie,Stephania=Stephána; Susanna,Susan,Suzanne=Susánna; Sibyl,Sybil,Sibyllina=Sibyllína; Teresa,Theresa,Therese=Terésia|Therésia; Theodora=Theodóra; Ursula=Úrsula|Ursula; Veronica=Verónica; Victoria=Victória; Villana=Villána; Winifred=Winefrída; Zita=Zita
'''
def cases(la, kind):
    """nominative, genitive, dative, accusative"""
    k = kind.split(':') if kind else []
    if k and k[0] == 'i': return [la] * 4
    if k and k[0] == '3':
        s = k[1]; return [la, s + 'is', s + 'i', s + 'em']
    if k and k[0] == '2':
        s = k[1]; return [la, s + 'i', s + 'o', s + 'um']
    if la.endswith('as'): s = la[:-2]; return [la, s + 'æ', s + 'æ', s + 'am']
    if la.endswith('us'): s = la[:-2]; return [la, s + 'i', s + 'o', s + 'um']
    if la.endswith('a'): s = la[:-1]; return [la, s + 'æ', s + 'æ', s + 'am']
    raise SystemExit(la)
def read(t):
    out = []
    for e in re.split(r';\s*', ' '.join(t.split())):
        if not e: continue
        en, r = e.split('='); r, _, kind = r.partition(':'); out.append((en.split(','), r.split('|'), kind))
    return out
if __name__ == '__main__':
    C = json.load(open(sys.argv[1], encoding='utf-8')) if len(sys.argv) > 1 else None
    keep = json.load(open(os.path.join(W, 'data', 'rites', 'names.json'), encoding='utf-8')) if not C and os.path.exists(os.path.join(W, 'data', 'rites', 'names.json')) else None
    O = {'m': {}, 'f': {}}; miss = []; part = []
    for g, T in (('m', M), ('f', F)):
        for ens, las, kind in read(T):
            best = None
            for la in las:
                cs = cases(la, kind); n = [C.get(x, 0) for x in cs] if C else [1]
                if C is None and keep and not any(keep[g].get(e.lower()) == cs for e in ens): n = [0]
                if sum(n) and (best is None or sum(n) > best[1]): best = (cs, sum(n), n)
            if not best: miss.append(ens[0] + '=' + las[0]); continue
            if C and best[2][0] == 0: part.append('%s: %s' % (ens[0], [(x, y) for x, y in zip(best[0], best[2])]))
            for e in ens: O[g].setdefault(e.lower(), best[0])
    json.dump(O, open(os.path.join(W, 'data', 'rites', 'names.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print({k: len(v) for k, v in O.items()}); print('left out (not in the books):', ', '.join(miss))
    if C: print('nominative not in the books, only another case:'); print('\n'.join(part))
