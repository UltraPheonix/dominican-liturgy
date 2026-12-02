#!/usr/bin/env node
/* Maundy Thursday 1939, Prime "Ad Pretiosa" (Quad6h_ten.src): the versicles, prayers, blessing and short lesson of the
   chapter office, as the Officium Triduo ante Pascha O.P. (1927) prints them, pp. 47-48, pointed for singing (‡ = flexa,
   ":" = metrum; every mark read by eye on the 300-dpi scan, 2 Dec 2026). In scope by Joseph's ruling ("Maundy Thursday:
   the Prime prayers ... are in scope for chant"). Tones, all from the Processionarium O.P. (1913):
   - Versicles: Art. II § IV 3°, pp. 395-396 ("... quotiescumque dicitur V. a Sacerdote"): tenor h, the syllables after
     the last accent to f (the book marks that place with ‡ at the end of each ℣ and ℟).
   - Prayers: tone III, pp. 407-408 ("Orationes ad Horas"); Dóminus vobíscum as p. 407.
   - Jube, domne, benedícere: p. 408, IV 1°, read note by note at 400 dpi: Ju(g) be(g) Dom(h) ne(h) be(h) ne(f) dí(g)
     ce(c) re(c).
   - The blessing: p. 409, IV 2° ("Benedictio cantatur flectendo syllabas post accentum de fa in re, in medio et in
     fine ... Et similiter cantantur Benedictiones sive in Matutinis, sive in Completorio ... quotiescumque petuntur ante
     Lectionem"); example Nos cum Prole pí(h)a(f) benedícat Virgo Marí(h)a(f). ℟. A(g)men(h); the middle at the book's ‡.
   - The short lesson: the lesson tone, pp. 408-413, its title by the engine's termination (as the other lesson titles),
     and the end "Tu autem" of p. 413, IV 10°, read note by note at 400 dpi: Tu(h) au(h)tem(h) Dó(h)mi(f)ne(f) |
     mi(h)se(h)ré(h)re(f) nos(g)tri(c). ℟. De(g)o(g) grá(g)ti(g)as(h).
   Kýrie, eléison ... Pater noster (no signs printed) and Ps. 116 (‡ at both halves of each verse): no tone in any Dominican
   book; recited on one note with the ‡ as a flexa (Joseph, 2 Dec 2026), the tenor h and flexa of tone III (pp. 407-408).
   Not set: "Commemorátio Fratrum ..." (an announcement).
   node tools/hw39/gen_quad6h_prime.js [--write] [--insert]   SHOW=1 prints the gabc */
'use strict';
const fs = require('fs'), path = require('path');
const SITE = path.resolve(__dirname, '..', '..'), HW = __dirname, SRC = path.join(HW, 'Quad6h_ten.src');
globalThis.window = globalThis; globalThis.self = globalThis;
require(path.join(SITE, 'js/psalm.js')); require(path.join(SITE, 'js/mtones.js')); require('./tonepunct.js');   // keep the Missal's ' :' under the notes (Holy Week QC)
const T = globalThis.OPMassTones, P = globalThis.OPPsalm;
const args = process.argv.slice(2), WRITE = args.includes('--write'), INSERT = args.includes('--insert');
const toI = g => g.replace(/j/g, 'i').replace(/J/g, 'I');
const nrm = w => w.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/j/g, 'i').replace(/æ/g, 'ae').replace(/œ/g, 'oe');
const wl = t => (t.match(/[A-Za-zÀ-ÿæœǽÆŒǼ]+/g) || []).map(nrm);

// tenor h, the syllables after the last accent to f (Proc. pp. 395-396 3°; and the blessing, p. 409 2°, "de fa in re")
function vflex(t) {
  const s = P.analyse(t); let A = -1; s.forEach((x, i) => { if (x.acc) A = i; });
  if (A < 0) A = Math.max(0, s.length - 2);
  return s.map((x, i) => x.t + '(' + (i > A ? 'f' : 'h') + ')' + (x.last ? ' ' : '')).join('').trim();
}
const recto = t => P.analyse(t).map(x => x.t + '(h)' + (x.last ? ' ' : '')).join('').trim();
const V = (v, r) => '<sp>V/</sp>. ' + vflex(v) + ' (::) <sp>R/</sp>. ' + vflex(r) + ' (::)';
const AMEN = '<sp>R/</sp>. A(g)men.(h) (::)';
const endStop = g => g.replace(/;\((\w+)\) \(::\)$/, '.($1) (::)');
const body = g => g.replace(/^\(f3\) /, '');

