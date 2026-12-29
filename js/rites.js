/* Other Sacraments + Rites (rites.html), asked for by Joseph on 21 Dec 2026: the rites of the Order outside the Mass and the Office, from the Order's own
   books, in Latin and English. The texts are data/rites/*.json, built by tools/rites/build.py; nothing of a rite is written here.
   - Each rite has its own tab (rites.html#anointing; #anointing-un opens it at a section).
   - The choices are a plain panel of settings behind the Settings button: it opens under the button on a computer, as a sheet on a phone. The rite builds itself from them (Joseph, 21 Dec: "the rites should build themselves based on the options"): only what is said and done in the case chosen stands on the page;
     nothing is struck out or folded away as "not chosen".
   - Two editions, never mixed. A word that changes is {friar|sister|friars|sisters} in the data; [[choice=value|words]] stand only in that case.
   - Rubrics (Joseph, 22 Dec: "the rubrics are in weird spots"): each stands small and red right before the words it leads to, as in the Office. Short: one plain English rubric in each place; in full: the book's own
     Latin and English. Beside the Latin alone the short rubrics are English too, as in the Office, and a tap on a line shows its English.
   - Joseph, 25 Dec 2026: "verify that options aren't in the prayer, and are only actually in the settings box"; "it just looks like we've pasted in stuff from a book instead of really making this website nice to use".
     No case and no "or" stands in the text: each is a row of the settings (tools/rites/plain.py). A direction is one plain line (tools/rites/dirs.txt), and a tap on it says more; what is a rule and not a
     direction stands at the foot, under "Rules and sources". The parts are numbered steps, with a bar that says where one is and goes on or back; on a wide screen the steps stand beside the text.
   - What the site has to say about the text (where words come from, what was set right) is a small number, never a paragraph among the prayers. Print or save as PDF: this rite, or all of them. All choices stay on the device. */
