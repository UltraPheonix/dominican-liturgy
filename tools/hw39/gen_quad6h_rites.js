#!/usr/bin/env node
/* Maundy Thursday 1939 (task W-B3, tools/handoff/W-B3.md, items 02-12 and 19): the priest's and ministers' sung texts of
   the absolution before Mass, the Mass, the procession to the altar of repose and the Mandatum, set to the Dominican
   tones of the Processionarium O.P. (1913) through js/mtones.js (OPMassTones). The Sermo Domini is gen_quad6h.js.

   Words: the Missal's (Quad6h.src, Missale O.P. 1939 pp. 54, 160-166) or, for the Mandatum prayers, Quad6h_mand.src.
   Inflexion marks (‡ = flexa, ":" = metrum / mediation, full stops): the Officium Triduo ante Pascha O.P. (1927), which
   prints every one of these texts pointed for singing; each page read by eye at 300 dpi on 2 Dec 2026 (pdf = printed/2
   + 3): pp. 64-65 (absolution), 66-68 (Collect, Epistle, Gospel), 71 (Postcommunion), 74 (procession), 112 and 121
   (Mandatum), 130 (Adjutórium). Where the book's marks equal the Missal's, the Missal's text is sung as it stands.

   node tools/hw39/gen_quad6h_rites.js            dry run: checks the words, prints each G: line and its place
   node tools/hw39/gen_quad6h_rites.js --write    writes gabc/op-hw-quad6h-NN.gabc (and -pc-dv)
   node tools/hw39/gen_quad6h_rites.js --insert   inserts the G: lines (re-reads each .src first; skips any present)
   SHOW=1 prints the gabc. */
'use strict';
const fs = require('fs'), path = require('path');
const SITE = path.resolve(__dirname, '..', '..'), HW = __dirname;
globalThis.window = globalThis; globalThis.self = globalThis;
require(path.join(SITE, 'js/psalm.js')); require(path.join(SITE, 'js/mtones.js')); require('./tonepunct.js');   // keep the Missal's ' :' under the notes (Holy Week QC)
const T = globalThis.OPMassTones, P = globalThis.OPPsalm;
const args = process.argv.slice(2), WRITE = args.includes('--write'), INSERT = args.includes('--insert');
const toI = g => g.replace(/j/g, 'i').replace(/J/g, 'I');
const nrm = w => w.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/j/g, 'i').replace(/æ/g, 'ae').replace(/œ/g, 'oe');
const wl = t => (t.match(/[A-Za-zÀ-ÿæœǽÆŒǼ]+/g) || []).map(nrm);

const PROC = 'Processionarium O.P. (1913)';
const SHORT = {II: 'in the Mass tone of the Orations (Processionarium O.P. 1913, pp. 404-406)', III: 'in the tone of the Orations at the Hours (Processionarium O.P. 1913, pp. 407-408)',
  V: 'in the Epistle tone (Processionarium O.P. 1913, pp. 414-420)', VI: 'in the Gospel tone (Processionarium O.P. 1913, pp. 424-430)',
  VR: 'in the tone of the Versicles (Processionarium O.P. 1913, pp. 395-396)'};
const TONE = {
  II: 'the Dominican tone of the Orations at Vespers, Lauds and Mass (' + PROC + ', pp. 404-406)',
  III: 'the Dominican tone of the Orations at the Hours and of "aliae Orationes quae non sunt de corpore Officii et Missae" (' + PROC + ', pp. 407-408)',
  V: 'the Dominican Epistle tone (' + PROC + ', pp. 414-420)',
  VI: 'the Dominican Gospel tone (' + PROC + ', pp. 424-430)',
  VR: 'the Dominican tone of the Versicles, Regulae Art. II § IV 3° (' + PROC + ', pp. 395-396: "Subscripto modo dicantur Versiculi ad Memorias et ante Laudes, et in Processionibus, et quotiescumque dicitur V. a Sacerdote"): tenor h, the syllables after the last accent fall to f (both after a proparoxytone), as the printed example Dignáre me laudáre te, Virgo sacráta. R. Da mihi virtútem contra hostes tuos'
};

