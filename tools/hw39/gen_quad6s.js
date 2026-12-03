#!/usr/bin/env node
/* Holy Saturday 1939 (tools/hw39/Quad6s.src), task W-B5: the priest's and ministers' sung texts (blessing of the fire,
   the four lessons and five prayers, the Mass Collect, Epistle, Gospel, the Vespers Postcommunion) set to the
   Dominican tones of the Processionarium O.P. (1913) through js/mtones.js (OPMassTones.*Proc).
   The words are the Missal's (read from the .src); the inflexion marks (flex sign ‡ and colons, which place the
   flexa / metrum / mediation) are the Triduum O.P. (1927)'s, read on its scan (Joseph's ruling: where a Dominican book
   prints the text pointed for singing, follow its pointing, keep the Missal's words). The Triduum's pointing was
   OCR'd (tesseract lat) and merged onto the Missal words, then every page was read by eye at 300 dpi and the OCR's
   misses corrected (2 Dec 2026): pp. 257, 268-276, 282, 284, 288 (pdf = printed/2 + 3).

   node tools/hw39/gen_quad6s.js             dry run: checks the words, prints each G: line and where it goes
   node tools/hw39/gen_quad6s.js --write     writes gabc/op-hw-quad6s-NN.gabc
   node tools/hw39/gen_quad6s.js --insert    inserts the G: lines into Quad6s.src (re-reads it first; skips any present)
   SHOW=1 prints the gabc. */
'use strict';
const fs = require('fs'), path = require('path');
const SITE = path.resolve(__dirname, '..', '..'), HW = __dirname;
globalThis.window = globalThis; globalThis.self = globalThis;
require(path.join(SITE, 'js/psalm.js')); require(path.join(SITE, 'js/mtones.js')); require('./tonepunct.js');   // keep the Missal's ' :' under the notes (Holy Week QC)
const T = globalThis.OPMassTones;
const args = process.argv.slice(2), WRITE = args.includes('--write'), INSERT = args.includes('--insert');
const SRC = path.join(HW, 'Quad6s.src');

const SHORT = {II: 'in the Mass tone of the Orations (Processionarium O.P. 1913, pp. 404-406)', III: 'in the tone of the Orations at the Hours (Processionarium O.P. 1913, pp. 407-408)',
  IV: 'in the tone of the Lessons (Processionarium O.P. 1913, pp. 408-413)', V: 'in the Epistle tone (Processionarium O.P. 1913, pp. 414-420)', VI: 'in the Gospel tone (Processionarium O.P. 1913, pp. 424-430)'};
const TONE = {
  II: 'the Dominican tone of the Orations at Vespers, Lauds and Mass (Processionarium O.P. 1913, pp. 404-406)',
  III: 'the Dominican tone of the Orations at the Hours and of "aliae Orationes quae non sunt de corpore Officii et Missae" (Processionarium O.P. 1913, pp. 407-408)',
  IV: 'the Dominican tone of the Lessons (Processionarium O.P. 1913, pp. 408-413), the lesson ending by n. 11, p. 413 (no Tu autem)',
  V: 'the Dominican Epistle tone (Processionarium O.P. 1913, pp. 414-420)',
  VI: 'the Dominican Gospel tone (Processionarium O.P. 1913, pp. 424-430)'
};
// conclusions written out (Rubr. gen. XI.2, Missale p. 52; pointing as RULINGS.md: "Fílium tuum; qui tecum",
// "Spíritus Sancti Deus: per ómnia"; ejúsdem when the prayer names the Holy Spirit)
function concl(c, body) {
  const ej = /Spírit/.test(body) ? 'ejúsdem ' : '';
  const U = 'in unitáte ' + ej + 'Spíritus Sancti Deus: per ómnia sǽcula sæculórum.';
  c = c.trim().replace(/\.$/, '');
  if (/^Per Dóminum( nostrum)?$/.test(c)) return 'Per Dóminum nostrum Jesum Christum Fílium tuum; qui tecum vivit et regnat ' + U;
  if (/^Per eúmdem( Dóminum( nostrum)?)?$/.test(c)) return 'Per eúmdem Dóminum nostrum Jesum Christum Fílium tuum; qui tecum vivit et regnat ' + U;
  if (/^Per eúmdem Christum Dóminum nostrum$/.test(c)) return c + '.';
  throw new Error('conclusion not known: ' + c);
}
const CONC = /\s*\b(Per eúmdem Christum( Dóminum nostrum)?|Per Dóminum( nostrum)?|Per eúmdem( Dóminum( nostrum)?)?)\.?\s*$/;
const CAPS = {OMNIPOTENS: 'Omnípotens', DOMINE: 'Dómine', IN: 'In', DEUS: 'Deus', APPREHENDENT: 'Apprehéndent', HÆC: 'Hæc', CONCEDE: 'Concéde',
  FRATRES: 'Fratres', VESPERE: 'Véspere', SPIRITUM: 'Spíritum'};
