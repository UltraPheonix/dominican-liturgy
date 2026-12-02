"""The flagged DM matches, each read on the 1959 scan by eye (dmimg2.py renders, 2 Dec): the 1959 text as printed where the OCR
was cut or garbled; the conclusion follows the 1939 Latin where the 1959 cue differs (its own Latin conclusion is not compared).
Updates /tmp/E1/review.json (new, flags=[]); batch.py then writes them."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e1 import FULL, ltype, cur
R = json.load(open('/tmp/E1/review.json')); P = json.load(open('/tmp/E1/plan.json'))
MAN = {
 'orations|Epi|se': "Look with mercy, O Lord, we beseech You, on the offerings of Your Church wherein are now no longer offered gold, frankincense and myrrh, but He who in these same gifts is revealed, is immolated and received, Jesus Christ Your Son our Lord: who lives and reigns with You.",
 'orations|Epi1|se': "We offer to You, O Lord, a victim of atonement, humbly entreating that through the intercession of the virgin mother of God and blessed Joseph, You would strongly establish our families in Your grace and peace: through the same Lord.",
 'orations|Quad3|se': "May this victim, we pray You, O Lord, cleanse us from our sins and sanctify the bodies and minds of Your servants for the celebration of this sacrifice: through our Lord.",
 'orations|Quad4w|se': "We humbly beseech You, almighty God, that our sins may be cleansed by these sacrifices; for then indeed do You bestow true health of body and soul: through our Lord.",
 'orations|Pent1|se': "Sanctify this victim we offer, O Lord, our God, we beseech You, through the invocation of Your holy name; and thereby make us an everlasting offering to You: through our Lord.",
 'orations|EmbSatSept|or': "Almighty and everlasting God, who by healthful fasting heals our bodies and souls, we humbly implore Your majesty that Your wrath being appeased by devout prayers and fastings, You may grant to us Your aid both now and hereafter: through our Lord.",
 'orations|S0208|or': "O God, who by means of Saint John ordained from heaven the Order of the Most Holy Trinity for the ransom of captives from the yoke of the Saracens; grant we beseech You, that through his intercession and Your help we may be freed from all bondage whether of soul or body: through our Lord.",
 'orations|S0613|or': "Let this solemn feast of blessed Anthony, Your confessor, gladden Your Church, O God, so that she may ever be strengthened by spiritual helps and be found worthy to enjoy unending gladness: through our Lord.",
 'orations|S0613|se': "Let this present offering, O Lord, become helpful to Your flock for whom You were pleased to offer Yourself a living victim to Your Father: who with the same God the Father and the Holy Spirit, live and reign God, forever and ever.",
 'orations|S0914|se': "May this offering, we pray You, O Lord, cleanse us from all sin; even as on the altar of the cross it took away the sin of the whole world: through the same Lord.",
 'orations|S1104|se': "Grant, O merciful God, that this salutary offering, through the intercession of blessed Charles, Your confessor and bishop, may ever loosen us from the bonds of our sins, and defend us against all ills: through our Lord.",
 'orations|S1221|or': "Grant, O Lord, we beseech You, that we may glory in the feast of blessed Thomas Your apostle; so that we may be ever uplifted by his aid and, with fitting earnestness, follow after his faith: through, etc.",
 'orations|S1228|pc': "We have taken these votive gifts, O Lord, and we pray through the intercession of Your saints, You would grant that they may bestow on us help in our life here and towards life hereafter: through our Lord.",
 'orations|S0201|se': "May this victim, we beseech You, O Lord, cleanse our sins; may it sanctify the bodies and souls of Your servants for the offering of this sacrifice: through our Lord.",
 'orations|S0214|pc': "May our hope of eternal salvation which You will us to have through the partaking of Your body and blood abide unshaken, O Lord; and may the prayers of blessed Jordan be an intercession ever strengthening us to obtain the crown of glory: who live and reign.",
 'orations|S0325|pc': "Pour forth, we beseech You, O Lord, Your grace into our hearts; that we, to whom the incarnation of Christ Your Son was made known by the message of an angel, may, by His passion and cross, be brought to the glory of His resurrection: through the same Lord.",
 'orations|S0507|pc': "You have nourished Your family with holy gifts, O Lord; quicken us we pray You, through the constant help of blessed Stanislaus, Your martyr and bishop, whose feast we are keeping: through our Lord.",
 'orations|S0817|se': "Through the intercession of Your most holy mother, may blessed Hyacinth, who fearlessly walked upon the waters, bring this sacred victim before the sight of Your divine majesty, O Lord; and mercifully be pleased to accept it as offered for our salvation: through our Lord.",
 'orations|S0821|or': "Almighty and merciful God, who in every path of life endowed blessed Jane Frances, inflamed with Your love, with a wondrous fortitude of soul for advancing in the way of perfection, and willed to adorn Your Church through her with a new family; grant to her merits and prayers, that we, who, conscious of our weakness, rely on Your strength, may, through the help of Your heavenly grace, conquer all our foes: through our Lord.",
 'orations|S0918|pc': "Refreshed with the bread of heaven, bestow on us, almighty God, ever to grow in Your love through the intercession of the blessed confessor, John, on whom You bestowed purity of life and a perfect love: through our Lord.",
 'orations|S1105|or': "O God, who exalt the humble, and who made blessed Martin, Your confessor, to pass to the heavenly kingdom; grant through his merits and intercession, that we may so follow the example of his humility on earth, as to deserve to be exalted with him in heaven: through our Lord.",
 'orations|S0219b|or': "O God, who signally endowed blessed Alvarez, Your confessor, with the gifts of penance and divine love; grant that we, by his intercession and example, may ever bear the mortification of Christ in our bodies, and Your love in our hearts: through the same Lord.",
 'orations|S0904b|or': "O Lord, our hope, who enriched with an abundance of heavenly gifts the heart of blessed Catherine, filled with You alone; grant through the intercession of so glorious a virgin, that she may be wholly fastened to our hearts, who for our sakes was wholly fastened to the cross: Jesus Christ our Lord, Your Son: who lives and reigns with You.",
 'orations|S1013b|or': "O God, You forsake no one who trusts in You, and mercifully hear the prayer of the devout; grant, we entreat you, that what we cannot obtain of our own merits we may receive through the help of Your blessed virgin, Magdalene: through our Lord.",
 'orations|S1023b|or': "O God, who made blessed Bartholomew, Your confessor and bishop, wonderful in leading the enemies of the faith from the darkness of error to the light of truth, and in bringing back multitudes to peace and concord; grant through his intercession that Your peace, which passes all understanding, may keep our hearts and minds in Christ Jesus, our Lord: who lives and reigns with You.",
 'orations|S0428|or': "O God, who made Your confessor, blessed Louis Mary, a wonderful preacher of the mystery of the cross and of the most holy rosary, and who, through him implanted a new order in Your Church; grant through his intercession and merits, that through the life, death and resurrection of Your Only-begotten Son, we may attain to the rewards of eternal salvation: through the same Lord.",
 'orations|S0622b|se': "Appeased by this present offering, O Lord, and by the prayers of the blessed bishop and confessor, Innocent, bestow on Your flock the gifts of unity and peace: through our Lord.",
 'orations|S0917|or': "O Lord Jesus Christ, who, in order to enkindle our hearts with the flame of love in a world grown cold, renewed the marks of Your passion in the flesh of blessed Francis; mercifully grant by his merits and prayers, that we may always bear the cross and bring forth worthy fruits of penance: who live and reign.",
 'orations|S1231|pc': "Grant, we beseech You, almighty God, that giving thanks for Your gifts received, we may, through the intercession of blessed Sylvester, Your confessor and bishop, welcome gifts still greater: through our Lord.",
 'memoriae|0123|S. Emerentianæ Virg. et Mart.|se': "Receive, O Lord, the gifts which we offer on this the feast day of blessed Emerentiana, Your virgin and martyr, in whose patronage we place our hopes of deliverance: through our Lord.",
 'memoriae|0301|S. Albini Ep. et Conf.|pc': "Grant, we beseech You, almighty God, that giving thanks for Your gifts received, we may, through the prayers of blessed Albinus, Your confessor and bishop, welcome gifts still greater: through our Lord.",
 'memoriae|0728|SS. Nazarii, Celsi et Pantaleonis MM.|pc': "Grant, we beseech You, O Lord, through the intercession of Nazarius, Celsus and Pantaleon, Your holy martyrs, that what we have touched with our lips, we may receive with a pure heart: through our Lord.",
 'memoriae|0801|SS. Machabæorum MM.|se': "May these offered mysteries which we celebrate with gladness of heart in memory of Your steadfast martyrs, sanctify us, O Lord; and through them may both our safety and our joy be increased: through our Lord.",
 'memoriae|0806|SS. Xysti II Papæ, Felicissimi et Agapiti MM.|pc': "Grant, we beseech You, O Lord, through the intercession of Xystus, Felicissimus and Agapitus, Your holy martyrs, that what we have touched with our lips, we may receive with a pure heart: through our Lord.",
 'addiv|defPM|or': "O God, You have commanded us to honor our father and mother; in Your loving kindness have mercy on the souls of our parents; forgive them their sins, and bring us to see them in the joy of eternal light: through our Lord.",
}
for a, b in (('Quad4t', 'Quad3'), ('EmbWedSept', 'Quad3'), ('S0320b', 'S0613'), ('S0428b', 'S0428'), ('S0203', 'S0201'), ('S0525', 'S0201')):
    MAN['orations|%s|se' % a if b != 'S0428' else 'orations|%s|or' % a] = MAN['orations|%s|se' % b if b != 'S0428' else 'orations|%s|or' % b]
# accepted as OCR'd (checked on the scan): the text is right; only the flag or the cue differed
ACC = ['orations|Dec25_1|or', 'orations|Dec25_3|or', 'orations|Dec25_3|se', 'orations|7a|pc', 'orations|6a|se', 'orations|Quad6w|or', 'orations|Quad6w|sp',
       'orations|Pasc0|or', 'orations|Pasc0w|se', 'orations|Asc|or', 'orations|Pent0w|or', 'orations|Pent0f|pc', 'orations|Pent17|se', 'orations|EmbSatSeptS|or',
       'orations|ChristusRex|or', 'orations|S0711|pc', 'orations|S0806|se', 'orations|S0821|pc', 'orations|S1107b|se', 'orations|S1010b|or', 'orations|S1007|se',
       'orations|S0910_2|se', 'orations|C82s|pc', 'addiv|defFr|pc']
def force(dm, la, key):
    """the 1959 body + the conclusion of the 1939 Latin (verbatim where the 1959 prints it in full)"""
    if re.search(r'(?:ever and ever|without end)\.?$', dm): return dm
    t, same, _ = ltype(la)
    full = FULL[t]
    if same: full = full.replace('unity of the Holy Spirit', 'unity of the same Holy Spirit')
    m = None
    for mm in re.finditer(r'(?P<mark>[;:,.]?)\s*(?:[Tt]h(?:r)?ough|[Ww]ho (?:live|lives))\b', dm): m = mm
    if m and len(dm) - m.start() < 60: body, mark = dm[:m.start()].rstrip(), m.group('mark') or ':'
    else: body, mark = dm.rstrip(' .'), ':'   # the 1959 prints no conclusion here
    if mark == '.': mark = ':'
    return body + mark + ' ' + full
def main():
  n = 0
  for k in list(MAN) + ACC:
    if k not in R: print('?', k); continue
    dm = MAN.get(k) or P[k]['dm']
    la = cur(k)[0]
    R[k]['new'] = force(dm, la, k); R[k]['flags'] = []; R[k]['manual'] = True; n += 1
  json.dump(R, open('/tmp/E1/review.json', 'w'), ensure_ascii=False, indent=0)
  print('set', n)
if __name__ == '__main__': main()
