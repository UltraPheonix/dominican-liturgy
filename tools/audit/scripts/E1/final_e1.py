"""E1 last batch (2 Dec): (a) prayers read by eye on their 1959 page (the pairing had missed them) -> 'dm';
(b) G491 pc: 1959 wording with the 1939 names -> 'ai'; (c) no 1959 text at all (vigils and octaves abolished in 1955, votives the
1959 Missal does not print, memories it omits) -> AI translation of the 1939 Latin, close to it, in the 1959's register -> 'ai'."""
import json, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import get, stateZ, FULL, ltype
from e1 import cur, assemble
DOM = "O God, You were pleased to enlighten Your Church with the merits and teaching of blessed Dominic, Your confessor and our father; grant, at his intercession, that she may not be wanting in temporal help, and may always increase in spiritual growth: through our Lord."
LOU = "We have partaken, O Lord, of this divine sacrament, the ceaseless token of Your passion; grant to the prayers of blessed Louis Mary, Your confessor, we beseech You, that this gift which You have bestowed on us with unspeakable love, may avail us for salvation: who live and reign."
SAC = "Refreshed by this sacred gift, we humbly beseech You, O Lord, that what we do in this rite of fitting homage, we may feel to be for an increase of Your salvation: through our Lord."
DED = "Incline, O Lord, we beseech You to our prayers: that while we give You these present offerings, we may through You, our helper, worthily obtain eternal rewards: through our Lord."
M = 'memoriae|'
DM = {  # key: (text as printed, pdf page)
 'orations|Adv4|pc': ("Having received Your gifts, O Lord, we pray You, that the work of our salvation may advance, by each performance of this sacred rite: through our Lord.", 51),
 'orations|Nat2|pc': ("Grant, we beseech You, O Lord, that these most sacred mysteries, which we have received in honor of the most lovable name of Your Son, our Lord Jesus Christ, may enkindle our hearts to love this saving name of Jesus and may happily incite us to rejoice in God our Savior: through the same Lord.", 75),
 'orations|5aw|se': ("Make us, O Lord, we pray, truly fit to offer these gifts whereby we commemorate the institution of this blessed sacrament: through our Lord.", 122),
 'orations|Quad2m|se': ("May this victim of atonement and praise, O Lord, make us worthy of Your protection: through our Lord.", 173),
 'orations|Quad3|or': ("We beseech You almighty God, look down upon the desires of the humble, and stretch forth the right hand of Your majesty in our defence: through our Lord.", 199),
 'orations|Quad4t|or': ("May the fasts of this holy observance, we beseech You, O Lord, yield us a growth in goodness of life and the abiding help of Your loving-kindness: through our Lord.", 243),
 'orations|Quad5s|pc': ("Filled with the bounty of Your divine gift, we beseech You, O Lord our God, that we may ever live by sharing in the same: through our Lord.", 305),
 'orations|Quad6h|pc': ("Refreshed with the food of life, we beseech You, O Lord our God, that what we seek for during our mortal life, we may obtain by the gift of Your immortality. Through our Lord.", 373),
 'orations|Pasc2w|pc': ("Refreshed at the fountainhead of Your divine gift, we beseech You, O Lord our God; that even as You make us enjoy the protection of the blessed Joseph, so You would also make us, through His merits and pleadings, to share in the glory of heaven: through our Lord.", 474),
 'orations|Pent0m|se': ("Graciously sanctify these gifts, O Lord, we beseech You; and having received this offering of a spiritual victim, make us a never-ending sacrifice to You: through our Lord.", 504),
 'orations|Pent0m|pc': ("Abide, O Lord, with Your people, we beseech You; and whom You have fed with these heavenly mysteries, defend from the wrath of the enemy: through our Lord.", 505),
 'orations|Pent2|se': ("May the sacrifice offered to Your name, O Lord, cleanse us and carry us onward day by day to a heavenly life: through our Lord.", 537),
 'orations|Pent2|pc': ("Having received these sacred gifts, we beseech You, O Lord, that by frequenting these mysteries the health of our souls may effectually increase: through our Lord.", 537),
 'orations|Pent18|pc': ("Nourished by Your sacred gift, O Lord, we return thanks, and humbly implore Your mercy that You would make us worthy of our share therein: through our Lord.", 613),
 'orations|Pent23|pc': ("We beseech You, almighty God, that those whom You have given to be gladdened by this divine participation, You may not let succumb to human dangers: through our Lord.", 630),
 'orations|Pent24|pc': ("Grant, we beseech You, O Lord, that through these sacraments we have received, whatever is amiss in our souls may be righted by their gift of healing: through our Lord.", 635),
 'orations|S0131|pc': ("O Lord, who have so amply satisfied us in this mystery of Your Body and Blood; grant, we beg You, that through the prayer of Your holy confessor John we may ever manifest the fullest thankfulness of heart: who live and reign.", 830),
 'orations|S0319|pc': ("We beseech You, O Lord, that through these hallowed mysteries of which we have partaken, the remembrance of the most blessed patriarch, Joseph, may be our strong defense; since he was accustomed to adore in the crib the Son of his beloved spouse, the maiden-mother: our Lord Jesus Christ Your Son: who lives and reigns with You.", 876),
 'orations|S0701|pc': ("Admitted to the heavenly banquet, O Lord, with joy we have drawn water from the living fountains of our Savior; may His blood become for us, we beseech You, a fountain of water springing up into life eternal: who lives and reigns with You.", 1024),
 'orations|S1003|or': ('O Lord, You have said, "Unless you become as little children, you shall not enter into the Kingdom of Heaven"; grant us, we beseech You, to follow in the footsteps of the holy maiden Theresa in humility and simplicity of heart, that we may attain to an eternal reward: who live and reign.', 1175),
 'orations|S1109|se': (DED, 1256), 'orations|S1118|se': (DED, 1256),
 'orations|S1206|or': ("O God, You adorned blessed bishop Nicholas with countless miracles; grant, we beseech You, that through his merits and prayers we may be delivered from the flames of hell: through our Lord.", 768),
 'orations|S1206|pc': ("May the sacrifice we have received, O Lord, on this feast day of Nicholas, Your holy bishop, strengthen us by its never failing protection: through our Lord.", 770),
 'orations|G494|pc': ("May the worshipful prayer of blessed John the Baptist go with us, O Lord, and implore Him, whose coming he foretold, to be gracious unto us: our Lord Jesus Christ Your Son: who lives and reigns with You.", 1002),
 'orations|S0424|pc': ("We humbly beseech You, almighty God, that these sacraments which we have received may serve to heal us by the power of that crown of Your most holy Son which we commemorate: through the same Lord.", 908),
 'orations|S0804|or': (DOM, 1075), 'orations|S0524|or': (DOM, 1075), 'orations|S0925|or': (DOM, 1075),
 'orations|S0817|pc': ("We, whom You have nourished with the boundless sweetness of Your body and blood, beseech You, O Lord, that, helped by the prayers of blessed Hyacinth, You would grant us to attain to eternal joy: who live and reign.", 1106),
 'orations|S1105|se': ("Mercifully receive this victim, O Lord, which we offer You to be consecrated in honor of blessed Martin, Your confessor; and grant through his holy prayer that it may yield us the fruit of salvation: through our Lord.", 1232),
 'orations|S0528b|se': ("At the prayer of Your blessed virgin, Mary Bartholomew, free us, O Lord, from all sin, who offer to You the bread of angels and the wine begetting virgins; that we may be worthy to be forever set amidst the unsullied ranks of the angels: through our Lord.", 968),
 'orations|S1026b|se': ("Receive, O Lord, this victim which we offer You, and grant through the merits of blessed Damian, Your confessor, that as he offered himself in sacrifice to You, so may we direct to You all the affections of our hearts: through our Lord.", 1215),
 'orations|S1126b|pc': ("May blessed James, Your confessor and bishop, intercede for us, O Lord, we pray: and grant through his prayers, that being strengthened with this heavenly food, we may scorn all earthly things: through our Lord.", 1252),
 'orations|S0815|se': ("May the prayer of the mother of God help Your people, O Lord, that we may feel her intercession for us in heavenly glory, whom we know to have passed out of this life to satisfy the condition of our mortality: through the same Lord.", 1099),
 'orations|C110s|se': ("Receive, O Lord, we pray, the gift offered on behalf of the hallowed bond of wedlock; and as You bestowed the gift, also dispose the work: through our Lord.", 1291),
 'orations|S0428|pc': (LOU, 915), 'orations|S0428b|pc': (LOU, 915),
 'orations|S0610b|pc': ("Be bounteous, O Lord, to us, who have partaken of this sacrifice; and grant us, through the merits of the blessed confessor and bishop, John, every good grace in this life and the reward of eternal recompense in the life to come: through our Lord.", 986),
 'orations|S0707b|or': ("O God, who by the grace of Your blessing raised to heaven blessed Benedict, Your chief bishop; sanctify Your people, we pray, with a new blessing of Your grace, that You may for the sake of his merits and prayers defend us from all threatening perils: through our Lord.", 1032),
 'orations|S0716|or': ("O God, who has crowned the order of Carmel with the special title of the most blessed Mary, ever a virgin and Your mother; mercifully grant that we who keep her feast today with a solemn rite, may be shielded by her protection and deserve to reach the joys that never end: who live and reign.", 1042),
 'orations|S0808b|se': ("O God, in whose sight this victim which we offer ever appears propitious; grant through the merits of blessed Jane and of her son Dominic, that it may be an aid to our salvation: through our Lord.", 1088),
 'orations|S0808b|pc': ("Nourished by this heavenly sweetness, we entreat Your boundless mercy, O God, that this victim may, through the pleading merits of blessed Jane and her holy son Dominic, be to us a cleansing from sin, a partaking of grace, and a means toward obtaining eternal reward: through our Lord.", 1088),
 'orations|S0529b|or': ("O God, for whose love and for zeal in keeping the faith, blessed William and his companions fell by the swords of wicked men; grant by their prayers that we may be firm in the faith and ever love You with all our hearts: through our Lord.", 969),
 'orations|S0506|pc': ("Refreshed with this bread of heaven, O Lord, we pray to be nourished for life eternal: through our Lord.", 941),
 'orations|S1031|se': ("Receive with gracious kindness, we pray You, O merciful God, these gifts offered to Your majesty, that they may be helpful to us through the prayers of those whose hallowed relics we venerate in this church: through our Lord.", 1220),
 M+'1129|S. Saturnini Ep. et Mart.|pc': ("May the partaking of Your sacrament sanctify us, we pray You, O Lord, and through the intercession of blessed Saturninus, Your martyr, make us acceptable to You: through our Lord.", 760),
 M+'0414|SS. Tiburtii, Valeriani et Maximi MM.|pc': (SAC, 899), M+'0602|SS. Marcellini Presb. et Petri Exorcistæ MM.|pc': (SAC, 899),
 M+'0428|S. Pauli a Cruce Conf.|pc': ("We have partaken, O Lord, of this divine sacrament, the everlasting memorial of Your boundless love; by the merits and example of Saint Paul grant us, we pray, that from Your fountains we may draw water welling up to everlasting life; and that in deed and life we may bear Your most holy passion as a seal upon our hearts: who live and reign.", 915),
 M+'0915|S. Nicomedis Mart.|pc': ("May the sacraments we have received cleanse us, O Lord, we pray, and through the pleading of blessed Nicomedes, Your martyr, may they free us from all vices: through our Lord.", 1147),
}
ADAPT = {'orations|G491|pc': ("Filled with the gift of Your salvation, we humbly beseech You, O Lord, that, through the intercession of Your holy martyrs Gervase and Protase, we may receive new life by the effect of that which we delight to taste: through our Lord.", 997)}
AI = {
 'orations|C64s|or': "O God, who for the glory of Your majesty and the salvation of mankind appointed Your Only-begotten Son the supreme and eternal Priest; grant that those whom He has chosen to be His ministers and the stewards of His mysteries may be found faithful in fulfilling the ministry they have received: through the same Lord.",
 'orations|C64s|se': "May our mediator, Jesus Christ, render these gifts acceptable to You, O Lord, and with Himself present us to You as victims pleasing in Your sight: who lives and reigns with You.",
 'orations|C64s|pc': "May the divine victim which we have offered and received give us life, we beseech You, O Lord; that, united to You in everlasting love, we may bring forth fruit that will abide: through our Lord.",
 'orations|C85s|or': "O God, who set right what has gone astray, gather what is scattered, and keep what You have gathered; we beseech You, mercifully pour forth upon the Christian people the grace of Your unity; that, putting away division and uniting itself to the true shepherd of Your Church, it may worthily serve You: through our Lord.",
 'orations|C85s|se': "Sanctify, O Lord, these gifts offered to You for the unity of the Christian people, and through them grant us the gifts of unity and peace in Your Church: through our Lord.",
 'orations|C85s|pc': "As this holy communion of Yours, O Lord, which we have received, foreshows the union of the faithful in You, so may it, we beseech You, bring about unity in Your Church: through our Lord.",
 'orations|C89s|or': "With humble entreaty, O Lord, we beseech You that in Your boundless goodness You would grant to the most holy Roman Church a pontiff who, by his loving zeal for us, may ever be pleasing to You, and by his wholesome government may be constantly revered by Your people for the glory of Your name: through our Lord.",
 'orations|C89s|se': "May the abundance of Your goodness grant us, O Lord, through the sacred gifts which we reverently offer You, to rejoice in a pontiff pleasing to Your majesty set over the government of holy mother Church: through our Lord.",
 'orations|C89s|pc': "Refreshed by the sacrament of Your precious body and blood, O Lord, may the wondrous grace of Your majesty gladden us with the grant of that supreme pontiff who will instruct Your people in virtue, and fill the minds of the faithful with the fragrance of spiritual sweetness: who live and reign.",
 'orations|C104s|or': "O God, who desire not the death but the repentance of sinners, mercifully turn Your people to Yourself, we beseech You; that while they are devoted to You, You may remove from them the scourges of Your anger: through our Lord.",
 'orations|C104s|se': "May the offering of this present sacrifice help us, we beseech You, O Lord; that it may mightily absolve us from all errors, and rescue us from the onset of all ruin: through our Lord.",
 'orations|C104s|pc': "Hear us, O God our Savior; and at the intercession of blessed Mary ever virgin, with all the saints, deliver Your people from the terrors of Your anger, and make them secure in the bounty of Your mercy: through our Lord.",
 'orations|S0909|or': "May Your holy martyr Gorgonius gladden us, O Lord, by his intercession, and make us rejoice in his holy feast: through our Lord.",
 'orations|S0909|se': "May the offering of our service be pleasing to You, O Lord, and may Your holy martyr Gorgonius plead on its behalf: through our Lord.",
 'orations|S0909|pc': "Look graciously, O Lord, we beseech You, upon Your family; and at the intercession of blessed Gorgonius, Your martyr, through these holy things which we have received, mercifully deliver us from all adversities: through our Lord.",
 'orations|S0911|or': "May the precious confession of Your blessed martyrs Protus and Hyacinth cherish us, O Lord, and their loving intercession ever protect us: through our Lord.",
 'orations|S0911|se': "In commemoration of Your holy martyrs Protus and Hyacinth, we pay You, O Lord, the gifts we owe; grant, we beseech You, that they may work in us the remedy of everlasting salvation: through our Lord.",
 'orations|S0911|pc': "May the prayer of Your blessed martyrs Protus and Hyacinth obtain for us, we beseech You, O Lord, that Your holy things which we have received may cleanse us: through our Lord.",
 'orations|S0615|or': "Grant to Your Church, we beseech You, O Lord, at the intercession of Your holy martyrs Vitus, Modestus and Crescentia, not to be proud-minded, but to advance in a humility pleasing to You; that, despising what is evil, she may practise with free charity whatever is right: through our Lord.",
 'orations|S0615|se': "As the gifts offered in honor of the saints bear witness to the glory of Your divine power, so, O Lord, may they bring us the effect of Your salvation: through our Lord.",
 'orations|S0615|pc': "Refreshed, O Lord, by the solemn blessing, we beseech You that, through the intercession of Your holy martyrs Vitus, Modestus and Crescentia, the medicine of the sacrament may profit both our bodies and our souls: through our Lord.",
 'orations|S0813|se': "Look, O Lord, upon the gifts of Your people, offered in devotion on the feast of Your saints; and may the witness they bore to Your truth profit us unto salvation: through our Lord.",
 'orations|S0813|pc': "May the communion of Your sacraments which we have received save us, O Lord, and confirm us in the light of Your truth: through our Lord.",
 'orations|S0922|or': "Grant, we beseech You, almighty God, that the festive solemnity of Your holy martyrs Maurice, Exuperius, Candidus, Vitalis, Innocent and their companions may gladden us; that we may glory in the heavenly birthday of those on whose prayers we rely: through our Lord.",
 'orations|S0922|se': "Look, we beseech You, O Lord, upon the gifts which we offer in commemoration of Your holy martyrs Maurice, Exuperius, Candidus, Vitalis, Innocent and their companions; and grant that, as they are acceptable in their honor, so they may be made profitable to us by their unceasing intercession: through our Lord.",
 'orations|S1210|or': "O God, who in Your mercy consecrated the house of the blessed virgin Mary by the mystery of the Word made flesh, and wondrously placed it in the bosom of Your Church; grant that, set apart from the tents of sinners, we may be made worthy dwellers in Your holy house: through the same Lord.",
 'orations|S1207v|or': "O God, who wondrously preserved the mother of Your Only-begotten Son from original sin in her conception; grant, we beseech You, that, guarded by her intercession, we may be made by You clean of heart to take part in her feast: through the same Lord.",
 'orations|S1207v|se': "May the prayer of the immaculate mother of God commend our gifts, O Lord, to Your mercy; for You preserved her from every stain of original sin, that she might be made worthy to become the dwelling-place of Your Son: who lives and reigns with You.",
 'orations|S0920v|or': "Grant, we beseech You, almighty God, that the venerable solemnity of blessed Matthew, Your apostle and evangelist, which we anticipate, may further our devotion and salvation: through our Lord.",
 'orations|S0920v|se': "Offering You these sacred mysteries in reverence for the apostolic dignity, we beseech You, O Lord, that through the prayers of blessed Matthew, Your apostle and evangelist, whose heavenly birthday we anticipate, Your people may ever both make known their desires and obtain what they desire: through our Lord.",
 'orations|S0920v|pc': "Appeased, O Lord, by the supplication of Your holy apostle and evangelist Matthew, grant us pardon, we beseech You, and bestow on us everlasting remedies: through our Lord.",
 'orations|S1027v|or': "Grant, we beseech You, almighty God, that as we anticipate the glorious heavenly birthday of Your apostles Simon and Jude, so they themselves may go before Your majesty on our behalf, that we may merit Your benefits: through our Lord.",
 'orations|S1027v|se': "With our gifts, O Lord, we go before the feast of Your holy apostles Simon and Jude, humbly entreating You that what is hindered by the obstacles of our conscience may be made acceptable by their merits: through our Lord.",
 'orations|S1027v|pc': "Having received the sacrament, O Lord, we humbly entreat You that, at the intercession of Your blessed apostles Simon and Jude, what we do in time we may receive unto life eternal: through our Lord.",
 'orations|S1031v|or': "O Lord our God, multiply Your grace upon us; and grant that we may follow in holy profession the joy of those whose glorious feast we anticipate: through our Lord.",
 'orations|S1031v|se': "We heap Your altar, O Lord, with the gifts we offer; grant, we beseech You, that by the prayers of all Your saints, whose coming feast we anticipate, they may profit us unto salvation: through our Lord.",
 'orations|S1031v|pc': "Filled with the sacraments and the joys of the longed-for festival, we beseech You, O Lord, that we may be helped by the prayers of those in whose remembrance they are offered: through our Lord.",
 M+'1207|Octava S. Andreæ Apost.|or': "May the oft-repeated feast of blessed Andrew, Your apostle, protect us, O Lord; that we may feel the unfailing defense of him whose patronage we unceasingly honor: through our Lord.",
 M+'1207|Octava S. Andreæ Apost.|se': "May these gifts, we beseech You, O Lord, which are offered at the intercession of Your venerable apostle Andrew, obtain for us a more abundant pardon: through our Lord.",
 M+'1207|Octava S. Andreæ Apost.|pc': "May blessed Andrew the apostle help Your family, O Lord, by his supplication to You; and may he who was the preacher of Your name become our loving advocate: through our Lord.",
 M+'0531|S. Angelæ Mericiæ Virg.|or': "O God, who willed that a new society of holy virgins should flourish in Your Church through blessed Angela; grant us by her intercession to live after the manner of the angels, that, renouncing all earthly things, we may be worthy to enjoy everlasting gladness: through our Lord.",
 M+'0531|S. Angelæ Mericiæ Virg.|se': "May the victim which we offer You, O Lord, in keeping the memory of blessed Angela, both implore pardon for our wickedness and win for us the gifts of Your grace: through our Lord.",
 M+'0531|S. Angelæ Mericiæ Virg.|pc': "Refreshed by the heavenly food, we humbly beseech You, O Lord, that by the prayers and example of blessed Angela, being cleansed from every stain, we may please You both in body and in mind: through our Lord.",
 M+'0811|S. Tiburtii Mart.|or': "May the continued protection of blessed Tiburtius, Your martyr, cherish us, O Lord; for You do not cease to look graciously upon those whom You have granted to be helped by such aids: through our Lord.",
 M+'0811|S. Tiburtii Mart.|se': "Be present, O Lord, to the prayers of Your people, be present to their gifts; that what is offered in these sacred mysteries may please You through the intercession of Your saints: through our Lord.",
 M+'0811|S. Tiburtii Mart.|pc': "We have received, O Lord, the pledge of eternal redemption; may it be to us, we beseech You, at the intercession of blessed Tiburtius, Your martyr, a help for this present life and for the life to come: through our Lord.",
}
WHY = {'dm': "1959 English as printed, read on the scan of its own page (the automatic pairing had missed it); its Latin there agrees with the 1939 Latin (OCR and spelling aside)",
       'adapt': "1959 wording (its Mass of SS. Mark and Marcellian, same Latin with other names) given the 1939 Missal's names Gervase and Protase: AI translation",
       'ai': "AI translation of the 1939 Missal's Latin, close to the Latin, in the 1959 Missal's register; the 1959 Missal has no text for it (vigil, octave or memory dropped in 1955, or a votive it does not print)"}