const caps = t => t.replace(/^([A-ZÆ]{2,})/, w => { if (!CAPS[w]) throw new Error('caps ' + w); return CAPS[w]; });
const nrm = w => w.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/j/g, 'i').replace(/æ/g, 'ae').replace(/œ/g, 'oe');
const wl = t => (t.match(/[A-Za-zÀ-ÿæœǽÆŒǼ]+/g) || []).map(nrm);
function missal(find, file) {
  const L = fs.readFileSync(file || SRC, 'utf8').split('\n'), i = L.findIndex(l => l.startsWith('T: ' + find));
  if (i < 0) throw new Error('not found: ' + find);
  return L[i].slice(3).replace(/^\^/, '').replace(/\s*\{℟\.\}\s*Amen\.\s*$/, '').replace(/\s*\{✠\}\s*/g, '').replace(/\{[^}]*\}/g, '').trim();
}
const toI = g => g.replace(/j/g, 'i').replace(/J/g, 'I');

// ------------------------------------------------------------------------------------------------ the items
// find: start of the T: line with the Missal text; at: where the G: line goes (before the line starting so; nth hit);
// pt: the Triduum pointing on the Missal words (null: the Missal text as it stands)
// (Holy Week QC, 3 Dec: Lesson I "multiplicámini, ‡" (Triduum p. 270) -> "multiplicámini ‡": the flex is drawn as ';', and ',;' was shown)
const ITEMS = [
  {n: 1, find: '^DOMINE sancte', at: 'T: ^DOMINE sancte', kind: 'oration', tone: 'III', o: {tone: 'hours', oremus: false, dv: false, pointing: 'book'},
   m: 179, tri: 257, name: 'Benedictio ignis: Dómine sancte',
   rub: 'Missal p. 179 and Triduum p. 257: "absque Dóminus vobíscum, et absque Orémus, legendo sine nota, benedicat ignem". Joseph\'s ruling: a rubric "sine nota" keeps the chant in its proper tone, with the rubric above it; tone III, Proc. p. 407 ("aliae Orationes quae non sunt de corpore Officii et Missae"). The Triduum prints only one colon (præsúmimus :) and no flex sign; it ends "Per eúmdem Christum Dóminum nostrum. ℟. Amen."',
   pt: 'Dómine sancte, Pater omnípotens, ætérne Deus, benedícere, et sanctificáre dignéris ignem istum, quem nos indígni per invocatiónem unigéniti Fílii tui Dómini nostri Jesu Christi benedícere præsúmimus: tu clementíssime eum tua benedictióne sanctífica, et ad proféctum humáni géneris proveníre concéde. Per eúmdem Christum Dóminum nostrum.'},
  {n: 2, find: '^IN princípio creávit', at: 'T: ^IN princípio creávit', kind: 'lesson', tone: 'IV', m: 180, tri: '268-270', name: 'Lectio prima (Gen. 1-2)',
   rub: 'Missal p. 180 "legantur sine titulo"; Triduum p. 268: "qua cum tribus aliis sequentibus ... absque titulo, et in tono Lectionis legantur". No Tu autem: the end by n. 11, Proc. p. 413.',
   pt: "IN princípio creávit Deus cœlum, et terram. Terra autem erat inánis et vácua ‡ et ténebræ erant super fáciem abýssi: et Spíritus Dei ferebátur super aquas. Dixítque Deus. Fiat lux. Et facta est lux. Et vidit Deus lucem quod esset bona: et divísit lucem a ténebris. Appellavítque lucem Diem: et ténebras Noctem. Factúmque est véspere, et mane, dies unus. Dixit quoque Deus. Fiat firmaméntum in médio aquárum: et dívidat aquas ab aquis. Et fecit Deus firmaméntum: divisítque aquas, quæ erant sub firmaménto, ab his, quæ erant super firmaméntum. Et factum est ita. Vocavítque Deus firmaméntum, cælum. Et factum est véspere et mane, dies secúndus. Dixit vero Deus. Congregéntur aquæ, quæ sub cœlo sunt, in locum unum: et appáreat árida. Et factum est ita. Et vocávit Deus áridam, Terram: congregationésque aquárum appellávit Mária. Et vidit Deus quod esset bonum: Et ait. Gérminet terra herbam viréntem, et faciéntem semen ‡ et lignum pomíferum fáciens fructum juxta genus suum: cujus semen in semetípso sit super terram. Et factum est ita. Et prótulit terra herbam viréntem, et faciéntem semen juxta genus suum: lignúmque fáciens fructum, et habens unumquódque seméntem secúndum spéciem suam. Et vidit Deus quod esset bonum: Et factum est véspere et mane, dies tértius. Dixit autem Deus. Fiant luminária in firmaménto cœli, et dívidant diem ac noctem ‡ et sint in signa et témpora, et dies et annos: ut lúceant in firmaménto cœli, et illúminent terram. Et factum est ita. Fecítque Deus duo luminária magna. lumináre majus, ut præésset diéi: et lumináre minus, ut præésset nocti. et stellas. Et pósuit eas in firmaménto cœli, ut lucérent super terram, et præéssent diéi ac nocti: et divíderent lucem ac ténebras. Et vidit Deus quod esset bonum: Et factum est véspere et mane, dies quartus. Dixit étiam Deus. Prodúcant aquæ réptile ánimæ vivéntis, et volátile super terram: sub firmaménto cæli. Creavítque Deus cete grándia ‡ et omnem ánimam vivéntem atque motábilem, quam prodúxerant aquæ in spécies suas, et omne volátile secúndum genus suum. Et vidit Deus quod esset bonum: Benedixítque eis, dicens. Créscite, et multiplicámini, et repléte aquas maris: avésque multiplicéntur super terram. Et factum est véspere et mane, dies quintus. Dixit quoque Deus. Prodúcat terra ánimam vivéntem in génere suo: juménta, et reptília, et béstias terræ secúndum spécies suas. Factúmque est ita. Et fecit Deus béstias terræ juxta spécies suas: et juménta, et omne réptile terræ in génere suo. Et vidit Deus quod esset bonum: et ait. Faciámus Hóminem ad imáginem, et similitúdinem nostram ‡ et præsit píscibus maris, et volatílibus cœli, et béstiis, universæque terræ: omníque réptili, quod movétur in terra. Et creávit Deus hóminem ad imáginem suam ‡ ad imáginem Dei creávit illum: másculum et féminam creávit eos. Benedixítque illis Deus: et ait. Créscite et multiplicámini ‡ et repléte terram, et subjícite eam: et dominámini píscibus maris, et volatílibus cœli, et univérsis animántibus, quæ movéntur super terram. Dixítque Deus. Ecce dedi vobis omnem herbam afferéntem semen super terram, et univérsa ligna quæ habent in semetípsis seméntem géneris sui ‡ ut sint vobis in escam, et cunctis animántibus terræ, omníque vólucri cœli, et univérsis quæ movéntur in terra, et in quibus est ánima vivens: ut hábeant ad vescéndum. Et factum est ita. Vidítque Deus cuncta quæ fécerat: et erant valde bona. Et factum est véspere et mane, dies sextus. Igitur perfécti sunt cœli et terra: et omnis ornátus eórum. Complevítque Deus die séptimo opus suum quod fécerat: et requiévit die séptimo ab univérso ópere quod patrárat."},
  {n: 3, find: '^IN diébus illis : Factum est in vigília', at: 'T: ^IN diébus illis : Factum est in vigília', kind: 'lesson', tone: 'IV', m: '180-181', tri: '270-271', name: 'Lectio secunda (Exod. 14-15)',
   rub: 'Triduum p. 268: "in tono Lectionis"; end by n. 11, Proc. p. 413.', pt: "IN diébus illis, Factum est in vigília matutína: et ecce respíciens Dóminus super castra Ægyptiórum per colúmnam ignis et nubis, interfécit exércitum eórum ‡ et subvértit rotas cúrruum: ferebantúrque in profúndum. Dixérunt ergo Ægýptii. Fugiámus Israélem: Dóminus enim pugnat pro eis contra nos. Et ait Dóminus ad Móysen. Exténde manum tuam super mare: ut revertántur aquæ ad Ægýptios super currus et équites eórum. Cumque extendísset Móyses manum contra mare: revérsum est primo dilúculo ad priórem locum. Fugientibúsque Ægýptiis occurrérunt aquæ: et invólvit eos Dóminus in médiis flúctibus. Reversæque sunt aquæ ‡ et operuérunt currus et équites cuncti exércitus Pharaónis, qui sequéntes ingréssi fúerant mare: nec unus quidem supérfuit ex eis. Fílii autem Israél perrexérunt per médium sicci maris: et aquæ eis erant quasi pro muro a dextris et a sinístris. liberavítque Dóminus in die illa Israël de manu Ægyptiórum ‡ Et vidérunt Ægýptios mórtuos super litus maris: et manum magnam quam exercúerat Dóminus contra eos. Timuítque pópulus Dóminum: et credidérunt Dómino, et Móysi servo ejus. Tunc cécinit Móyses et fílii Israël carmen hoc Dómino: et dixérunt."},
  {n: 4, find: '^APPREHENDENT', at: 'T: ^APPREHENDENT', kind: 'lesson', tone: 'IV', m: 182, tri: '272-273', name: 'Lectio tertia (Isai. 4)',
   rub: 'Triduum p. 268: "in tono Lectionis"; end by n. 11, Proc. p. 413.', pt: "APPREHENDENT septem mulíeres virum unum in die illa: dicéntes. Panem nostrum comedémus, et vestiméntis nostris operiémur ‡ tantúmmodo invocétur nomen tuum super nos: aufer oppróbrium nostrum. In die illa erit germen Dómini in magnificéntia, et glória ‡ et fructus terræ sublímis: et exsultátio his, qui salváti fúerint de Israël. Et erit, omnis qui relíctus fúerit in Sion, et resíduus in Jerúsalem, sanctus vocábitur: omnis qui scriptus est in vita in Jerúsalem. Si ablúerit Dóminus sordes filiárum Sion, et sánguinem Jerúsalem láverit de médio ejus: in spíritu judícii, et spíritu ardóris. Et creábit Dóminus super omnem locum montis Sion, et ubi invocátus est, nubem per diem, et fumum: et splendórem ignis flammántis in nocte. super omnem enim glóriam protéctio ‡ Et tabernáculum erit in umbráculum diéi ab æstu: et in securitátem, et absconsiónem a túrbine, et a plúvia."},
  {n: 5, find: '^HÆC est heréditas', at: 'T: ^HÆC est heréditas', kind: 'lesson', tone: 'IV', m: '182-183', tri: '274-275', name: 'Lectio quarta (Isai. 54-55)',
   rub: 'Triduum p. 268: "in tono Lectionis"; it ends "Dicit Dóminus omnípotens.", the very example of n. 11, Proc. p. 413.', pt: "HÆC est heréditas servórum Dómini ‡ et justítia eórum apud me: dicit Dóminus. Omnes sitiéntes veníte ad aquas: et qui non habétis argéntum, properáte, émite, et comédite. Veníte, émite absque argénto, et absque ulla commutatióne: vinum et lac. Quare appénditis argéntum non in pánibus ‡ et labórem vestrum non in saturitáte? Audíte audiéntes me, et comédite bonum: et delectábitur in crassitúdine ánima vestra. Inclináte aurem vestram, et veníte ad me: audíte, et vivet ánima vestra. et fériam vobíscum pactum sempitérnum: misericórdias David fidéles. Ecce testem pópulis dedi eum: ducem ac præceptórem géntibus. Ecce gentem, quam nesciébas, vocábis ‡ et gentes, quæ te non cognovérunt, ad te current: propter Dóminum Deum tuum, et sanctum Israél, quia glorificávit te. Quǽrite Dóminum, dum inveníri potest: invocáte eum, dum prope est. Derelínquat ímpius viam suam, et vir iníquus cogitatiónes suas ‡ et revertátur ad Dóminum, et miserébitur ejus: et ad Deum nostrum, quóniam multus est ad ignoscéndum. Non enim cogitatiónes meæ, cogitatiónes vestræ: neque viæ vestræ, viæ meæ, dicit Dóminus. Quia sicut exaltántur cœli a terra ‡ sic exaltátæ sunt viæ meæ a viis vestris: et cogitatiónes meæ a cogitatiónibus vestris. Et quómodo descéndit imber, et nix de cœlo, et illuc ultra non revértitur ‡ sed inébriat terram, et infúndit eam, et germináre eam facit, et dat semen serénti, et panem comedénti: sic erit verbum meum, quod egrediétur de ore meo. Non revertétur ad me vácuum ‡ sed fáciet quæcúmque vólui: et prosperábitur in his, ad quæ misi illud. Dicit Dóminus omnípotens."},
  {n: 6, find: '^DEUS, qui mirabíliter', at: 'T: Orémus.', nth: 0, kind: 'oration', tone: 'II', o: {tone: 'mass', oremus: true, dv: false, pointing: 'book'}, m: 180, tri: 270, name: 'Orémus. Oratio post Lectionem I: Deus, qui mirabíliter',
   rub: 'Missal p. 180 (Triduum p. 270): "Quinque Orationes sequentes ... dicantur, sine Dóminus vobíscum, et sine Flectámus génua, præmisso Orémus"; tone II (Proc. p. 404).', pt: "DEUS, qui mirabíliter creásti hóminem, et mirabílius redemísti: da nobis, quǽsumus, contra oblectaménta peccáti mentis ratióne persístere ‡ ut mereámur ad gáudia ætérna perveníre: Per Dóminum."},
  {n: 7, find: '^DEUS, cujus antíqua', at: 'T: Orémus.', nth: 1, kind: 'oration', tone: 'II', o: {tone: 'mass', oremus: true, dv: false, pointing: 'book'}, m: 181, tri: 272, name: 'Orémus. Oratio post Lectionem II: Deus, cujus antíqua',
   rub: 'as the first prayer (Missal p. 180, Triduum p. 270).', pt: "DEUS, cujus antíqua mirácula étiam nostris sǽculis coruscáre sentímus: præsta, quǽsumus, ut sicut priórem pópulum ab Ægýptiis liberásti ‡ hoc ad salútem Géntium per aquas baptísmatis operéris: Per Dóminum"},
  {n: 8, find: '^DEUS, qui nos ad celebrándum', at: 'T: Orémus.', nth: 2, kind: 'oration', tone: 'II', o: {tone: 'mass', oremus: true, dv: false, pointing: 'book'}, m: 182, tri: 274, name: 'Orémus. Oratio post Lectionem III: Deus, qui nos ad celebrándum',
   rub: 'as the first prayer (Missal p. 180, Triduum p. 270).', pt: "DEUS, qui nos ad celebrándum Paschále sacraméntum utriúsque testaménti páginis ínstruis: da nobis intellígere misericórdiam tuam ‡ ut ex perceptióne præséntium múnerum firma sit exspectátio futurórum: Per Dóminum."},
  {n: 9, find: '^DEUS, qui Ecclésiam tuam semper', at: 'T: Orémus.', nth: 3, kind: 'oration', tone: 'II', o: {tone: 'mass', oremus: true, dv: false, pointing: 'book'}, m: 183, tri: 275, name: 'Orémus. Oratio post Lectionem IV: Deus, qui Ecclésiam tuam',
   rub: 'as the first prayer (Missal p. 180, Triduum p. 270).', pt: "DEUS, qui Ecclésiam tuam semper Géntium vocatióne multíplicas: concéde propítius, ut quos aqua baptísmatis ábluis ‡ contínua protectióne tueáris: Per Dóminum"},
  {n: 10, find: '^CONCEDE, quǽsumus', at: 'T: Orémus.', nth: 4, kind: 'oration', tone: 'II', o: {tone: 'mass', oremus: true, dv: false, pointing: 'book'}, m: 184, tri: 276, name: 'Orémus. Oratio post Tractum Sicut cervus: Concéde, quǽsumus',
   rub: 'as the first prayer (Missal p. 180, Triduum p. 270). Triduum p. 276 prints "Per Dóminum nostrum".', pt: "CONCEDE, quǽsumus omnípotens Deus: ut qui festa Paschália ágimus ‡ cæléstibus desidériis accénsi fontem vitæ sitiámus: Per Dóminum"},
  {n: 11, find: '^DEUS, qui hanc sacratíssimam', at: 'T: Orémus.', nth: 5, kind: 'oration', tone: 'II', o: {tone: 'mass', oremus: true, dv: true, pointing: 'book'}, m: 188, tri: 282, name: 'Missa: Dóminus vobíscum. Orémus. Oratio Deus, qui hanc sacratíssimam',
   rub: 'Missal p. 188 / Triduum p. 282: "Finito Glória in excélsis, dicat Sacerdos: Dóminus vobíscum ... Orémus"; tone II (Proc. p. 404). The Triduum ends it "Per eúmdem Dóminum." (written out here; no ejúsdem: "adoptiónis spíritum" is not the Holy Spirit).',
   pt: 'Deus, qui hanc sacratíssimam noctem glória Domínicæ resurrectiónis illústras: consérva in nova famíliæ tuæ progénie adoptiónis spíritum, quem dedísti ‡ ut córpore et mente renováti, puram tibi exhíbeant servitútem: Per eúmdem Dóminum.'},
  {n: 12, find: '^FRATRES : Si consurrexístis', at: 'T: {L}éctio Epístolæ beáti Pauli Apóstoli ad Colossénses', kind: 'epistle', tone: 'V', m: 188, tri: 282, name: 'Epistola Col. 3, with its title',
   title: 'Léctio Epístolæ beáti Pauli Apóstoli ad Colossénses.', rub: 'Proc. p. 414, V "Modus legendi Epistolam"; the Triduum p. 282 prints the text with the Missal\'s punctuation.', pt: null},
  {n: 13, find: '^VESPERE autem sábbati', at: 'T: {✠ S}equéntia sancti Evangélii secúndum Matthǽum', kind: 'gospel', tone: 'VI', m: 188, tri: 284, name: 'Evangelium Matth. 28, with Dóminus vobíscum and Sequéntia',
   rub: 'Missal p. 188 / Triduum p. 284: "Ad Evangelium Cerei non deferantur, sed tantum Thus: petatur tamen Benedictio, et cetera fiant de more"; Proc. p. 424, VI.',
   pt: 'Véspere autem sábbati, quæ lucéscit in prima sábbati, venit María Magdaléne, et áltera María vidére sepúlcrum. Et ecce terræmótus factus est magnus. Angelus enim Dómini descéndit de cœlo: et accédens revólvit lápidem, et sedébat super eum: Erat autem aspéctus ejus sicut fulgur: et vestiméntum ejus sicut nix. Præ timóre autem ejus extérriti sunt custódes, et facti sunt velut mórtui. Respóndens autem Angelus, dixit muliéribus: Nolíte timére vos: Scio enim, quod Jesum, qui crucifíxus est, quǽritis: Non est hic: Surréxit enim, sicut dixit. Veníte, et vidéte locum, ubi pósitus erat Dóminus. Et cito eúntes, dícite discípulis ejus quia surréxit: et ecce præcédit vos in Galilǽam: Ibi eum vidébitis. Ecce prædíxi vobis.'},
  {n: 15, find: '^SPIRITUM nobis', at: 'T: ^SPIRITUM nobis', kind: 'oration', tone: 'II', o: {tone: 'mass', oremus: true, dv: true, pointing: 'book'}, m: 190, tri: 288, name: 'Ad Vesperas: Dóminus vobíscum. Orémus. Postcommunio Spíritum nobis',
   rub: 'Missal p. 190: "Sacerdos conversus ad populum, seu Conventum dicat Dóminus vobíscum, et reversus ad librum, prosequatur Orémus" (Triduum p. 288 prints "Orémus. Postcommunio"); tone II. Triduum: "... concórdes. Per Dóminum." (written out; ejúsdem: the prayer names the Spirit). Not a "dv" id: the Order of Mass does not sing this one.',
   pt: 'Spíritum nobis, Dómine, tuæ caritátis infúnde: ut quos sacraméntis Paschálibus satiásti ‡ tua fácias pietáte concórdes. Per Dóminum.'},
];
// existing gabc placed by rubric (no new file)
const EXISTING = [
  {n: 14, id: '7339', after: 'R: Non dicatur *Credo,* nec Offertorium', label: 'Dóminus vobíscum (Graduale O.P. 1950, p. 146*)', why: 'Missal p. 188: "sed tantum Dóminus vobíscum. Orémus."'},
  {n: 14.5, id: 'op13-quad6f-oremus', after: 'G: 7339 | Dóminus vobíscum (Graduale O.P. 1950, p. 146*)', label: 'Orémus (Processionarium O.P. 1913, p. 405)', why: 'the same rubric'},
  {n: 16, id: '7339', before: 'G: 7310', label: 'Dóminus vobíscum (Graduale O.P. 1950, p. 146*)', why: 'Missal p. 191: "convertat se iterum Sacerdos ad populum, et dicat Dóminus vobíscum. Et Diaconus subjungat Ite missa est"'},
];