const VT = 'Processionarium O.P. 1913, pp. 395-396';
const ITEMS = [
  {n: 'p1', at: 'T: {℣.} Pretiósa est in conspéctu Dómini.', label: '℣. Pretiósa ℟. Mors sanctórum · in the tone of the Versicles (' + VT + ')',
   page: 'p. 47', words: 'Pretiósa est in conspéctu Dómini. Mors sanctórum ejus.',
   g: () => '(f3) ' + V('Pretiósa est in conspéctu Dómini.', 'Mors sanctórum ejus.'),
   rub: 'Triduum p. 47: "dicatur Pretiósa, hoc modo: ℣. Pretiósa est in conspéctu Dómini ‡ ℟. Mors sanctórum ejus ‡". Versicle tone 3° (Proc. pp. 395-396).'},
  {n: 'p2', at: 'T: ^Sancta María et omnes Sancti', label: 'Sancta María et omnes Sancti · in the tone of the Orations at the Hours (Processionarium O.P. 1913, pp. 407-408)',
   page: 'p. 47', words: 'Sancta María et omnes Sancti intercédant pro nobis ad Dóminum ut mereámur adjuvári ab eo qui vivit et regnat per ómnia sǽcula sæculórum Amen',
   g: () => endStop(T.orationProc('Sancta María et omnes Sancti intercédant pro nobis ad Dóminum: ut mereámur adjuvári ab eo, qui vivit et regnat per ómnia sǽcula sæculórum;', {tone: 'hours', dv: false, oremus: false, pointing: 'book', final: 'flex'})) + ' ' + AMEN,
   rub: 'Triduum p. 47: "Oratio absque Orémus: Sancta María ... ad Dóminum: ut mereámur ... per ómnia sǽcula sæculórum ‡ ℟. Amen." Tone III (Proc. p. 407), metrum at the colon, the last member with the flexa (as the conclusions of p. 408).'},
  {n: 'p3', at: 'T: {℣.} Deus, in adjutórium meum inténde. {℟.} Dómine, ad adjuvándum me festína.', label: '℣. Deus, in adjutórium ℟. Dómine, ad adjuvándum (ter) · in the tone of the Versicles (' + VT + ')',
   page: 'p. 47', words: 'Deus in adjutórium meum inténde Dómine ad adjuvándum me festína',
   g: () => '(f3) ' + V('Deus, in adjutórium meum inténde.', 'Dómine, ad adjuvándum me festína.'),
   rub: 'Triduum p. 47: "℣. Deus, in adjutórium meum inténde ‡ ℟. Dómine, ad adjuvándum me festína ‡. Hic ℣. Deus, in adjutórium, cum ℟. Dómine, ad adjuvándum, ter dicatur." Versicle tone 3°; sung three times.'},
  {n: 'p4', at: 'T: Kýrie, eléison. Christe, eléison. Kýrie, eléison. Pater noster…', label: 'Kýrie, eléison … Pater noster (recited on the tenor) · ℣. Et ne nos ℟. Sed líbera · ℣. Réspice, Dómine, in servos tuos ℟. Et sit splendor · in the tone of the Versicles (' + VT + ')',
   page: 'p. 47', words: 'Kýrie eléison Christe eléison Kýrie eléison Pater noster Et ne nos indúcas in tentatiónem Sed líbera nos a malo Réspice Dómine in servos tuos et in ópera tua et dírige fílios eórum Et sit splendor Dómini Dei nostri super nos et ópera mánuum nostrárum dírige super nos et opus mánuum nostrárum dírige',
   g: () => '(f3) ' + recto('Kýrie, eléison.') + ' (;) ' + recto('Christe, eléison.') + ' (;) ' + recto('Kýrie, eléison.') + ' (:) ' + recto('Pater noster…') + ' (::) ' + V('Et ne nos indúcas in tentatiónem.', 'Sed líbera nos a malo.') + ' ' + V('Réspice, Dómine, in servos tuos, et in ópera tua, et dírige fílios eórum.', 'Et sit splendor Dómini Dei nostri super nos, et ópera mánuum nostrárum dírige super nos: et opus mánuum nostrárum dírige.'),
   rub: 'Triduum p. 47: "Kýrie, eléison ... Pater noster... Et ne nos indúcas in tentatiónem ‡ ℟. Sed líbera nos a malo ‡ ℣. Réspice, Dómine, in servos tuos ... fílios eórum ‡ ℟. Et sit splendor ... dírige super nos: et opus mánuum nostrárum dírige ‡". Versicle tone 3°; the ℟ is recited through its colon (the tone has no mediation). The Kýrie and the Pater noster (printed with no sign) are recited on one note, the tenor h of the prayer tone III used at Prime (Proc. pp. 407-408), by Joseph\'s ruling of 2 Dec 2026 ("recited on one note"); the rest of the Pater noster is said secreto.'},
  {n: 'p5', at: 'T: ^Dirígere et sanctificáre dignéris', label: 'Dirígere et sanctificáre · in the tone of the Orations at the Hours (Processionarium O.P. 1913, pp. 407-408)',
   page: 'p. 47', words: 'Dirígere et sanctificáre dignéris Dómine sancte Pater omnípotens ætérne Deus hódie corda et córpora nostra in lege tua et in opéribus mandatórum tuórum ut hic et in ætérnum te auxiliánte semper salvi esse mereámur Per Christum Dóminum nostrum Amen',
   g: () => T.orationProc('Dirígere et sanctificáre dignéris, Dómine sancte, Pater omnípotens, ætérne Deus, hódie corda et córpora nostra in lege tua, et in opéribus mandatórum tuórum; ut hic, et in ætérnum, te auxiliánte, semper salvi esse mereámur: Per Christum Dóminum nostrum.', {tone: 'hours', dv: false, oremus: false, pointing: 'book'}),
   rub: 'Triduum p. 47: "Oratio absque Orémus: Dirígere ... mandatórum tuórum ‡ ut hic ... mereámur: Per Christum Dóminum nostrum ‡ ℟. Amen." Tone III (Proc. pp. 407-408).'},
  {n: 'p6', at: 'T: Jube, domne, benedícere. {Benedictio}', label: 'Jube, domne, benedícere · Benedictio Divínum auxílium (Processionarium O.P. 1913, pp. 408-409)',
   page: 'pp. 47-48', words: 'Jube domne benedícere Divínum auxílium máneat semper nobíscum Amen',
   g: () => '(f3) Ju(g)be,(g) dom(h)ne,(h) be(h)ne(f)dí(g)ce(c)re.(c) (::) ' + vflex('Divínum auxílium') + ' (;) ' + vflex('máneat semper nobíscum.') + ' (::) ' + AMEN,
   rub: 'Triduum pp. 47-48: "Jube, domne, benedícere. Benedictio Divínum auxílium ‡ máneat semper nobíscum ‡ ℟. Amen." Proc. p. 408, IV 1° ("Quando petenda est Benedictio, Lector dicat: Jube Domne benedícere", notes as printed) and p. 409, IV 2° (the blessing: the syllables after the accent from fa to re, in the middle, at the book\'s ‡, and at the end; ℟. Amen as printed).'},
  {n: 'p7', at: 'T: ^Secúndum Joánnem. Cap. 13.', label: 'Secúndum Joánnem: Ante diem festum · Tu autem · in the tone of the Lessons (Processionarium O.P. 1913, pp. 408-413)',
   page: 'p. 48', words: 'Secúndum Joánnem Ante diem festum Paschæ sciens Jesus quia venit hora ejus ut tránseat ex hoc mundo ad Patrem cum dilexísset suos qui erant in mundo in finem diléxit eos Tu autem Dómine miserére nostri Deo grátias',
   g: () => {
     let g = T.lessonProc('Ante diem festum Paschæ, sciens Jesus quia venit hora ejus ut tránseat ex hoc mundo ad Patrem: cum dilexísset suos, qui erant in mundo, in finem diléxit eos. Et dixit.', {title: 'Secúndum Joánnem.', pointing: 'book'});
     const cut = g.lastIndexOf(' (:) ');
     if (!/^Et\(.\) di\(.\)xit\.\(.\) \(::\)$/.test(g.slice(cut + 5).trim())) throw new Error('dummy verse');
     return g.slice(0, cut) + ' (:) Tu(h) au(h)tem(h) Dó(h)mi(f)ne(f) (,) mi(h)se(h)ré(h)re(f) nos(g)tri.(c) (::) <sp>R/</sp>. De(g)o(g) grá(g)ti(g)as.(h) (::)';
   },
   rub: 'Triduum p. 48: "Evangelium. Secúndum Joánnem. Cap. 13. Ante diem festum Paschæ ... ad Patrem: cum dilexísset suos ... diléxit eos. Tu autem, Dómine ‡ miserére nostri. ℟. Deo grátias." The lesson tone (Proc. pp. 408-413): the title by the termination ("Cap. 13" is not read), mediation at the colon, the ordinary termination, then the end of p. 413, IV 10° ("Fines Lectionum"), as printed.'},
  {n: 'p8', at: 'T: Requiéscant in pace. {℟.} Amen.', label: 'Requiéscant in pace ℟. Amen · in the tone of the Versicles (' + VT + ')',
   page: 'p. 48', words: 'Requiéscant in pace Amen',
   g: () => '(f3) <sp>V/</sp>. ' + vflex('Requiéscant in pace.') + ' (::) <sp>R/</sp>. ' + vflex('Amen.') + ' (::)',
   rub: 'Triduum p. 48: "Requiéscant in pace ‡ ℟. Amen." Versicle tone 3° ("quotiescumque dicitur V. a Sacerdote", Proc. pp. 395-396); Amen: Á(h)men(f).'},
  {n: 'p8b', at: 'T: {Ps. 116} Laudáte Dóminum, omnes gentes', label: 'Ps. 116 Laudáte Dóminum (recited on the tenor, the flexa at the book\'s ‡) · in the tone of the Orations at the Hours (Processionarium O.P. 1913, pp. 407-408)',
   page: 'p. 48', words: 'Laudáte Dóminum omnes gentes laudáte eum omnes pópuli Quóniam confirmáta est super nos misericórdia ejus et véritas Dómini manet in ætérnum',
   g: () => '(f3) ' + vflex('Laudáte Dóminum omnes gentes') + ' (;) ' + vflex('laudáte eum omnes pópuli.') + ' (:) ' + vflex('Quóniam confirmáta est super nos misericórdia ejus') + ' (;) ' + vflex('et véritas Dómini manet in ætérnum.') + ' (::)',
   rub: 'Triduum p. 48: "Psalmus 116. Laudáte Dóminum omnes gentes ‡ * laudáte eum omnes pópuli ‡ Quóniam confirmáta est super nos misericórdia ejus ‡ * et véritas Dómini manet in ætérnum ‡". No Dominican book gives a tone for it; by Joseph\'s ruling of 2 Dec 2026 it is recited on one note with the ‡ as a flexa: the tenor h and the flexa of tone III (Proc. pp. 407-408: the syllables after the last accent to f), the tone of the prayers at Prime. The asterisk takes a half bar. "Omisso Glória Patri".'},
  {n: 'p9', at: 'T: {℣.} Osténde nobis, Dómine, misericórdiam tuam.', label: '℣. Osténde nobis ℟. Et salutáre · Dóminus vobíscum · Orémus · Actiónes nostras · in the tones of the Versicles and of the Orations at the Hours (Processionarium O.P. 1913, pp. 395-396, 407-408)',
   page: 'p. 48', words: 'Osténde nobis Dómine misericórdiam tuam Et salutáre tuum da nobis Dóminus vobíscum Et cum spíritu tuo Orémus Actiónes nostras quǽsumus Dómine aspirándo prǽveni et adjuvándo proséquere ut cuncta nostra operátio a te semper incípiat et per te cœpta finiátur Per Christum Dóminum nostrum Amen',
   g: () => '(f3) ' + V('Osténde nobis, Dómine, misericórdiam tuam.', 'Et salutáre tuum da nobis.') + ' ' + body(T.orationProc('Actiónes nostras, quǽsumus, Dómine, aspirándo prǽveni et adjuvándo proséquere: ut cuncta nostra operátio a te semper incípiat; et per te cœpta finiátur: Per Christum Dóminum nostrum.', {tone: 'hours', dv: true, oremus: true, pointing: 'book'})),
   rub: 'Triduum p. 48: "℣. Osténde nobis, Dómine, misericórdiam tuam ‡ ℟. Et salutáre tuum da nobis ‡ ℣. Dóminus vobíscum ‡ ℟. Et cum spíritu tuo. Orémus ‡ Actiónes nostras ... proséquere: ut cuncta ... incípiat ‡ et per te cœpta finiátur. Per Christum Dóminum nostrum. ℟. Amen." Versicles in tone 3°; Dóminus vobíscum, Orémus and the prayer in tone III (Proc. pp. 407-408). The full stop before "Per Christum" takes the metrum, as the same prayer is printed at the Mandatum (p. 112: "finiátur: Per Christum").'},
  {n: 'p10', at: 'T: {℣.} Adjutórium nostrum in nómine Dómini. {℟.} Qui fecit cælum et terram.', existing: 'op-hw-quad6h-19',
   label: '℣. Adjutórium nostrum ℟. Qui fecit · in the tone of the Versicles (' + VT + ')'},
];

