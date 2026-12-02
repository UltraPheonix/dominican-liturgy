#!/usr/bin/env node
/* Holy Saturday, blessing of the font (M39 App. pp. 148*-149*): the Preface after "ætérne Deus." set to the solemn
   Preface tone ADAPTED (Joseph, 2 Dec 2026): the cadences printed in the solemn Prefaces of the Appendix applied to
   these words by tools/hw39/pref_solemn.js (its header states every rule and its printed examples; test_pref_solemn.js
   reproduces 28 printed members). The member division below (where a mediant and where a final falls, which members
   open with the intonation) is chosen by the sense, as the printed Prefaces do; it is listed member by member in
   tools/hw39/font_preface_adapted.md for Joseph to check. The "legendo" passages (Hæc nobis ...; Per Dóminum ... per
   ignem) are set in the same tone with their rubric kept above (main, 27 Nov, Q3); Descéndat once (Q4).
   node tools/hw39/gen_font_preface.js [--write] [--insert]   (G: lines into Quad6s_font.src) */
'use strict';
const fs = require('fs'), path = require('path');
const SITE = path.resolve(__dirname, '..', '..'), FONT = path.join(__dirname, 'Quad6s_font.src');
const M = require('./pref_solemn.js');
const args = process.argv.slice(2), WRITE = args.includes('--write'), INSERT = args.includes('--insert');
const toI = g => g.replace(/j/g, 'i').replace(/J/g, 'I');
// [text, type (med|final|recto), intonation]
const BLOCKS = [
  {n: 'f5', at: 'T: Qui invisíbili', m: [
    ['Qui invisíbili poténtia sacramentórum tuórum', 'recto', 1],
    ['mirabíliter operáris efféctum:', 'med', 0],
    ['Et licet nos tantis mystériis exsequéndis', 'recto', 1],
    ['simus indígni:', 'med', 0],
    ['Tu tamen grátiæ tuæ dona non déserens,', 'med', 1],
    ['étiam ad nostras preces aures tuæ pietátis inclínas.', 'final', 0],
    ['Deus cujus Spíritus super aquas,', 'recto', 1],
    ['inter ipsa mundi primórdia ferebátur:', 'med', 0],
    ['ut jam tunc virtútem sanctificatiónis,', 'med', 1],
    ['aquárum natúra concíperet.', 'final', 0],
    ['Deus qui nocéntis mundi crímina per aquas ábluens,', 'med', 1],
    ['regeneratiónis spéciem in ipsa dilúvii effusióne signásti:', 'med', 0],
    ['ut uníus ejusdémque eleménti mystério,', 'med', 1],
    ['et finis esset vítiis,', 'med', 1],
    ['et orígo virtútibus.', 'final', 1],
    ['Réspice, Dómine, in fáciem Ecclésiæ tuæ,', 'med', 1],
    ['et multíplica in ea regeneratiónes tuas,', 'med', 1],
    ['qui grátiæ tuæ affluéntis ímpetu lætíficas civitátem tuam,', 'med', 1],
    ['fontémque baptísmatis áperis toto orbe terrárum géntibus innovándis:', 'med', 0],
    ['ut tuæ majestátis império', 'recto', 1],
    ['sumat Unigéniti tui grátiam de Spíritu Sancto.', 'final', 0]]},
  {n: 'f6', at: 'T: Qui hanc aquam', m: [
    ['Qui hanc aquam regenerándis homínibus præparátam,', 'med', 1],
    ['arcána sui Núminis admistióne fecúndet:', 'med', 0],
    ['ut sanctificatióne concépta,', 'med', 1],
    ['ab immaculáto divíni fontis útero,', 'med', 0],
    ['in novam renáta creatúram,', 'med', 0],
    ['progénies cæléstis emérgat:', 'final', 0],
    ['Et quos aut sexus in córpore,', 'med', 1],
    ['aut ætas discérnit in témpore,', 'med', 0],
    ['omnes in unam páriat grátia mater infántiam.', 'final', 0],
    ['Procul ergo hinc, jubénte te, Dómine,', 'med', 1],
    ['omnis spíritus immúndus abscédat:', 'med', 0],
    ['procul tota nequítia diabólicæ fraudis absístat.', 'final', 1],
    ['Nihil hic loci hábeat contráriæ virtútis admístio:', 'med', 1],
    ['non insidiándo circúmvolet:', 'med', 1],
    ['non laténdo subrépat:', 'med', 1],
    ['non inficiéndo corrúmpat.', 'final', 1]]},
  {n: 'f7', at: 'T: Sit hæc sancta', m: [
    ['Sit hæc sancta et ínnocens creatúra líbera ab omni impugnatóris incúrsu', 'med', 1],
    ['et totíus nequítiæ purgáta discéssu.', 'final', 1],
    ['Sit fons vivus, aqua regénerans,', 'med', 1],
    ['unda puríficans:', 'med', 0],
    ['ut omnes hoc lavácro salutífero diluéndi,', 'med', 1],
    ['operánte in eis Spíritu Sancto,', 'med', 0],
    ['perféctæ purgatiónis indulgéntiam consequántur.', 'final', 0]]},
  {n: 'f8', at: 'T: Unde benedíco te', m: [
    ['Unde benedíco te, creatúra aquæ,', 'med', 1],
    ['per Deum vivum, per Deum verum, per Deum sanctum:', 'med', 1],
    ['per Deum qui te in princípio, verbo separávit ab árida:', 'med', 1],
    ['cujus Spíritus super te ferebátur.', 'final', 1]]},
  {n: 'f9', at: 'T: Qui te de Paradísi', m: [
    ['Qui te de Paradísi fonte manáre fecit,', 'med', 1],
    ['et in quátuor flumínibus totam terram rigáre præcépit.', 'final', 1],
    ['Qui te in desérto amáram,', 'med', 1],
    ['suavitáte índita fecit esse potábilem,', 'med', 0],
    ['et sitiénti pópulo de petra prodúxit.', 'final', 1],
    ['Benedíco te et per Jesum Christum, Fílium ejus únicum, Dóminum nostrum:', 'med', 1],
    ['qui te in Cana Galilǽæ, signo admirábili,', 'med', 1],
    ['sua poténtia convértit in vinum:', 'final', 0],
    ['Qui pédibus super te ambulávit:', 'med', 1],
    ['et a Joánne in Jordáne in te baptizátus est.', 'final', 1],
    ['Qui te una cum sánguine de látere suo prodúxit:', 'med', 1],
    ['et discípulis suis jussit ut credéntes baptizaréntur in te, dicens:', 'med', 1],
    ['Ite, docéte omnes gentes,', 'med', 1],
    ['baptizántes eos in nómine Patris, et Fílii, et Spíritus Sancti.', 'final', 0]]},
  {n: 'f10', at: 'T: Hæc nobis præcépta', legendo: true, m: [
    ['Hæc nobis præcépta servántibus tu Deus omnípotens clemens adésto:', 'med', 1],
    ['tu benígnus aspíra.', 'final', 1]]},
  {n: 'f11', at: 'T: Tu has símplices', m: [
    ['Tu has símplices aquas tuo ore benedícito:', 'med', 1],
    ['ut præter naturálem emundatiónem,', 'med', 1],
    ['quam lavándis possunt adhibére corpóribus,', 'med', 1],
    ['sint étiam purificándis méntibus efficáces.', 'final', 0]]},
  {n: 'f12', at: 'T: Descéndat in hanc', m: [
    ['Descéndat in hanc plenitúdinem fontis', 'med', 1],
    ['virtus Spíritus Sancti.', 'final', 0]]},
  {n: 'f13', at: 'T: Totámque hujus', m: [
    ['Totámque hujus aquæ substántiam', 'med', 1],
    ['regenerándi fecúndet efféctu.', 'final', 0]]},
  {n: 'f14', at: 'T: Hic ómnium peccatórum', m: [
    ['Hic ómnium peccatórum máculæ deleántur:', 'med', 1],
    ['hic natúra ad imáginem tuam cóndita,', 'med', 1],
    ['et ad honórem sui reformáta princípii,', 'med', 1],
    ['cunctis vetustátis squalóribus emundétur:', 'final', 0],
    ['ut omnis homo sacraméntum hoc regeneratiónis ingréssus,', 'med', 1],
    ['in veræ innocéntiæ novam infántiam renascátur.', 'final', 0]]},
  {n: 'f15', at: 'T: Per Dóminum nostrum Jesum Christum Fílium tuum : qui ventúrus', legendo: true, amen: true, m: [
    ['Per Dóminum nostrum Jesum Christum Fílium tuum:', 'med', 1],
    ['qui ventúrus est judicáre vivos et mórtuos', 'med', 1],
    ['et sǽculum per ignem.', 'final', 1]]},
];
const nrm = t => t.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/j/g, 'i').replace(/æ/g, 'ae').replace(/[^a-z ]/g, ' ').replace(/\s+/g, ' ').trim();
const L = fs.readFileSync(FONT, 'utf8').split('\n');
const note = ['# The font-blessing Preface, solemn tone ADAPTED: every member and the choices made (for Joseph)',
  '', 'Generated by tools/hw39/gen_font_preface.js; rules and printed models in tools/hw39/pref_solemn.js (header) and',
  'tools/hw39/test_pref_solemn.js (28 printed members reproduced; 2 printed exceptions to the intonation rule: "sed(f) in(f)',
  'hac(h)", "cum(f)que(f) óm(h)ni"). Bars: (;) after a mediant or a recited member, (:) after a final, (::) at the end.',
  'Columns: member | type | intonation | notes | choice made by the rule.', ''];