function sing(it) {
  if (it.kind === 'fixed') return {text: it.text, g: it.gabc};
  const mt = caps(missal(it.find, it.file));
  let text = it.pt == null ? mt : it.pt.replace(/^([A-ZÆ]{2,})/, w => caps(w));
  // the book's words must be the Missal's (accents, case, punctuation, j/i aside)
  const cut = t => it.bodyOnly ? t.replace(/\s*:?\s*\b(Per )?Dóminum( nostrum)?\b.*$/, '') : t.replace(CONC, '');
  const a = wl(cut(mt)), b = wl(cut(text));
  const k = a.findIndex((w, i) => w !== b[i]);
  if (a.length !== b.length || k >= 0) throw new Error('#' + it.n + ' words differ at ' + k + ': ' + a.slice(k, k + 4).join(' ') + ' | ' + b.slice(k, k + 4).join(' '));
  if (it.kind === 'oration') {
    const m = CONC.exec(text);
    if (m) { const body = text.slice(0, m.index).trim(); text = body + ' ' + concl(m[1], body); }
    else if (!/\.$/.test(text)) text += '.';
    return {text, g: T.orationProc(text.replace(/\s*‡/g, ';'), it.o)};
  }
  if (it.kind === 'lesson') return {text, g: T.lessonProc(text.replace(/\s*‡/g, ';'), {pointing: 'book'})};
  if (it.kind === 'epistle') return {text: it.title + ' ' + text, g: T.epistleProc(text, {title: it.title})};
  if (it.kind === 'gospel') return {text, g: T.gospelProc(text, {book: 'Matthæus', dv: true})};
}
function header(it) {
  const off = {oration: 'Oratio', lesson: 'Lectio', epistle: 'Epistola', gospel: 'Evangelium'}[it.kind];
  return ['name:' + it.name.replace(/;/g, ',') + ';', 'office-part:' + off + ';', 'occasion:Sabbato Sancto (Missale O.P. 1939, p. ' + it.m + ');',
    'book:set to ' + TONE[it.tone].replace(/;/g, ',') + ', text Missale O.P. (1939), p. ' + it.m + (it.pt ? ', with the inflexion marks of the Officium Triduo ante Pascha O.P. (1927), p. ' + it.tri : '') + ';',
    'commentary:' + it.rub.replace(/;/g, ',') + ';',
    'transcriber:generated by tools/hw39/gen_quad6s.js with OPMassTones (js/mtones.js), Holy Week task W-B5, 2026-12-02;', '%%'].join('\n');
}
function insertBefore(lines, startsWith, nth, gline, after) {
  if (lines.some(l => l.split('|')[0].trim() === gline.split('|')[0].trim() && !/^G: 7339|^G: op13/.test(gline))) return 'present';
  const hits = lines.map((l, i) => l.startsWith(startsWith) ? i : -1).filter(i => i >= 0);
  let i = hits[nth || 0];
  if (i == null) throw new Error('anchor not found: ' + startsWith);
  if (after) { i++; while (lines[i] && lines[i].startsWith(' = ')) i++; }
  if (lines[i] && lines[i].trim() === gline.trim()) return 'present';
  if (!after && lines[i - 1] && lines[i - 1].trim() === gline.trim()) return 'present';
  lines.splice(i, 0, gline); return 'inserted at line ' + (i + 1);
}
for (const it of ITEMS) {
  const id = 'op-hw-quad6s-' + String(it.n).padStart(2, '0');
  const r = sing(it), g = toI(r.g);
  const gline = 'G: ' + id + ' | ' + it.name + ' · ' + SHORT[it.tone];
  if (WRITE) fs.writeFileSync(path.join(SITE, 'gabc', id + '.gabc'), header(it) + '\n' + g + '\n');
  if (process.env.SHOW) console.log(g);
  let note = '';
  if (INSERT) { const L = fs.readFileSync(SRC, 'utf8').split('\n'); note = insertBefore(L, it.at, it.nth, gline); fs.writeFileSync(SRC, L.join('\n')); }
  console.log('#' + it.n + ' ' + (WRITE ? 'wrote ' : '') + id + '  before "' + it.at + '"' + (it.nth ? ' (hit ' + (it.nth + 1) + ')' : '') + (note ? '  ' + note : '') + '\n   ' + gline);
}
for (const e of EXISTING) {
  const gline = 'G: ' + e.id + ' | ' + e.label;
  let note = '';
  if (INSERT) { const L = fs.readFileSync(SRC, 'utf8').split('\n'); note = e.after ? insertBefore(L, e.after, 0, gline, true) : insertBefore(L, e.before, 0, gline); fs.writeFileSync(SRC, L.join('\n')); }
  console.log('#' + e.n + ' existing ' + e.id + (e.after ? '  after "' + e.after + '"' : '  before "' + e.before + '"') + ' (' + e.why + ')' + (note ? '  ' + note : '') + '\n   ' + gline);
}