const SRC_L = fs.readFileSync(SRC, 'utf8').split('\n');
const start = SRC_L.findIndex(l => l === 'H: AD PRETIOSAM'), stop = SRC_L.findIndex((l, i) => i > start && l.startsWith('H: '));
const at = it => { const h = SRC_L.map((l, i) => i > start && i < stop && l.startsWith(it.at) ? i : -1).filter(i => i >= 0); if (h.length !== 1) throw new Error(it.n + ': ' + h.length + ' anchors'); return h[0]; };
const sung = g => wl(g.replace(/<sp>[^<]*<\/sp>\.?/g, ' ').replace(/\([^)]*\)/g, '').replace(/\s+/g, ' '));
let S = fs.readFileSync(SRC, 'utf8').split('\n');
for (const it of ITEMS) {
  const i = at(it), id = it.existing || 'op-hw-quad6h-' + it.n, gline = 'G: ' + id + '|' + it.label;
  if (!it.existing) {
    const g = toI(it.g());
    const a = sung(g), b = wl(it.words).map(w => w.replace(/j/g, 'i'));
    const k = a.findIndex((w, j) => w !== b[j]);
    if (a.length !== b.length || k >= 0) throw new Error(it.n + ': sung words differ at ' + k + ': ' + a.slice(k, k + 3) + ' | ' + b.slice(k, k + 3));
    // the sung words must be the .src line's (Triduum words), but for the parts the .src carries in braces
    const head = ['name:' + it.label.split(' · ')[0].replace(/;/g, ',') + ' (ad Primam, ad Pretiosa);', 'office-part:' + (/Orémus|Dirígere|Sancta/.test(it.label) ? 'Oratio' : /Secúndum/.test(it.label) ? 'Lectio brevis' : /Ps\. 116/.test(it.label) ? 'Psalmus' : 'Versiculus') + ';',
      'occasion:Feria V in Cena Domini, ad Primam (Officium Triduo ante Pascha O.P. 1927, ' + it.page + ');',
      'book:set to the Dominican tones of the ' + it.label.split(' · ').pop().replace(/^in the tones? of the /, '').replace(/;/g, ',') + ', text and pointing of the Officium Triduo ante Pascha O.P. (1927), ' + it.page + ';',
      'commentary:' + it.rub.replace(/;/g, ',') + ';',
      'transcriber:generated by tools/hw39/gen_quad6h_prime.js with OPMassTones (js/mtones.js), 2026-12-02;', '%%'].join('\n');
    if (WRITE) fs.writeFileSync(path.join(SITE, 'gabc', id + '.gabc'), head + '\n' + g + '\n');
    if (process.env.SHOW) console.log(g);
  }
  let note = 'before line ' + (i + 1);
  if (INSERT) {
    const j = S.findIndex((l, x) => x > start && l === SRC_L[i]);
    if (S[j - 1] && S[j - 1].split('|')[0] === 'G: ' + id) note = 'present';
    else { S.splice(j, 0, gline); note = 'inserted'; }
  }
  console.log(id + (WRITE && !it.existing ? ' written' : '') + '  ' + note);
}
if (INSERT) fs.writeFileSync(SRC, S.join('\n'));