// the versicle tone (as tools/proc/gen_tones.js vr(), the rule of the live processions)
function vflex(t) {
  const s = P.analyse(t); let A = -1; s.forEach((x, i) => { if (x.acc) A = i; });
  if (A < 0) A = Math.max(0, s.length - 2);
  return s.map((x, i) => x.t + '(' + (i > A ? 'f' : 'h') + ')' + (x.last ? ' ' : '')).join('').trim();
}
const VR = (v, r) => '(f3) <sp>V/</sp>. ' + vflex(v) + ' (::) <sp>R/</sp>. ' + vflex(r) + ' (::)';

function srcLine(file, start) {
  const L = fs.readFileSync(path.join(HW, file), 'utf8').split('\n'), hits = L.filter(l => l.startsWith(start));
  if (hits.length < 1 || new Set(hits).size !== 1) throw new Error(file + ': ' + hits.length + ' lines start ' + start);
  return hits[0].slice(3).replace(/^\^/, '').replace(/\s*\{℟\.\}\s*Amen\.\s*$/, '').replace(/\s*\{[^}]*\}\s*/g, ' ').trim();
}
const CAPS = {EXAUDI: 'Exáudi', DOMINUS: 'Dóminus', DEUS: 'Deus', FRATRES: 'Fratres', ANTE: 'Ante', REFECTI: 'Refécti'};
const caps = t => t.replace(/^([A-ZÆ]{2,})/, w => { if (!CAPS[w]) throw new Error('caps ' + w); return CAPS[w]; });
const sp = t => t.replace(/\s+([:;?!])/g, '$1');          // the Missal's " : " spacing
// the book's pointing must carry the Missal's (or the .src's) words, letter for letter but for accents, case, j/i
function sameWords(a, b, n) {
  const x = wl(a), y = wl(b), k = x.findIndex((w, i) => w !== y[i]);
  if (x.length !== y.length || k >= 0) throw new Error(n + ': words differ at ' + k + ': ' + x.slice(k, k + 4).join(' ') + ' | ' + y.slice(k, k + 4).join(' '));
}
// restore a final full stop in the lyric where the book's flexa sign ‡ ends the text (turned into ';' for the engine)
const endStop = g => g.replace(/;\((\w+)\) \(::\)/, '.($1) (::)');