// ------------------------------------------------------------------ the blessing of the font (Quad6s_font.src, M39 App. pp. 147*-150*)
// The Triduum 1927 has no font blessing: the pointing is the Missal's. Answers from main (W-B5): the Concede at the font
// in tone II; "Omnípotens ... réspice" and "Omnípotens ... adésto" in tone III; the Preface in the SOLEMN Preface tone.
const FONT = path.join(HW, 'Quad6s_font.src');
// the solemn Preface dialogue and its common opening, read note by note on the scan of the Præfatio solemnis de Cruce,
// M39 Appendix pp. 7-8 (pdf 449-450, 400 dpi, 2 Dec 2026), whose words up to "ætérne Deus." are the font Preface's own
// (the solemn Common Preface, App. p. 1, prints the same notes)
const PREF_OPEN = '(f3) Per(c) óm(e)ni(f)a(f) sǽ(g)cu(f)la(f) sæ(e)cu(f)ló(fe)rum.(e) (::) <sp>R/</sp>. A(e)men.(f) (::) ' +
  'Dó(e)mi(f)nus(g) vo(ef)bís(gf)cum.(f) (::) <sp>R/</sp>. Et(e) cum(f) spí(g)ri(e)tu(f) tu(gf)o.(f) (::) ' +
  'Sur(fgh)sum(g) cor(fg)da.(fe) (::) <sp>R/</sp>. Ha(f)bé(fgh)mus(g) ad(gf) Dó(fg)mi(f)num.(fe) (::) ' +
  'Grá(g)ti(fe)as(ef) a(g)gá(fgh)mus(g) (;) Dó(g)mi(f)no(fe) De(ef)o(g) no(fg)stro.(f) (::) <sp>R/</sp>. Di(fgh)gnum(g) et(g) jus(fg)tum(f) est.(fe) (::) ' +
  'Ve(h)re(h) di(h)gnum(g) et(gf) jus(fg)tum(g) est,(g) (;) æ(gh)quum(g) et(fe) sa(ef)lu(g)tá(fg)re,(f) (:) ' +
  'nos(f) ti(h)bi(h) sem(h)per(h) et(h) u(h)bí(h)que(h) (;) grá(h)ti(g)as(gf) á(fg)ge(g)re,(g) (:) ' +
  'Dó(h)mi(h)ne(h) sanc(h)te,(h) (;) Pa(h)ter(h) om(h)ní(h)po(h)tens,(h) (;) æ(h)tér(h)ne(gf) De(fg)us.(g) (:)';