(function () {
  'use strict';
  var d = document, H = d.documentElement, box = d.getElementById('rites'); if (!box) return;
  var FAC = 'These are the texts of the Order’s books as they stood. A priest uses them within the faculties and permissions he has.';
  var TABS = [
    {id: 'confession', file: 'penance', tab: 'Confession', la: 'Absolutiones', en: 'Absolution in Confession'},
    {id: 'general', file: 'penance', tab: 'General absolution', la: 'Absolutio generalis', en: 'General Absolution', ed: '1909'},
    {id: 'anointing', file: 'anointing', tab: 'Anointing', la: 'De Sacramento Extremæ Unctionis', en: 'The Anointing of a Sick Friar'},
    {id: 'dying', file: 'anointing', tab: 'Blessing of the dying', la: 'Benedictio Apostolica in articulo mortis', en: 'The Apostolic Blessing at the Hour of Death'},
    {id: 'viaticum', file: 'viaticum', tab: 'Viaticum', la: 'De Communione Infirmi, per modum Viatici', en: 'Holy Communion for a Sick Friar, as Viaticum'},
    {id: 'commendation', file: 'commendation', tab: 'Commendation', la: 'De Commendatione Animæ in transitu Fratris', en: 'The Commendation of the Soul of a Dying Friar'},
    {id: 'blessings', file: 'blessings', tab: 'Blessings', la: 'Benedictiones', en: 'Blessings'},
    {id: 'habit', file: 'habit', tab: 'The habit', la: 'De receptione Novitiorum ad Habitum', en: 'The Reception of Novices to the Habit'},
    {id: 'profession', file: 'profession', tab: 'Profession', la: 'Modus faciendi Professionem', en: 'The Profession of a Friar'},
    {id: 'veil', file: 'veiling', tab: 'The veil', la: 'Officium ad ponendum velum Monialibus', en: 'The Giving of the Veil to a Nun', ed: '1913'},
    {id: 'burial', file: 'burial', tab: 'Burial', la: 'De Officio Sepulturæ', en: 'The Burial of the Dead'},
    // the rites of the Cæremoniale of 1869 (tools/rites/caer.py): cae marks them, bk names their editions
    {id: 'visit', file: 'visit', cae: 1, bk: 'Breviary of', tab: 'Visiting the sick', la: 'Orationes faciendæ in visitatione Infirmorum', en: 'Prayers When Visiting the Sick'},
    {id: 'chapter', file: 'chapter', cae: 1, bk: 'Breviary of', tab: 'The daily Chapter', la: 'De Capitulo quotidiano', en: 'The Daily Chapter'},
    {id: 'gencap', file: 'gencap', cae: 1, bk: 'Breviary of', tab: 'The General Chapter', la: 'De Capitulo Generali', en: 'The General Chapter'},
    {id: 'excom', file: 'excom', cae: 1, bk: 'Book of', tab: 'Excommunication', la: 'De Absolutione ab Excommunicatione in foro exteriori', en: 'Absolution from Excommunication in the External Forum'},
    {id: 'nuptial', file: 'nuptial', cae: 1, tab: 'Nuptial blessing', la: 'De Benedictione Nuptiarum', en: 'The Nuptial Blessing', ed: '1869'},
    {id: 'magister', file: 'magister', cae: 1, tab: 'Master of Theology', la: 'De modo promovendi ad Magisterium sacræ Theologiæ', en: 'Promotion to Master of Sacred Theology', ed: '1869'},
    {id: 'refectory', file: 'refectory', cae: 1, bk: 'Breviary of', tab: 'In the refectory', la: 'De Benedictione Mensæ', en: 'The Blessing of the Table in the Refectory'},
    {id: 'rules', file: 'rules', cae: 1, tab: 'Rules', la: 'De Benedictionibus et sacris Reliquiis', en: 'Rules for Blessings, Journeys and Relics', ed: '1869'},
    // the receptions and the elections (tools/rites/receptions.py, elections.py)
    {id: 'convent', file: 'convent', tab: 'New convent', la: 'In solemni receptione Conventus', en: 'The Solemn Reception of a Convent'},
    {id: 'legate', file: 'legate', tab: 'Legate or Prelate', la: 'In solemni receptione Legatorum Sedis Apostolicæ et aliorum Prælatorum', en: 'The Solemn Reception of a Legate or Another Prelate'},
    {id: 'prince', file: 'prince', tab: 'Prince', la: 'In solemni receptione sæcularium Principum', en: 'The Solemn Reception of a Secular Prince'},
    {id: 'prelate', file: 'prelate', tab: 'Visitation', la: 'De solemni Receptione Prælatorum', en: 'The Reception of a Prelate after the Roman Rite', ed: '1930'},
    {id: 'master', file: 'master', tab: 'The Master', la: 'In electione Magistri Ordinis', en: 'The Election of the Master of the Order'},
    {id: 'prior', file: 'prior', tab: 'A Prior', la: 'In electione Prioris Provincialis vel Conventualis', en: 'The Election of a Provincial or Conventual Prior'},
    {id: 'benediction', file: 'benediction', tab: 'Benediction', la: 'De Expositione, Benedictione et Repositione SS. Sacramenti', en: 'Benediction of the Blessed Sacrament'},   // (tools/rites/benediction.py)
    // the Breviaries of 1909 and 1924 (tools/rites/penitential.py)
    {id: 'penitential', file: 'penitential', bk: 'Breviary of', tab: 'Penitential Psalms', la: '', en: 'The Seven Penitential Psalms'}, {id: 'litany', file: 'litany', bk: 'Breviary of', tab: 'Litany', la: '', en: 'The Litany of the Saints'},
    // the Little Offices of the Order (tools/rites/officiola.py)
    {id: 'losapientia', file: 'losapientia', tab: 'Eternal Wisdom', la: '', en: 'The Little Office of the Eternal Wisdom', ed: '1895'}, {id: 'losacramentum', file: 'losacramentum', tab: 'Blessed Sacrament', la: '', en: 'The Little Office of the Blessed Sacrament', ed: '1895'},
    {id: 'locrux', file: 'locrux', tab: 'Holy Cross', la: '', en: 'The Little Office of the Holy Cross', ed: '1895'}, {id: 'lospiritus', file: 'lospiritus', tab: 'Holy Ghost', la: '', en: 'The Little Office of the Holy Ghost', ed: '1895'},
    {id: 'loangeli', file: 'loangeli', tab: 'The Angels', la: '', en: 'The Little Office of the Angels', ed: '1895'}, {id: 'lodominicus', file: 'lodominicus', tab: 'Saint Dominic', la: '', en: 'The Little Office of Saint Dominic', ed: '1895'},
    {id: 'lothomas', file: 'lothomas', tab: 'Saint Thomas', la: '', en: 'The Little Office of Saint Thomas Aquinas', ed: '1895'},
    // the prayers of the day (tools/rites/daily.py)
    {id: 'mane', file: 'mane', tab: 'Morning', la: '', en: 'Morning Prayers', ed: '1895'}, {id: 'vespere', file: 'vespere', tab: 'Evening', la: '', en: 'Evening Prayers', ed: '1895'}, {id: 'salutatio', file: 'salutatio', tab: 'Name of Mary', la: '', en: 'The Salutation of the Name of Mary', ed: '1895'},
    {id: 'passio', file: 'passio', tab: 'The Passion', la: '', en: 'Prayers on the Passion', ed: '1895'}, {id: 'confessio', file: 'confessio', tab: 'For Confession', la: '', en: 'Before and after Confession', ed: '1895'}, {id: 'communio', file: 'communio', tab: 'For Communion', la: '', en: 'Before and after Holy Communion', ed: '1895'}, {id: 'sancti', file: 'sancti', tab: 'The Saints', la: '', en: 'Prayers of the Order’s Saints', ed: '1895'}, {id: 'angustia', file: 'angustia', tab: 'In need', la: '', en: 'Prayers in Time of Need', ed: '1895'},
    // the Cæremoniale of 1869 and the Formularium of 1913 (tools/rites/third.py, confrat.py): the Latin title is that of each book
    {id: 'third', file: 'third', tab: 'Third Order', la: '', en: 'The Third Order: Clothing and Profession'}, {id: 'child', file: 'child', tab: 'A child', la: '', en: 'A Child in the Habit of the Order'},
    {id: 'tertiaries', file: 'tertiaries', tab: 'Tertiaries', la: '', en: 'General Absolution of the Third Order', ed: '1913'}, {id: 'rosary', file: 'rosary', tab: 'Rosary', la: '', en: 'The Confraternity of the Rosary'},
    {id: 'confrat', file: 'confrat', tab: 'Confraternities', la: '', en: 'Reception into a Confraternity'}, {id: 'imelda', file: 'imelda', tab: 'Blessed Imelda', la: '', en: 'Reception into the Confraternity of Blessed Imelda', ed: '1913'},
    {id: 'benefits', file: 'benefits', tab: 'Benefits', la: '', en: 'Reception to the Benefits of the Order', ed: '1869'}];
  var NEWR = /^(third|child|tertiaries|rosary|confrat|imelda|benefits|penitential|litany|mane|vespere|salutatio|passio|confessio|communio|sancti|angustia|lo(sapientia|sacramentum|crux|spiritus|angeli|dominicus|thomas))$/, LO = /^(lo[^n]|mane$|vespere$|salutatio$)/, PEN = /^(penitential|litany|mane|vespere|salutatio|passio|confessio|communio|sancti|angustia|lo(sapientia|sacramentum|crux|spiritus|angeli|dominicus|thomas))$/, HYMN = /^(third|rosary|confrat)$/;   // (these say in their own data what "About this text" says; the second list: those with the Veni Creator and the Te Deum)
  var ORD = /^(convent|legate|prince|prelate|master|prior|benediction)$/, ELEC = /^(master|prior)$/;   // the receptions and the elections; ELEC: the elections, with the book of 1869 as a third to choose
  var FAC2 = 'These are the texts of the Order’s books as they stood. The law now in force decides who may use them, and how.';
  var SHORT = {'mane-mat': 'On waking', 'mane-med': 'Four points', 'mane-ang': 'The Angelus', 'mane-off': 'The Office', 'mane-stu': 'Study', 'mane-ecc': 'Going out, church', 'mane-mis': 'At Mass', 'mane-men': 'Grace', 'vespere-som': 'Before bed', 'vespere-exa': 'Examination', 'vespere-chr': 'Hymn and prayers', 'vespere-cub': 'Lying down', 'vespere-eva': 'Saint John’s Gospel', 'passio-med': 'Seven prayers', 'passio-mem': 'The members of Christ', 'passio-vul': 'His wounds', 'passio-off': 'Offering', 'passio-art': 'Each part', 'passio-ali': 'Two more',
    'confessio-pra': 'Preparation', 'confessio-tho': 'Saint Thomas', 'confessio-ant': 'Before', 'confessio-pos': 'After', 'communio-amb': 'Before', 'communio-tho': 'Saint Thomas, before', 'communio-gra': 'Saint Thomas, after', 'communio-bon': 'Saint Bonaventure', 'communio-ine': 'After', 'sancti-con': 'To please God', 'sancti-vir': 'For the virtues', 'sancti-bmv': 'To Our Lady', 'sancti-vin': 'A good death', 'sancti-fid': 'Profession of faith', 'sancti-piu': 'For the Church',
    'angustia-aug': 'In trouble', 'angustia-tri': 'Any trouble', 'angustia-afl': 'Affliction', 'angustia-ten': 'Temptation', 'angustia-mor': 'A holy death', 'angustia-fid': 'Faith', 'angustia-ecc': 'The Church', 'angustia-hae': 'Heretics', 'angustia-ini': 'Enemies', 'angustia-bel': 'War', 'angustia-pes': 'Plague', 'angustia-fam': 'Famine', 'angustia-plu': 'Rain', 'angustia-sic': 'Drought',
    'benediction-exp': 'Exposition', 'benediction-ant': 'Chants', 'benediction-tan': 'Tantum ergo', 'benediction-ben': 'The blessing', 'benediction-pos': 'Afterwards', del: 'To the church', vig: 'The watch', 'burial-mis': 'Mass and Office', 'burial-rec': 'Reception', 'burial-abs': 'Absolutions', 'burial-pro': 'To the grave', sep: 'At the grave', cle: 'Last prayers', red: 'The return', exa: 'The Office', par: 'Burial of a child', suf: 'Eight days', exs: '7th, 30th day, anniversary', ad: 'Procession', 'in': 'In the sickroom', ven: 'Pardon and Confiteor', ps: 'Penitential Psalms', un: 'Anointing', or: 'Prayers', abs: 'Absolution', mort: 'Blessing at the hour of death', com: 'Holy Communion', fin: 'Conclusion', obit: 'If death comes',
    'habit-cap': 'In the Chapter', ves: 'Clothing', ecc: 'Prayers', pax: 'Kiss of peace', pro: 'New name', 'profession-cap': 'In the Chapter', vow: 'The vow', sca: 'Scapular', mis: 'Mass', call: 'Veni, sponsa', psal: 'Psalm', pre: 'Prayers', vel: 'Blessing of the veil', imp: 'Veiling', amo: 'Amo Christum', red: 'Return', 'profession-fin': 'Kiss of peace',
    sig: 'The signal', lit: 'Litany', lor: 'Prayers', prot: 'Protestations', ago: 'In the agony', bmv: 'To our Lady', que: 'Questions', 'commendation-pro': 'Commendation', anx: 'If it lasts', sub: 'After death', exi: 'Psalm 113', cho: 'Psalms 114–118', ult: 'Last prayers',
    'visit-int': 'On coming', 'visit-pro': 'The promise', 'visit-mat': 'Psalm 6, Gospel', 'visit-exa': 'Psalm 19', 'visit-ver': 'Versicles, prayers', 'visit-vin': 'Prayer of St Vincent', 'visit-eva': 'Last Gospel', 'visit-bnd': 'Blessing',
    'chapter-pre': 'Pretiosa', 'chapter-lec': 'Reading', 'chapter-com': 'The dead', 'chapter-ser': 'Sermon', 'chapter-ben': 'Pope and benefactors', 'chapter-cul': 'Faults', 'chapter-fin': 'The end', 'chapter-obi': 'Death, anniversary',
    'gencap-ora': 'Prayer for the Chapter', 'gencap-pro': 'Procession', 'gencap-cel': 'Celebration', 'gencap-abs': 'Absolutions', 'master-bef': 'Before', 'master-pos': 'After', 'prior-bef': 'Before', 'prior-pos': 'After', inv: 'Veni Creátor', tedeum: 'Te Deum', chap: 'The Chapter', after: 'After',
    way: 'On the way', pla: 'In the street', ext: 'Outer church', 'convent-cho': 'In the choir', oth: 'Other churches', por: 'At the door', ing: 'Into the choir', pos: 'Afterwards', rul: 'Rules', vis: 'Visitation', cem: 'Cemetery', 'prelate-fin': 'The church visited',
    'excom-jur': 'Before', 'excom-psa': 'Psalm and strokes', 'excom-pre': 'Prayer', 'excom-abs': 'Absolution', 'nuptial-pro': 'After the Pater noster', 'nuptial-fin': 'Before the last blessing', 'nuptial-quando': 'When it may be given', 'magister-pet': 'Petition', 'magister-fid': 'Profession of faith', 'magister-ann': 'Ring', 'magister-sed': 'Seat and biretta',
    'refectory-ven': 'Going in', 'refectory-ant': 'Before the meal', 'refectory-pos': 'After the meal', 'refectory-col': 'Collation',
    'rules-itn': 'Travellers', 'rules-vis': 'The Visitator', 'rules-res': 'Blessings', 'rules-rel': 'Relics',
    'third-pet': 'Petition', 'third-ben': 'Blessing the habit', 'third-hym': 'Veni Creator', 'third-ora': 'Prayers', 'third-ves': 'Clothing', 'third-vow': 'Profession', 'third-tdm': 'Te Deum', 'third-fin': 'Blessing', 'rosary-ere': 'Preparation', 'rosary-dec': 'Declaration', 'rosary-rec': 'Reception', 'rosary-aft': 'Te Deum', 'rosary-act': 'Register', 'benefits-cap': 'Coming in', 'benefits-ask': 'Petition', 'benefits-rcp': 'Reception', 'benefits-oth': 'Other cases', 'benefits-let': 'The letters'};
  var DATA = {}, NEED = null, PS = null, cur = null, KEY = 'rites2';
  var DEF = {hyv: 'first', dead: 'rel', dig: 'no', fill: 'no', recv: 'nave', pra: 'a', conf: 'yes', aft: 'd', era: 'new', rub: 'short', who: 'm', sex: 'm', num: 'one', pen: 'lay', form: 'com', grp: 'friars', occ: 'feast', mensa: 'no', priest: 'no', unct: 'all', comm: 'no', death: 'no', time: 'whole', nov: 'one', lay: 'no', prof: 'temp', term: 'three', rec: 'prior', vir: 'yes',
    agr: 'field', loc: 'house', meat: 'sheep', thing: 'one', wear: 'm', inf: 'one', kids: 'boys', art: 'pic', img: 'lord', rel: 'relic', whom: 'master', way: 'come', meal: 'dinner', tri: 'no', rosf: 'long', terti: 'one', chant: 'yes', via: 'viat', dyp: 'rel', prot: 'yes',
    cap: 'culp', lec: 'con', obit: 'no', elec: 'prov', pres: 'yes', bke: 'new', gives: 'no', prn: 'lord', pvis: 'no', tan: '1', alle: 'no', vis: 'whole', gos: 'joa', pas: 'no',
    ants: 'salut', benaf: 'five', cib: 'mon', lead: 'priest', act: 'hab', give: 'scap', pub: 'yes', dele: 'no', on: 'yes', tdo: 'many', rdo: 'recv', ere: 'op', alt: 'altar', con: 'name', pers: 'com'};
  var bl = '', bg = '';   // the blessing that is open ('' = the list), and the kind of blessings (#blessings-g-water)
  // (Joseph, 22 Dec 2026: "Make a note for the English at the top of the blessings page that it is not to be used for blessings"; "The Latin can be used but especially here the English is not allowed to be used")
  var USE = '<b>Bless in Latin.</b> The English may not be used to bless; it only helps you follow.';
  var S = {}; Object.keys(DEF).forEach(function (k) { S[k] = DEF[k]; });
  try { var sv = JSON.parse(localStorage.getItem(KEY) || '{}'); if (!sv.dyp) delete sv.prot; Object.keys(DEF).forEach(function (k) { if (typeof sv[k] === 'string') S[k] = sv[k]; }); if (!sv.bke) S.bke = S.era; } catch (e) {}
  // Benediction: "Tempore paschali et per totam Octavam Corporis Christi addatur Allelúia" (Processionarium 1913, p. 321): set by the day on which the page is opened; Settings can change it
  (function () { var n = new Date(), y = n.getFullYear(), a = y % 19, b = Math.floor(y / 100), c = y % 100, e = (19 * a + b - Math.floor(b / 4) - Math.floor((b - Math.floor((b + 8) / 25) + 1) / 3) + 15) % 30, g = (32 + 2 * (b % 4) + 2 * Math.floor(c / 4) - e - c % 4) % 7, m = Math.floor((a + 11 * e + 22 * g) / 451), q = e + g - 7 * m + 114;
    var k = Math.round((Date.UTC(y, n.getMonth(), n.getDate()) - Date.UTC(y, Math.floor(q / 31) - 1, q % 31 + 1)) / 864e5); S.alle = (k >= 0 && k <= 55) || (k >= 60 && k <= 67) ? 'yes' : 'no'; })();
  // a condition of the data: "a=x&b=y,z", "a=x/b=y" (one or the other), "a~x" (x is among those chosen)
  function fits(o, c) { return !c || c.split('/').some(function (alt) { return alt.split('&').every(function (q) { var m = /^(\w+)([=~])(.*)$/.exec(q), v = o[m[1]]; return v === '*' || (m[2] === '~' ? (',' + v + ',').indexOf(',' + m[3] + ',') >= 0 : m[3].split(',').indexOf(v) >= 0); }); }); }
  // the choices that the data themselves name (tools/rites/plain.py): [name, label, [[value, words] ...], where it is asked, the tab or "many"]
  function rowsOf(t) { return (DATA[t.file].rows || []).filter(function (q) { return !q[4] || q[4] === 'many' || q[4] === t.id; }); }
  function settle(t) {   // a choice that is not asked in this case stands on its first value
    S.bl = bl; S.cau = 'one';
    rowsOf(t).forEach(function (q) { if (S[q[0]] === undefined || (q[4] !== 'many' && !(fits(S, q[3]) && q[2].some(function (x) { return x[0] === S[q[0]]; })))) S[q[0]] = q[2][0][0]; });
  }
  function every(t) { settle(t); var o = copy(S); rowsOf(t).forEach(function (q) { o[q[0]] = '*'; }); o.cau = '*'; return o; }   // (printed all together: every case)
  function over(o) { var x = {}; Object.keys(o).forEach(function (k) { if (o[k] !== S[k]) x[k] = o[k]; }); return x; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  var NAME = {la: '', en: ''};   // for this visit only: it is a sick person's name, and is not kept on the device (nor are those below)
  var NAMES = {w: {la: '', en: ''}, r: {la: '', en: ''}, p: {la: '', en: ''}, c: {la: '', en: ''}, m: {la: '', en: ''}, x: {la: '', en: ''}, y: {la: '', en: ''}, l: {la: '', en: ''}, s: {la: '', en: ''}, t: {la: '', en: ''}};   // the name in the world, in the Order; the Prior's, the convent's, the Master's; of a fraternity of the Third Order the Master, the Prior or Prioress, the place; the Saint of a church, of an altar
  var FORMS = null, CASE = {w: 0, r: 0, m: 1, p: 2, N: 3, g: 1, n: 0, s: 1, t: 1}, CNAME = ['nominative', 'genitive', 'dative', 'accusative'];   // data/rites/names.json: each English name with its Latin in the four cases
  // the Latin of a name typed in English (Joseph, 22 Dec 2026: "Convert the english name to latin automatically"), in the case its place in the text needs; '' when the name is not on the list: the page never guesses
  function latin(en, k, fem) {
    if (!FORMS) return ''; var a = FORMS[fem ? 'f' : 'm'], b = FORMS[fem ? 'm' : 'f'], out = [], bad = false;
    en.trim().replace(/^(fr|br|sr|bro|father|brother|sister|friar)\.?\s+/i, '').split(/\s+/).forEach(function (w, i) {
      if (!w) return; var q = w.toLowerCase(), f = w.split('-').map(function (x) { var c = a[x.toLowerCase()] || b[x.toLowerCase()]; return c && c[CASE[k]]; });
      if (f.every(Boolean)) out.push(f.join('-')); else if (i && /^[A-ZÀ-Þ]/.test(w)) out.push(w); else bad = true;   // (a surname after the name stands as it is)
    });
    return bad ? '' : out.join(' ');
  }
  var EMPTY = {c: {la: 'N. talis loci', en: 'N., in such a place'}, l: {la: 'talis loci', en: 'of such a place'}, a: {la: 'N. N.', en: 'N. N.'}, b: {la: 'N. N.', en: 'N. N.'}}, SAME = {a: 'r', b: 'm'};   // {Na} {Nb}: where the book of 1869 has two names, "N. N."

  function el(t, a, kids) {
    var e = d.createElement(t); Object.keys(a || {}).forEach(function (k) { if (k === 'text') e.textContent = a[k]; else if (k === 'html') e.innerHTML = a[k]; else e.setAttribute(k, a[k]); });
    (kids || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? d.createTextNode(c) : c); }); return e;
  }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function lang() { return window.OPPageLang ? OPPageLang.get('ritesLang') : 'both'; }
  function tabOf(id) { return TABS.filter(function (t) { return t.id === id; })[0]; }
  function edOf(t, o) {
    if (t.file === 'blessings') return DATA.blessings.editions['1924'].parts.some(function (p) { return p.id === (t.part || bl); }) && o.era === 'new' ? '1924' : '1909';   // a blessing the Breviary of 1924 has not is shown from the older book, with its name
    if (t.ed) return t.ed; var E = DATA[t.file].editions, k = Object.keys(E), i; for (i = 0; i < k.length; i++) if (E[k[i]].era === (ELEC.test(t.file) ? o.bke : o.era)) return k[i]; return k[0];
  }
  function partsOf(t, o) { return DATA[t.file].editions[edOf(t, o)].parts; }
  function P(t, o, id) { return partsOf(t, o).filter(function (p) { return p.id === id; })[0]; }
  function laOf(t, o) {   // the book's own title: of the rite, or of the part that is shown
    if (t.id === 'commendation' && o.dyp === 'sec') return 'De Commendatione Animæ pro sæcularibus personis';
    var p = t.id === 'child' ? P(t, o, o.on === 'no' ? 'off' : 'on') : t.id === 'tertiaries' ? P(t, o, o.tdo === 'papal' ? 'pap' : 'abs') : t.id === 'rosary' && o.rdo === 'recv' ? P(t, o, 'rec') : null; return (p && p.la) || DATA[t.file].editions[edOf(t, o)].la || t.la;
  }
  function copy(o, x) { var n = {}; Object.keys(o).forEach(function (k) { n[k] = o[k]; }); Object.keys(x || {}).forEach(function (k) { n[k] = x[k]; }); return n; }

  // ---- a line's text: the words that change, the cases, what the book shortens, the words said inside a rubric
  function form(t, o) {
    if (t.file === 'blessings' || ORD.test(t.file) || (t.cae && t.file !== 'visit')) return 0; if (t.file === 'commendation') return (o.who === 'f' || o.who === 'ff' ? 1 : 0) + (o.dyp === 'sec' ? 2 : 0);   // (one dying person: a friar, a sister, a lay man, a lay woman)
    if (/^(rosary|confrat|imelda)$/.test(t.file)) return 0; if (t.file === 'child') return o.sex === 'f' ? 1 : 0; if (t.file === 'tertiaries') return o.sex === 'f' ? 3 : 2;
    if (t.file === 'habit') return o.nov === 'more' ? 2 : 0; if (t.file === 'profession' || t.file === 'veiling') return 0; if (t.file === 'burial') return o.sex === 'f' ? 1 : 0;
    if (t.file === 'penance') return t.id === 'general' ? (o.grp === 'sisters' ? 3 : 2) : o.pen === 'woman' ? 1 : 0;
    return {m: 0, f: 1, mm: 2, ff: 3}[o.who] || 0;
  }
  function txt(c, s, L, sh) {   // sh: a short rubric (when every case is printed it speaks of the usual one)
    var i = form(c.t, c.o), nm = NAME[L].trim(), pl = i > 1 && c.t.file !== 'commendation', out = esc(s);
    out = out.replace(/\[\[([a-z]+)=([a-z,]+)\|(.*?)\]\]/g, function (m, id, vs, t) {
      if (c.o[id] === '*') {   // every case (all the rites, printed): as the book prints it, brackets and all
        if (sh) return vs.split(',').indexOf(DEF[id]) >= 0 ? t : '';
        return vs === 'chap' ? (L === 'la' ? ', (vel ' : ', (or ') + t + ')' : vs === 'sisters' ? ' ' + t : t;
      }
      if (vs.split(',').indexOf(c.o[id]) < 0) return '';
      if (c.t.file === 'blessings') return t.replace(/^([ ,]*)\(?(?:vel |or |sive |aut )?/, '$1').replace(/^([^(]*)\)$/, '$1');   // ("(vel hac vínea vel hoc viridário)": one bracket round several cases)
      return t.replace(/^([ ,]*)\((?:vel |or )?(.*)\)$/, '$1$2');   // the book's brackets mean "in this case": the case is chosen, so the words simply stand
    });
    out = out.replace(/ {2,}/g, ' ').replace(/ (?=[,;:.])/g, '').trim();
    if (NAMES.c[L].trim()) out = out.replace('({Nc})', '{Nc}');
    out = out.replace(/\{N([a-z])\}(\.?)/g, function (m, k, dot) { var x = pl ? '' : k === 'g' || k === 'n' ? (L === 'en' ? NAME.en.trim() : latin(NAME.en, k, i % 2 === 1)) : NAMES[SAME[k] || k][L].trim();   // {Ng} {Nn}: the dying person's name in the genitive, the nominative
      return x ? '<span class="rt-n">' + esc(x) + '</span>' + dot : EMPTY[k] ? EMPTY[k][L] + dot : 'N.'; }).replace(/ \/ /g, '<br>');
    out = out.replace(/\{([^{}]*)\}/g, function (m, t) {
      if (t === 'N') return nm ? '<span class="rt-n">' + esc(nm) + '</span>' : pl ? (L === 'la' ? 'N. et N.' : 'N. and N.') : 'N.';
      return t.split('|')[i];
    });
    return out.replace(/\[\+([^\]]*)\]/g, '$1').replace(/\[([^\[\]]{2,})\]/g, '$1').replace(/\*([^*]+)\*/g, '<b class="rb-inc">$1</b>').replace(/⁎/g, '<span class="rt-st">*</span>').replace(/([℟℣]\.)(?= )/g, '<span class="rt-st">$1</span>').replace(/((?:[Bb][eé]ne|[Cc]onse|Cru|F[ií]|Pa|[Pp]uri|[Ss]anct[ií])) ✠ (?=(?:d[ií]c|cr|cis|li|t[re]|f[ií]c))/g, '$1✠').replace(/✠/g, '<span class="rt-x">✠</span>');
  }
  function pg(src) { return src.replace(/ \(pdf [^)]*\)/, ''); }
  function shortPg(src) { return pg(src).replace(/^.*?, (vol\. 1, )?(?=pp?\. )/, ''); }
  function bookOf(src) { return pg(src).replace(/, (vol\. 1, )?pp?\. .*$/, ''); }
  function range(ls) {   // the pages of a section, beside its heading
    var n = [], star = false; ls.forEach(function (l) { if (l.ref || l.help || l.fold || l.k === 'S') return; (shortPg(l.src).match(/\d+\*?/g) || []).forEach(function (x) { if (/\*/.test(x)) star = true; n.push(parseInt(x, 10)); }); });
    if (!n.length) return ''; var q = star ? '*' : '', runs = [];   // (the words for several novices stand in an appendix of the 1913 book: two runs of pages)
    n.sort(function (a, b) { return a - b; }).forEach(function (x) { var r = runs[runs.length - 1]; if (r && x - r[1] < 4) r[1] = x; else runs.push([x, x]); });
    return (runs.length > 1 || runs[0][0] !== runs[0][1] ? 'pp. ' : 'p. ') + runs.map(function (r) { return r[0] === r[1] ? r[0] + q : r[0] + q + '–' + r[1] + q; }).join(', ');
  }

  var MARK = {V: '℣.', A: '℟.'}, CLS = {R: 'rt-rub', V: 'rt-v', A: 'rt-a', P: 'rt-pr', O: 'rt-o', F: 'rt-f', T: 'rt-t', H: 'rt-h', H2: 'rt-h2'};
  // the site's own remarks on a line: a small number in the text; a tap shows the remark under the line, and all of them stand in "Rules and sources"
  function noteOf(c, l) { if (c.redo) return l._n || 0; return (l._n = noteNo(c, l)); }
  function noteNo(c, l) {
    var f = form(c.t, c.o), t = [l.fix, l.note, f % 2 && c.t.file === 'anointing' ? l.notef : ''].filter(Boolean).join(' '); if (!t) return 0;
    c.notes.push((c.full || c.print || l.k === 'R' ? '' : '“' + l.la.replace(/\[\[.*?\]\]|[\[\]+*⁎]|\{[^}]*\}/g, '').split(' ').slice(0, 4).join(' ').replace(/[,;:.]$/, '') + ' …”: ') + t); return c.full || c.print ? c.notes.length : 0;   // (to use the rite nothing but the words and the rubrics: the notes stand in "About this text")
  }
  function fn(c, n) { return !n ? '' : c.print ? '<sup class="rt-sup">' + n + '</sup>' : '<button type="button" class="rt-fn" aria-expanded="false" aria-label="Note ' + n + '">' + n + '</button>'; }
  function under(c, n, b) {
    if (!n || c.print) return b; var p = el('p', {class: 'rt-note', hidden: '', text: c.notes[n - 1]}); b.appendChild(p);
    b.addEventListener('click', function (e) { var x = e.target.closest && e.target.closest('.rt-fn'); if (!x) return; p.hidden = !p.hidden; Array.prototype.forEach.call(b.querySelectorAll('.rt-fn'), function (q) { q.setAttribute('aria-expanded', p.hidden ? 'false' : 'true'); }); });
    return b;
  }
  function pair(c, l, n) {
    var m = l.nomark ? '' : MARK[l.k] || l.lab || '', cls = m ? ' rt-hang' + (l.lab ? ' rt-hant' : '') : '', pre = m ? '<span class="rt-m">' + m + '</span>' : '';
    var one = function (L) {
      var a = L === 'en' ? l.afteren || '' : l.after || '', w = L === 'en' && l.wh && !c.full ? txt(c, l.wh, 'en') : '';
      return pre + txt(c, l[L], L) + (w ? ': ' + w : '') + (a ? ' <span class="rt-cite">' + esc(a) + '</span>' : '') + (l.k === 'R' && l.ref ? ' <span class="rt-cite">(' + shortPg(l.src) + ')</span>' : '') + fn(c, n);
    };
    return '<div class="rt-pair"><p class="rt-la' + cls + '" lang="la">' + one('la') + '</p><p class="rt-en' + cls + '" lang="en">' + one('en') + '</p></div>';
  }
  function to(c, l, b) {   // where the rubric sends to a blessing that stands on this site
    if (l.to && !c.print) b.appendChild(el('p', {class: 'rt-to hide-print', lang: 'en'}, l.to.map(function (x) { return el('a', {href: x[0], text: x[1]}); }))); return b;
  }
  function line(c, l) {
    var n = noteOf(c, l), sg = sung(c, l), b = el('div', {class: 'rt-l ' + CLS[l.k] + (l.ve ? ' rt-vs' : '') + (l.la === 'Amen.' ? ' rt-amen' : '') + (sg ? ' rt-gl' + (SC[l.g.split('.')[0]].plain && /^(Orémus|Amen)\.$/.test(l.la) ? ' rt-gs' : '') : ''), html: sg ? score(c, l, n) : pair(c, l, n)});
    if (c.tap && l._r && l.g && !c.print) { if (l._f && !c.redo) RUN[l._r] = []; RUN[l._r].push([l, b]); if (l._f && has(c, l)) b.insertBefore(noteBtns(c, l), b.firstChild); }
    if (sg && !c.print) want(b); if (l.s && SC && !c.print && c.L !== 'en') b.appendChild(offer(l.s)); return under(c, n, to(c, l, b));
  }
  // ---- the chant (tools/rites/chant.py). Where the book has something sung, its notes stand in place of the Latin; where it has an antiphon said by the priest, and the Order's books have a melody for it, the notes are folded below
  var SC = null, PRE = {}, LIBS = null, OWN = [];   // OWN: the notes that came with a rite's own file (the Little Offices), put with the others as soon as those are there
  var NT = {}, RUN = {};   // the daily prayers and the Little Offices: words, and a tap beside a hymn or an antiphon shows its notes (1), and every verse of a hymn (2); RUN: the lines of each piece on the page
  function has(c, l) { return !!(l.g && SC && SC[l.g.split('.')[0]] && c.L !== 'en'); }
  function sung(c, l) { return has(c, l) && !(c.print && !PRE[gk(c, l)]) && (c.tap ? (NT[l._r] || 0) >= (l.hy === 2 ? 2 : 1) : c.o.chant !== 'no'); }
  function pieces(c, p, ls) {   // which lines are one piece of chant: a hymn, an antiphon, a responsory with its verse
    c.tap = LO.test(c.t.id) && !c.all; if (!c.tap) return; var at = '', n = 0, f = null;
    ls.forEach(function (l) { var b = l.g ? l.g.split('.')[0] : ''; if (b && (b !== at || l.hy === 1)) { f = l; l._f = 1; l._m = 0; l._r = c.t.id + '.' + p.id + '.' + (++n); } else if (b) { l._f = 0; l._r = f._r; } if (b && l.hy === 2) f._m = 1; at = b; });
  }
  function noteBtns(c, l) {
    var lv = NT[l._r] || 0, one = function (id, name, on, to) {
      var x = el('button', {type: 'button', class: 'rt-ntb', 'data-n': id, 'aria-pressed': on ? 'true' : 'false', html: (id === 'n' ? '<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3" fill="currentColor"/><circle cx="17" cy="16" r="3" fill="currentColor"/></svg>' : '') + '<span>' + name + '</span>'});
      x.addEventListener('click', function (e) { e.stopPropagation(); NT[l._r] = to; var o = RUN[l._r] || []; RUN[l._r] = []; c.redo = 1; o.forEach(function (q) { q[1].replaceWith(line(c, q[0])); }); c.redo = 0; var g = RUN[l._r][0] && RUN[l._r][0][1].querySelector('[data-n="' + id + '"]'); if (g) g.focus({preventScroll: true}); }); return x;
    };
    return el('div', {class: 'rt-nt hide-print', lang: 'en'}, [lv && l._m ? one('v', 'Every verse', lv === 2, lv === 2 ? 1 : 2) : null, one('n', 'Notes', lv > 0, lv ? 0 : 1)].filter(Boolean));
  }
  function gk(c, l) { var q = l.g.split('.'); return SC[q[0]] && /\{/.test(SC[q[0]].v[+(q[1] || 0)]) ? l.g + '@' + form(c.t, c.o) : l.g; }   // (a score with a word that changes with the person: {tó|trí|...})
  function score(c, l, n) {
    return '<div class="rt-pair rt-sung"><div class="rt-la" lang="la"><div class="chant rt-score" data-g="' + gk(c, l) + '">' + (c.print ? PRE[gk(c, l)] : '') + '</div><p class="rt-words">' + txt(c, l.la, 'la') + '</p>' + (n ? '<p class="rt-gn">' + fn(c, n) + '</p>' : '') + '</div><p class="rt-en" lang="en">' + txt(c, l.en, 'en') + fn(c, n) + '</p></div>';
  }
  function libs() {   // what draws the notes, read when a rite with chant is opened
    var one = function (u) { return new Promise(function (ok, no) { var x = el('script', {src: u}); x.onload = ok; x.onerror = no; d.head.appendChild(x); }); };
    return LIBS || (LIBS = (window.exsurge ? Promise.resolve() : one('js/exsurge.min.js')).then(function () { return one('js/flats.js'); }).then(function () { return window.OPPlay ? 0 : one('js/play.js'); }).then(function () { return window.OPChant ? 0 : one('js/chant.js'); }).catch(function (e) { LIBS = null; throw e; }));
  }
  function notes(b, k, o) {   // k: the score and its strophe or verse
    var f = k.split('@'), q = f[0].split('.'), x = SC[q[0]], i = +(q[1] || 0), g = x.v[i].replace(/\{([^{}]*)\}/g, function (m, t) { return t.split('|')[+(f[1] || 0)]; }); if (!/^\([cf]/.test(g)) g = /^\([cf]b?\d\)/.exec(x.v[0])[0] + ' ' + g;
    return OPChant.render(b, g, Object.assign({dropCap: !i && !x.plain, mode: i ? '' : x.mode, label: i ? '' : x.lab || '', keepTP: true, mel: !!x.mode, quiet: i > 0}, o || {}));
  }
  function plain(b) { var w = b.closest('.rt-gl'); if (w) w.classList.add('rt-nog'); }   // (the notes could not be drawn: the words stand)
  function want(b) { libs().then(function () { var x = b.querySelector('.rt-score'), f = b.closest('details'), go = function () { if (!x.childNodes.length) notes(x, x.getAttribute('data-g')); }; if (f && !f.open) f.addEventListener('toggle', go); else go(); }).catch(function () { plain(b.querySelector('.rt-score')); }); }
  function offer(k) {
    var w = el('details', {class: 'rt-fold rt-sing hide-print', lang: 'en'}, [el('summary', {html: '<span><b>The chant</b><small>' + esc(SC[k].src) + '</small></span>'})]), x = el('div', {class: 'chant rt-score'});
    w.appendChild(x); w.addEventListener('toggle', function () { if (w.open && !x.childNodes.length) libs().then(function () { notes(x, k); }).catch(function () { x.textContent = 'The notes could not be loaded. Check the connection and try again.'; }); }); return w;
  }
  function predraw(all) {   // for the print: the notes at the width of the page, made while the print window is open (the pages must be ready in the tap itself)
    var T1 = TABS.filter(function (t) { return (t.cae || t.id === 'burial' || ORD.test(t.id) || PEN.test(t.id)) && (all || t.id === cur); });   // (of these only what the rite shows, as it is set)
    if (!SC || !(all || cur === 'habit' || cur === 'veil' || HYMN.test(cur) || T1.length)) return Promise.resolve(); var y = S.era === 'new' ? '30' : '13', V = Object.keys(SC).filter(function (k) { return /^vel/.test(k); }), ks = [], need = {};
    V = T1.length && !all ? [] : cur === 'veil' && !all ? V : HYMN.test(cur) && !all ? ['veniF', 'tdF'] : ['veni' + y, 'td' + y].concat(all ? V.concat(['veniF', 'tdF']) : []);
    T1.forEach(function (t) { if (DATA[t.file]) partsOf(t, S).forEach(function (p) { var c = {t: t, o: all ? every(t) : S, all: all, full: S.rub === 'full', print: 1, notes: []}; linesOf(c, p).forEach(function (l) { var k = l.g && gk(c, l); if (k && !need[k]) { need[k] = 1; ks.push(k); } }); }); });
    return libs().then(function () {
      var h = el('div', {class: 'rt-draw', 'aria-hidden': 'true'}); d.body.appendChild(h); var p = Promise.resolve();
      V.forEach(function (k) { SC[k].v.forEach(function (g, i) { ks.push(k + '.' + i); }); });
      ks.forEach(function (id) { if (PRE[id]) return; p = p.then(function () { var b = el('div', {class: 'chant'}); h.appendChild(b); return notes(b, id, {now: true, width: 640}).then(function () { if (b.querySelector('svg')) PRE[id] = b.innerHTML; }); }); });
      return p.then(function () { h.remove(); }, function () { h.remove(); });
    }).catch(function () {});
  }
  function rule(c, h, l) {   // a rule or a proof: not in the middle of the rite but in "Rules and sources" at its foot, with its page
    if (!c.good.some(function (x) { return x[0] === h; })) c.good.push([h, l && l.src && !/\(\d|Cæremoniale/.test(h) ? pg(l.src) : '']);
  }
  function rubric(c, l) {   // short: one plain line, and a tap says more; nothing where another line already says it
    if (c.full) return line(c, l);
    var h = txt(c, (c.all && l.shA) || l.sh, 'en', 1); if (!h) return null;
    if (l.no) return null;
    if (l.ab && c.more) { c.more.push(h); return null; }
    if (l.gk || l.ab) { rule(c, h, l); return null; }
    var g = l.dir ? txt(c, l.dir, 'en', 1) : h, n = noteOf(c, l); if (!g) return null; g = g.charAt(0).toUpperCase() + g.slice(1);
    var b = el('div', {class: 'rt-l rt-rb' + (/:(<\/b>)?$/.test(g) ? ' rt-cue' : ''), lang: 'en', html: '<p>' + g + fn(c, n) + '</p>'}), more = l.dir ? [h] : []; c.more = l.dir ? more : null;
    if (l.dir && !c.print) {
      var p = b.firstChild; p.setAttribute('role', 'button'); p.setAttribute('tabindex', '0'); p.setAttribute('aria-expanded', 'false'); b.classList.add('rt-has');
      var tog = function () { var x = b.querySelector('.rt-more'); if (x) x.remove(); else { x = el('div', {class: 'rt-more', html: more.map(function (m) { return '<p>' + m + '</p>'; }).join('')}); p.insertAdjacentElement('afterend', x); } p.setAttribute('aria-expanded', b.querySelector('.rt-more') ? 'true' : 'false'); };
      p.addEventListener('click', function (e) { if (!(e.target.closest && e.target.closest('.rt-fn')) && !String(window.getSelection())) tog(); }); p.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); tog(); } });
    }
    return under(c, n, to(c, l, b));
  }
  function fold(c, title, sub) {   // something folded away under its name (on paper it stands open)
    var w = el('details', {class: 'rt-fold'}); if (c.print) w.open = true;
    w.appendChild(el('summary', {html: '<span><b>' + title + '</b>' + (sub ? '<small>' + sub + '</small>' : '') + '</span>'})); return w;
  }
  function psalms(c, l, glo) {
    var w = fold(c, 'The seven Penitential Psalms', 'Psalms 6, 31, 37, 50, 101, 129 and 142'), Q = (PS || {})[l.ed] || [], n = 0; w.classList.add('rt-ps');
    if (glo) { c.notes.push('The Processional prints only “Glória Patri” after each psalm. The words are those of the ' + pg(glo.src).replace('Breviarium', 'Breviary of') + '.'); n = c.notes.length; }
    Q.forEach(function (q, k) {
      var s = el('section', {class: 'rt-psalm'}); s.appendChild(el('h4', {html: 'Psalm' + (c.L === 'la' ? 'us' : '') + ' ' + q.n + ' <small>p. ' + q.p + '</small>'}));
      q.v.forEach(function (v) {
        var m = 0; if (v[3]) { c.notes.push(v[3]); m = c.notes.length; }
        s.appendChild(under(c, m, el('div', {class: 'rt-l rt-vs', html: '<div class="rt-pair"><p class="rt-la" lang="la">' + esc(v[1]).replace(/[*†]/g, '<span class="rt-m">$&</span>') + fn(c, m) + '</p><p class="rt-en" lang="en">' + esc(v[2]) + fn(c, m) + '</p></div>'})));
      });
      if (glo) s.appendChild(under(c, k ? 0 : n, el('div', {class: 'rt-l rt-vs', html: '<div class="rt-pair"><p class="rt-la" lang="la">' + esc(glo.la) + (k ? '' : fn(c, n)) + '</p><p class="rt-en" lang="en">' + esc(glo.en) + (k ? '' : fn(c, n)) + '</p></div>'})));
      w.appendChild(s);
    });
    return w;
  }

  // ---- what of a section stands in the case chosen
  function starts(l, x) { return l.la.indexOf(x) === 0; }
  function linesOf(c, p) {
    var o = c.o, ls = p.lines.filter(function (l) {
      if (l.top && !c.full && !c.print) return false;   // ("Before you begin" says it)
      if (!fits(o, l['if']) || (l.dup && c.all)) return false;
      return !l.x || (l.x === 'full') === c.full;
    });
    if (p.id === 'un' && o.unct === 'one') ls = ls.filter(function (l) { return !starts(l, 'primo faciens'); });   // the order of the six places
    if (p.id === 'mort') {   // the blessing at the hour of death, in the four cases of its own rubrics ("ut supra" gives the words themselves)
      var tm = c.t.id === 'dying' ? o.time : 'whole';
      ls = ls.filter(function (l) { return tm === '*' ? !l.noall : l.tm === undefined ? tm === 'whole' : l.tm.split(',').indexOf(tm) >= 0; });
      if (tm !== '*') ls = ls.filter(function (l) { return l.top; }).concat(ls.filter(function (l) { return !l.top; }));
    }
    if (p.id === 'jub') ls = jubilee(c, ls);
    return ls;
  }
  // the form for a Jubilee sends to the common form for two prayers ("Misereátur tui, etc. Dóminus noster, etc., ut pag. ..."): they stand here
  function jubilee(c, ls) {
    var com = P(c.t, c.o, 'com').lines, out = [];
    ls.forEach(function (l) { out.push(l); if (l.go === 'com') com.forEach(function (x) { if (starts(x, 'Misereátur tui') || starts(x, 'Dóminus noster')) { var y = copy(x); y.ref = 1; out.push(y); } }); });
    return out;
  }
  function section(c, p, extra) {
    var own = linesOf(c, p); if (!own.length) return null; pieces(c, p, own);
    if (!c.full && !c.print) p.lines.forEach(function (l) { if (!l.top || l.k !== 'R' || !l.sh || !fits(c.o, l['if'])) return; var h = txt(c, l.sh, 'en', 1); rule(c, /wearing a stole, says:$/.test(h) ? 'The priest wears a stole.' : h, l); });
    c.more = null; var ls = (extra || []).concat(own), glo = ls.filter(function (l) { return l.gloria; })[0], body = el('div', {class: 'rt-body'}), box = null, at = '';
    ls.forEach(function (l) {
      if (l.gloria) return;
      var e = l.k === 'S' ? psalms(c, l, glo) : l.k === 'R' ? rubric(c, l) : line(c, l), k = l.fold ? txt(c, l.fold, 'en', 1) : l.cs && c.all ? txt(c, l.cs, 'en', 1) : '', g = k ? 'f' + k : ''; if (!e) return; if (l.k !== 'R') c.more = null;   // (folded: only a long psalm said meanwhile by others; when all the rites are printed, each case under its name)
      if (g !== at) { at = g; box = g ? fold(c, k) : null; if (box) body.appendChild(box); }
      (box || body).appendChild(e);
    });
    var id = (c.print ? 'pr-' : '') + c.t.id + '-' + p.id;
    if (!body.childNodes.length) return null;   // (nothing but rules: they stand at the foot)
    var rg = c.full || c.print ? range(own) : '', plainT = !c.full && !c.print, en = (c.all && p.enA) || p.en, sh = plainT ? stepName(c.t.id + '-' + p.id) : '', nm = function (x) { return FLAT(x).replace(/\b(the|a|an|of)\b/g, '').replace(/[^a-z0-9]/g, ''); }, sub = '', h = el('h2', {class: 'rt-t2' + (p.la ? ' rt-two' : ''), html: (p.la && !plainT ? '<span class="rt-la" lang="la">' + esc(p.la) + '</span><span class="rt-en rt-tt" lang="en">' + esc(en) + '</span>' : (plainT ? '<span class="rt-tt">' + esc(sh || en) + '</span>' + (sub ? '<span class="rt-sub">' + esc(sub) + '</span>' : '') : '<span class="rt-tt">' + esc(en) + '</span>')) + (rg ? ' <small class="rt-pp">' + rg + '</small>' : '')});
    return el('section', {class: 'rt-part', id: id}, [c.t.id === 'dying' || (plainT && c.one) || (c.t.id === 'blessings' && !c.many) ? null : h, body]);   // (the blessing of the dying is one section, and so is each of the blessings: its title is the page's)
  }
  function build(c) {
    var t = c.t, o = c.o, ids, w = el('div', {class: 'rt-text'}), early = [];
    c.L = c.L || lang(); c.full = o.rub === 'full'; c.notes = []; c.good = [];
    if (t.id === 'confession') ids = o.form === '*' ? ['com', 'brevior', 'mortis', 'jub', 'frep', 'not'] : (o.exco === 'yes' && !/^(mortis|frep)$/.test(o.form) ? ['not'] : []).concat([o.form]);
    else if (t.id === 'general') { var g = o.grp === 'sisters'; ids = o.occ === '*' ? ['genf', 'gens', 'leo', 'elf', 'els'] : [o.occ === 'leo' ? 'leo' : o.occ === 'el' ? (g ? 'els' : 'elf') : (g ? 'gens' : 'genf')]; }
    else if (t.id === 'dying') ids = ['mort'];
    else if (t.id === 'blessings') ids = [t.part || bl];
    else if (t.file === 'habit' || t.file === 'profession' || t.file === 'veiling' || t.file === 'viaticum' || t.file === 'commendation' || t.file === 'burial' || t.cae || ORD.test(t.file) || NEWR.test(t.file)) { ids = partsOf(t, o).map(function (p) { return p.id; });
      if (t.file === 'commendation' && o.dyp === 'sec') { var lay = ['que', 'prot', 'ago', 'bmv']; ids = lay.concat(ids.filter(function (x) { return lay.indexOf(x) < 0; })); } }   // (the order of the book's chapter for lay people: 1913, pp. 212-221; 1930, pp. 210-219)
    else ids = ['ad', 'in', 'ven', 'ps', 'un', 'or', 'abs'].concat(o.death === 'yes' ? ['mort'] : [], o.comm === '*' ? ['fin', 'com'] : o.comm === 'yes' ? ['com'] : ['fin'], ['obit']);
    c.ids = ids; c.one = ids.filter(function (id) { return id !== 'not'; }).length < 2;   // one form: the page's title is enough
    if (c.print && t.id === 'confession' && o.form !== 'mortis' && o.form !== 'frep') w.appendChild(el('div', {class: 'rt-l rt-rb', lang: 'en', html: '<p>In the church, the confessor wears a violet stole and the cappa of the Order' + (c.print ? ' (Cæremoniale 1869, nn. 543, 567, 571).' : ' (Cæremoniale, nn. ' + DATA.penance.caer.map(function (x) { return '<a href="caeremoniale.html#caer-' + x[0] + '">' + x[0] + '</a>'; }).join(', ') + ').') + '</p>'}));
    if (!c.full && o.comm === 'yes' && t.id === 'anointing') early = linesOf(c, P(t, o, 'com')).filter(function (l) { return l.first; });   // what is done while the prayers are said stands there
    ids.forEach(function (id) {
      var p = P(t, o, id); if (!p) return; if (id === 'com' && early.length) { p = copy(p); p.lines = p.lines.filter(function (l) { return !l.first; }); }
      if (o.grp === '*' && id !== 'leo') c.o = copy(o, {grp: id === 'gens' || id === 'els' ? 'sisters' : 'friars'});   // printed together, each formula speaks of its own
      var s = section(c, p, id === 'or' ? early : null); if (s) w.appendChild(s); c.o = o;
    });
    return w;
  }

  // ---- the settings: one row for each choice, plain buttons (Joseph, 21 Dec: "just give a simple settings view"; "in a button, not always there")
  var open = false;
  function row(id, label, opts, dflt) {
    var v = S[id]; if (!opts.some(function (x) { return x[0] === v; })) v = S[id] = dflt || opts[0][0];
    if (opts.length === 2 && opts.map(function (x) { return x[1]; }).sort().join() === 'No,Yes') {   // yes or no: a switch, with its name beside it
      var w = el('button', {type: 'button', role: 'switch', class: 'rt-sw', 'aria-checked': v === 'yes' ? 'true' : 'false', 'data-c': id, html: '<span class="rt-k">' + esc(label.replace(/\?$/, '')) + '</span><i aria-hidden="true"></i>'});
      w.addEventListener('click', function () { S[id] = S[id] === 'yes' ? 'no' : 'yes'; save(); draw(true); var f = d.querySelector('#rites .rt-sw[data-c="' + id + '"]'); if (f) f.focus({preventScroll: true}); }); return el('div', {class: 'rt-row rt-swr'}, [w]);
    }
    var g = el('div', {class: 'seg pl-lang' + (opts.some(function (x) { return x[1].length > (opts.length > 3 ? 8 : 14); }) ? (opts.length === 3 || opts.some(function (x) { return x[1].length > 23; }) ? ' rt-many rt-stack' : ' rt-many') : ''), role: 'radiogroup', 'aria-label': label, 'data-c': id});
    var choose = function (x, focus) { if (x === S[id]) return; S[id] = x; if (id === 'bke' && x !== 'cae') S.era = x; if (id === 'era' && S.bke !== 'cae') S.bke = x; save(); draw(true); if (focus) { var f = d.querySelector('#rites [data-c="' + id + '"] [aria-checked="true"]'); if (f) f.focus({preventScroll: true}); } };
    opts.forEach(function (x) { var on = x[0] === v, b = el('button', {type: 'button', role: 'radio', 'aria-checked': on ? 'true' : 'false', tabindex: on ? '0' : '-1', 'data-v': x[0], text: x[1]}); if (on) b.className = 'on'; b.addEventListener('click', function () { choose(x[0], true); }); g.appendChild(b); });
    g.addEventListener('keydown', function (e) { var n = /^Arrow(Right|Down)$/.test(e.key) ? 1 : /^Arrow(Left|Up)$/.test(e.key) ? -1 : 0; if (!n) return; e.preventDefault(); var q = opts.map(function (x) { return x[0]; }).indexOf(S[id]); choose(opts[(q + n + opts.length) % opts.length][0], true); });
    return el('div', {class: 'rt-row'}, [el('span', {class: 'rt-k', 'aria-hidden': 'true', text: label}), g]);
  }
  function many(id, label, opts) {   // several may be chosen
    var on = function () { return (S[id] || '').split(',').filter(Boolean); }, g = el('div', {class: 'rt-many2', role: 'group', 'aria-label': label, 'data-m': id});
    opts.forEach(function (x) { var b = el('button', {type: 'button', 'aria-pressed': on().indexOf(x[0]) >= 0 ? 'true' : 'false', 'data-v': x[0], text: x[1]}); b.addEventListener('click', function () { var a = on(), k = a.indexOf(x[0]); if (k >= 0) a.splice(k, 1); else a.push(x[0]); S[id] = opts.map(function (y) { return y[0]; }).filter(function (y) { return a.indexOf(y) >= 0; }).join(','); save(); draw(true); var f = d.querySelector('#rites [data-m="' + id + '"] [data-v="' + x[0] + '"]'); if (f) f.focus({preventScroll: true}); }); g.appendChild(b); });
    return el('div', {class: 'rt-row rt-wide'}, [el('span', {class: 'rt-k', 'aria-hidden': 'true', text: label}), g]);
  }
  function names(k, label, laPh, enPh) {   // a name in English; its Latin fills itself in, and can be set right by hand (k: 'N' the sick person's, or one of NAMES)
    var V = k === 'N' ? NAME : NAMES[k], auto = k in CASE, fem = (k === 'N' || (k === 'r' && cur === 'third')) && S.sex === 'f', redo = function () { var t = d.querySelector('#rites .rt-text'); if (t) t.replaceWith(build({t: tabOf(cur), o: S, L: lang()})); };
    var inp = function (L, ph) { var i = el('input', {type: 'text', placeholder: ph, 'aria-label': label + ', in ' + (L === 'la' ? 'Latin' : 'English'), lang: L, autocomplete: 'off', spellcheck: 'false', autocapitalize: 'words', maxlength: '80'}); i.value = V[L]; return i; };
    var en = inp('en', enPh), la = inp('la', laPh), say = el('p', {class: 'rt-say', role: 'status'});
    var tell = function () { var miss = auto && V.en.trim() && !V.la.trim() && FORMS; say.textContent = miss ? 'This name is not on the list. Type its Latin yourself, in the ' + CNAME[CASE[k]] + '.' : /^[xyl]$/.test(k) && V.en.trim() && !V.la.trim() ? 'Type the Latin yourself, as it stands in the text: the page does not put this name into Latin.' : ''; };
    if (auto && !V.own && V.en) la.value = V.la = latin(V.en, k, fem);   // (a friar's name or a sister's: the list may differ)
    en.addEventListener('input', function () { V.en = en.value; if (auto && !V.own) la.value = V.la = latin(V.en, k, fem); tell(); redo(); });
    la.addEventListener('input', function () { V.la = la.value; V.own = !!la.value.trim(); tell(); redo(); });
    tell(); return el('div', {class: 'rt-row'}, [el('span', {class: 'rt-k', 'aria-hidden': 'true', text: label}), el('div', {class: 'rt-in2'}, [en, la, say])]);
  }
  var NY = [['no', 'No'], ['yes', 'Yes']];
  var ONE = [['one', 'One'], ['more', 'Several']], WEAR = [['m', 'A man'], ['f', 'A woman']];
  var BLS = {   // what each blessing lets one choose, by its own brackets in the book
    agri: [['agr', 'What is blessed', [['field', 'A field'], ['vine', 'A vineyard'], ['garden', 'A garden']]]], locus: [['loc', 'What is blessed', [['house', 'A house'], ['place', 'A place']]]],
    carn: [['meat', 'Which meat', [['sheep', 'Of sheep'], ['birds', 'Of birds'], ['other', 'Other']]]], omnia: [['thing', 'How many things', ONE]], cing: [['thing', 'How many', ONE]],
    rosar: [['thing', 'How many', ONE], ['rosf', 'Form', [['long', 'The longer'], ['short', 'The shorter']]]], vestbmv: [['wear', 'The girdle is for', WEAR]], vestim: [['wear', 'It is for', WEAR]],
    infans: [['inf', 'How many infants', ONE]], pueri: [['kids', 'The children are', [['boys', 'Boys, or both'], ['girls', 'Girls only']]]],
    imago: [['art', 'It is', [['pic', 'A picture'], ['sculp', 'A statue']]], ['img', 'It shows', [['lord', 'Our Lord'], ['bvm', 'Our Lady'], ['apo', 'An Apostle'], ['mar', 'A Martyr'], ['conf', 'A Confessor'], ['pont', 'A Bishop'], ['virg', 'A Virgin']]]],
    aqvinc: [['rel', 'The water is touched with', [['relic', 'A relic'], ['image', 'An image']]]], tert: [['terti', 'Given to', [['one', 'One, after absolution'], ['many', 'Several together']], '1909']],
    mensa: [['meal', 'The meal', [['dinner', 'Dinner'], ['fast', 'Dinner on a fast day'], ['supper', 'Supper']]]], prel: [['whom', 'Who', [['master', 'The Master'], ['prov', 'A Provincial'], ['prior', 'A Prior']]]]};
  // the choices of the rites of the Cæremoniale: name, label, choices, and the case in which it is asked at all (else it stands on the first)
  var CAE = {
    visit: [['sex', 'The sick person is', [['m', 'A man'], ['f', 'A woman']]], ['num', 'How many are sick', ONE], ['vis', 'Form', [['whole', 'The whole form'], ['vin', 'The shorter prayer of St Vincent']], 'era=old'], ['gos', 'The last Gospel', [['joa', 'St John'], ['mar', 'St Mark']]]],
    chapter: [['cap', 'It is held', [['culp', 'As the Chapter of faults'], ['plain', 'With the Pretiosa alone'], ['serm', 'With a sermon to the friars'], ['sols', 'Solemnly, with a sermon before outsiders']]], ['lec', 'Reading from', [['con', 'The Constitutions'], ['gos', 'The Gospel']]],
      ['obit', 'Read out', [['no', 'No death'], ['ob', 'Death of a Master'], ['obs', 'Deaths of Masters'], ['ann', 'Anniversary'], ['both', 'Anniversary and death']]]],
    refectory: [['meal', 'The meal', [['dinner', 'Dinner'], ['fast', 'Dinner on a fast day'], ['supper', 'Supper'], ['coll', 'Collation']]], ['tri', 'Maundy Thursday or Good Friday', NY, 'meal=fast'], ['pas', 'Time of Easter or the Ascension', NY, 'meal=dinner,fast']]};
  function setCae(add, t) {
    (CAE[t.id] || []).forEach(function (q) { var c = q[3] && q[3].split('='); if (c && c[1].split(',').indexOf(S[c[0]]) < 0) S[q[0]] = q[2][0][0]; else add(row(q[0], q[1], q[2])); });
    S.who = S.num === 'more' ? (S.sex === 'f' ? 'ff' : 'mm') : S.sex; return !t.ed;
  }
  function setBl(add, t) {
    var both = DATA.blessings.editions['1924'].parts.some(function (p) { return p.id === bl; }), ed = edOf(t, S);
    if (S.meal !== 'fast' || bl !== 'mensa') S.tri = 'no'; if (S.whom === 'prior') S.way = 'come';   // (the book has no rite for a Prior who leaves)
    (BLS[bl] || []).forEach(function (q) { if (!q[3] || q[3] === ed) add(row(q[0], q[1], q[2])); });
    if (bl === 'mensa' && S.meal === 'fast') add(row('tri', 'Maundy Thursday or Good Friday', NY));
    if (bl === 'prel' && S.whom !== 'prior') add(row('way', 'He is', [['come', 'Coming'], ['go', 'Leaving']]));
    return both;
  }
  // what the settings of a rite ask at once (of a rite that is not named here: everything); the rest stands under "More options"
  var moreO = false, MAIN = {confession: 'pen form', general: 'occ grp', tertiaries: 'tdo sex', excom: 'sex auth', penitential: 'pday', litany: 'lmin', benediction: 'tan ants benaf', visit: 'sex num', viaticum: 'sex num via', anointing: 'sex num unct comm death', dying: 'sex num time',
    commendation: 'dyp sex agon', burial: 'dead sex dig', habit: 'nov lay', profession: 'prof term', third: 'act sex num pub', child: 'on sex', chapter: 'cap obit', refectory: 'meal tri pas', rosary: 'rdo rbl', confrat: 'con', benefits: 'sex num pers', convent: 'cant'};
  function settings(t, r) {
    S.who = S.num === 'more' ? (S.sex === 'f' ? 'ff' : 'mm') : S.sex;   // friar or sister, one or several: which of the four forms of the words
    var b = el('div', {class: 'rt-rows'}), add = function (x) { b.appendChild(x); }, f = S.sex === 'f';
    var ers = !t.ed; if (t.id === 'blessings') { ers = setBl(add, t); }
    else if (t.cae) { ers = setCae(add, t); if (/^(chapter|refectory)$/.test(t.id)) add(row('chant', 'The chant', [['yes', 'With notes'], ['no', 'Words only']])); }
    else if (t.id === 'confession') {
      add(row('pen', 'The penitent is', [['cleric', 'A cleric'], ['lay', 'A layman'], ['woman', 'A woman']]));
      var forms = [['com', 'Common form'], ['brevior', 'Shorter form'], ['mortis', 'In danger of death'], ['jub', 'For a Jubilee']]; if (P(t, S, 'frep')) forms.push(['frep', 'Sudden death (Formularium, 1913)']);
      add(row('form', 'Form of absolution', forms));
    } else if (t.id === 'general') {
      add(row('occ', 'When', [['feast', 'Great feasts'], ['chap', 'Chapters'], ['el', 'Before an election'], ['leo', 'With plenary indulgence']]));
      add(row('grp', 'Given to', S.occ === 'leo' ? [['friars', 'The friars'], ['conv', 'Lay brothers only'], ['sisters', 'The sisters']] : [['friars', 'The friars'], ['sisters', 'The sisters']]));
      if (S.occ !== 'leo') add(row('mensa', 'Given by', [['no', 'The Prelate of the house'], ['yes', 'The Master, a Provincial, or one they commission']]));
    } else if (t.id === 'habit') {
      add(row('nov', 'How many are clothed', [['one', 'One'], ['more', 'Several']])); add(row('lay', 'Received', [['no', 'For the choir'], ['yes', 'As a lay brother']]));
      if (S.lay === 'no') add(row('chant', 'The hymn and the Te Deum', [['yes', 'With notes'], ['no', 'Words only']]));
      if (S.nov === 'one') { add(names('w', 'Name in the world', 'Latin', 'English: John')); add(names('r', 'Name in the Order', 'Latin', 'English: Thomas')); }
    } else if (t.id === 'burial') {
      add(row('dead', 'Who is buried', [['rel', 'A friar or a sister'], ['ext', 'One from outside'], ['extf', 'One from outside, as the friars are'], ['chi', 'A child']]));
      add(row('sex', 'The dead is', S.dead === 'rel' ? [['m', 'A friar'], ['f', 'A sister']] : S.dead === 'chi' ? [['m', 'A boy'], ['f', 'A girl']] : [['m', 'A man'], ['f', 'A woman']]));
      if (S.sex === 'm' && S.dead !== 'chi') add(row('dig', 'He was', [['no', 'Not a priest'], ['priest', 'A priest'], ['bishop', 'A bishop']])); else S.dig = 'no';
      if (/^ext/.test(S.dead)) add(row('recv', 'The body is', [['nave', 'Met in procession, set down in the church'], ['choir', 'Met in procession, carried into the choir'], ['noproc', 'Received without a procession']]));
      if (S.dead === 'ext') add(row('pra', 'Prayer at the absolution', [['a', 'Deus, cui ómnia vivunt'], ['b', 'Fac, quǽsumus'], ['c', S.sex === 'f' ? 'Quǽsumus, Dómine' : S.dig === 'no' ? 'Inclína, Dómine' : 'Deus, qui inter Apostólicos']]));
      if (S.dead === 'rel' || S.dead === 'extf') add(row('fill', 'After the psalms', [['no', 'The grave still being filled'], ['yes', 'The grave already filled']]));
      if (S.dead === 'chi') add(row('conf', 'Psalm 137 and its prayer', [['yes', 'With Psalm 137'], ['no', 'Without Psalm 137']]));
      else add(row('aft', 'The later exequies are', [['d', 'On the 7th or 30th day'], ['ann', 'On the anniversary'], ['anns', 'On the anniversary of several']]));
      add(row('chant', 'What is sung', [['yes', 'With notes'], ['no', 'Words only']]));
    } else if (t.id === 'third') {
      var old3 = S.era === 'old'; add(row('act', 'What is done', [['hab', 'Clothing with the habit'], ['prof', 'Profession'], ['both', 'Some clothed, others professed']])); if (S.act === 'hab') S.dele = 'no';
      add(row('sex', S.num === 'more' ? 'They are' : 'The one received is', S.num === 'more' ? [['m', 'Brothers'], ['f', 'Sisters']] : [['m', 'A brother'], ['f', 'A sister']])); add(row('num', 'How many', ONE));
      if (S.act !== 'prof' && !old3) add(row('give', 'The priest gives', [['scap', 'The scapular'], ['cinct', 'The girdle']]));
      if (S.act !== 'hab') {
        if (!old3) add(row('pub', 'The profession is made', [['yes', 'Before the Master and the Prior'], ['no', 'Privately']])); if (!old3 && S.pub === 'yes') S.dele = 'no'; else add(row('dele', 'The priest is a delegate', NY));
        if (S.num === 'one' && !old3) add(names('r', 'Name in the Order', 'Latin', f ? 'English: Catherine' : 'English: Thomas'));
        if (S.num === 'one' && old3) add(names('p', 'The priest’s name', 'Latin', 'English: John'));
        if (S.num === 'one' && !old3) add(names('x', S.pub === 'yes' ? 'The Master of the fraternity' : 'The priest’s name', 'Latin, after “coram”: Joánne', 'English: John'));
        if (S.num === 'one' && !old3 && S.pub === 'yes') { add(names('y', f ? 'The Prioress' : 'The Prior', f ? 'Latin, after “coram”: María' : 'Latin, after “coram”: Petro', f ? 'English: Mary' : 'English: Peter')); add(names('l', 'The place', 'Latin: Bonóniæ', 'English: of Bologna')); }
        if (S.num === 'one' && S.dele === 'yes') add(names('m', 'In whose place (“vice N.”)', 'Latin', 'English: Martin'));
      }
      add(row('chant', 'The hymn and the Te Deum', [['yes', 'With notes'], ['no', 'Words only']]));
    } else if (t.id === 'child') {
      add(row('on', 'What is done', [['yes', 'The habit is put on'], ['no', 'The habit is taken off']])); add(row('sex', 'The child is', [['m', 'A boy'], ['f', 'A girl']]));
    } else if (t.id === 'tertiaries') {
      add(row('tdo', 'What is given', [['many', 'Absolution, to several together'], ['one', 'Absolution, to one in confession'], ['papal', 'The Papal Blessing']])); if (S.tdo === 'many') add(row('sex', 'They are', [['m', 'Brothers, or both'], ['f', 'Sisters only']]));
    } else if (t.id === 'rosary') {
      add(row('rdo', 'What is done', [['recv', 'People are received'], ['erect', 'The Confraternity is erected']]));
      if (S.rdo === 'erect') {
        if (S.era === 'new') { add(row('ere', 'The priest is', [['op', 'A friar'], ['sac', 'Another priest']])); add(row('alt', 'The Confraternity has', [['altar', 'An altar'], ['chapel', 'A chapel']])); }
        add(names('r', 'The priest’s name', 'Latin', 'English: Thomas')); add(names('m', 'The Master’s name', 'Latin', 'English: Martin')); add(names('s', 'The Saint of the church', 'Latin', 'English: Peter')); if (S.era === 'new') add(names('t', 'The Saint of the ' + S.alt, 'Latin', 'English: Dominic'));
        if (S.era === 'new') add(row('chant', 'The hymn and the Te Deum', [['yes', 'With notes'], ['no', 'Words only']]));
      }
    } else if (t.id === 'confrat') {
      add(row('con', 'The Confraternity', [['name', 'The Holy Name'], ['sacr', 'The Blessed Sacrament'], ['mil', 'The Angelic Warfare'], ['oth', 'Another']])); add(row('chant', 'The hymn and the Te Deum', [['yes', 'With notes'], ['no', 'Words only']]));
    } else if (t.id === 'benefits') {
      add(row('sex', S.num === 'more' ? 'They are' : 'The one received is', S.num === 'more' ? [['m', 'Men, or both'], ['f', 'Women only']] : [['m', 'A man'], ['f', 'A woman']])); add(row('num', 'How many', ONE)); add(row('pers', 'Rank', [['com', 'Of no special rank'], ['subl', 'Of high rank'], ['high', 'A Bishop, Cardinal, King or the like']]));
    } else if (t.id === 'imelda') {
    } else if (PEN.test(t.id)) {
      if (/^(penitential|litany)$/.test(t.id)) settle(t); if (/^(penitential|litany)$/.test(t.id) && (t.id === 'litany' || S.pday !== 'priv')) add(row('chant', t.id === 'litany' ? 'The Litany' : 'The prayer and the absolution', [['yes', 'With notes'], ['no', 'Words only']]));
    } else if (ORD.test(t.id)) {
      if (t.id === 'benediction') { add(row('tan', 'Tantum ergo', [['1', 'Dominican, mode iii'], ['2', 'Dominican, mode vi'], ['3', 'Dominican, mode v'], ['4', 'Mode i'], ['5', 'Mode ii'], ['6', 'Mode iv']])); add(row('alle', 'Easter time, or the Octave of Corpus Christi', NY)); }
      if (t.id === 'legate') add(row('gives', 'The Legate gives the blessing', NY));
      if (t.id === 'prince') add(row('prn', 'Who is received', [['lord', 'A lord'], ['king', 'A King'], ['emperor', 'An Emperor'], ['queen', 'A Queen'], ['empress', 'An Empress']]));
      if (t.id === 'prelate') add(row('pvis', 'He comes to visit the parish', NY));
      if (t.id === 'master') add(row('pres', 'The Master elected is', [['yes', 'Present'], ['no', 'Not present']]));
      if (t.id === 'prior') add(row('elec', 'The Prior elected is', [['prov', 'A Provincial'], ['prior', 'A Conventual Prior']]));
      if (t.id !== 'prior' || S.elec === 'prov') add(row('chant', 'What is sung', [['yes', 'With notes'], ['no', 'Words only']]));
    } else if (t.id === 'veil') {
      add(row('vir', 'The sister is', [['yes', 'A virgin'], ['no', 'Not a virgin']]));
    } else if (t.id === 'profession') {
      if (S.era === 'new') {   // the book of 1913 has one profession only, until death
        add(row('prof', 'The vows are', [['temp', 'Temporary'], ['sol', 'Solemn']]));
        if (S.prof === 'temp') add(row('term', 'They last', [['three', 'Three years'], ['age', 'Until the age of 21']]));
      }
      add(row('rec', 'Received by', [['prior', 'The Prior'], ['sub', 'The Subprior']]));
      add(names('r', 'Name in the Order', 'Latin', 'English: Thomas')); add(names('p', S.rec === 'sub' ? 'The Subprior’s name' : 'The Prior’s name', 'Latin', 'English: John'));
      add(names('c', 'The convent and its place', 'Latin: Bonóniæ', 'English: Bologna')); add(names('m', 'The Master’s name', 'Latin', 'English: Martin'));
    } else if (t.id === 'commendation') {
      add(row('dyp', 'Who is dying', [['rel', 'A friar or a sister'], ['sec', 'A lay person']])); add(row('sex', 'The dying person is', S.dyp === 'sec' ? [['m', 'A man'], ['f', 'A woman']] : [['m', 'A friar'], ['f', 'A sister']]));
      if (S.dyp === 'rel') add(row('prot', 'Protestations and long prayers', NY)); else S.prot = 'yes';
      add(names('N', 'Name of the dying person', 'Latin', f ? 'English: Catherine' : 'English: Thomas'));
    } else if (t.id === 'viaticum') {
      add(row('sex', 'The sick person is', [['m', 'A friar'], ['f', 'A sister']])); add(row('num', 'How many are sick', [['one', 'One'], ['more', 'Several']]));
      if (S.era === 'new') add(row('via', 'Communion is given', [['viat', 'As Viaticum'], ['ord', 'Not as Viaticum']])); else S.via = 'viat';
    } else {
      add(row('sex', 'The sick person is', [['m', 'A friar'], ['f', 'A sister']])); add(row('num', 'How many are sick', [['one', 'One'], ['more', 'Several']]));
      if (t.id === 'anointing') {
        if (S.who === 'm') add(row('priest', 'The sick friar is a priest', NY)); else S.priest = 'no';
        add(row('unct', 'Places anointed', [['all', 'All six'], ['one', 'One, in urgent need']])); add(row('comm', 'Give Holy Communion', NY)); add(row('death', 'Add the blessing at the hour of death', NY));
      } else {
        var tm = [['whole', 'The whole rite'], ['near', 'No time for the prayers'], ['very', 'Death is very near']]; if (P(t, S, 'mort').lines.some(function (l) { return l.tm === 'need'; })) tm.push(['need', 'The shortest words']);
        add(row('time', 'Form of the blessing', tm));
      }
      if (t.id === 'dying' ? S.time === 'whole' : S.death === 'yes') add(names('N', 'Name of the sick person', 'Latin', f ? 'English: Catherine' : 'English: Thomas'));
    }
    settle(t); rowsOf(t).forEach(function (q) { if (fits(S, q[3])) { var x = q[4] === 'many' ? many(q[0], q[1], q[2]) : row(q[0], q[1], q[2]), h = t.id === 'blessings' && b.querySelector('hr'); if (h) b.insertBefore(x, h); else b.appendChild(x); } });
    if (ers) add(row(ELEC.test(t.id) ? 'bke' : 'era', t.bk || (ELEC.test(t.id) ? 'Book of' : NEWR.test(t.file) ? 'The book' : t.file === 'penance' || t.file === 'blessings' ? 'Breviary of' : 'Processionarium of'), Object.keys(r.editions).map(function (k) { return [r.editions[k].era, r.editions[k].label]; })));
    add(row('rub', 'Rubrics', [['short', 'Short'], ['full', 'In full']]));
    // in order: the case (who, how many, which form), the language, and folded away what is seldom changed: the rare cases, the notes, the book, the rubrics
    var ls = !(t.id === 'rules' && S.rub !== 'full') && window.OPPageLang && OPPageLang.seg('ritesLang', 'Language of the rite', function (v) { setLang(v); }), M = MAIN[t.id], rare = [], put = function (w, A) { var sg = el('div', {class: 'rt-sws'}); A.forEach(function (x) { if (x.classList.contains('rt-swr')) sg.appendChild(x); else w.appendChild(x); }); if (sg.firstChild) w.appendChild(sg); }, top = [], chg = [];
    Array.prototype.slice.call(b.childNodes).forEach(function (x) {
      b.removeChild(x); if (x.tagName === 'HR') return; var g = x.querySelector('[data-c]'), k = g ? g.getAttribute('data-c') : '';
      if (/^(rub|era|bke|chant)$/.test(k) && t.id !== 'rules' || (k && (t.id === 'blessings' ? /^(hora|mors)$/.test(k) : M && (' ' + M + ' ').indexOf(' ' + k + ' ') < 0))) { rare.push(x); var on = g.classList.contains('rt-sw') ? (S[k] === 'yes' ? {textContent: x.querySelector('.rt-k').textContent} : null) : g.querySelector('.on'); if (on && (/^(era|bke)$/.test(k) ? S[k] !== 'new' : on !== g.firstChild)) chg.push(k === 'rub' ? 'rubrics in full' : k === 'era' || k === 'bke' ? 'the book of ' + on.textContent.replace(/^.*?(\d{4})$/, '$1') : on.textContent.charAt(0).toLowerCase() + on.textContent.slice(1)); }
      else top.push(x);
    });
    put(b, top); if (top.length) b.appendChild(el('hr'));
    if (ls) b.appendChild(el('div', {class: 'rt-row'}, [el('span', {class: 'rt-k', 'aria-hidden': 'true', text: 'Language'}), ls]));
    var say = chg.join(', '), mo = el('details', {class: 'rt-moreo'}, [el('summary', {html: '<span>More options' + (say ? '<small>' + esc(say.charAt(0).toUpperCase() + say.slice(1)) + '</small>' : '') + '</span>'})]); mo.open = moreO; mo.addEventListener('toggle', function () { moreO = mo.open; });
    var com = rare.filter(function (x) { return x.querySelector('[data-c="chant"],[data-c="era"],[data-c="bke"],[data-c="rub"]'); }); put(mo, rare.filter(function (x) { return com.indexOf(x) < 0; })); com.sort(function (x, y) { return (x.querySelector('[data-c="chant"]') ? 0 : 1) - (y.querySelector('[data-c="chant"]') ? 0 : 1); }); put(mo, com); if (rare.length) b.appendChild(mo);
    return b;
  }
  function printBtn(small) {
    var pb = el('button', {type: 'button', class: 'rt-print', html: '<svg width="17" height="17" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M6 9V3h12v6M6 17H4a1 1 0 0 1-1-1v-6a1 1 0 0 1 1-1h16a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1h-2M7 14h10v7H7z"/></svg><span>Print</span>', 'aria-label': 'Print or save as PDF'}); if (small) pb.classList.add('rt-psm'); pb.addEventListener('click', printBox); return pb;
  }
  function sheetOpen(on) { open = on; H.classList.toggle('rt-open', on); var b = d.querySelector('.rt-setbtn'); if (b) { b.setAttribute('aria-expanded', on ? 'true' : 'false'); if (!on) b.focus({preventScroll: true}); } if (on) { var f = d.querySelector('.rt-side .rt-done'); if (f) f.focus({preventScroll: true}); } }
  function sickTitle() { return {m: 'The Anointing of a Sick Friar', f: 'The Anointing of a Sick Sister', mm: 'The Anointing of Sick Friars', ff: 'The Anointing of Sick Sisters'}[S.who]; }
  function srcLine(p) {   // the book and the pages of a blessing
    return (/^Form/.test(p.book) ? 'The Order’s book of blessings, 1913' : 'Breviary of ' + (/1924/.test(p.book) ? '1924' : '1909')) + ', ' + range(p.lines);
  }
  function titleOf(t, o) {
    if (t.id === 'blessings') return bl ? P(t, o, bl).en : t.en;
    if (t.id === 'third') return (o.act === 'both' ? 'Clothing and Profession' : o.act === 'prof' ? 'Profession' : 'Clothing with the Habit') + ' in the Third Order';
    if (t.id === 'child') return o.on === 'no' ? 'A Child Lays Aside the Habit' : 'Clothing a Child with the Habit'; if (t.id === 'tertiaries') return o.tdo === 'papal' ? 'The Papal Blessing for the Third Order' : t.en + (o.tdo === 'one' ? ', in Confession' : '');
    if (t.id === 'rosary') return o.rdo === 'erect' ? 'Erecting the Confraternity of the Rosary' : 'Reception into the Confraternity of the Rosary';
    if (t.id === 'confrat') return 'Reception into ' + {name: 'the Confraternity of the Holy Name', sacr: 'the Confraternity of the Blessed Sacrament', mil: 'the Angelic Warfare', oth: 'a Confraternity'}[o.con];
    if (t.id === 'burial') return 'The Burial of ' + (S.dead === 'chi' ? 'a Child' : /^ext/.test(S.dead) ? 'One from Outside' : S.sex === 'f' ? 'a Sister' : 'a Friar');
    if (t.id === 'commendation') return 'The Commendation of the Soul of a Dying ' + (S.dyp === 'sec' ? 'Lay Person' : S.sex === 'f' ? 'Sister' : 'Friar');
    if (t.id === 'prior') return 'The Election of ' + (o.elec === 'prior' ? 'a Conventual Prior' : 'a Prior Provincial');
    if (t.id === 'visit') return 'Prayers When Visiting ' + {m: 'a Sick Man', f: 'a Sick Woman', mm: 'Sick Men', ff: 'Sick Women'}[S.who];
    if (t.id === 'viaticum') return 'Holy Communion for ' + {m: 'a Sick Friar', f: 'a Sick Sister', mm: 'Sick Friars', ff: 'Sick Sisters'}[S.who] + (o.via === 'ord' && o.era === 'new' ? '' : ', as Viaticum');
    if (t.id === 'anointing') return sickTitle(); if (t.id === 'habit') return o.nov === 'more' ? t.en : 'The Reception of a Novice to the Habit';
    return t.id === 'profession' && o.era === 'new' ? (o.prof === 'sol' ? 'The Solemn Profession of a Friar' : 'The Temporary Profession of a Friar') : t.en;
  }
  // ---- choosing: what the rites are for, in plain words (Joseph, 22 Dec: "what will the user need and design around that")
  var HOME = [
    ['Daily prayers', [['#mane', 'Morning prayers', 'And the Angelus, grace, prayers for study and at Mass'], ['#vespere', 'Evening prayers', 'With the examination of conscience'], ['#confessio', 'Before and after Confession', 'With the prayer of Saint Thomas'], ['#communio', 'Before and after Holy Communion', 'Of Saint Thomas and Saint Bonaventure'], ['#passio', 'Prayers on the Passion', 'To the wounds and the members of Christ'],
      ['#angustia', 'In time of need', 'Trouble, temptation, enemies, war, plague, famine'], ['#sancti', 'Prayers of the Order’s Saints', 'Saint Thomas, Saint Vincent Ferrer, Saint Pius V'], ['#salutatio', 'The Salutation of the Name of Mary', 'Of Blessed Jordan of Saxony'], ['prayers.html', 'Before and after Mass, for the priest', 'Preparation, vesting, thanksgiving']], 'daily', 'aic16327'],
    ['Penance', [['#confession', 'Confession', 'The words of absolution'], ['#general', 'General absolution', 'For friars or sisters together'], ['#tertiaries', 'Third Order: general absolution', 'For Tertiaries, with the Papal Blessing'], ['#excom', 'Absolution from excommunication', 'Outside confession'],
      ['#penitential', 'The seven Penitential Psalms', 'On any day, or in choir in Lent'], ['#litany', 'The Litany of the Saints', 'With its psalm, versicles and prayers']], 'penance', 'cma153927'],
    ['The Blessed Sacrament', [['#benediction', 'Benediction', 'Exposition, the chants, the blessing']], 'sacrament', 'met437527'],
    ['The Little Offices', [['#losapientia', 'The Eternal Wisdom', 'Of Blessed Henry Suso, with the Jesu dulcis memória'], ['#losacramentum', 'The Blessed Sacrament', 'With the hymns of Saint Thomas'], ['#locrux', 'The Holy Cross', 'The Passion, hour by hour'], ['#lospiritus', 'The Holy Ghost', 'With the hymns of Pentecost'],
      ['#loangeli', 'The Angels', 'To one’s own Angel guardian'], ['#lodominicus', 'Saint Dominic', 'And the prayer of Blessed Jordan'], ['#lothomas', 'Saint Thomas Aquinas', 'And the prayer to the patron of schools']], 'offices', 'met437736'],
    ['Marriage', [['#nuptial', 'The nuptial blessing', 'For bride and groom, within the Mass']], 'marriage', 'met436801'],
    ['The sick and the dying', [['#visit', 'Visiting the sick', 'Psalms, Gospels and prayers at the bedside'], ['emergency.html', 'In danger of death', 'Absolution, anointing and blessing in short', 1], ['#viaticum', 'Communion of the sick', 'For a sick friar or sister, or as Viaticum'], ['#anointing', 'Anointing of the sick', 'The whole rite, for a friar or sister'], ['#dying', 'Blessing at the hour of death', 'With the plenary indulgence'],
      ['#commendation', 'Commendation of the dying', 'Litany and prayers at the deathbed']], 'sick', 'met198906'],
    ['The dead', [['office.html#Vespera&o=dead', 'The Office of the Dead', 'Vespers, Matins and Lauds, on any day, with their chant'], ['#burial', 'Burial', 'A friar or sister, one from outside, a child'], ['index.html#C114o', 'Mass on the day of burial', 'Requiem, with the sequence Dies iræ'],
      ['index.html#C114t', 'Mass on the third, seventh and thirtieth day', 'Requiem'], ['index.html#C114a', 'Mass on an anniversary', 'Requiem'], ['processions.html#defuncti', 'The procession of All Souls', 'Its stations, 2 November']], 'dead', 'cma109283'],
    ['Entering the Order', [['#habit', 'Clothing with the habit', 'A novice, for the choir or as a lay brother'], ['#profession', 'Profession', 'The vows of a friar, temporary or solemn'], ['#veil', 'The veil of a nun', 'Its blessing, and the veiling after Mass'],
      ['#third', 'The Third Order', 'Clothing and profession'], ['#child', 'A child in the habit', 'A boy or girl, from devotion or a vow']], 'order', 'aic25778'],
    ['Chapter and house', [['#chapter', 'The daily Chapter', 'The Pretiosa and the Chapter of faults'], ['#refectory', 'The table in the refectory', 'Dinner, supper and collation'], ['#prior', 'Election of a Prior', 'Provincial or Conventual'],
      ['#master', 'Election of the Master of the Order', 'Prayers before and after, and the Te Deum'], ['#gencap', 'The General Chapter', 'Its prayers, procession and absolutions'], ['#magister', 'Master of Sacred Theology', 'The ring, the seat and the biretta'], ['#convent', 'A new convent', 'The friars come to it in procession']], 'house', 'met435617'],
    ['Receiving a Prelate or a prince', [['#legate', 'A Legate or another Prelate', 'Of the Holy See, or a Bishop'], ['#prelate', 'A Bishop’s visitation', 'His visit to a parish and its cemetery'], ['#prince', 'A secular prince', 'A lord, a King or a Queen']], 'prelates', 'aic80906'],
    ['Confraternities and benefactors', [['#rosary', 'The Rosary', 'Receiving members, and erecting it'], ['#confrat', 'Other Confraternities', 'Holy Name, Blessed Sacrament and others'],
      ['#imelda', 'Blessed Imelda', 'Good First Communion, and its medal'], ['#benefits', 'Benefits of the Order', 'A share in the good works of the friars']], 'confrat', 'met437216']];
  // the pictures: those of the days (art/pd, all in the public domain; js/art.js has their names)
  var ART = {
    confession: 'cma153927', general: 'aic120172', tertiaries: 'met458974', excom: 'nga45750', benediction: 'met437527', nuptial: 'met436801', visit: 'met436199', viaticum: 'met435728', anointing: 'met198906', dying: 'aic16177',
    commendation: 'nga41698', burial: 'nga41688', habit: 'met436054', profession: 'aic25774', veil: 'met438021', third: 'cma142384', child: 'nga182', chapter: 'nga33268', refectory: 'met459131', prior: 'aic58052',
    master: 'met467417', gencap: 'aic41217', magister: 'met471924', convent: 'met435616', legate: 'met458955', prelate: 'aic80906', prince: 'met437212', rosary: 'met437216', confrat: 'met437527', imelda: 'met436511',
    benefits: 'met471878', penitential: 'aic236975', litany: 'met437743', mane: 'aic16327', vespere: 'nga460', salutatio: 'aic16257', passio: 'met435760', confessio: 'nga34956', communio: 'cma129220', sancti: 'met232207', angustia: 'met670698', losapientia: 'met437736', losacramentum: 'met459131', locrux: 'aic25770', lospiritus: 'aic41217', loangeli: 'nga370', lodominicus: 'aic16434', lothomas: 'met435617', rules: 'aic223806', blessings: 'cma124137'};
  function pic(k, big) {
    var im = el('img', {src: 'art/pd/' + (big ? 'w/' : 'thumb/') + k + '.webp', alt: '', loading: big ? 'eager' : 'lazy', decoding: 'async'}), b = el('div', {class: 'rt-pic', 'aria-hidden': 'true'}, [im]);
    if (window.OPPictureIn) OPPictureIn(b, k, function (p) { im.style.objectPosition = p; });      // (the faces in sight, whatever the size)
    return b;
  }
  function hero(k, up, h1, la, kids) {   // the head of a page: the picture, the way back, the name and the book's own title
    d.body.classList.add('ph-pic'); d.body.classList.remove('ph-cv');   // (the site's bar lies over the picture)
    return el('header', {class: 'rt-hero'}, [pic(k, 1), up ? el('a', {class: 'rt-up hide-print', href: up[0], html: '<svg width="8" height="13" viewBox="0 0 9 15" aria-hidden="true"><path d="M7.5 1.5 1.5 7.5 7.5 13.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span>' + esc(up[1].replace(' and the dying', '')) + '</span>'}) : null, el('h1', {text: h1}), la ? el('p', {class: 'rt-hla', lang: /[A-Z]/.test(la) ? 'la' : 'en', text: la}) : null].concat(kids || []));
  }
  function cover(k, h1, kids, inp) {   // the first page of the rites and of the blessings: under a painting, the search on it; while one looks for something it makes room for what is found
    var h = hero(k, null, h1, '', [el('div', {class: 'rt-act rt-actb hide-print'}, kids)]), f = function () { h.classList.toggle('rt-look', !!inp.value.trim()); };
    d.body.classList.add('ph-cv'); h.classList.add('rt-cov'); if (k === 'met437061') { h.classList.add('rt-tondo'); h.firstChild.style.setProperty('--art', 'url(' + new URL('art/pd/thumb/' + k + '.webp', d.baseURI).href + ')'); }   // (a round panel: on a wide screen it hangs whole at the right)
    inp.addEventListener('input', f); f(); return h;
  }
  function groups() { return HOME.concat([['Blessings', [['#blessings', 'All the blessings', 'Holy water, rosaries, a house, food: 61 in all'], ['#rules', 'Rules for blessings and relics', 'Who may bless what, and how relics are shown']], 'blessings', 'cma124137']]); }
  function groupOf(id) { return groups().filter(function (g) { return g[1].some(function (x) { return x[0] === '#' + id; }); })[0]; }
  function item(h, name, sub, red) { return el('li', {}, [el('a', {href: h, class: red ? 'rt-red' : ''}, [el('b', {text: name}), sub ? el('span', {text: sub}) : null])]); }
  var FLAT = function (x) { return x.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/æ/g, 'ae').replace(/œ/g, 'oe'); }, findR = '';
  var seenR = []; try { seenR = JSON.parse(localStorage.getItem('rtSeen') || '[]'); } catch (e) {}
  function home() {   // the first page: a search, what cannot wait, the last ones opened, and a picture for each kind of rite
    box.innerHTML = ''; unprint(); H.classList.remove('rt-reading', 'rt-ing'); d.body.classList.remove('ph-pic'); var G = groups(), R = [];
    G.forEach(function (g) { g[1].forEach(function (x) { R.push(x.concat([g[0]])); }); });
    var inp = el('input', {type: 'search', class: 'rt-find', placeholder: 'Find a rite', 'aria-label': 'Find a rite', autocomplete: 'off', spellcheck: 'false'}); inp.value = findR;   // (the glass: a background in rites.html)
    var red = R.filter(function (x) { return x[0] === 'emergency.html'; })[0], last = seenR.map(function (id) { return R.filter(function (x) { return x[0] === '#' + id; })[0]; }).filter(Boolean).slice(0, 4);
    var w = el('div', {class: 'rt-tiles'}), res = el('ul', {class: 'rt-items rt-res', hidden: ''}), none = el('p', {class: 'rt-hint', hidden: '', text: 'No rite by that name.'});
    if (red) w.appendChild(el('section', {class: 'rt-gc rt-gred'}, [el('a', {class: 'rt-tile rt-tred', href: red[0]}, [el('b', {text: red[1]}), el('small', {text: red[2]})])]));
    G.forEach(function (g) { var L = g[1].filter(function (x) { return x[0] !== 'emergency.html'; }), one = L.length === 1, n = L.length;
      w.appendChild(el('section', {class: 'rt-gc'}, [el('a', {class: 'rt-tile', href: one || g[2] === 'blessings' ? L[0][0] : '#g-' + g[2]}, [pic(g[3]), el('b', {text: one ? L[0][1] : g[0]}), el('small', {text: one ? L[0][2] : g[2] === 'blessings' ? (d.getElementById('rites').getAttribute('data-bless') || '') + ' blessings' : g[2] === 'daily' ? 'Morning, evening, Confession, Communion' : n + ' rites'})]),
        one ? null : el('ul', {}, L.map(function (x) { return el('li', {}, [el('a', {href: x[0]}, [el('b', {text: x[1]}), el('small', {text: x[2]})])]); }))])); });
    var rec = last.length ? el('div', {class: 'rt-seen'}, [el('h2', {text: 'Last opened'}), el('p', {}, last.map(function (x) { return el('a', {href: x[0], text: x[1]}); }))]) : null;
    var sift = function () {
      findR = inp.value; var q = FLAT(findR).split(/\s+/).filter(Boolean); res.innerHTML = ''; w.hidden = !!q.length; if (rec) rec.hidden = !!q.length; res.hidden = !q.length;
      if (q.length) R.forEach(function (x) { var t = tabOf(x[0].slice(1)), k = FLAT([x[1], x[2], x[x.length - 1], t ? t.en + ' ' + t.la : ''].join(' ')); if (q.every(function (y) { return k.indexOf(y) >= 0; })) res.appendChild(item(x[0], x[1], x[2])); });
      none.hidden = !q.length || !!res.childNodes.length;
    };
    inp.addEventListener('input', sift); if (findR) sift();
    box.appendChild(cover('met437298', 'Sacraments + Rites', [inp], inp));
    box.appendChild(el('div', {class: 'rt-main rt-home'}, [rec, res, none, w])); d.title = 'Dominican Rite — Other Sacraments + Rites';
  }
  function groupPage(g, up) {   // the rites, or the blessings, of one kind
    box.innerHTML = ''; unprint(); H.classList.remove('rt-ing'); H.classList.add('rt-reading');
    box.appendChild(hero(g[3], up || ['#all', 'Rites'], g[0])); if (up) box.appendChild(useNote());
    box.appendChild(el('ul', {class: 'rt-items'}, g[1].map(function (x) { return item(x[0], x[1], x[2], x[3]); }))); d.title = 'Dominican Rite — ' + g[0];
  }
  // the blessings by kind: the picture of each, and what stands in it
  var BLP = {
    dev: 'aic82511', water: 'cma127746', home: 'aic16275', table: 'met459063', fam: 'met435848', sick: 'met198906', way: 'nga370', field: 'met670693', flower: 'aic20534', wear: 'aic25778', altar: 'aic14691', order: 'aic25774',
    exorc: 'met437729', any: 'cma124137'};
  // each blessing on a picture of its own matter (Joseph, 25 Dec 2026: "make sure the pics line up with the thing, rosary seems weird when it's a Eucharist picture")
  var BLI = {
    rosar: 'met437216', crux: 'aic56133', imago: 'aic190405', icon: 'aic82511', candros: 'met232207', candex: 'nga46127', orvinc: 'met376877', aqua: 'cma127746', aqvinc: 'met400383', aqpet: 'aic100354', dompasc: 'nga41670',
    thal: 'met436488', puteus: 'nga41697', lapis: 'met458955', terr: 'met670692', mensa: 'nga131415', coll: 'cma112626', panis: 'nga111627', carn: 'aic111041', agnus: 'aic16159', ova: 'cma150115', fruct: 'aic62450',
    oleum: 'nga46627', comest: 'nga46134', mulier: 'met437298', infans: 'aic111456', pueri: 'met437736', lintea: 'nga41630', blas: 'aic111444', via: 'nga50', exit: 'nga46166', adv: 'nga34956', equi: 'aic67362', pecora: 'nga267',
    mures: 'met670695', oliv: 'met437998', palm: 'met461036', vestim: 'met436054', velum: 'aic25778', cing: 'met435617', vestbmv: 'aic87479', param: 'met439120', mappa: 'aic14691', corpor: 'met437722', tabern: 'met437527',
    osten: 'nga3973', incens: 'met458977', tert: 'cma142559', conc: 'nga894', prel: 'nga33268', papa: 'cma105928', locus: 'nga41590', domalio: 'met459059', itin: 'nga32', agri: 'met435809', rosae: 'nga131027', exsat: 'cma140149',
    extem: 'aic136062', omnis: 'met437649', omnia: 'met436243'};
  function blPic(id) { return BLI[id] || BLP[kindOf(id)]; }
  function kind(g) {
    var L = DATA.blessings.editions['1909'].parts.filter(function (p) { return p.g === g; }).map(function (p) { return ['#blessings-' + p.id, bname(p)]; });
    return (g === 'sick' ? [['#anointing', 'Anointing of the sick'], ['#dying', 'Blessing at the hour of death']] : []).concat(L);
  }
  function kindOf(id) { var p = DATA.blessings.editions['1909'].parts.filter(function (x) { return x.id === id; })[0]; return p ? p.g : ''; }
  function useNote() { return el('p', {class: 'rt-use', role: 'note', html: USE}); }
  var find = '';
  // the names a person looks for, short; and the groups in the order they are asked for
  var NAME58 = {domalio: 'A house, with the sprinkling of its rooms', locus: 'A house or a place', dompasc: 'Houses on Holy Saturday', terr: 'Against earthquakes and lightning', candros: 'Candles of the Rosary', candex: 'Candles', icon: 'An icon', imago: 'A picture or statue',
    crux: 'A cross', vestim: 'The habit and the scapular', cing: 'The cincture of St Thomas Aquinas', vestbmv: 'Clothes and girdle of our Lady', aqpet: 'Water of St Peter Martyr', oliv: 'Olive branches of St Peter Martyr', palm: 'Palms of St Peter Martyr', orvinc: 'Written prayers of St Vincent Ferrer',
    aqvinc: 'Water of St Vincent Ferrer', conc: 'A preacher before the sermon', exit: 'Friars setting out', adv: 'Friars coming home', itin: 'Prayers for setting out', via: 'Daily prayers on the way', prel: 'A Master, Provincial or Prior, coming or leaving', tert: 'Lay Dominicans, with plenary indulgence',
    papa: 'In the name of the Pope', pueri: 'Children', blas: 'St Blaise: candles and throats', lintea: 'Linen for the sick', agri: 'Fields, vineyards and gardens', equi: 'Horses and other animals', pecora: 'Sick cattle', param: 'Vestments', mappa: 'Altar cloths', corpor: 'Corporals and palls',
    tabern: 'A tabernacle or ciborium', lapis: 'A foundation stone', omnis: 'Anything without its own blessing', omnia: 'Anything without its own blessing (the book of blessings)', coll: 'Collation on fast days', agnus: 'A lamb at Easter', carn: 'Meat', fruct: 'New fruits', comest: 'Any food', oleum: 'Oil',
    mures: 'Against mice, locusts and worms', exsat: 'Exorcism against Satan and the apostate angels (Leo XIII)', extem: 'Exorcism against storms of lightning and hail'};
  var ORDER = [], GNAME = {};   // (the groups and their order come with the blessings: tools/rites/blessings.py)
  function bname(p) { return NAME58[p.id] || p.en; }
  var seen = []; try { seen = JSON.parse(localStorage.getItem('blSeen') || '[]'); } catch (e) {}
  function list(t, r, y, keep) {   // the blessings: a search, the last ones opened, and a picture for each kind
    if (bg && GNAME[bg]) { groupPage([GNAME[bg], kind(bg), bg, BLP[bg]], ['#blessings', 'Blessings']); return; }
    box.innerHTML = ''; unprint(); H.classList.remove('rt-reading', 'rt-ing'); d.body.classList.remove('ph-pic'); var P9 = r.editions['1909'].parts;
    var inp = el('input', {type: 'search', class: 'rt-find', placeholder: 'Find a blessing', 'aria-label': 'Find a blessing', autocomplete: 'off', spellcheck: 'false'}); inp.value = find;
    box.appendChild(cover('met437061', t.en, [inp, printBtn(1)], inp));
    box.appendChild(useNote());
    var last = seen.map(function (id) { return P9.filter(function (p) { return p.id === id; })[0]; }).filter(Boolean).slice(0, 4), rec = last.length ? el('div', {class: 'rt-seen'}, [el('h2', {text: 'Last opened'}), el('p', {}, last.map(function (p) { return el('a', {href: '#blessings-' + p.id, text: bname(p)}); }))]) : null;
    if (rec) box.appendChild(rec);
    var w = el('div', {class: 'rt-tiles'}), res = el('ul', {class: 'rt-items rt-res', hidden: ''}), none = el('p', {class: 'rt-hint', hidden: '', text: 'No blessing by that name. “Anything without its own blessing” serves for all other things.'});
    ORDER.forEach(function (g) { var L = kind(g), one = L.length === 1;
      w.appendChild(el('section', {class: 'rt-gc'}, [el('a', {class: 'rt-tile', href: one ? L[0][0] : '#blessings-g-' + g}, [pic(BLP[g]), el('b', {text: GNAME[g]}), el('small', {text: one ? L[0][1] : L.length + (g === 'exorc' ? ' exorcisms' : ' blessings')})]),
        one ? null : el('ul', {}, L.map(function (x) { return el('li', {}, [el('a', {href: x[0]}, [el('b', {text: x[1]})])]); }))])); });
    var flat = function (x) { return x.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/æ/g, 'ae').replace(/œ/g, 'oe'); };
    var sift = function () {
      find = inp.value; var q = flat(find).split(/\s+/).filter(Boolean); res.innerHTML = ''; w.hidden = !!q.length; if (rec) rec.hidden = !!q.length; res.hidden = !q.length;
      if (q.length) P9.forEach(function (p) { var x = flat([bname(p), p.en, p.la, GNAME[p.g]].join(' ')); if (q.every(function (k) { return x.indexOf(k) >= 0; })) res.appendChild(item('#blessings-' + p.id, bname(p), GNAME[p.g])); });
      none.hidden = !q.length || !!res.childNodes.length;
    };
    inp.addEventListener('input', sift); if (find) sift();
    box.appendChild(el('div', {class: 'rt-main'}, [res, none, w, el('footer', {class: 'rt-foot'}, [about([['Source', 'The Order’s own book of blessings, the Formularium benedictionum et absolutionum (1913, with its appendix of 1919), and the Breviaries of 1909 and 1924.'], ['English', 'Made for this site with AI from the Latin. It is unofficial, no Dominican has checked it yet, and it may not be used to give a blessing.'], ['Faculties', FAC]])])]));
    d.title = 'Dominican Rite — Blessings'; if (keep) window.scrollTo(0, y);
  }
  function about(rows) { var w = el('details', {class: 'rt-fold rt-about'}, [el('summary', {html: '<span><b>Rules and sources</b></span>'})]); rows.forEach(function (x) { w.appendChild(el('p', {html: '<b>' + x[0] + '.</b> ' + esc(x[1])})); }); return w; }
  // what is set now, said on the button that changes it
  var SAY = {hyv: {first: '', all: 'every verse of the hymns'}, pday: {priv: '', cin: 'Ash Wednesday', cena: 'Maundy Thursday'}, lmin: {priest: '', other: 'led by one who is no priest'}, ants: {}, benaf: {five: '', six: 'then Psalm 116', cor: 'then Cor Jesu', parce: 'then Parce Dómine', td: 'then the Te Deum', none: ''}, cib: {mon: '', cib: 'with the ciborium'}, altr: {yes: 'from another altar', no: ''}, spk: {yes: '', no: 'too weak to speak'}, cprel: {yes: 'the Prelate', no: ''}, wayps: {mis: '', gra: 'with the Gradual Psalms'}, exco: {yes: 'and from an excommunication', no: ''},
    mag: {yes: 'Master of the Order', no: ''}, brk: {yes: '', no: ''}, nxt: {yes: 'kept until the next day', no: ''}, clem: {yes: 'with Clementíssime', no: ''}, sepr: {all: '', a: '', b: '', c: '', d: ''}, depr: {yes: '', no: ''}, crea: {yes: '', no: ''}, far: {yes: '', no: ''}, ppm: {no: '', all: '', week: '', ann: ''}, mnow: {yes: 'with Mass at once', no: ''}, cfs: {yes: '', no: ''}, jfac: {pap: '', oth: ''}, elk: {sol: '', cap: 'at a Chapter'}, mdig: {priest: '', bishop: ''}, rbl: {yes: '', no: ''}, mas: {yes: '', no: 'the Order has no Master'}, chin: {'in': '', out: 'outside the choir'}, cas: {lib: '', ini: 'from table', din: 'after dinner', cen: 'after supper', mis: 'from the choir'}, agon: {no: '', yes: 'the agony goes on', stay: 'death does not come yet'}, cant: {salve: 'Salve Regína', ave: 'Ave Regína'},
    auth: {pap: 'by the Pope', epi: 'by a Bishop', sup: 'by a Superior'}, exf: {whole: '', short: 'the shorter words'}, decl: {no: '', yes: 'declared by a judge'}, sevs: {yes: 'several sentences', no: ''}, tit: {vos: '', nob: '', exc: '', pat: ''}, fav: {com: '', big: 'a greater favour', max: 'the greatest favour'}, lead: {priest: '', other: 'led by a friar who is no priest'}, sts: {one: '', more: ''}, pest: {mus: 'Against mice', loc: 'Against locusts', bru: 'Against grasshoppers', ver: 'Against worms'}, hora: {no: '', yes: ''}, mors: {no: '', yes: 'the signal for a dying friar is heard'}, stm: {no: '', yes: 'the storm goes on'}, tan: {1: ''}, alle: {yes: 'with Alleluia', no: ''}, cap: {culp: 'Chapter of faults', plain: 'Pretiosa alone', serm: 'a sermon to the friars', sols: 'solemn, before outsiders'}, lec: {con: 'Constitutions', gos: 'Gospel'}, obit: {no: ''}, elec: {prov: '', prior: ''}, pres: {yes: 'the Master is present', no: 'the Master is not present'},
    vis: {whole: '', vin: 'the shorter prayer of St Vincent'}, gos: {joa: 'Gospel of St John', mar: 'Gospel of St Mark'}, meal: {coll: 'Collation'}, pas: {yes: 'in the time of Easter', no: ''},
    thing: {one: '', more: 'several'}, rosf: {long: 'longer form', short: 'shorter form'}, num: {one: '', more: 'several'}, term: {three: '', age: 'until the age of 21'}, unct: {all: '', one: 'one anointing'}, comm: {yes: 'with Holy Communion', no: ''}, death: {yes: 'with the blessing of the dying', no: ''}, priest: {yes: 'a priest', no: ''},
    pen: {cleric: 'A cleric', lay: 'A layman', woman: 'A woman'}, nov: {one: 'One novice', more: 'Several novices'}, lay: {no: 'for the choir', yes: 'as a lay brother'}, prof: {temp: 'Temporary vows', sol: 'Solemn vows'}, rec: {prior: 'received by the Prior', sub: 'received by the Subprior'}, vir: {yes: 'For a virgin', no: 'For one who is not a virgin'},
    dead: {rel: '', ext: 'One from outside', extf: 'One from outside, as the friars are', chi: 'A child'}, dig: {no: '', priest: 'a priest', bishop: 'a bishop'}, recv: {nave: '', choir: '', noproc: ''}, pra: {a: '', b: '', c: ''}, fill: {no: '', yes: ''}, conf: {yes: '', no: ''}, aft: {d: '', ann: '', anns: ''}, via: {viat: 'as Viaticum', ord: 'not as Viaticum'}, dyp: {rel: '', sec: 'A lay person'}, prot: {yes: '', no: 'without the Protestations'},
    inf: {one: 'One infant', more: 'Several infants'}, terti: {one: 'For one, after absolution', many: 'For several together'}, wear: {m: 'For a man', f: 'For a woman'}, mensa: {yes: 'with “et in mensa”', no: ''}, act: {hab: '', prof: '', both: ''}, give: {scap: 'with the scapular', cinct: 'with the girdle'}, pub: {yes: '', no: 'privately'}, dele: {yes: 'by a delegate', no: ''}, on: {yes: '', no: ''}, tdo: {many: 'Several together', one: 'One, in the confessional', papal: ''}, rdo: {recv: '', erect: ''}, ere: {op: 'by a friar', sac: 'by another priest'}, con: {name: '', sacr: '', mil: '', oth: ''}, pers: {com: '', subl: 'of high rank', high: 'A Bishop, King or the like'}, rel: {relic: 'With a relic', image: 'With an image'}, gives: {yes: 'The Legate gives the blessing', no: ''}, pvis: {yes: 'With the visitation of the parish', no: ''}};
  function now(set) {
    var a = []; Array.prototype.forEach.call(set.querySelectorAll('.rt-row [data-c]'), function (g) { if (g.closest('.rt-moreo') || /^(era|bke|rub|chant)$/.test(g.getAttribute('data-c'))) return;   // (what is folded away says itself beside "More options")
      var on = g.classList.contains('rt-sw') ? {textContent: g.getAttribute('aria-checked') === 'true' ? 'Yes' : 'No'} : g.querySelector('.on'); if (!on) return; var id = g.getAttribute('data-c'), v = SAY[id] && S[id] in SAY[id] ? SAY[id][S[id]] : /^(Yes|No)$/.test(on.textContent) ? '' : on.textContent; a.push(v); });
    a = a.filter(Boolean).map(function (x, i) { return i ? x.replace(/^(In|For|With|Brothers|Sisters|Men|Women|The|A|An|All|Common|Shorter|Great|Before|Three|Until|Of|Our|Death|No|Supper|Dinner) /, function (m) { return m === 'Our ' ? m : m.toLowerCase(); }) : x.charAt(0).toUpperCase() + x.slice(1); });
    return a.slice(0, 4).join(', ');
  }
  function needs(t, p, c) {
    // the rows of the rite, then those that hold only for a setting ("burial@dead=chi", or "@rosf=short" in a blessing)
    var A = t.id === 'blessings' ? p.need || {} : NEED || {}, pre = t.id === 'blessings' ? '' : t.id, n = copy(t.id === 'blessings' ? A : A[t.id] || {}), ROW = [['wear', 'Wear'], ['have', 'Have ready'], ['who', ORD.test(t.id) || /^(visit|magister)$/.test(t.id) ? 'Who leads it' : 'Who may give it'], ['note', '']];
    if (t.id === 'confession' && /^(mortis|frep)$/.test(S.form)) return null;
    Object.keys(A).forEach(function (k) { var c = k.split('@'); if (c.length < 2 || c[0] !== pre) return; if (c[1].split(',').every(function (x) { x = x.split('='); return S[x[0]] === x[1]; })) n = copy(n, A[k]); });
    if (!ROW.some(function (x) { return n[x[0]]; })) return null;
    if (t.id === 'anointing' && S.unct === 'one') n.have = n.have.replace('six balls of cotton wool or linen for each', 'cotton wool or linen').replace('six balls of', 'some'); if (t.id === 'profession' && (S.era === 'old' || S.prof === 'temp')) n.have = 'The new scapular; ' + n.have.charAt(0).toLowerCase() + n.have.slice(1);
    if (/^stole$/i.test(n.wear || '')) n.wear = '';   // (as in every blessing: the rule stands at the foot)
    var fac = n.who && /facult|authority|leave|delegated|power|Prelates|parish priest/.test(n.who); if (n.who && !fac) c.good.push(['<b>Who gives it.</b> ' + esc(n.who) + '.', '']);
    if (n.note && t.id !== 'anointing') { c.good.push([esc(n.note), '']); n.note = ''; } if (!fac) n.who = '';
    var L = ROW.filter(function (x) { return n[x[0]]; }); if (!L.length) return null; var sum = ['wear', 'have'].map(function (k) { return n[k]; }).filter(Boolean).map(function (x, i) { x = x.replace(/[.]$/, ''); return i && !/^A? ?[A-Z][a-z]+ [A-Z]/.test(x) ? x.charAt(0).toLowerCase() + x.slice(1) : x; }).concat(fac ? ['a faculty'] : []).join('; ') || n[L[0][0]]; sum = sum.charAt(0).toUpperCase() + sum.slice(1);
    if (L.length === 1 && !fac && sum.length < 34) return el('p', {class: 'rt-prep rt-prep1 hide-print', html: '<b>You need</b> ' + esc(sum)});
    return el('details', {class: 'rt-prep hide-print'}, [el('summary', {html: '<span><b>You need</b> <small>' + esc(sum) + '</small></span>'}), el('dl', {class: 'rt-need'}, [].concat.apply([], L.map(function (x) { return [el('dt', {text: x[1]}), el('dd', {text: n[x[0]]})]; })))]);
  }
  var SLID = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" d="M4 7h9m5 0h2M4 17h2m5 0h9"/><circle cx="15.5" cy="7" r="2.3" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="8.5" cy="17" r="2.3" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>';
  function parts(secs) {   // the steps of the rite, in one row that stays at hand; the one being read is marked
    var a = Array.prototype.map.call(secs, function (s) { var h = s.querySelector('.rt-t2 .rt-tt') || s.querySelector('.rt-t2'); return {id: s.id, t: stepName(s.id) || (h ? h.textContent : '')}; }), row = el('div', {class: 'rt-steps'}, a.map(function (x) { return el('a', {href: '#' + x.id, text: x.t}); })), sb = el('button', {type: 'button', class: 'rt-jset', 'aria-label': 'Settings', title: 'Settings', html: SLID}), w = el('nav', {class: 'rt-jump hide-print', 'aria-label': 'Steps of this rite'}, [row, sb]), at = -1;
    sb.addEventListener('click', function () { if (window.innerWidth > 760) window.scrollTo(0, 0); sheetOpen(true); });   // (once the picture is out of sight)
    w.put = function (id) { a.forEach(function (x, i) { if (x.id !== id || i === at) return; at = i; Array.prototype.forEach.call(row.children, function (l, k) { l.classList.toggle('on', k === i); if (k === i) l.setAttribute('aria-current', 'step'); else l.removeAttribute('aria-current'); }); var l = row.children[i]; if (row.scrollTo) row.scrollTo({left: l.offsetLeft - (row.clientWidth - l.offsetWidth) / 2, behavior: 'smooth'}); }); };
    w.put(a[0].id); return w;
  }
  var HOURS = {mat: 'Matins', lau: 'Lauds', pri: 'Prime', ter: 'Terce', sex: 'Sext', non: 'None', ves: 'Vespers', com: 'Compline', ora: 'Prayer'};
  function stepName(id) { if (/^lo[^n]/.test(id)) return HOURS[id.split('-')[1]]; return SHORT[id] || SHORT[id.split('-')[1]] || ''; }
  function hint() {   // once on this device: what a tap does
    try { if (tapped || localStorage.getItem('rtTip')) return; localStorage.setItem('rtTip', '1'); } catch (e) { return; }
    var x = el('div', {class: 'o-tip hide-print', role: 'status', text: 'Tap a prayer for its English, a red line for more'}); d.body.appendChild(x); setTimeout(function () { x.classList.add('on'); }, 900); setTimeout(function () { x.classList.remove('on'); setTimeout(function () { x.remove(); }, 500); }, 6000);
  }
  var lock = null;   // the screen stays on while a rite is open
  function awake() { if (!('wakeLock' in navigator)) return; if (H.classList.contains('rt-reading') && d.visibilityState === 'visible') { if (!lock) navigator.wakeLock.request('screen').then(function (w) { lock = w; w.addEventListener('release', function () { lock = null; }); }).catch(function () {}); } else if (lock) { lock.release().catch(function () {}); lock = null; } }
  d.addEventListener('visibilitychange', awake);
  function draw(keep) {
    if (!cur) { home(); return; }
    var t = tabOf(cur), r = DATA[t.file], y = window.scrollY, was = d.querySelector('.rt-side'), sy = was ? was.scrollTop : 0;
    if (t.id === 'blessings' && !bl) { list(t, r, y, keep); return; }
    H.classList.add('rt-reading'); var set = settings(t, r);   // (it also sets right a choice this rite does not have)
    var E = r.editions[edOf(t, S)], c = {t: t, o: S, L: lang()}, one = t.id === 'blessings' && P(t, S, bl), h1 = one ? bname(one) : titleOf(t, S), st = now(set);
    box.innerHTML = ''; unprint();
    var sb = el('button', {type: 'button', class: 'rt-setbtn', 'aria-expanded': open ? 'true' : 'false', html: SLID + '<span>' + esc(st || 'Settings') + '</span>', 'aria-label': 'Settings' + (st ? ': ' + st : '')}); sb.addEventListener('click', function () { sheetOpen(!open); });
    var done = el('button', {type: 'button', class: 'rt-done', text: 'Done'}); done.addEventListener('click', function () { sheetOpen(false); });
    var back = el('div', {class: 'rt-back hide-print'}); back.addEventListener('click', function () { sheetOpen(false); });
    var side = el('aside', {class: 'rt-side hide-print', 'aria-label': 'Settings of this rite'}, [el('div', {class: 'rt-sideh'}, [el('h2', {text: 'Settings'}), done]), set]);
    var gr = one ? null : groupOf(t.id), up = one ? ['#blessings-g-' + kindOf(bl), GNAME[kindOf(bl)]] : gr && gr[1].length > 1 && gr[2] !== 'blessings' ? ['#g-' + gr[2], gr[0]] : gr && gr[2] === 'blessings' ? ['#blessings', 'Blessings'] : ['#all', 'Rites'], la = one ? one.la : laOf(t, S); H.classList.add('rt-ing');
    box.appendChild(hero((one && blPic(bl)) || ART[t.id] || 'cma124137', up, h1, FLAT(la || '') === FLAT(h1) ? '' : la, [el('div', {class: 'rt-act hide-print'}, [sb, printBtn(1), back, side])]));
    if (one && c.L !== 'la') box.appendChild(useNote());
    H.classList.toggle('rt-rules', t.id === 'rules'); var tx = build(c), secs = tx.querySelectorAll('.rt-part:not(.rt-aside)'), main = el('div', {class: 'rt-main'}), nd = needs(t, one, c), many = t.file === 'anointing' && (S.who === 'mm' || S.who === 'ff');
    if (nd) main.appendChild(nd);
    if (secs.length > 2) { box.appendChild(parts(secs)); H.classList.add('rt-hassteps'); } else H.classList.remove('rt-hassteps');
    main.appendChild(tx); main.appendChild(foot(t, r, E, c, many));
    box.appendChild(main); side.scrollTop = sy; if (c.L === 'la' && t.id !== 'rules') hint();
    d.title = 'Dominican Rite — ' + h1;
    if (keep) window.scrollTo(0, y); spy(); awake();
  }
  var tapped = false; try { tapped = !!localStorage.getItem('rtTap'); } catch (e) {}
  // where the Cæremoniale of 1869 (caeremoniale.html) says how each rite is carried out: its section, and the numbers
  var CAEREM = {general: ['a3-s7', 1859], dying: ['', 1862], anointing: ['a5-s3', 1913, 1924], viaticum: ['a5-s2', 1905, 1912], commendation: ['a5-s4', 1925, 1932], visit: ['a5-s1', 1902, 1904], burial: ['a6', 1937, 1971],
    blessings: ['a4-s7', 1889, 1893], litany: ['', 675, 678], habit: ['a2-s4', 1790, 1797], profession: ['a2-s5', 1798, 1801], veil: ['a2-s6', 1802, 1807], magister: ['a2-s7', 1808, 1811], third: ['a2-s8', 1812, 1816], child: ['a2-s9', 1817, 1819],
    rosary: ['a2-s10', 1820, 1823], confrat: ['a2-s10', 1820, 1823], benefits: ['a2-s11', 1824, 1830], convent: ['a2-s1', 1773, 1779], legate: ['a2-s2', 1780, 1785], prince: ['a2-s3', 1786, 1789], gencap: ['a3-s1', 1831, 1838],
    master: ['a3-s4', 1839, 1843], prior: ['a3-s5', 1844, 1846], chapter: ['a3-s6', 1847, 1858], refectory: ['a4-s1', 1863, 1873], nuptial: ['a4-s5', 1886, 1887], rules: ['a4-s7', 1889, 1897], benediction: ['a1-s5', 1739, 1753]};
  function foot(t, r, E, c, many) {
    var f = el('footer', {class: 'rt-foot'}), w = el('details', {class: 'rt-fold rt-about'}), add = function (h) { w.appendChild(el('p', {html: h})); }, own = t.file === 'habit' || t.file === 'profession', cae = !!t.cae, veil = t.file === 'veiling', bles = t.file === 'blessings';
    var pp = bles ? '' : range([].concat.apply([], partsOf(t, S).filter(function (p) { return d.getElementById(t.id + '-' + p.id) || c.ids.indexOf(p.id) >= 0; }).map(function (p) { return p.lines; })));
    w.appendChild(el('summary', {html: '<span><b>Rules and sources</b></span>'})); var x = CAEREM[t.id];
    if (c.good.length) { w.appendChild(el('h3', {text: 'Rules'})); w.appendChild(el('ul', {class: 'rt-rules-l'}, c.good.map(function (g) { return el('li', {html: g[0] + (g[1] ? ' <small>' + esc(g[1]) + '</small>' : '')}); }))); }
    w.appendChild(el('h3', {text: 'Sources'}));
    if (x) w.appendChild(el('p', {class: 'hide-print', html: '<b>How it is carried out.</b> <a href="caeremoniale.html#caer-' + (x[0] ? 'p4-c2-' + x[0] : x[1]) + '">Cæremoniale of 1869, ' + (x[2] ? 'nn. ' + x[1] + '–' + x[2] : 'n. ' + x[1]) + '</a>'}));
    add('<b>Source.</b> ' + esc(bles ? srcLine(P(t, S, bl)) + ' (' + P(t, S, bl).la + ')' : (cae || ELEC.test(t.id) ? E.book.split('; ') : [E.book]).map(function (x, i) { return i ? x : x + (pp ? ', ' + pp : '') + ' (' + laOf(t, S) + ')'; }).join('; ')) + '. The Latin was read on the pages themselves, and follows their spelling' + (LO.test(t.id) ? '' : '; the accent is supplied on words printed in capitals') + '. To see the book’s own rubrics in full, with its pages, choose Settings, Rubrics, In full.');
    if (!PEN.test(t.file)) add('<b>English.</b> Made for this site with AI from the Latin; it is unofficial, and no Dominican has checked it yet.' + (t.id === 'habit' ? ' The hymn and the Te Deum are as in the Office.' : veil ? ' The psalms are the Douay-Rheims.' : t.id === 'benediction' ? ' The Tantum ergo, its versicle and its prayer are in the words of the Saint Dominic Missal (1959, p. 350); the psalm and the verses of Scripture are the Douay-Rheims.' : NEWR.test(t.file) ? (/^(child|benefits)$/.test(t.file) ? ' The psalms are the Douay-Rheims.' : HYMN.test(t.file) ? ' The hymn and the Te Deum are as in the Office.' : '') : cae ? (/^(magister|rules|nuptial)$/.test(t.id) ? '' : ' The psalms' + (t.id === 'visit' ? ' and the Gospels' : '') + ' are the Douay-Rheims.') : t.id === 'master' ? ' The hymn and the Te Deum are as in the Office.' : t.id === 'prior' ? ' The hymn is as in the Office; the psalm is the Douay-Rheims.' : own || bles || (ORD.test(t.file) && t.id !== 'prelate') ? (bles ? ' It may not be used to give a blessing.' : '') : ' The psalms are the Douay-Rheims' + (/^(commendation|burial|prelate)$/.test(t.file) ? '.' : '; the Confiteor is as in the Office.')) + (many ? ' The book gives this rite for one sick person; the plural is made from its own note.' : ''));
    if (!PEN.test(t.file)) add('<b>Faculties.</b> ' + esc(own || veil || cae || ORD.test(t.file) || t.file === 'commendation' || t.file === 'burial' || NEWR.test(t.file) ? FAC2 : FAC));
    (E.about || []).forEach(function (x) { add('<b>' + esc(x[0]) + '.</b> ' + esc(x[1])); });
    if (t.id === 'confession') add('<b>Vestments.</b> The violet stole and the cappa: Cæremoniale, nn. ' + DATA.penance.caer.map(function (x) { return '<a href="caeremoniale.html#caer-' + x[0] + '">' + x[0] + '</a>'; }).join(', ') + '.');
    if (bles) add('<b>What the book shortens.</b> Where it prints only the first words of a versicle or of an ending (“Adjutórium nostrum, etc.”, “Per Christum”), or leaves out the answer, the rest stands here in full, as the Order’s books print it elsewhere.');
    if (own) add('<b>Accents.</b> The addresses are printed without accents, because they are spoken and not sung; they stand so here.' + (t.id === 'habit' ? ' The notes of the hymn and of the Te Deum were read from these pages. The books print the notes of the hymn with its first strophe, and the others are sung to the same notes; the Amen is as in the Antiphonary of 1933 (p. 13).' : ''));
    if (t.file === 'burial') add('<b>Chant.</b> The notes were read from the pages of this book, with its bars. After a verse the book prints only the first word of the repeat; here the repeat stands whole, with the notes that it has in the responsory. Of a psalm the book gives the notes of the first verse; the others are sung in the same way, and the voice falls at the sign †.');
    if ((cae && !/^(magister|rules|visit|nuptial)$/.test(t.id) && !(t.id === 'excom' && S.era === 'new')) || (ELEC.test(t.id) && S.bke === 'cae')) add('<b>What the book shortens.</b> The Cæremoniale names most prayers and versicles only by their first words. They stand here whole, from the books named above; every line says its page when the rubrics are shown in full.');
    if (/^(chapter|refectory)$/.test(t.id)) add('<b>Chant.</b> The psalms at the Pretiosa, for the benefactors, and before and after table have one tone (Processionarium 1913, p. 388). Its rule: “Eadem fit flexio in medio et in fine Versus, descendendo de fa in re post ultimum accentum: si vero vox hebraica aut monosyllaba sit in medio vel in fine Versus, flexis duabus syllabis ante illam, ipsa elevetur in fa.” (The same fall is made in the middle and at the end of the verse, going down from fa to re after the last accent; but if a Hebrew word or a word of one syllable stands in the middle or at the end of the verse, the two syllables before it fall, and it rises to fa.) The book prints notes for a few words only; the verses here are set by this rule. The versicles have the same fall (pp. 395–396, “quotiescumque dicitur ℣. a Sacerdote”); the prayers have the tone of the prayers at the Hours (pp. 407–408); *Jube Domne*, *Benedícite* and *Tu autem* are as printed (pp. 408–409, 413).'.replace(/\*([^*]+)\*/g, '<i>$1</i>')
      + (t.id === 'refectory' ? ' Without notes: the verses before and after the meal, the blessings of the Reader and of the drink, and “Benedicámus Dómino”, for which no page we have shows the notes or the place of the fall.' : ' Without notes: the blessing “Reguláribus disciplínis”, and what the Prelate says in plain speech.'));
    if (veil) { add('<b>One edition.</b> Only the Processionary of 1913 has this rite. That of 1930 (p. 158) leaves the clothing, the profession and the veil of the nuns and sisters to a book of their own, the Cæremoniale de Receptione ad habitum et Professione pro Monialibus et Sororibus. We have not found a copy of it yet.');
      add('<b>What the book shortens.</b> It gives only the beginning of the Glória Patri, of the endings of the prayers and of some answers; they stand here in full. The three prayers of the Mass are printed at the end of the rite.'); add('<b>Chant.</b> The notes were read from these pages, with their bars.'); }
    if (t.id === 'prelate') add('<b>One edition.</b> Only the Processionary of 1930 has this chapter, in its Appendix. It sends to other pages of the book for much of its text; those texts stand here whole, with their pages.');
    if (ORD.test(t.file) && partsOf(t, S).some(function (p) { return p.lines.some(function (l) { return l.help && /^Cærem/.test(l.src); }); })) add('<b>Rubrics of the Cæremoniale.</b> ' + (t.id === 'benediction' ? 'The Processionary gives the blessing at the end of the procession of the Blessed Sacrament. The Cæremoniale of 1869 (nn. 1749–1753, pp. 516–518) gives the rules for the exposition and the blessing without a procession, the chants meanwhile, and the silence at the blessing.' : 'What the Cæremoniale of 1869 adds to the Processionary is marked with its name and number.'));
    if (t.id === 'prior' && S.elec === 'prov') add('<b>Chant.</b> The psalm after the election of a Provincial is set to the tone of the psalms at the Pretiosa, by the rule the Processionaries print for it (1913, p. 388; 1930, p. 399). All the rest is read.');
    if (t.id === 'master') add('<b>Chant.</b> The notes of the Te Deum were read from the pages of the Processionary of ' + (S.era === 'new' && S.bke !== 'cae' ? '1930' : '1913') + ', with their bars. The versicles and the prayer have no notes on their pages: they are set here to the tones for versicles and prayers which the Processionary of 1913 prints on pp. 395–396 and 407–408.');
    if (t.id === 'benediction') add('<b>Chant.</b> The chants are those of the Order’s book for Benediction, <i>Cantus pro Benedictionibus SS. Sacramenti in Ordine Fratrum Prædicatorum</i> (ed. M. Barge O.P., 1909), pp. 1–18, read note by note from its pages. The five from the Office of Corpus Christi (O sacrum, O quam suavis, Homo quidam, Respexit, Unus panis) have the notes of other books of the Order that stand on this site. The strophes of the Adoro te after the first are sung to its notes; the Amen is that of the fifth tone in the same book. The versicle and the prayers are set to the tones of the Processionary of 1913 (pp. 395–396, 407–408).');
    if (ORD.test(t.file) && !ELEC.test(t.id) && t.id !== 'benediction') add('<b>Chant.</b> The notes of the responsories and antiphons were read from the pages of these books, with their bars. The versicles and prayers have no notes on their pages: they are set here to the tones for versicles and prayers which the Processionary of 1913 prints on pp. 395–396 and 407–408.');
    if (t.id === 'confession') add(esc(r.intro)); if (E.note && t.id === 'confession') add(esc(E.note)); if (many) add(esc(r.sevnote));
    var pc = window.OPArt && OPArt.P && OPArt.P[(t.id === 'blessings' && blPic(bl)) || ART[t.id]]; if (pc) add('<b>Picture.</b> ' + esc(pc[0]) + (pc[1] ? ', ' + esc(pc[1]) : '') + '. In the public domain.');
    if (c.notes.length) { add('<b>Notes.</b>'); w.appendChild(el('ol', {}, c.notes.map(function (n) { return el('li', {text: n}); }))); }
    f.appendChild(w);
    return f;
  }

  // the part being read, marked in the list of parts
  var heroIO = null, secIO = null;
  function spy() {
    if (secIO) secIO.disconnect(); if (heroIO) heroIO.disconnect(); var nav = d.querySelector('.rt-jump'), hr = d.querySelector('.rt-hero'); if (!nav || !window.IntersectionObserver) return;
    heroIO = new IntersectionObserver(function (es) { nav.classList.toggle('past', !es[0].isIntersecting); }); if (hr) heroIO.observe(hr);
    secIO = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) nav.put(e.target.id); }); }, {rootMargin: '-18% 0px -72% 0px'});
    Array.prototype.forEach.call(d.querySelectorAll('.rt-text > .rt-part'), function (s) { secIO.observe(s); });
  }

  // ---- print, or save as PDF: this rite as it stands, or all the rites with every form
  function printBox() {
    var t = tabOf(cur), dl = el('dialog', {class: 'rt-dlg hide-print', 'aria-labelledby': 'rtDlg'}), L = lang();
    var radio = function (n, v, a, b, on) { var i = el('input', {type: 'radio', name: n, value: v}); i.checked = !!on; return el('label', {class: 'rt-rad'}, [i, el('span', {html: '<b>' + a + '</b>' + (b ? '<small>' + b + '</small>' : '')})]); };
    var go = el('button', {type: 'button', class: 'rt-go', text: 'Print or save as PDF'}), no = el('button', {type: 'button', class: 'rt-no', text: 'Cancel'});
    dl.appendChild(el('h2', {id: 'rtDlg', text: 'Print or save as PDF'}));
    dl.appendChild(el('fieldset', {}, [el('legend', {text: 'What'}), t.id === 'blessings' && !bl ? null : radio('w', 'one', t.id === 'blessings' ? 'This blessing' : 'This rite', esc(titleOf(t, S)) + ', as you have set it', true), t.id === 'blessings' ? radio('w', 'bl', 'All the blessings', 'each as you have set it', !bl) : null, radio('w', 'all', 'All the rites', 'every form, for friars and for sisters')]));
    dl.appendChild(el('fieldset', {}, [el('legend', {text: 'Language'}), radio('l', 'both', 'Latin and English', 'side by side', L !== 'la' && L !== 'en'), radio('l', 'la', 'Latin only', '', L === 'la'), radio('l', 'en', 'English only', '', L === 'en')]));
    dl.appendChild(el('p', {class: 'rt-hint', text: 'To keep a PDF, choose “Save as PDF” in the print window. On an iPhone, tap Share there, then Save to Files.'}));
    dl.appendChild(el('div', {class: 'rt-dbtn'}, [no, go]));
    var shut = function () { if (dl.close) dl.close(); dl.remove(); };
    no.addEventListener('click', shut); dl.addEventListener('cancel', function (e) { e.preventDefault(); shut(); }); dl.addEventListener('click', function (e) { if (e.target === dl) shut(); });
    var turn = 0, make = function (all) { var k = ++turn; go.disabled = true; predraw(all).then(function () { if (k === turn) go.disabled = false; }); }; make(false);   // (the button waits for the notes of what is chosen last)
    dl.addEventListener('change', function (e) { if (e.target.name === 'w') make(e.target.value === 'all'); });
    if (ALL.some(function (f) { return !DATA[f]; })) { var al = dl.querySelector('[value=all]'); al.disabled = true; load(ALL).then(function () { al.disabled = false; }).catch(function () {}); }   // (the pages must be ready in the tap itself)
    go.addEventListener('click', function () { var w = dl.querySelector('[name=w]:checked').value, l = dl.querySelector('[name=l]:checked').value; shut(); print(w === 'one' ? '' : w, l); });
    d.body.appendChild(dl); if (dl.showModal) dl.showModal(); else dl.setAttribute('open', '');
  }
  function sheet(t, o, title, L, all) {
    settle(t); if (all) o = copy(every(t), o === S ? {} : over(o));
    var E = DATA[t.file].editions[edOf(t, o)], h = title || t.en, c = {t: t, o: o, print: 1, L: L, all: all}, body = build(c);
    if (t.part && all) { var p = P(t, o, t.part); return el('section', {class: 'pr-bl'}, [el('h2', {class: 'pr-blh', html: esc(p.en) + '<span lang="la">' + esc(p.la) + '</span><small>' + esc(srcLine(p)) + '</small>'}), body, c.notes.length ? el('ol', {class: 'pr-notes'}, c.notes.map(function (n) { return el('li', {text: n}); })) : null]); }
    return el('section', {class: 'pr-rite'}, [el('header', {class: 'pr-h'}, [el('h1', {html: esc(h) + '<span lang="la">' + esc(t.file === 'blessings' ? P(t, o, bl).la : laOf(t, o)) + '</span>'}), el('p', {text: (t.file === 'blessings' ? srcLine(P(t, o, bl)) : E.book) + '.'}), t.file === 'blessings' ? useNote() : null]), body, L !== 'la' && c.good.length ? el('div', {class: 'pr-good'}, [el('h3', {text: 'Good to know'}), el('ul', {}, c.good.map(function (h) { return el('li', {html: h}); }))]) : null, c.notes.length ? el('ol', {class: 'pr-notes'}, c.notes.map(function (n) { return el('li', {text: n}); })) : null]);
  }
  // (what is printed stays, unseen, until the page is drawn again: an iPhone says "printed" before it has made the pages; and window.print() is called at once, in the tap itself, or Safari asks whether the page may print)
  var title0 = '';
  function unprint() { var w = d.getElementById('rtPrint'); if (w) w.remove(); H.classList.remove('rt-printing'); }
  function blAll(L) {   // all the blessings, one after another under their groups
    var w = el('section', {class: 'pr-rite'}, [el('header', {class: 'pr-h'}, [el('h1', {html: 'Blessings<span lang="la">Benedictiones</span>'}), el('p', {text: DATA.blessings.editions[S.era === 'new' ? '1924' : '1909'].book + (S.era === 'new' ? '; what it does not have, from the Formularium benedictionum of 1913 and the Breviarium of 1909' : '') + '.'}), useNote()])]);
    DATA.blessings.groups.forEach(function (g) { var n = 0; DATA.blessings.editions['1909'].parts.forEach(function (p) { if (p.g !== g[0]) return; if (!n++) w.appendChild(el('h2', {class: 'pr-g', text: g[1]})); w.appendChild(sheet(copy(tabOf('blessings'), {part: p.id}), S, '', L, true)); }); });
    return w;
  }
  function print(all, L) {
    unprint();
    var w = el('div', {id: 'rtPrint', class: 'rt pr-' + L}), T = tabOf, b = function (x) { return copy(S, x); }, add = function (id, o, title) { w.appendChild(sheet(T(id), o, title, L, all)); };
    if (all === 'bl') w.appendChild(blAll(L));
    else if (all) {
      add('confession', b({form: '*'})); add('general', b({grp: '*', occ: '*', mensa: 'yes'}));
      add('anointing', b({unct: '*', comm: '*', death: 'no'}), sickTitle()); add('dying', b({time: '*'}));
      add('viaticum', S, titleOf(T('viaticum'), S)); add('commendation', S, titleOf(T('commendation'), S)); add('burial', S, titleOf(T('burial'), S));
      w.appendChild(blAll(L)); add('habit', S, titleOf(T('habit'), S)); if (S.era === 'new') { add('profession', b({prof: 'temp'}), 'The Temporary Profession of a Friar'); add('profession', b({prof: 'sol'}), 'The Solemn Profession of a Friar'); } else add('profession', S, '');
      add('veil', S, titleOf(T('veil'), S));
      [{act: 'hab'}, {act: 'prof'}].forEach(function (x) { add('third', b(x), titleOf(T('third'), x)); }); [{on: 'yes'}, {on: 'no'}].forEach(function (x) { add('child', b(x), titleOf(T('child'), x)); });
      [{tdo: 'many'}, {tdo: 'one'}, {tdo: 'papal'}].forEach(function (x) { add('tertiaries', b(x), titleOf(T('tertiaries'), x)); }); add('rosary', b({rdo: 'erect'}), titleOf(T('rosary'), {rdo: 'erect'})); add('confrat', S, titleOf(T('confrat'), S)); add('imelda', S, ''); add('benefits', S, '');
      TABS.forEach(function (t) { if (t.cae || ORD.test(t.id) || PEN.test(t.id)) add(t.id, S, titleOf(t, S)); });
    } else add(cur, S, titleOf(T(cur), S));
    w.appendChild(el('p', {class: 'pr-end', text: ((/^(habit|profession|veil|commendation|burial)$/.test(cur) || (cur && tabOf(cur).cae) || NEWR.test(cur) || ORD.test(cur)) && !all ? FAC2 : FAC) + (L === 'la' ? '' : ' The English is an unofficial AI translation, for understanding only' + (all || cur === 'blessings' ? '; it may not be used to give a blessing.' : '.')) + ' The Latin is from the Order’s books named above. dominicanrite.com'}));
    d.body.appendChild(w); H.classList.add('rt-printing'); title0 = title0 || d.title; d.title = (all === 'bl' ? 'Blessings' : all ? 'Other Sacraments and Rites' : cur === 'blessings' ? titleOf(tabOf(cur), S) : tabOf(cur).en).replace(/[^\w ,.()-]/g, '') + ' - Dominican Rite';
    window.print(); setTimeout(function () { d.title = title0; title0 = ''; }, 1500);
  }

  function setLang(v) {   // the rite is built again in the language chosen; the part being read stays where it was
    var q = null; if (cur && window.scrollY > 200) Array.prototype.some.call(d.querySelectorAll('.rt-text > .rt-part'), function (x) { var a = x.getBoundingClientRect(); if (a.bottom > 90) { q = [x.id, a.top]; return true; } return false; });
    H.classList.remove('rtl-la', 'rtl-both', 'rtl-en'); H.classList.add('rtl-' + v); if (!cur) return;
    draw(true); var x = q && d.getElementById(q[0]); if (x) window.scrollBy(0, x.getBoundingClientRect().top - q[1]);
    var f = open && d.querySelector('#rites .rt-rows .rt-row:last-child [aria-checked="true"]'); if (f) f.focus({preventScroll: true});
  }
  function fail() { box.style.minHeight = ''; box.innerHTML = ''; box.appendChild(el('p', {class: 'rt-hint', text: 'The rites could not be loaded. Check the connection and open the page again.'})); }
  // a rite is read when it is first opened (the Commendation and the Burial are half a megabyte each)
  var FIRST = null, turn = 0, ALL = ['penance', 'anointing', 'viaticum', 'commendation', 'burial', 'habit', 'profession', 'veiling', 'third', 'child', 'tertiaries', 'rosary', 'confrat', 'imelda', 'benefits', 'blessings', 'visit', 'chapter', 'gencap', 'excom', 'nuptial', 'magister', 'refectory', 'rules', 'convent', 'legate', 'prince', 'prelate', 'master', 'prior', 'benediction', 'penitential', 'litany', 'mane', 'vespere', 'salutatio', 'passio', 'confessio', 'communio', 'sancti', 'angustia', 'losapientia', 'losacramentum', 'locrux', 'lospiritus', 'loangeli', 'lodominicus', 'lothomas'];
  function load(F) { return Promise.all(F.map(function (f) { return DATA[f] ? null : get('data/rites/' + f + '.json').then(function (x) { DATA[f] = x; if (x.chant) OWN.push(x.chant); }); })).then(function (r) { if (SC) while (OWN.length) Object.assign(SC, OWN.pop()); return r; }); }
  function get(u) { return fetch(u).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); }
  var was0 = null;   // the address before this one
  function glide(show) {
    var a = tapped0, now = location.hash, back = was0; tapped0 = null; was0 = now;
    var calm = true; try { calm = localStorage.getItem('anim') === 'off' || matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
    var c = box.querySelector('.rt-hero'); if (calm || back === null || !d.startViewTransition || !c || d.hidden) { show(); return; }
    var from = a && a.isConnected ? a : c, r = from.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) { show(); return; }
    from.style.viewTransitionName = 'cover'; var to = null;
    var v = d.startViewTransition(function () { show(); window.scrollTo(0, 0); from.style.viewTransitionName = '';
      to = !a && back ? [].filter.call(box.querySelectorAll('a.rt-tile, a.rt-cvf'), function (x) { return x.getAttribute('href') === back; })[0] : null; if (to) { var q = to.getBoundingClientRect(); if (q.top > innerHeight || q.bottom < 0) to = null; }
      to = to || box.querySelector('.rt-hero'); if (to) to.style.viewTransitionName = 'cover'; });
    v.finished.finally(function () { if (to) to.style.viewTransitionName = ''; });
  }
  function go() {
    var h = ''; try { h = decodeURIComponent(location.hash.slice(1)); } catch (e) {}
    var id = h.split('-')[0], sec = h.split('-')[1] || '';
    if (id === 'penance') { id = /^(genf|gens|leo|elf|els)$/.test(sec) ? 'general' : 'confession'; if (/^(com|brevior|mortis|jub|frep)$/.test(sec)) S.form = sec; sec = ''; }   // the addresses of the first day
    if (id === 'penitential' && /^(cin|cena)$/.test(sec)) { S.pday = sec; S.era = h.split('-')[2] === '1909' ? 'old' : 'new'; sec = ''; }   // (from None of the day: js/office.js)
    if (id === 'election') id = 'master';   // (the elections are two rites)
    var gp = id === 'g' && groups().filter(function (g) { return g[2] === sec; })[0];   // one kind of rite
    if (!tabOf(id)) id = '';   // the first page: what the rites are for
    var t = tabOf(id), show = function () {
      setTimeout(function () { box.style.minHeight = ''; }, 0);   // (rites.html holds the room until something stands here)
      if (!id) { cur = ''; bl = ''; open = false; H.classList.remove('rt-open'); if (gp) groupPage(gp); else home(); awake(); var up = function () { window.scrollTo(0, 0); }; up(); requestAnimationFrame(function () { requestAnimationFrame(up); }); return; }   // (again once drawn: the address #rites is also the name of the box, and the browser jumps to it)
      var b1 = id === 'blessings' && DATA.blessings.editions['1909'].parts.some(function (p) { return p.id === sec; }) ? sec : ''; var g1 = id === 'blessings' && sec === 'g' ? h.split('-')[2] || '' : ''; if (id === 'blessings') sec = '';
      if (id === 'blessings' && !ORDER.length) DATA.blessings.groups.forEach(function (g) { ORDER.push(g[0]); GNAME[g[0]] = g[1]; });
      if (cur !== id || (id === 'blessings' && (b1 !== bl || g1 !== bg))) { cur = id; bg = g1; bl = id === 'blessings' ? b1 : bl; open = false; H.classList.remove('rt-open'); if (bl && id === 'blessings') { seen = [bl].concat(seen.filter(function (x) { return x !== bl; })).slice(0, 6); try { localStorage.setItem('blSeen', JSON.stringify(seen)); } catch (e) {} } if (id !== 'blessings') { seenR = [id].concat(seenR.filter(function (x) { return x !== id; })).slice(0, 6); try { localStorage.setItem('rtSeen', JSON.stringify(seenR)); } catch (e) {} } draw(false); if (!sec) window.scrollTo(0, 0); }
      var q = sec && d.getElementById(id + '-' + sec); if (q) q.scrollIntoView();
    };
    if (!FIRST) FIRST = Promise.all([get('data/rites/need.json').then(function (x) { NEED = x; }).catch(function () {}), get('data/rites/names.json').then(function (x) { FORMS = x; }).catch(function () {}), get('data/rites/chant.json').then(function (x) { SC = x; while (OWN.length) Object.assign(SC, OWN.pop()); }).catch(function () {}), get('data/rites/psalms.json').then(function (x) { PS = x; })]);   // (without the names the Latin of a name is typed by hand)
    if (!id) { ++turn; FIRST.catch(function () {}); glide(show); return; }   // the list of the rites needs none of these files
    var me = ++turn; Promise.all([FIRST, load(id ? [t.file] : [])]).then(function () { if (me === turn) glide(show); }).catch(function (e) { FIRST = PS ? FIRST : null; fail(e); });
  }
  box.addEventListener('click', function (e) {   // Latin alone: a tap on a line shows its English, as in the Office
    if (!H.classList.contains('rtl-la') || (e.target.closest && e.target.closest('button, a'))) return; var x = e.target.closest && e.target.closest('.rt-pair'); if (!x || String(window.getSelection())) return; x.classList.toggle('on'); if (!tapped) { tapped = true; try { localStorage.setItem('rtTap', '1'); } catch (e2) {} var tip = d.querySelector('.rt-tip'); if (tip) tip.remove(); }
  });
  var tapped0 = null; box.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('a.rt-tile, a.rt-cvf'); tapped0 = a || null; }, true);
  window.addEventListener('hashchange', go);
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && open) sheetOpen(false); });
  d.addEventListener('click', function (e) {   // a link to the place already in the address changes no hash
    var a = e.target.closest && e.target.closest('#rites a[href^="#"]'); if (a && a.getAttribute('href') === location.hash) { e.preventDefault(); go(); }
  });
  function start() { H.classList.remove('rtl-la', 'rtl-both', 'rtl-en'); H.classList.add('rtl-' + lang()); go(); }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', start); else start();
})();
