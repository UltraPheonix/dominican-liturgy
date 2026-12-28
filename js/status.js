/* The roadmap (status.html). Its figures come from data/status.json, written at every push by tools/status/status_data.py
   (Joseph, 16 Dec 2026: "Every push update the percentages"). Each item: a state, a percentage worked out from those figures,
   a plain summary and the technical detail. */
(function () {
var M = {}, K = {};
function n(x) { return (x == null ? '?' : Number(x).toLocaleString('en-GB')); }
function pc(a, b) { return b ? Math.round(1000 * a / b) / 10 : 0; }
function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
function g(o, path, d) { try { return path.split('.').reduce(function (a, k) { return a[k]; }, o); } catch (e) { return d; } }
function dated(o) { return o && o.date ? ' (figures of ' + o.date + ')' : ''; }

// ---------------------------------------------------------------- the items
function items() {
  var D = M.o54_days || {}, A = M.o54_audit || {}, O = M.o54_ordo || {}, Q = M.o54_questions || {}, P9 = M.o09_parts || {};
  var dz = K.b24_doubts || {}, lb = K.b24_labels || {}, ps = K.b24_psalter || {}, kinds = K.o54_kinds || [], aq = K.o54_audit_questions || {};
  var bp = M.o54_built_pieces || {}, kd = kinds.filter(function (k) { return k[1] == 'g'; }).length;
  var dis = O.disagree || {}, cmp = O.compared || {};
  var disTxt = Object.keys(dis).map(function (k) { return {rank: 'rank', vespers: 'Vespers', vesp_mem: 'Memoriae at Vespers', lauds_mem: 'Memoriae at Lauds', compline: 'Compline', tedeum: 'Te Deum', preces: 'preces'}[k] + ' ' + dis[k] + ' of ' + cmp[k]; }).join(', ');
  var labAvg = Math.round(((lb.psalter || 0) + (lb.tempora || 0) + 100 + (lb.commune || 0)) / 4 * 10) / 10;
  var engOk = (A.ok || 0) + (A.fixed || 0), engAll = engOk + (A.open || 0) + (A.notimpl || 0);
  var qS = (Q.settled || 0) + (aq.settled || 0), qA = qS + (Q.open || 0) + (aq.open || 0);
  return [
  ['o54', 'The Office of 1954', 'Built from the Breviarium S.O.P. of 1924 (Theissling): every word from that book, each piece citing its page. The 1962 text of Divinum Officium stands in where a day is not yet rebuilt.', [
    {id: 'b24read', t: 'Reading the 1924 Breviary', p: 100, s: 'Every page read by machine, twice.',
      d: n(g(K, 'b24_read.pages')) + ' pdf pages, read by two independent readers (the main page reader and the Mac’s own text recognition) and compared word by word; ' + g(K, 'b24_read.identical_with_checked') + ' words in 100 are identical with texts already checked by eye.'},
    {id: 'doubts', t: 'Settling doubtful words', p: pc((dz.zoom || 0) + (dz.eye || 0), dz.total), s: n((dz.zoom || 0) + (dz.eye || 0)) + ' of ' + n(dz.total) + ' words where the two readings disagree are settled.',
      d: 'A word is doubtful when the two readings differ. ' + n(dz.zoom) + ' were settled by re-reading the single word at 600 dpi, when it then matched one reading exactly (' + n(dz.zoom_sampled) + ' of these checked by eye: ' + n(dz.zoom_sample_wrong) + ' wrong). ' + n(dz.eye) + ' were settled by eye on sheets of word pictures (the Psalter, Advent to the Epiphany, December saints, the Commons). Left: ' + n(dz.total - dz.zoomed) + ' still to be re-read at 600 dpi and about ' + n(dz.zoomed - dz.zoom - dz.eye) + ' to settle by eye; ' + n(dz.sheets_ready) + ' sheets (' + n(dz.words_ready) + ' words) are ready.' + dated(dz)},
    {id: 'labels', t: 'Sorting the text by feast, Hour and piece', p: labAvg, s: 'Each block of the book labelled with its feast, Hour and kind of piece.',
      d: 'Labels measured against texts checked by eye: Psalter ' + lb.psalter + '%, the Seasons ' + lb.tempora + '%, the Saints ' + lb.saints_tested + ' test feasts right (' + n(lb.saints_feasts) + ' feasts labelled), the Commons ' + lb.commune + '% (strict). The bar is the average of the four. The builder checks every label it uses against the page’s own headings, and a wrong one is fixed by hand (tools/office/b24/fix/).' + dated(lb)},
    {id: 'psalter', t: 'The Psalter of 1924', p: 100, s: 'All 150 psalms, divided and ordered as in the 1924 book, with their antiphons.',
      d: n(ps.psalms) + ' psalms in ' + n(ps.parts) + ' parts (data/office/psalter, shards 50-66); every verse compared with the 1909 Psalter (' + n(ps.remarks) + ' parts with remarks, each settled on the page). English kept on ' + n(ps.en_verses) + ' of ' + n(ps.verses) + ' verses (' + pc(ps.en_verses, ps.verses) + '%) where the Latin is the same; the rest to be translated (marked AI).'},
    {id: 'engine', t: 'Choosing the Office of each day (the rubrics engine)', p: pc(engOk, engAll), s: 'Which Office is said, its rank, commemorations, Te Deum, preces and Compline, by the Rubricae generales of 1924.',
      d: 'js/mrank.js (occurrence) and js/orank.js (the Office). Audited paragraph by paragraph (' + n(A.rows) + ' rows; tools/check/office_rubric_audit_1954.md): ' + n(A.ok) + ' right, ' + n(A.fixed) + ' were wrong and are fixed (each change cites § and page), ' + n(A.open) + ' open, ' + n(A.notimpl) + ' not built; the Alleluia of Paschaltide, the short responsories and the prostrations, which the engine leaves to the day files, were checked there on 25 December 2026; ' + n(A.na) + ' not the engine’s. Rule probes over 14 months (tools/check/orank_rules54.js): ' + n(M.o54_probe_failures) + ' failures, from 238.'},
    {id: 'ordo', t: 'Checked against the Ordo of 1944', p: pc(O.agree, O.days), s: n(O.agree) + ' of ' + n(O.days) + ' days agree with the printed Ordo on everything compared.',
      d: 'tools/check/office54_days.py reads the Ordo O.P. of 1944 day by day. Disagreements: ' + disTxt + '. Most are reading errors in the Ordo scan or need its context (its month headings are unreliable); each is being looked at.'},
    {id: 'builder', t: 'The builder: kinds of day it can assemble', p: pc(kd, kinds.length), s: kd + ' of ' + kinds.length + ' kinds of day are built; the rest are being written one kind at a time.',
      d: 'tools/office/b24/assemble24.py (with proper24.py for Christmastide and sancti24.py for the saints): takes each piece from its 1924 page, follows that page’s rubrics, and records the page in the day’s file. Every day is checked by tools/check/check54.py (rubric_spec54.json) and in a browser at phone and desktop width before it goes live. Kinds: ' + kinds.map(function (k) { return k[0] + (k[1] == 'g' ? ' ✓' : k[1] == 'y' ? ' (in progress)' : ''); }).join('; ') + '.'},
    {id: 'days', t: 'Days on the site built from the 1924 Breviary', p: pc(D.b24a, D.total), s: n(D.b24a) + ' of ' + n(D.total) + ' days fully from 1924; ' + n(D.b24) + ' partly; ' + n(D.old) + ' still the 1962 text.',
      d: 'Days from ' + 'November 2026 to December 2027. In the days built from 1924: ' + n(bp.eye) + ' pieces checked by eye, ' + n(bp.machine) + ' machine reading (marked on the page), ' + n(bp.missing) + ' still “in præparatione” (a source page missing or a question open).'},
    {id: 'rulings', t: 'Questions of the rubrics settled', p: pc(qS, qA), s: n(qS) + ' of ' + n(qA) + ' settled from the book.',
      d: 'Questions raised while building (tools/office/b24/questions.json: ' + n(Q.settled) + ' settled, ' + n(Q.open) + ' open) and by the engine audit (' + n(aq.settled) + ' settled, ' + n(aq.open) + ' open). Each is settled by quoting the rubric and its page; only where the book is silent is it asked.'},
    {id: 'post24', t: 'Feasts added after 1924', p: null, st: 'y', s: 'Feasts the 1924 book does not have, from the Order’s later books.',
      d: 'Built where the Antiphonarium of 1933 and the Matutinum of 1936 print them (for example the Sacred Heart’s octave, from the 1948 supplement of the Antiphonarium); the rest show “in præparatione”. No Breviary of the 1950s nor Ordo of 1950-55 is online.'},
    {id: 'proof', t: 'Proofreading the words against the page', p: null, st: 'y', s: 'Every Latin word of the 1909 Office has been compared by program with two machine readings of the whole Breviary of 1909; the words that did not agree were looked at on the page, and 29 were put right (24 December). The 1954 Office has now been compared in the same way with the readings of the Breviary of 1924 (25 December): seven words were put right, the later spellings in the feasts of the Sacred Heart and the Immaculate Heart changed to those of the older books, the feasts granted after 1924 were given the older spelling (Jesus, ejus, jugum), and the five days of November 2026 that still had the text of 1962 were built from the Breviary of 1924.', d: 'The readings from the Constitutions at Prime (1909) were compared with a second reading of the Martyrology of 1890 on 25 December: every word agrees.'},
    {id: 'mart54', t: 'Martyrology for 1954', p: 100, s: 'The Martyrology of the Order of 1925 at Prime, every day.', d: 'tools/office/martyr54.py from tools/office/mart25/mart1925.json (live since v546).'},
    {id: 'chant54', t: 'Chant of the Hours', p: null, st: 'y', s: 'Since 27 December an antiphon is begun before its psalm, to the first double bar of its chant, and sung whole after it, as the Cæremoniale and both Breviaries ask; 168 antiphons whose chant marks no beginning in our books are still printed whole. Where the psalm begins with the words of its antiphon, the notes go on from there. Every rubric on antiphons in the three books was checked against every Hour from November 2026 to the end of 2027. From 26 to 27 December the hymns in notes were without their first verse; that is mended, and every hymn of 2027 was gone through. Every Hour of every day of both Offices, from Christmas 2026 to the end of 2027, was opened with its notes on 25 December: three Vespers of 1909 did not open and were mended. Every sung text of both Offices has its notes, as far as the Order’s chant books print them: 995 in every 1,000 places. On 25 December all of Joseph’s Drive and the internet were searched for the rest: three Sunday antiphons were found and added; 109 texts, at Matins of eight feasts, have no melody in any Dominican book we could find, and stand as text.', d: 'The notes come only from printed Dominican chant books and are never reconstructed: the Antiphonarium of 1933, the Matutinum of 1936, the Antiphonary of 1862, the Completoria, the Processionaries, the Triduum of 1927, and the scores of GregoBase compared with them. The hymns change their tune with the Hour, the season and the feast, as the books rule, the short responsories have their forms with and without Allelúia, and the Glória Patri of the responsories its own tones. The whole site’s chant can be seen in four ways (Settings, Chant): with equal notes or with the long and short notes of the books of 1862, and in the new look or the old. The 1,378 chants we have from the book of 1862 have its own notes, read by machine and checked against the book’s rule (about one in a hundred may still be wrong); the others follow that rule, which gives 96 notes in 100 as that book prints them, and are marked “after 1862”. Without notes (24 Dec 2026): Matins of St Teresa, Our Lady of Lourdes, the Sacred Heart, Christ the King, the Seven Sorrows (15 Sept.), the Holy Family, St Margaret of Hungary and the Translation of St Catherine, and three antiphons of Sundays: each was looked for in thirteen chant books of the Order and on every page where its words stand.'}]],
  ['o09', 'The Office of 1909', 'The Breviarium S.O.P. of 1909, both volumes.', [
    {id: 'a1', t: 'Structure and calendar', p: 100, s: 'Every day and Hour laid out with the 1909 ranks and rubrics.', d: 'tools/b09/build.py builds every day (about three minutes) into data/office1909.'},
    {id: 'a2', t: 'Reading the 1909 Breviary', p: 100, s: 'Both volumes read twice; about ' + K.o09_read_exact + ' words in 100 exact.', d: 'Doubtful words settled by eye feast by feast as each goes on the site; machine text marked on the page.'},
    {id: 'a4', t: 'Parts of the Hours in place', p: pc(P9.rows - P9.placeholder, P9.rows), s: n(P9.placeholder) + ' of ' + n(P9.rows) + ' parts still “in præparatione”.',
      d: n(P9.days_with_placeholder) + ' of ' + n(P9.days) + ' days have at least one. Whole Offices built from the page as machine readings (marked) on 18 Dec 2026: the Passion feasts, the Translation of St Catherine, the Sacred Heart, the Rosary, the Guardian Angels, St Gabriel, St Michael, St Joseph’s Patronage, the Pure Heart of Mary. Chiefly left: St Scholastica (16 Apr), the octave of St Agnes (27 Apr), 11 Jan, 15 May, All Souls; the reading after Pretiosa at Prime; some commemorations at Vespers and Lauds; some Matins lessons.'},
    {id: 'a9', t: 'Rubrics checked paragraph by paragraph', p: M.o09_audit ? pc(M.o09_audit.ok + M.o09_audit.fixed, M.o09_audit.ok + M.o09_audit.fixed + M.o09_audit.open + M.o09_audit.notimpl) : pc(g(K, 'o09_audit_pending.ok'), g(K, 'o09_audit_pending.ok') + g(K, 'o09_audit_pending.fixed') + g(K, 'o09_audit_pending.notfixed') + g(K, 'o09_audit_pending.notimpl')), st: 'y',
      s: M.o09_audit ? n(M.o09_audit.ok + M.o09_audit.fixed) + ' rubric paragraphs right (' + n(M.o09_audit.fixed) + ' of them fixed in the audit); ' + n(M.o09_audit.open) + ' wrong and not yet fixed, ' + n(M.o09_audit.notimpl) + ' not built yet, ' + n(M.o09_audit.question || 0) + ' questions.' : 'Audit done; ' + g(K, 'o09_audit_pending.fixed') + ' fixes in review, not yet live; ' + g(K, 'o09_audit_pending.questions') + ' questions.',
      d: '117 rows over §§ I-XXXIX, gone through again on 25 December 2026: 67 right, 26 wrong and fixed (Te Deum on 34 days, Quicumque on 14 Sundays, 26 Memoriae, transfers of St Ambrose, the Annunciation, St Vincent), 24 without a case before the end of 2027. Audit: tools/check/office_rubric_audit_1909.md; day by day against the Ordo: tools/check/office09_days.py.'},
    {id: 'a8', t: 'Every day checked against the Ordo', p: pc(g(K, 'o09_ordo1913_same_day.same'), g(K, 'o09_ordo1913_same_day.of')), s: g(K, 'o09_ordo1913_same_day.same') + ' of ' + g(K, 'o09_ordo1913_same_day.of') + ' days are the same Office as in the Ordo of 1913.',
      d: 'The others differ through the 1913 weekdays and transfers and that Ordo’s Polish proper feasts; the Ordo of 1916 settles most.' + dated(K.o09_ordo1913_same_day)},
    {id: 'a6', t: 'Martyrology at Prime', p: pc(g(K, 'o09_martyrology_days_missing.of') - g(K, 'o09_martyrology_days_missing.days'), g(K, 'o09_martyrology_days_missing.of')), s: 'The 1890 Martyrology matched to its days.', d: (g(K, 'o09_martyrology_days_missing.days') == 1 ? 'One day still without it (31 March: a syllable cut off on both scans).' : g(K, 'o09_martyrology_days_missing.days') + ' days still without it.') + ' Blank patches, erasures and a pasted slip in our copy read from the clean Internet Archive copy.' + dated(K.o09_martyrology_days_missing)},
    {id: 'a13', t: 'Chant of the Hours', p: null, st: 'y', s: 'The same chants as the 1954 Office where the 1909 text agrees, and its own from the Antiphonary of 1862: 95 in 100 antiphons and responsories in notes.', d: 'Since 24 December the hymns of the Commons and of Our Lady take the tune of the day’s rank at Vespers and Matins, after the Antiphonary of 1862 (450 hymns on 272 days). Shares the work of the 1954 chant (left: the hymns of the Hours by rank, the pieces newer than 1862 and the proper hymns).'}]],
  ['o62', 'The Office of 1962', 'A third Breviary, by the rubrics of 1960, from the Breviarium O.P. of 1962. It goes online a few weeks at a time: a day is shown only when it has been compared with the pages of the book.', [
    {id: 'z1', t: 'Days online', p: pc(g(K, 'o62_days.done'), g(K, 'o62_days.of')), s: g(K, 'o62_days.done') + ' of ' + g(K, 'o62_days.of') + ' days to the end of 2027: ' + g(K, 'o62_days.from') + ' to ' + g(K, 'o62_days.to') + '.',
      d: 'Every Latin line of these days was compared by program with three machine readings of the book, and the places that differed were looked at on the page (about 110 pages); then the pages were read the other way, for anything the site had left out. On the evening of 25 December a fourth and better reading, made by Joseph’s own computer, went over all of it: one wrong prayer (1 February), one word too many (17 January) and some 240 stops and capitals were put right, each place seen on the page. The psalms are those of the 1954 Office, compared with the pages of 1962 verse by verse.' + dated(K.o62_days)},
    {id: 'z2', t: 'The rest of the year', p: null, st: 'y', s: 'A draft of every day is built; its lessons, responsories, versicles and memories are being put right from the book, stretch by stretch.', d: 'Order: Septuagesima and Lent, Easter, the time after Pentecost with the saints of each month, Advent.'},
    {id: 'z3', t: 'Chant', p: null, st: 'y', s: 'Where the words are the same, the melodies of the books of 1933 to 1949 already on the site; no chant book of the Order after 1960 for the whole Office has been found.', d: 'Of the antiphons of the draft, 1,251 of 1,439 have such a melody.'}]],
  ['mass', 'The Mass', 'Missale O.P. of 1933 and 1939.', [
    {id: 'm2', t: 'Mass for every day', p: 100, s: 'Propers, readings, Order of Mass, prefaces and rubrics; the 1939 and 1960 calendars. The Masses of one day, as at Christmas and on All Souls, stand side by side.', d: 'Checked at every update that touches the Mass page: 224 forms of the page loaded, none flagged.'},
    {id: 'c1', t: 'Chant of the Mass', p: 100, s: 'Typeset chant for the propers and the Ordinary, played aloud.', d: ''},
    {id: 'm5', t: 'Prayers still missing', p: null, st: 'y', s: n(M.mass_missing_prayers) + ' Masses have no pre-1955 Dominican source yet for their prayers.', d: 'tools/orat39/MISSING.md'},
    {id: 's2', t: 'Booklets', p: 100, s: 'Choir, priest, people, readings and propers sheets, printing from a phone.', d: ''}]],
  ['chk', 'Checking and the site', '', [
    {id: 'c2', t: 'Chant reader', p: null, st: 'y', s: n(K.chant_reader_chants) + ' Office chants read from the 1862 Antiphonary; every note compared with the page a second time on 23 December.', d: ''},
    {id: 's6', t: 'Rubrics of the Breviary', p: 100, s: 'The general rubrics of 1909 (§§ I-XXXIX) and of 1924 (§§ I-XLIII, the two Tables, their Notanda, the Modus terminandi) in the Library, every section read on the page images, in Latin and English.', d: 'tools/office/rubrics/text/*.txt; the 1924 text also as one file for reading by program: tools/office/rubrics/rubricae_generales_1924.md and .json.'},
    {id: 'k4', t: 'Readers help check', p: 0, st: 'p', s: 'Volunteers choose the right reading of doubtful words; last, once all the text and chant are in.', d: ''},
    {id: 'r1', t: 'Other Sacraments + Rites', p: null, st: 'y', s: 'New on Christmas Day: the Order’s own morning and evening prayers, with the Angelus, grace at table, prayers before study and at Mass, and the examination of conscience; its prayers before and after Confession and Communion and on the Passion; prayers of Saint Thomas, Saint Vincent Ferrer and Saint Pius V; prayers in time of need (trouble, affliction, temptation, a holy death, the faith, the Church, heretics, enemies, war, plague, famine, rain, drought); and the Salutation of the Name of Mary by Blessed Jordan of Saxony; from the Order’s book of 1895, with notes where its chant books have the same words. The seven Little Offices of the Order (the Eternal Wisdom of Blessed Henry Suso, the Blessed Sacrament, the Holy Cross, the Holy Ghost, the Angels, Saint Dominic, Saint Thomas), every Hour in Latin and English, from the Order’s book of 1895, with the prayer of Blessed Jordan to Saint Dominic, and with the notes of every antiphon, responsory and hymn that stands in the Order’s chant books. The Office of the Dead on any day of the year (Vespers, Matins and Lauds of 1909 and of the 1924 Breviary, with the chant), with the prayers for one person, for several, for a sister, for the dead of the Order or for an anniversary; the seven Penitential Psalms, on any day or as in choir on Ash Wednesday and Maundy Thursday; and the Litany of the Saints with its notes, its psalm and its prayers. The pages were made new on Christmas Day, in the dress of the Office and the Mass, each rite with its picture and its steps in a row: every choice is in the settings and none in the prayer, the directions are short and plain (a tap says more), and each rite goes in numbered steps. Since the evening of Christmas Day the settings ask only what matters (who, how many, which form, the language), and the rest is folded away under “More options”; in the daily prayers and the Little Offices the notes open with a tap beside each hymn or antiphon. New on Christmas Eve: Benediction of the Blessed Sacrament, with the exposition, eleven chants to choose from before the blessing and those for the Pope, six tunes for the Tantum ergo, the prayer and the blessing in the forms of 1913 and 1930, all with notes from the Order’s own book for Benediction (1909). Penance, the Anointing of a sick friar, the reception of the habit and the profession, each from two editions; the veil of a nun (1913); the 58 blessings, with a tab of their own; and the emergency page for the danger of death. Communion of the sick, the commendation of the dying and burial. What the books set to music has its notes: the burial since 24 December.', d: 'The nuns’ own ceremonial is not found yet. The English is AI and unread by a Dominican.'},
    {id: 'lo', t: 'The Little Office of our Lady', p: 100, s: 'Every Hour in every season, from the Breviary of 1909 and from that of 1924, and the days on which the rubrics of 1909 ask for it beside the Office of the day. Read again on 25 December, line by line, against the pages of both books: the words, the order and the seasons stood; in the text of 1909 one day too many, one missing rubric and some fifteen stops and accents were put right. The Office of 1909 opens only on the days its rubrics name (20 days from November 2026 to December 2027, whole or in part); on every other day the page says why it is left out and when it is next said, and opens the text only where the Cæremoniale gives leave to say it alone (n. 317). That of 1924 is private prayer, for any day (§ XL).', d: 'tools/office/bmv. Pages: 1909 vol. 1, pp. 159*–174*; 1924, pp. 140*–146*. The antiphons are given in full before and after each psalm, as in the rest of the site; the books print most of them only after it. The English is AI where no published one was found, and unread by a Dominican.'},
    {id: 'fast', t: 'A light site', p: null, st: 'y', s: 'On 25 December the Office of 1909 was made forty times lighter to open: a phone now loads about 120 KB for the first Hour, not 4.7 MB.', d: 'tools/office/pack.py: the texts of a day lie in the file of that day.'},
    {id: 'look', t: 'One look for every page', p: null, st: 'y', s: 'On 25 December every page of reading was put on clean paper, and every page of the site opens under its own painting: Rites, Blessings, the Library and its books, the Ordo, as the Mass and the Office do. The Emergency page was made anew, and each Hour of the Office begins under a living sky (the clouds pass, the light moves on the water, the moon stands in its true phase) and ends with the sky of the next. Every page now also opens in its own colours at once, with nothing jumping while it loads. With the language on English, the text stands in a stronger and larger letter. On 26 December the Latin, its English and the red directions were given one letter on all pages, and the square brackets went. The same day every page was measured against the published rules of good reading: larger letters and lines of about eighty letters on a computer, ten sizes of letters in place of some fifty, larger places to touch on a phone. On 28 December the page of the Office was made much quieter: the sky with the Hour, the saint and one button; while one prays, nothing but the prayer; everything else in one sheet; the prayers in a stronger letter, close to the one under the notes; each direction on its own line, a long one folded to its first words. The same day Today was made to open on the day’s painting: the first screen is the picture with the name of the day, and the buttons begin when one scrolls, close under the name. Still to do: to try both on an iPhone.', d: 'office-look.css and js/office-look.js (the Office); shell.css, the last part; js/sky.js and tools/theme/sky.py; tests: tools/check/covers.js (28 days on six sizes of screen: nothing lies on anything else) and tools/check/pages_cover.js (the other pages, nine sizes); tools/check/design_audit.js (contrast, sizes, places to touch, length of lines).'},
    {id: 'med', t: 'A meditation for each day', p: null, st: 'y', s: 'New on 28 December: the Medulla of Saint Thomas by Father Mézard of the Order (1906 and 1907), one meditation for every day of the Church’s year and for the feasts, 379 in all, in Latin and English, on Today and in the Library. Still to do: the Latin of 372 of them has to be read on the printed page, and the AI English has to be checked by a translator.', d: 'tools/medulla/src: one file for each meditation; tools/medulla/build.py makes the data and a PDF of the whole year. The Latin is the machine reading of the Internet Archive’s copy, compared with the text of St Thomas and the Vulgate; 7 days read on the page. The English of 120 meditations is that of the English Dominican Fathers, of 59 partly theirs, of the others AI. Which meditation is read on a day: the rule of vol. 1, p. viii (js/meditation.js, keyFor).'},
    {id: 's9', t: 'The front page of the Library', p: null, st: 'y', s: 'New on 28 December: the Library opens as an altarpiece: Saint Dominic in the middle, and under a plain gold arch, for each of its other books, a picture that fits what it holds, nearly all Dominican: a page of a choir book with the antiphon of Saint Dominic for the chants, Saint Albert the Great with his book for the rubrics, a priest at the altar for the prayers of the priest. Still to do: a clearer picture for Holy Week, a better cut of the page of chant, and to try it on an iPhone. On Today the meditation of the day has its own button, with its title.', d: 'shelves.html, made by tools/library/build_home.py; the paintings are parts of those in art/pd/w, cut into art/pd/lib; shelves.css, js/shelves.js.'},
    {id: 's5', t: 'Offline download', p: 100, s: 'Settings, App and offline: the next two weeks, or the whole site, kept on the device and brought up to date by itself.', d: 'js/offline.js, sw.js, tools/offline/build_list.py; test: tools/check/offline_test.js (the pages opened with the server stopped).'}]]
  ];
}
function stateOf(it) { return it.st || (it.p == null ? 'y' : it.p >= 100 ? 'g' : it.p <= 0 ? 'r' : 'y'); }

// ---------------------------------------------------------------- the simple view
function renderSimple() {
  var T = M.todo || {}, D = M.o54_days || {}, P9 = M.o09_parts || {}, S = items(), h = '';
  var up = M.updated ? new Date(M.updated) : null;
  document.getElementById('stUpd').textContent = 'Where every part of this site stands, and what comes next.' + (up ? ' Updated ' + up.toLocaleString('en-GB', {day: 'numeric', month: 'long', year: 'numeric', hour: '2-digit', minute: '2-digit'}) + (M.version ? ' (version ' + M.version + ')' : '') + '.' : '');
  document.getElementById('stTop').innerHTML =
    '<div class="st-card"><b>' + pc(T.done, T.done + T.open) + '%</b><span>of the master list ticked (' + n(T.done) + ' of ' + n(T.done + T.open) + ' tasks)</span></div>' +
    '<div class="st-card"><b>' + n(D.b24a) + ' / ' + n(D.total) + '</b><span>days of the 1954 Office built from the 1924 Breviary</span></div>' +
    '<div class="st-card"><b>' + pc(P9.rows - P9.placeholder, P9.rows) + '%</b><span>of the parts of the 1909 Hours in place</span></div>';
  S.forEach(function (sec) {
    h += '<h2>' + esc(sec[1]) + '</h2>' + (sec[2] ? '<p class="st-sec">' + esc(sec[2]) + '</p>' : '') + '<ul class="st-list">';
    sec[3].forEach(function (it) {
      var s = stateOf(it), p = it.p;
      h += '<li class="st-' + s + '"><span class="st-dot"></span><div class="st-body"><div class="st-head"><b>' + esc(it.t) + '</b>' +
        (p == null ? '' : '<span class="st-pct">' + p + '%</span>') + '</div>' +
        (p == null ? '' : '<div class="st-bar" role="img" aria-label="' + p + ' per cent"><i style="width:' + Math.max(0, Math.min(100, p)) + '%"></i></div>') +
        '<span>' + esc(it.s) + '</span>' +
        (it.d ? '<details class="st-tech"><summary>Technical detail</summary><div>' + esc(it.d) + '</div></details>' : '') + '</div></li>';
    });
    h += '</ul>';
  });
  document.getElementById('stSecs').innerHTML = h;
}

// ---------------------------------------------------------------- the tech tree (each node may carry a percentage from an item above)
var Tr = [['mass', 'The Mass'], ['o09', 'Office of 1909'], ['o54', 'Office of 1954'], ['o62', 'Office of 1962'], ['chant', 'Chant'], ['check', 'Checking'], ['site', 'Site & tools']];
var N = [
 ['m1', 'mass', 'g', 'Calendar 1939 and 1960', 'Ranks, provinces, the yearly Ordo for 1960.', []],
 ['m2', 'mass', 'g', 'Propers and readings', 'Missale O.P. 1933/1939; Epistles and Gospels.', ['m1']],
 ['m3', 'mass', 'g', 'Order of Mass and prefaces', 'Low, Sung and Solemn; priest, choir, pews, friar.', ['m2']],
 ['m4', 'mass', 'g', 'Holy Week', 'The solemn conventual rite, Palm Sunday to Easter. On 24 December the chants printed in the Order’s Triduum book of 1927 were read a second time against its pages, from the Lamentations to the Exsultet. Since 26 December Tenebræ stand beside the rite of the day on the three days, in the form of 1939 and in that of 1959. The four Passions have been checked against the Missal, and all four can be sung in Latin or in English; since 27 December the clef of the English changes with every singer, as in the Processionarium of 1913, and every voice of Saint Mark is that of the Missal. The form of 1959 is whole from Palm Sunday to Maundy Thursday; Good Friday and Holy Saturday are being finished.', ['m3']],
 ['m5', 'mass', 'y', 'Missing prayers', 'Masses with no pre-1955 Dominican source yet.', ['m2']],
 ['m6', 'mass', 'v', 'Priest booklet tones', 'Ite / Benedicamus, Gloria and Credo intonations, oration and lesson tones.', ['m3']],
 ['m7', 'mass', 'v', 'Friars’ rubrics and Cæremoniale', 'The “For friars” setting; the Cæremoniale of 1869.', ['m3']],
 ['a1', 'o09', 'g', 'Calendar and structure', 'Every day and Hour laid out with 1909 ranks.', []],
 ['a2', 'o09', 'g', 'Breviary read (both volumes)', 'Read twice on the laptop.', []],
 ['a4', 'o09', 'y', 'Feasts’ own texts on the site', 'Every part in place to the end of 2027; machine readings stay marked until each word is checked.', ['a2', 'a1']],
 ['a6', 'o09', 'y', 'Martyrology at Prime', 'The 1890 Martyrology on every day; damaged pages read from a clean copy; about 40 entries still have small faults, being corrected.', ['a1']],
 ['a9', 'o09', 'y', 'Rubrics audit', 'Paragraph by paragraph against the Ordos of 1913 and 1916.', ['a1']],
 ['a8', 'o09', 'y', 'Every day checked against the Ordo', 'Office, rank and commemorations for each day.', ['a4', 'a9']],
 ['a10', 'o09', 'v', 'Praying alone vs. in choir', 'Instructions and options for each Hour.', ['a1']],
 ['a11', 'o09', 'y', 'Special Offices', 'The Office of the Dead on All Souls and the four Anniversaries; the daily Office of Our Lady, on the days the rubrics ask for it and for private prayer.', ['a4']],
 ['a13', 'o09', 'y', 'Chant of the Hours', 'Shared with the 1954 Office where the texts agree.', ['c4']],
 ['a12', 'o09', 'y', 'English', 'Every line has its English: published translations where they exist, the rest AI, and every Hour says so.', ['a4']],
 ['engine', 'o54', 'y', 'Ranking of the days', 'Pre-1955 rules: concurrence, commemorations, Te Deum, preces, Compline.', []],
 ['b24read', 'o54', 'g', '1924 Breviary read', 'All pages, twice.', []],
 ['doubts', 'o54', 'y', 'Doubtful words settled', 'Zoomed re-reading, then by eye.', ['b24read']],
 ['labels', 'o54', 'y', 'Text sorted by feast and Hour', 'Labels for every block of the book.', ['b24read']],
 ['psalter', 'o54', 'g', 'Psalter from 1924', 'The psalms and antiphons by the book’s own rubrics.', ['doubts']],
 ['builder', 'o54', 'y', 'The builder', 'Assembles each kind of day from the 1924 pages.', ['engine', 'psalter', 'labels']],
 ['days', 'o54', 'y', 'Days built from 1924', 'All of 2027; five days of November and December 2026, now over, still show the older text.', ['builder']],
 ['ordo', 'o54', 'y', 'Checked against the Ordo of 1944', 'Day by day.', ['engine']],
 ['post24', 'o54', 'r', 'Feasts added after 1924', 'From the 1933 Antiphonary, 1936 Matutinum, 1939 Missal.', ['days']],
 ['proof', 'o54', 'y', 'Proofreading against the page', 'Every word against two readings of the book, then the page itself: 1909 done but for Prime, 1954 begun.', ['days']],
 ['z_rub', 'o62', 'g', 'Rubrics of 1960', 'The ranks, the lessons, the blessings, the Te Deum, the memories and the preces by the book’s own rubrics.', []],
 ['z_draft', 'o62', 'y', 'A draft of every day', 'Built from the older text, then put right from the book.', ['z_rub']],
 ['z_days', 'o62', 'y', 'Days compared with the book', 'Online so far: 26 December to 9 February.', ['z_draft']],
 ['z_chant', 'o62', 'y', 'Melodies', 'From the books of 1933 to 1949, where the words are the same.', ['z_days', 'c4']],
 ['c1', 'chant', 'g', 'Mass chant', 'Typeset chant for propers and Ordinary; play aloud. Since 24 December a flat holds to the end of the line, as the Order’s books say, read from the Graduale of 1950; the words, the pause strokes and the small notes of the Mass chants compared with that book, and the chants of the Graduale of 1928 note by note with theirs.', ['m2']],
 ['c2', 'chant', 'g', 'Chant reader', 'Trained on the laptop: 99.86% of notes right; reads the 1862 Antiphonary.', []],
 ['c4', 'chant', 'y', 'Lauds to Compline chant', '96 in 100 antiphons in notes; left: pieces newer than 1862 and some proper hymns.', ['c2', 'a4', 'days']],
 ['c5', 'chant', 'y', 'Matins chant', 'Psalm 94 in all its tones; 94 in 100 responsories in notes.', ['c4']],
 ['k1', 'check', 'g', 'Two readings of every book', 'The main reader and the Mac’s own; compared word by word.', []],
 ['k3', 'check', 'y', 'Word cut-outs', 'Doubtful words checked as small pictures instead of whole pages.', ['k1']],
 ['k4', 'check', 'p', 'Readers help check', 'Volunteers choose the right reading; the site updates when enough agree.', ['k3', 'c5', 'proof']],
 ['k5', 'check', 'p', 'Accounts', 'Login; settings and favourites on every device.', ['k4']],
 ['r1', 'site', 'y', 'Other Sacraments + Rites', 'Confession, general absolution, Anointing, the blessing of the dying, the habit, the profession, the blessings and the emergency page are open, with a PDF and the chant; Benediction of the Blessed Sacrament, with the chants of the Order’s book of 1909 (24 December); Communion of the sick, the commendation of the dying and burial, with the notes of the burial from the Processionaries of 1913 and 1930 (24 December).', []],
 ['s1', 'site', 'g', 'Today page and search', 'Home page, search and the Daily Ordo. Since 28 December Today opens on the day’s painting, with the buttons close under it.', []],
 ['s2', 'site', 'g', 'Booklets', 'Choir, priest, people, readings and propers; printing from a phone.', ['m3']],
 ['s3', 'site', 'g', 'Laptop control centre', 'Progress, temperatures, pause, queue, lock-in; from anywhere with Tailscale.', []],
 ['s4', 'site', 'g', 'Project status', 'This page, its figures updated at every push.', []],
 ['s6', 'site', 'y', 'Rubrics of the Breviary', 'Latin of 1909 and 1924 (machine reading); English (AI, marked) for part.', ['a2', 'b24read']],
 ['s7', 'site', 'y', 'A meditation for each day', 'The Medulla of St Thomas (Mézard, 1906 and 1907), Latin and English, every day of the year; the Latin still to be read on the page for most days.', []],
 ['s8', 'site', 'y', 'The page of the Office', 'Redrawn on 28 December: the sky, the words, and one button for everything else. Built and compared with the page before it, word for word and note for note; still to be tried on an iPhone.', []],
 ['s9', 'site', 'y', 'The front page of the Library', 'An altarpiece of nine arches, one for each book, each with a picture, nearly all Dominican, that fits what the book holds; the pictures of Holy Week and the chants are being worked on; still to be tried on an iPhone; on Today, a button for the meditation of the day.', ['s7']],
 ['s5', 'site', 'g', 'Offline download', 'Two weeks or the whole site on a device.', []]];
var L = {g: 'Done', y: 'In progress', r: 'Not started', v: 'Built; to be verified', p: 'Planned for last'};
var byId = {}; N.forEach(function (x) { byId[x[0]] = x; });
var root = document.getElementById('tree');
function renderTree() {
  var P = {}; items().forEach(function (sec) { sec[3].forEach(function (it) { P[it.id] = it; }); });
  var html = '';
  Tr.forEach(function (t) {
    html += '<section class="tt-lane"><h3>' + t[1] + '</h3>';
    N.filter(function (x) { return x[1] == t[0]; }).forEach(function (x) {
      var it = P[x[0]], st = it ? stateOf(it) : x[2], p = it ? it.p : null;
      html += '<div class="tt-node st-' + st + '" data-id="' + x[0] + '" tabindex="0"><div class="tt-top"><span class="st-dot"></span><b>' + x[3] + '</b></div>' +
        (p == null ? '' : '<span class="tt-pct">' + p + '%</span>') + '<span class="tt-note">' + x[4] + '</span>' +
        (p == null ? '' : '<div class="tt-bar"><i style="width:' + Math.max(0, Math.min(100, p)) + '%"></i></div>') +
        (x[5].length ? '<span class="tt-needs">needs: ' + x[5].map(function (y) { return '<i data-go="' + y + '">' + byId[y][3] + '</i>'; }).join('') + '</span>' : '') +
        '<span class="tt-state">' + L[st] + '</span></div>';
    });
    html += '</section>';
  });
  root.innerHTML = html;
  var cnt = {g: 0, y: 0, r: 0, v: 0, p: 0};
  root.querySelectorAll('.tt-node').forEach(function (e) { var m = e.className.match(/st-(\w)/); if (m) cnt[m[1]]++; });
  document.getElementById('ttsum').innerHTML = N.length + ' features: <span class="st-g"><span class="st-dot"></span>' + cnt.g + ' done</span> <span class="st-y"><span class="st-dot"></span>' + cnt.y + ' in progress</span> <span class="st-v"><span class="st-dot"></span>' + cnt.v + ' to verify</span> <span class="st-r"><span class="st-dot"></span>' + cnt.r + ' not started</span> <span class="st-p"><span class="st-dot"></span>' + cnt.p + ' last</span>';
}
function chain(id, dir, acc) { acc = acc || {}; N.forEach(function (x) { var hit = dir == 'up' ? (byId[id][5].indexOf(x[0]) >= 0) : (x[5].indexOf(id) >= 0); if (hit && !acc[x[0]]) { acc[x[0]] = 1; chain(x[0], dir, acc); } }); return acc; }
function pick(id) {
  var up = chain(id, 'up'), dn = chain(id, 'down');
  root.querySelectorAll('.tt-node').forEach(function (e) { var x = e.getAttribute('data-id'); e.classList.toggle('tt-sel', x == id); e.classList.toggle('tt-up', !!up[x]); e.classList.toggle('tt-dn', !!dn[x]); e.classList.toggle('tt-dim', x != id && !up[x] && !dn[x]); });
}
root.addEventListener('click', function (e) {
  var go = e.target.getAttribute('data-go'), nd = e.target.closest('.tt-node'), id = go || (nd && nd.getAttribute('data-id'));
  if (!id) return;
  if (nd && nd.classList.contains('tt-sel') && !go) { root.querySelectorAll('.tt-node').forEach(function (x) { x.classList.remove('tt-sel', 'tt-up', 'tt-dn', 'tt-dim'); }); return; }
  pick(id); var t = root.querySelector('[data-id="' + id + '"]'); if (go && t) t.scrollIntoView({behavior: 'smooth', block: 'center', inline: 'center'});
});
function view(v) {
  document.getElementById('v-simple').hidden = v != 'simple'; document.getElementById('v-tree').hidden = v != 'tree';
  document.querySelectorAll('.st-tab').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-v') == v); });
  try { localStorage.setItem('statusView', v); } catch (e) {}
}
document.querySelectorAll('.st-tab').forEach(function (b) { b.onclick = function () { view(b.getAttribute('data-v')); }; });
var v = 'simple'; try { v = localStorage.getItem('statusView') || 'simple'; } catch (e) {}
view(v);
function go(data) { M = data || {}; K = M.manual || {}; try { renderSimple(); } catch (e) { console.error(e); } try { renderTree(); } catch (e) { console.error(e); } }
fetch('data/status.json', {cache: 'no-store'}).then(function (r) { return r.json(); }).then(go).catch(function () { go({}); });
})();