// the Missal's own marks (Proc. p. 405, 2°: the flexa "ad signum ‡ (vel in Missali ad punctum cum virgula ;)", the metrum
// "ad duo puncta :"), hence pointing: 'book'
const FONT_ITEMS = [
  {n: 'f1', bodyOnly: true, file: FONT, find: '^CONCEDE, quǽsumus, omnípotens', at: 'T: Orémus.', nth: 0, kind: 'oration', tone: 'II', o: {tone: 'mass', oremus: true, dv: false, pointing: 'book'},
   m: '147*', name: 'Ad fontem: Orémus. Concéde, quǽsumus',
   rub: 'M39 App. p. 147*: "Finito Tractu, Sabbato Sancto dicat Sacerdos absque Dóminus vobíscum: Orémus"; tone II (main, 27 Nov). The Missal prints "sitiámus : Dóminum nostrum Jesum Christum Fílium..." without Per: sung "Per Dóminum" (main, 27 Nov, Q6).',
   pt: 'Concéde, quǽsumus, omnípotens Deus: ut qui festa Paschália ágimus, cæléstibus desidériis accénsi Fontem vitæ sitiámus: Per Dóminum.'},
  {n: 'f2', file: FONT, find: '^OMNIPOTENS sempitérne Deus, réspice', at: 'T: {℣.} Dóminus vobíscum.', nth: 0, kind: 'oration', tone: 'III', o: {tone: 'hours', oremus: true, dv: true, pointing: 'book'},
   m: '147*', name: 'Ad fontem: Dóminus vobíscum. Orémus. Omnípotens sempitérne Deus, réspice',
   rub: 'M39 App. p. 147*: "Deinde Sacerdos antequam intret ad benedictionem fontis, dicat hanc Orationem juxta fontem. ℣. Dóminus vobíscum ... Orémus"; tone III, Proc. p. 407 (main, 27 Nov, Q1). The conclusion as printed, pointed as RULINGS.md ("Fílium tuum; qui tecum ... Deus: per ómnia").',
   bodyOnly: true, pt: 'Omnípotens sempitérne Deus, réspice propítius ad devotiónem pópuli renascéntis, qui sicut cervus aquárum tuárum éxpetit fontem, et concéde propítius ut fídei ipsíus sitis, baptísmatis mystério, ánimam corpúsque sanctíficet: Per Dóminum nostrum Jesum Christum Fílium tuum; qui tecum vivit et regnat in unitáte Spíritus Sancti Deus: per ómnia sǽcula sæculórum.'},
  {n: 'f3', bodyOnly: true, file: FONT, find: '^OMNIPOTENS sempitérne Deus, adésto', at: 'T: {℣.} Dóminus vobíscum.', nth: 1, kind: 'oration', tone: 'III', o: {tone: 'hours', oremus: true, dv: true, pointing: 'book'},
   m: '148*', name: 'Benedictio fontis: Dóminus vobíscum. Orémus. Omnípotens sempitérne Deus, adésto ... Deus:',
   rub: 'M39 App. pp. 147*-148*: "Postea procedit ad benedictionem Fontis, dicens: ℣. Dóminus vobíscum ... Orémus. Oratio"; tone III (main, 27 Nov, Q1), the conclusion ending at "Deus :" as printed ("Prosequitur junctis manibus: Per ómnia..." in the Preface tone).',
   pt: 'Omnípotens sempitérne Deus, adésto magnæ pietátis tuæ mystériis, adésto sacraméntis, et ad recreándos novos pópulos, quos tibi fons baptísmatis párturit, spíritum adoptiónis emítte: ut quod nostræ humilitátis geréndum est ministério, virtútis tuæ impleátur efféctu: Per Dóminum nostrum Jesum Christum Fílium tuum; qui tecum vivit et regnat in unitáte Spíritus Sancti Deus.'},
  {n: 'f4', file: FONT, find: '^PER ómnia sǽcula', at: 'T: ^PER ómnia sǽcula', kind: 'fixed', tone: 'P', m: '148*', name: 'Benedictio fontis: Per ómnia ... Vere dignum ... ætérne Deus (tonus solemnis Præfationis)',
   rub: 'M39 App. p. 148*: "Prosequitur junctis manibus: Per ómnia ..."; the SOLEMN Preface tone (main, 27 Nov, Q2; App. p. 10: "cum cantu solemni dicatur in Vigilia ... Paschæ"). The words up to "ætérne Deus." are those of the printed solemn Prefaces: notes read on the Præfatio solemnis de Cruce, App. pp. 7-8. The rest of the font Preface ("Qui invisíbili ..." to "renascátur", "Hæc nobis ...", "Per Dóminum ... per ignem") is NOT set: no Dominican book prints it notated or gives the rule for placing the solemn formulas on new words (question for Joseph).',
   text: 'Per ómnia sǽcula sæculórum. ℟. Amen. Dóminus vobíscum. ℟. Et cum spíritu tuo. Sursum corda. ℟. Habémus ad Dóminum. Grátias agámus Dómino Deo nostro. ℟. Dignum et justum est. Vere dignum et justum est, æquum et salutáre, nos tibi semper et ubíque grátias ágere, Dómine sancte, Pater omnípotens, ætérne Deus.',
   gabc: PREF_OPEN},
];
SHORT.P = 'in the solemn Preface tone (Missale O.P. 1939, Appendix pp. 7-8)';
TONE.P = 'the solemn Preface tone of the Missale O.P. (1939), Appendix (Præfatio solemnis de Cruce, pp. 7-8)';
for (const it of FONT_ITEMS) {
  const id = 'op-hw-quad6s-' + it.n;
  let r = sing(it), g = toI(r.g);
  if (it.n === 'f3') { if (!/De\(h\)us\.\(h\) \(::\)$/.test(g)) throw new Error('f3 ending'); g = g.replace(/De\(h\)us\.\(h\) \(::\)$/, 'De(h)us:(h) (::)'); }
  if (it.n === 'f1') g = g;
  const gline = 'G: ' + id + ' | ' + it.name + ' · ' + SHORT[it.tone];
  if (WRITE) fs.writeFileSync(path.join(SITE, 'gabc', id + '.gabc'), header(Object.assign({tri: '-'}, it, {pt: null})).replace('occasion:Sabbato Sancto (Missale O.P. 1939, p. ' + it.m + ');', 'occasion:Sabbato Sancto, Benedictio fontis (Missale O.P. 1939, Appendix p. ' + it.m + ');').replace(/text Missale O\.P\. \(1939\), p\. ([^,;]*)/, 'text Missale O.P. (1939), Appendix p. $1') + '\n' + g + '\n');
  if (process.env.SHOW) console.log(g);
  let note = '';
  if (INSERT || process.env.FONTINSERT) { const L = fs.readFileSync(FONT, 'utf8').split('\n'); note = insertBefore(L, it.at, it.nth, gline); fs.writeFileSync(FONT, L.join('\n')); }
  console.log('#' + it.n + ' ' + (WRITE ? 'wrote ' : '') + id + '  Quad6s_font.src before "' + it.at + '"' + (it.nth ? ' (hit ' + (it.nth + 1) + ')' : '') + (note ? '  ' + note : '') + '\n   ' + gline);
}