const MISSAL = 'Quad6h.src', MAND = 'Quad6h_mand.src';
const ITEMS = [
  {n: '01', file: MISSAL, at: {before: 'T: Et ne nos indúcas in tentatiónem.'}, tone: 'VR', kind: 'preces',
   pairs: [['Et ne nos indúcas in tentatiónem.', 'Sed líbera nos a malo.'], ['Salvos fac servos tuos.', 'Deus meus, sperántes in te.'],
     ['Mitte eis, Dómine, auxílium de sancto.', 'Et de Sion tuére eos.'], ['Esto eis, Dómine, turris fortitúdinis.', 'A fácie inimíci.'],
     ['Dómine, exáudi oratiónem meam.', 'Et clamor meus ad te véniat.']],
   name: 'Ad absolutionem: Preces ℣. Et ne nos indúcas ... ℟. Et clamor meus ad te véniat',
   page: 'Missale p. 54, Officium Triduo p. 64',
   rub: 'Missal p. 54 / Triduum p. 64: "Quo finito, surgat Prior ... dicat: ℣. Et ne nos indúcas in tentatiónem. ℟. Sed líbera nos a malo. ... ℣. Dómine, exáudi oratiónem meam. ℟. Et clamor meus ad te véniat." (the Triduum prints the ℟℟, the Missal the ℣℣ only; no inflexion signs). Sung by Joseph\'s ruling (2 Dec 2026) in the tone of the Versicles 3° ("quotiescumque dicitur V. a Sacerdote", Proc. pp. 395-396), as the ℣. Panem de cælo of Triduum p. 74: tenor h, the syllables after the last accent fall to f (in te: the monosyllable te alone falls, as eis in Panem de cælo).'},
  {n: '02', file: MISSAL, find: 'T: ^EXAUDI Dómine preces', at: {before: 'T: Dóminus vobíscum. Orémus.'}, tone: 'III', kind: 'oration',
   o: {tone: 'hours', dv: true, oremus: true, pointing: 'book'}, name: 'Ad absolutionem: Dóminus vobíscum. Orémus. Exáudi, Dómine, preces nostras',
   page: 'Missale p. 54, Officium Triduo pp. 64-65',
   rub: 'Missal p. 54 / Triduum p. 64: "Quæ sequuntur, dicat eo modo, quo dicuntur Orationes ad Horas" (tone III, Proc. p. 407). The Triduum p. 64 prints the Dóminus vobíscum with its notes (h h h h h f, ℟. g g g g g g h, as the engine) and the prayer pointed "peccátis ‡ ut quos ... absólvat: Per Christum Dóminum nostrum ‡ ℟. Amen." (the Missal: "Per Christum."; written out as the Triduum prints it).',
   pt: null},
  {n: '03', file: MISSAL, find: 'T: ^DOMINUS Jesus Christus, qui beáto', at: {before: 'T: ^DOMINUS Jesus Christus, qui beáto'}, tone: 'III', kind: 'absolution',
   name: 'Absolutio: Dóminus Jesus Christus, qui beáto Petro', page: 'Missale p. 54, Officium Triduo p. 65',
   rub: 'Missal p. 54: "faciat absolutionem absque Dóminus vobíscum, et absque Orémus", still under "Quæ sequuntur, dicat eo modo, quo dicuntur Orationes ad Horas" (tone III, Proc. p. 407). Triduum p. 65 points it "delictórum ‡ et quantum ... vestris: habeatísque vitam ætérnam, et vivátis in sǽcula sæculórum ‡ ℟. Amen.": the last member takes the flexa (sæculó(h)rum(f)), as the book marks it and as the conclusions of Proc. p. 408.',
   pt: 'Dóminus Jesus Christus, qui beáto Petro Apóstolo suo potestátem dedit ligándi atque solvéndi, ipse vos absólvat ab omni vínculo delictórum ‡ et quantum meæ fragilitáti permíttitur, sitis absolúti ante tribúnal ejúsdem Dómini nostri Jesu Christi ab ómnibus peccátis et negligéntiis vestris: habeatísque vitam ætérnam, et vivátis in sǽcula sæculórum ‡'},
  {n: '04', file: MISSAL, find: 'T: ^DEUS, a quo et Judas', at: {before: 'T: ^DEUS, a quo et Judas'}, tone: 'II', kind: 'oration',
   o: {tone: 'mass', dv: true, oremus: true, pointing: 'book'}, name: 'Missa: Dóminus vobíscum. Orémus. Oratio Deus, a quo et Judas',
   page: 'Missale p. 161, Officium Triduo p. 66',
   rub: 'Rubr. gen. XI.1 (Missal p. 52: before the first prayer Dóminus vobíscum); Proc. p. 404, II "Modus cantandi Orationes ad Vesperas, Laudes et Missam". "Hæc sola Oratio dicatur." The Triduum p. 66 prints the Missal\'s marks (sumpsit; ... efféctum: ... meritórum; ... largiátur: Qui tecum vivit et regnat.).',
   pt: null},
  {n: '05', file: MISSAL, find: 'T: ^FRATRES : Conveniéntibus', at: {before: 'T: {L}éctio Epístolæ beáti Pauli Apóstoli ad Corínthios.'}, tone: 'V', kind: 'epistle',
   title: 'Léctio Epístolæ beáti Pauli Apóstoli ad Corínthios.', name: 'Epistola 1 Cor. 11, with its title', page: 'Missale p. 161, Officium Triduo pp. 66-67',
   rub: 'Proc. p. 414, V "Modus legendi Epistolam"; the Triduum pp. 66-67 prints the text with the Missal\'s punctuation; both spell cena (Missal p. 161).', pt: null},
  {n: '06', file: MISSAL, find: 'T: ^ANTE diem festum Paschæ', at: {before: 'T: {✠ S}equéntia sancti Evangélii secúndum Joánnem. {c. 13}'}, tone: 'VI', kind: 'gospel',
   name: 'Evangelium Joann. 13, with Dóminus vobíscum and Sequéntia', page: 'Missale p. 162, Officium Triduo p. 68',
   rub: 'Proc. p. 424, VI. The words are the Missal\'s, the punctuation that places the cadences the Triduum\'s (p. 68): "exívit et ad Deum vadit, surgit" and "vestiménta sua. Et cum" (the Missal: "exívit, et ad Deum vadit : surgit", "sua : Et cum").',
   pt: 'Ante diem festum Paschæ, sciens Jesus quia venit hora ejus ut tránseat ex hoc mundo ad Patrem: cum dilexísset suos, qui erant in mundo, in finem diléxit eos. Et cena facta, cum diábolus jam misísset in cor ut tráderet eum Judas Simónis Iscariótæ: sciens quia ómnia dedit ei Pater in manus, et quia a Deo exívit et ad Deum vadit, surgit a cena, et ponit vestiménta sua. Et cum accepísset línteum, præcínxit se. Deínde mittit aquam in pelvim, et cœpit laváre pedes discipulórum, et extérgere línteo, quo erat præcínctus. Venit ergo ad Simónem Petrum. Et dicit ei Petrus: Dómine, tu mihi lavas pedes? Respóndit Jesus, et dixit ei: Quod ego fácio, tu nescis modo, scies autem póstea. Dicit ei Petrus: Non lavábis mihi pedes in ætérnum. Respóndit ei Jesus: Si non lávero te, non habébis partem mecum. Dicit ei Simon Petrus: Dómine, non tantum pedes meos, sed et manus, et caput. Dicit ei Jesus: Qui lotus est, non índiget nisi ut pedes lavet, sed est mundus totus. Et vos mundi estis, sed non omnes. Sciébat enim quisnam esset qui tráderet eum: proptérea dixit, Non estis mundi omnes. Postquam ergo lavit pedes eórum, et accépit vestiménta sua: cum recubuísset íterum, dixit eis: Scitis quid fécerim vobis? Vos vocátis me Magíster, et Dómine: et bene dícitis: sum étenim. Si ergo ego lavi pedes vestros, Dóminus, et Magíster: et vos debétis alter alteríus laváre pedes. Exémplum enim dedi vobis, ut quemádmodum ego feci vobis, ita et vos faciátis.'},
  {n: 'pc-dv', file: MISSAL, at: {afterLabel: 'L: Postcommunio'}, tone: 'II', kind: 'dv', name: 'Dóminus vobíscum. Orémus. before the Postcommunion (hidden by js/app.js when the Order of Mass is shown)',
   page: 'Missale p. 164, Officium Triduo p. 71',
   rub: 'Missal p. 164 / Triduum p. 71: "verso vultu ad populum dicat Dóminus vobíscum. Deinde reversus ad librum, dicat more solito: Orémus." Joseph\'s ruling (27 Nov 2026): each Holy Week Postcommunion carries its own sung Dóminus vobíscum and Orémus. Proc. pp. 404-405, tone II.'},
  {n: '07', file: MISSAL, find: 'T: ^REFECTI vitálibus', at: {before: 'T: ^REFECTI vitálibus'}, tone: 'II', kind: 'oration',
   o: {tone: 'mass', dv: false, oremus: false, pointing: 'book'}, name: 'Missa: Postcommunio Refécti vitálibus aliméntis (its Dóminus vobíscum and Orémus: op-hw-quad6h-pc-dv)',
   page: 'Missale p. 164, Officium Triduo p. 71', rub: 'Proc. p. 404, II. The Triduum p. 71 prints the Missal\'s marks (noster: ... exséquimur; ... consequámur: Per Dóminum.).', pt: null},
  {n: '08', file: MISSAL, find: 'T: {℣.} Panem de cælo', at: {before: 'T: {℣.} Panem de cælo'}, tone: 'VR', kind: 'versicle',
   v: 'Panem de cælo præstitísti eis.', r: 'Omne delectaméntum in se habéntem.', name: '℣. Panem de cælo ℟. Omne delectaméntum (ad repositorium)',
   page: 'Missale p. 165, Officium Triduo p. 74',
   rub: 'Triduum p. 74: "Quo facto, Acolythi dicant: ℣. Panem de cælo præstitísti eis ‡ ℟. Omne delectaméntum in se habéntem ‡" (the book\'s flexa sign at the end of each); Proc. pp. 395-396, 3° ("in Processionibus").'},
  {n: '09', file: MISSAL, find: 'T: ^DEUS, qui nobis sub Sacraménto', at: {before: 'T: Orémus.', afterLine: 'T: {℣.} Panem de cælo'}, tone: 'III', kind: 'oration',
   o: {tone: 'hours', dv: false, oremus: true, pointing: 'book'}, name: 'Ad repositorium: Orémus. Deus, qui nobis sub Sacraménto mirábili',
   page: 'Missale p. 165, Officium Triduo p. 74',
   rub: 'Triduum p. 74: "Et Prior subjungat: Orémus ‡ ... venerári ‡ ut redemptiónis ... sentiámus: Qui vivis et regnas per ómnia sǽcula sæculórum ‡ ℟. Amen." Not a prayer of the Mass: tone III, Proc. p. 407 ("aliae Orationes quae non sunt de corpore Officii et Missae"), conclusion sæculó(h)rum(f) as p. 408 and as the book\'s flexa sign. The Missal\'s marks are the book\'s.', pt: null},
  {n: '10', file: MISSAL, find: 'T: ^REFECTI vitálibus', at: {afterLine: 'R: Deinde reversus ad librum dicat more solito : *Orémus. Refécti'}, tone: 'II', kind: 'oration',
   o: {tone: 'mass', dv: false, oremus: true, pointing: 'book'}, name: 'Si Vesperæ prius dicantur: Orémus. Refécti vitálibus aliméntis',
   page: 'Missale p. 165, Officium Triduo p. 75',
   rub: 'Missal p. 165: "Deinde reversus ad librum dicat more solito: Orémus. Refécti vitálibus aliméntis, ut supra." Its Dóminus vobíscum is the printed T line above (gabc 7339, Graduale O.P. 1950 p. 146*). Proc. p. 404, II.', pt: null},
  {n: '11', file: MAND, find: 'T: ^Actiónes nostras', at: {before: 'T: ^Actiónes nostras'}, tone: 'III', kind: 'oration',
   o: {tone: 'hours', dv: false, oremus: false, pointing: 'book'}, name: 'Ad Mandatum: Actiónes nostras',
   page: 'Officium Triduo p. 112',
   rub: 'Triduum p. 112: "Prior ... verso vultu ad Crucifixum, dicat humili voce hanc Orationem" (no Orémus). Joseph\'s ruling: "sine nota" / "humili voce" keeps the chant in its proper tone, the rubric above it. Tone III (Proc. p. 407), the book\'s pointing: "proséquere: ut cuncta ... incípiat ‡ et per te cœpta finiátur: Per Christum Dóminum nostrum ‡ ℟. Amen." (the .src: "incípiat, et ... finiátur. Per").',
   pt: 'Actiónes nostras, quǽsumus, Dómine, aspirándo prǽveni, et adjuvándo proséquere: ut cuncta nostra operátio a te semper incípiat ‡ et per te cœpta finiátur: Per Christum Dóminum nostrum.'},
  {n: '12', file: MAND, find: 'T: ^Adésto, Dómine', at: {before: 'T: ^Adésto, Dómine'}, tone: 'III', kind: 'oration',
   o: {tone: 'hours', dv: false, oremus: false, pointing: 'book'}, name: 'Ad Mandatum: Adésto, Dómine, nostræ offício servitútis',
   page: 'Officium Triduo p. 121',
   rub: 'Triduum p. 121: "Prælatus in loco suo stans, dicat humili voce Orationem sequentem, sine Orémus" (the rubric stays above it, Joseph\'s ruling). Tone III (Proc. p. 407), the book\'s pointing: "servitútis: et quia ... mandásti ‡ sed præsta ... lavéntur peccáta: Qui vivis et regnas per ómnia sǽcula sæculórum ‡ ℟. Amen." (the .src: "mandásti: sed", "laventur").',
   pt: 'Adésto, Dómine, nostræ offício servitútis: et quia tu pedes laváre dignátus es tuis Discípulis, ne despícias ópera mánuum tuárum, quæ nobis retinénda mandásti ‡ sed præsta, ut, sicut hæc exterióra abluúntur inquinaménta, sic a te ómnium nostrum interióra lavéntur peccáta: Qui vivis et regnas per ómnia sǽcula sæculórum.'},
  {n: '19', file: MAND, at: {afterLine: 'R: Finíto sermóne sine *Tu autem,*'}, tone: 'VR', kind: 'versicle',
   v: 'Adjutórium nostrum in nómine Dómini.', r: 'Qui fecit cælum et terram.', name: '℣. Adjutórium nostrum ℟. Qui fecit (post Sermonem Domini)',
   page: 'Officium Triduo p. 130',
   rub: 'Triduum p. 130: "Prælato signum faciente, surgant omnes, et ipso dicente ℣. Adjutórium nostrum, etc., et Conventu ℟. Qui fecit, etc." (written out as in the Breviary). Said by the Prelate: Proc. pp. 395-396, 3° ("quotiescumque dicitur V. a Sacerdote"); Dómini is a proparoxytone, both syllables after the accent fall.'},
  {n: 'respice-l', multi: [['Quad6h_ten.src', [0]]], find: 'T: ^Réspice, quǽsumus, Dómine, super hanc', file: 'Quad6h_ten.src', tone: 'II', kind: 'respiceL',
   name: 'Oratio Réspice, quǽsumus, Dómine (ad Laudes)', page: 'Officium Triduo p. 44',
   rub: 'Triduum p. 44: "Deinde, absque Dóminus vobíscum, et absque Orémus, dicatur: Oratio Réspice ... famíliam tuam ‡ pro qua ... mánibus tradi nocéntium: et crucis subíre torméntum." (a full stop, no flexa sign at the end); "Non dicatur Qui tecum, neque Amen". Tone II, "Orationes ad Vesperas, Laudes et Missam" (Proc. pp. 404-406), by Joseph\'s ruling of 2 Dec 2026 ("tone II with its full ending"): the flexio at the book\'s sign, the elevatio at its colon, and at the end the elevatio ("in fine semper elevatio fiat", p. 405 2°).',
   pt: 'Réspice, quǽsumus, Dómine, super hanc famíliam tuam ‡ pro qua Dóminus noster Jesus Christus non dubitávit mánibus tradi nocéntium: et crucis subíre torméntum.'},
  {n: 'respice', multi: [['Quad6h_ten.src', [1, 2, 3, 4]], ['Quad6h_compl.src', [0]]], find: 'T: ^Réspice, quǽsumus, Dómine, super hanc', file: 'Quad6h_ten.src', tone: 'III', kind: 'respice',
   name: 'Oratio Réspice, quǽsumus, Dómine (ad Primam, Tertiam, Sextam, Nonam et Completorium)', page: 'Officium Triduo pp. 46, 51, 54, 56, 134',
   rub: 'Triduum p. 44: "Usque ad Completorium Sabbati exclusive, non dicatur ... nec Dóminus vobíscum, nec Orémus, nec Qui tecum vivit ... post Horas"; p. 46 (Prime): "dicatur Oratio"; Compline p. 134: "Non additur Qui tecum, neque Amen". Tone III, the Orations at the Hours (Proc. p. 407). Each Hour prints it pointed alike (pp. 46, 51, 54, 56, 134, read by eye): "famíliam tuam ‡ pro qua ... mánibus tradi nocéntium: et crucis subíre torméntum ‡" (the last member takes the flexa, Proc. p. 408), no Amen. Not for Lauds (p. 44 ends with a full stop and no flexa sign: question for Joseph).',
   pt: 'Réspice, quǽsumus, Dómine, super hanc famíliam tuam ‡ pro qua Dóminus noster Jesus Christus non dubitávit mánibus tradi nocéntium: et crucis subíre torméntum ‡'},
];