for (const b of BLOCKS) {
  const src = L.find(l => l.startsWith(b.at));
  if (!src) throw new Error('not found ' + b.at);
  const want = nrm(src.slice(3).replace(/\{[^}]*\}/g, '')), got = nrm(b.m.map(x => x[0]).join(' '));
  if (want.replace(/ amen$/, '') !== got) throw new Error(b.n + ' words differ:\n ' + want + '\n ' + got);
  let g = '(f3) ';
  note.push('## ' + b.n + ' "' + b.m[0][0].split(' ').slice(0, 4).join(' ') + ' ..."' + (b.legendo ? ' (rubric: "legendo", same tone, Q3)' : ''), '');
  b.m.forEach((x, i) => {
    const r = M.member(x[0], x[1], x[2]);
    const last = i === b.m.length - 1;
    g += r.gabc + (last ? ' (::)' : x[1] === 'final' ? ' (:) ' : ' (;) ');
    note.push('- ' + x[0] + ' | ' + x[1] + ' | ' + (x[2] ? 'yes' : 'no') + ' | ' + toI(r.gabc) + (r.why ? ' | ' + r.why : ''));
  });
  if (b.amen) g = g.replace(/ \(::\)$/, ' (:) <sp>R/</sp>. A(e)men.(f) (::)');   // the printed solemn "Amen" (App. p. 7)
  note.push('');
  const id = 'op-hw-quad6s-' + b.n;
  const head = ['name:Benedictio fontis: the Preface, ' + b.m[0][0].split(' ').slice(0, 4).join(' ') + ' ... (adapted);', 'office-part:Praefatio;',
    'occasion:Sabbato Sancto, Benedictio fontis (Missale O.P. 1939, Appendix pp. 148*-149*);',
    'book:the solemn Preface tone of the Missale O.P. (1939), Appendix (printed cadences of the solemn Prefaces, de Cruce pp. 7-8 etc.), ADAPTED to these words, text Missale O.P. (1939), Appendix pp. 148*-149*;',
    'commentary:Adapted (Joseph, 2 Dec 2026): no Dominican book notates this Preface; the printed solemn cadences are applied by tools/hw39/pref_solemn.js, every choice listed in tools/hw39/font_preface_adapted.md.' + (b.legendo ? ' Rubric "legendo": sung in the same Preface tone with the rubric kept above (main, 27 Nov, Q3).' : '') + ';',
    'transcriber:generated by tools/hw39/gen_font_preface.js, Holy Week task W-B5, 2026-12-02;', '%%'].join('\n');
  if (WRITE) fs.writeFileSync(path.join(SITE, 'gabc', id + '.gabc'), head + '\n' + toI(g) + '\n');
  const gline = 'G: ' + id + ' | Benedictio fontis: Præfatio, ' + b.m[0][0].split(' ').slice(0, 4).join(' ') + ' … · in the solemn Preface tone, adapted (Missale O.P. 1939, Appendix)';
  if (INSERT) {
    const S = fs.readFileSync(FONT, 'utf8').split('\n');
    if (!S.some(l => l.startsWith('G: ' + id + ' '))) { const i = S.findIndex(l => l.startsWith(b.at)); S.splice(i, 0, gline); fs.writeFileSync(FONT, S.join('\n')); }
  }
  console.log(id + (WRITE ? ' written' : '') + '  ' + g.length + ' chars');
}
if (WRITE) fs.writeFileSync(path.join(__dirname, 'font_preface_adapted.md'), note.join('\n') + '\n');