if __name__ == '__main__':
    T = json.load(open('ai_todo.json'))
    allk = list(DM) + list(ADAPT) + list(AI)
    print('todo not covered:', [k for k in T if k not in allk]); print('covered not in todo:', [k for k in allk if k not in T])
    F = '/home/claude/dominican-liturgy/tools/audit/fixes/E1.json'; E = json.load(open(F)); stateZ()
    files = {'orations': 'data/orations.js', 'memoriae': 'data/memoriae.js'}
    out = []; pending = {}; bad = []
    for k in allk:
        if k in DM: text, pg = DM[k]; kind = 'dm'
        elif k in ADAPT: text, pg = ADAPT[k]; kind = 'adapt'
        else: text, pg = AI[k], None; kind = 'ai'
        la = cur(k)[0]
        new, fl = assemble(text, la)
        if fl: bad.append((k, fl)); continue
        lab = 'dm' if kind == 'dm' else 'ai'
        file, rest = k.split('|', 1); mk, f = rest.rsplit('|', 1); fn = files[file]
        src = f'St Dominic Missal 1959, pdf p. {pg}' if pg else 'M39 Latin (as on the site); no 1959 text'
        why = WHY[kind] + (" (the words in parentheses left out, as its rubric directs for a church other than the one dedicated)" if k.endswith(('S1109|se', 'S1118|se')) else '')
        vv = get(file, [mk]); items = [([mk, f, 1], new, vv[f][1])]
        es = vv.get('en_src')
        if es is None and (fn, mk) in pending: pending[(fn, mk)]['new'][f] = lab
        elif es is None: items.append(([mk, 'en_src'], {f: lab}, None))
        else: items.append(([mk, 'en_src', f], lab, es.get(f)))
        for path, val, old in items:
            if val == old: continue
            e = {'file': fn, 'path': path, 'old': old, 'new': val, 'src': src, 'why': why if path[-1] == 1 else 'label: ' + ('St Dominic Missal 1959' if lab == 'dm' else 'AI translation')}
            if old is None: e['op'] = 'add'
            out.append(e)
            if path[-1] == 'en_src': pending[(fn, mk)] = e
    print('bad', bad)
    if not bad:
        E += out; json.dump(E, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('entries', len(out), 'total', len(E))