function sing(it) {
  if (it.kind === 'dv') return T.orationProc('', it.o || {tone: 'mass', dv: true, oremus: true});
  if (it.kind === 'versicle') return VR(it.v, it.r);
  if (it.kind === 'preces') return '(f3) ' + it.pairs.map(([v, r]) => '<sp>V/</sp>. ' + vflex(v) + ' (::) <sp>R/</sp>. ' + vflex(r) + ' (::)').join(' ');
  let text = caps(srcLine(it.file, it.find));
  if (it.pt) {
    const cut = t => t.replace(/\s*:?\s*\b(Per Christum|Qui vivis)\b.*$/, '');
    sameWords(cut(text), cut(it.pt), it.n); text = it.pt;
  }
  text = sp(text);
  if (it.kind === 'oration') return T.orationProc(text.replace(/\s*‡/g, ';'), it.o);
  if (it.kind === 'absolution') {
    // the body by the book's marks; the last member ends with the book's ‡: the flexa (Proc. p. 408), then ℟. Amen
    const g = T.orationProc(text.replace(/\s*‡/g, ';'), {tone: 'hours', dv: false, oremus: false, pointing: 'book', final: 'flex'});
    if (!/sæ\(h\)cu\(h\)ló\(h\)rum;\(f\) \(::\)$/.test(g)) throw new Error('absolution ending: ' + g.slice(-60));
    return endStop(g) + ' <sp>R/</sp>. A(g)men.(h) (::)';
  }
  if (it.kind === 'respice') {
    const g = T.orationProc(text.replace(/\s*‡/g, ';'), {tone: 'hours', dv: false, oremus: false, pointing: 'book', final: 'flex'});
    if (!/tor\(h\)mén\(h\)tum;\(f\) \(::\)$/.test(g)) throw new Error('respice ending ' + g.slice(-50));
    return endStop(g);
  }
  if (it.kind === 'respiceL') {
    const g = T.orationProc(text.replace(/\s*‡/g, ';'), {tone: 'mass', dv: false, oremus: false, pointing: 'book'});
    if (!/su\(h\)bí\(h\)re\(g\) tor\(g\)mén\(h\)tum\.\(h\) \(::\)$/.test(g)) throw new Error('Lauds respice ending ' + g.slice(-60));
    return g;
  }
  if (it.kind === 'epistle') return T.epistleProc(text, {title: it.title});
  if (it.kind === 'gospel') return T.gospelProc(text, {book: 'Joannes', dv: true});
  throw new Error('kind ' + it.kind);
}
function header(it) {
  const off = {oration: 'Oratio', absolution: 'Absolutio', epistle: 'Epistola', gospel: 'Evangelium', dv: 'Oratio', versicle: 'Versiculus', preces: 'Preces', respice: 'Oratio', respiceL: 'Oratio'}[it.kind];
  const t = TONE[it.kind === 'dv' ? 'II' : it.tone];
  return ['name:' + it.name.replace(/;/g, ',') + ';', 'office-part:' + off + ';',
    (/^respice/.test(it.kind) ? 'occasion:Feria V in Cena Domini, ad Horas (' : 'occasion:Feria V in Cena Domini (') + it.page.replace(/;/g, ',') + ');',
    'book:set to ' + t.replace(/;/g, ',') + ', text ' + (it.file === MAND || /^respice/.test(it.kind) ? 'and pointing of the Officium Triduo ante Pascha O.P. (1927)' : 'of the Missale O.P. (1939) with the inflexion marks of the Officium Triduo ante Pascha O.P. (1927)') + ', ' + it.page.replace(/;/g, ',') + ';',
    'commentary:' + it.rub.replace(/;/g, ',') + ';',
    'transcriber:generated by tools/hw39/gen_quad6h_rites.js with OPMassTones (js/mtones.js), Holy Week task W-B3, 2026-12-02;', '%%'].join('\n');
}
function place(it, gline) {
  if (it.multi) return it.multi.map(([f, nths]) => {
    const file = path.join(HW, f), L = fs.readFileSync(file, 'utf8').split('\n');
    const hits = L.map((l, j) => l.startsWith(it.find) ? j : -1).filter(j => j >= 0), notes = [];
    for (const k of nths.slice().reverse()) {
      const i = hits[k]; if (i == null) throw new Error(f + ': occurrence ' + k);
      if (L[i - 1] === gline) { notes.push('present'); continue; }
      if (INSERT) { L.splice(i, 0, gline); notes.push('inserted at ' + f + ':' + (i + 1)); } else notes.push(f + ':' + (i + 1));
    }
    if (INSERT) fs.writeFileSync(file, L.join('\n'));
    return notes.reverse().join(', ');
  }).join('; ');
  const file = path.join(HW, it.file), L = fs.readFileSync(file, 'utf8').split('\n'), id = gline.split('|')[0].trim();
  if (L.some(l => l.split('|')[0].trim() === id)) return 'present';
  let i;
  if (it.at.afterLabel) { i = L.indexOf(it.at.afterLabel) + 1; if (i === 0) throw new Error('label'); if (L[i].startsWith(' = ')) i++; }
  else if (it.at.before && it.at.afterLine) { const k = L.findIndex(l => l.startsWith(it.at.afterLine)); i = L.findIndex((l, j) => j > k && l === it.at.before); }
  else if (it.at.before) { const h = L.map((l, j) => l.startsWith(it.at.before) ? j : -1).filter(j => j >= 0); if (h.length !== 1) throw new Error(it.n + ': anchor hits ' + h.length); i = h[0]; }
  else { i = L.findIndex(l => l.startsWith(it.at.afterLine)) + 1; if (L[i] && L[i].startsWith(' = ')) i++; }
  if (i == null || i < 1) throw new Error(it.n + ': anchor not found');
  if (INSERT) { L.splice(i, 0, gline); fs.writeFileSync(file, L.join('\n')); return 'inserted at ' + it.file + ':' + (i + 1); }
  return it.file + ': goes at line ' + (i + 1) + ' (before "' + (L[i] || '').slice(0, 50) + '")';
}
// existing gabc placed by rubric (no new file)
const EXISTING = [
  {id: '7339', file: MISSAL, before: 'T: Dóminus vobíscum.', label: 'Dóminus vobíscum (Graduale O.P. 1950, p. 146*)',
   why: 'Missal p. 165 (Vespers said before the end of Mass): "Prior conversus ad Conventum, seu populum, dicat: Dóminus vobíscum. Deinde reversus ad librum dicat more solito: Orémus. Refécti ... ut supra" (op-hw-quad6h-10 follows the rubric)'},
];
for (const e of EXISTING) {
  const file = path.join(HW, e.file), L = fs.readFileSync(file, 'utf8').split('\n'), gline = 'G: ' + e.id + '|' + e.label;
  const h = L.map((l, j) => l === e.before ? j : -1).filter(j => j >= 0);
  if (h.length !== 1) throw new Error('existing anchor hits ' + h.length);
  let note;
  if (L[h[0] - 1] === gline) note = 'present';
  else if (INSERT) { L.splice(h[0], 0, gline); fs.writeFileSync(file, L.join('\n')); note = 'inserted at ' + e.file + ':' + (h[0] + 1); }
  else note = e.file + ': goes at line ' + (h[0] + 1) + ' (before "' + e.before + '")';
  console.log(e.id + '  ' + note + '\n   ' + gline + '   [' + e.why + ']');
}
for (const it of ITEMS) {
  const id = 'op-hw-quad6h-' + it.n, g = toI(sing(it));
  if (WRITE) fs.writeFileSync(path.join(SITE, 'gabc', id + '.gabc'), header(it) + '\n' + g + '\n');
  if (process.env.SHOW) console.log(id + '\n' + g + '\n');
  const label = it.kind === 'dv' ? 'Dóminus vobíscum · Orémus (Processionarium O.P. 1913, pp. 404-405)' : it.name.replace(/ \(its Dóminus.*\)$/, '') + ' · ' + SHORT[it.tone];
  const gline = 'G: ' + id + '|' + label;
  console.log(id + (WRITE ? ' written' : '') + '  ' + place(it, gline) + '\n   ' + gline);
}
