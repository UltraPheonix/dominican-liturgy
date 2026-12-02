// Tests for tools/passion/tones.js: every printed example of tools/passion/TONES.md (Processionarium O.P. 1913,
// pp. 435-440) must come out note for note, and every gabc must compile with gregorio.
// Run: node tools/passion/test_tones.js   (writes the gabc to /tmp/pt/test/ and compiles each there: cd /tmp/pt/test && gregorio -o x.gtex /tmp/pt/test/x.gabc)
'use strict';
const fs = require('fs'), cp = require('child_process');
const T = require('./tones.js');
const OUT = '/tmp/pt/test/';
fs.mkdirSync(OUT, {recursive: true});

// [name, page, function returning a member result, expected notes per syllable (as TONES.md), comment]
// Notes are written with the engine's conventions: "gx" = the flat printed before that syllable's note,
// "," inside a group = the printed short stroke (divisio minima, Q5).
const C = T.chronista, X = T.christus, S = T.turba;
const cases = [
  // 1. Chronista, pp. 435-437
  ['chr_med_passio', 435, () => C('Pássio Dómini nostri Jesu Christi.', 'med'), 'h h h h h h h h g f h h'],
  ['chr_med_inillo', 435, () => C('In illo témpore.', 'med'), 'h g f h h h'],
  ['chr_final_secundum', 436, () => C('Secúndum Matthǽum.', 'final'), 'h h e gxf gf ed'],
  ['chr_final_discipulis', 436, () => C('Discípulis suis.', 'final'), 'h h e gxf gf ed',
    'the book prints no flat here; Q3 (Joseph): the flat in every final'],
  ['chr_final_dactyl_Q1', 'Q1', () => C('Et adoravérunt Dóminum.', 'final'), 'h h h h e gxf g f ed',
    'not printed; Joseph Q1: Dó(g) mi(f) num(ed)'],
  ['chr_christ_dixit', 436, () => C('Dixit Jesus discípulis suis:', 'christ'), 'h h h h gxh gi h h gFE_gFE ef'],
  ['chr_turba_dicebant', 436, () => C('Dicébant autem:', 'turba'), 'h h i h d'],
  ['chr_turba_dicentes', 436, () => C('Dicéntes:', 'turba'), 'i h d'],
  ['chr_clamor_atilli', 436, () => C('At illi magis clamábant, dicéntes:', 'clamor'), 'h h h h h h h i j i h'],
  ['chr_end_voce', 436, () => C('Voce magna dicens.', 'end'), 'h h hi_jk_,_kJIH gxgh ih h', 'Q8: the flat added (Joseph, 2 Dec)'],
  ['chr_end_tradidit', 436, () => C('Trádidit spíritum.', 'end'), 'hi_jk_,_kJIH gxg h i h h', 'Q8'],
  ['chr_end_contra', 437, () => C('Contra sepúlcrum.', 'end'), 'hi_jk_,_kJIH gxg h ih h', 'Q8'],
  ['chr_hoc_est', 438, () => T.sing('Hoc est:', 'C', 'christ'), 'gxhg_iHGFE_,_gFE ef', 'fixed; flat at the clef in the book'],
  // 2. Christus, pp. 437-439
  ['xp_incipit_scitis', 437, () => X('Scitis | quia post bíduum.', 'recto'), 'de_fh_giHGFE e e e e e e e',
    'the stroke after Scitis is given in the text as "|"'],
  ['xp_med_pascha', 437, () => X('Scitis | quia post bíduum Pascha fíet,', 'med'), 'de_fh_giHGFE e e e e e e e d e fg f',
    'the incipit example and the mediation example of p. 437 are one member of Mt 26:2'],
  ['xp_recto_filius', 437, () => X('et Fílius hóminis', 'recto', {incipit: false}), 'e e e e e e e'],
  ['xp_final_tradetur', 437, () => X('tradétur ut crucifigátur.', 'final', {incipit: false}), 'e e e e e f g fEDC_e d'],
  ['xp_alt_opus', 437, () => X('Opus enim bonum', 'med', {incipit: 'opus'}), 'gFE e d e fg f', 'alternative incipit, not used (Q2)'],
  ['xp_alt_jam', 437, () => X('Jam semper.', 'recto', {incipit: 'jam'}), 'hg_iHGFE e e', 'alternative incipit, not used (Q2)'],
  ['xp_alt_mittens', 437, () => X('Mittens.', 'recto', {incipit: 'mittens'}), 'hFD_gFE e', 'alternative incipit, not used (Q2)'],
  ['xp_interr_quid', 437, () => X('Quid molésti estis huic mulíeri?', 'interr'), 'de_fh_giHGFE e e e e e e e b d d ef'],
  ['xp_interr_simon', 438, () => X('Simon, dormis?', 'interr'), 'de_fh_giHGFE b d ef'],
  ['xp_interr_quem', 438, () => X('Quem quǽritis?', 'interr'), 'de_fh_giHGFE_b d d ef'],
  ['xp_ego_sum', 438, () => T.sing('Ego sum.', 'X', 'final'), 'de fg_fEDC_e d'],
  ['xp_tu_dixisti', 438, () => T.sing('Tu dixísti.', 'X', 'final'), 'de_fg g fEDC_e d'],
  ['xp_sitio', 438, () => T.sing('Sítio.', 'X', 'final'), 'de_fg_fEDC_e d d'],
  ['xp_eli', 438, () => T.sing('Eli, Eli, lamma sabactháni?', 'X', 'interr'),
    'i_jk_,_kJIHGF_h i i_jk_,_kJIHGF_h i e f g h gf hi'],
  ['xp_deus_meus', 438, () => T.sing('Deus meus, Deus meus, ut quid dereliquísti me?', 'X', 'interr'),
    'i i i_jk_,_kJIHGF_h i i i i_jk_,_gxkJIHGF_h i e f g h g f e hi'],
  ['xp_eli_vel', 438, () => T.sing('Eli, Eli, lamma sabactháni?', 'X', 'interr', {vel: true}),
    'g_gFD_fg g jki_iHGFE_f g c d e f ed fg'],
  ['xp_deus_meus_vel', 438, () => T.sing('Deus meus, Deus meus, ut quid dereliquísti me?', 'X', 'interr', {vel: true}),
    'g g_gFD fg g g g jki_iHGFE g c d e f e d c fg'],
  ['xp_consummatum', 438, () => T.sing('Consummátum est.', 'X', 'final'), 'g_gFD fg g_,_jki_iHGF hi g'],
  ['xp_pater', 439, () => T.sing('Pater, in manus tuas comméndo spíritum meum.', 'X', 'final'),
    'g_gFD_fg g g h i j j j k j g g f hi g'],
  // 3. Turba, pp. 439-440
  ['tb_med_non', 439, () => S('Non in die festo,', 'med'), 'i i h g i i'],
  ['tb_final_ne', 439, () => S('ne forte tumúltus fíeret in pópulo.', 'final'), 'i i i i i i j h h h i h gf'],
  ['tb_interr_utquid', 439, () => S('Ut quid perdítio hæc?', 'interr'), 'i i i i h f gji'],
  ['tb_flexio_quid', 439, () => S('Quid vultis mihi dare,', 'flexio'), 'i i i i i i g'],
  ['tb_interr_etego', 439, () => S('et ego vobis eum tradam?', 'interr'), 'i i i i i h f g ji'],
  ['tb_interr_numquid', 439, () => S('Numquid ego sum, Dómine?', 'interr'), 'i i i h f g g ji'],
  ['tb_interr_quidad', 439, () => S('Quid ad nos?', 'interr'), 'h f gji'],
  ['tb_tu_videris', 439, () => T.sing('Tu víderis.', 'S', 'final'), 'j hi h gf'],
  ['tb_tu_videris_rule', 439, () => S('Tu víderis.', 'final'), 'j hi h gf', 'the general rule (Q11) gives the printed setting'],
  ['tb_non_sum', 439, () => T.sing('Non sum.', 'S', 'final'), 'jh_ih gf'],
  ['tb_barabbam', 439, () => T.sing('Barábbam.', 'S', 'final'), 'j hih gf'],
  ['tb_tolle', '439-440', () => T.sing('Tolle, tolle, crucifíge eum.', 'S', 'final'), 'i i i i i i lxl kJIH j i'],
  ['tb_crucifige_eum', 440, () => T.sing('Crucifíge eum.', 'S', 'final'), 'i i lxl kJIH j i'],
  ['tb_crucifigatur', 440, () => T.sing('Crucifigátur.', 'S', 'final'), 'i lxl kJIH j i'],
  ['tb_crucifige_crucifige', '439-440', () => T.sing('Crucifíge, crucifíge eum.', 'S', 'final'), 'i i i i i i lxl kJIH j i',
    'Lk 23:21, Jn 19:6: the printed Tolle, tolle, crucifige eum with Crucifige, for Tolle, tolle, (after Fr Smith, see TONES.md)'],
  ['smith_tolle_hunc', 'Smith', () => T.sing('Tolle hunc, et dimítte nobis Barábbam.', 'S', 'final'), 'i i i i i i i j h h ih gf', 'Lk 23:18 after Smith Lk l. 203 + book Tolle, tolle'],
  ['smith_non_hunc', 'Smith', () => T.sing('Non hunc, sed Barábbam.', 'S', 'final'), 'i j h h ih gf', 'Jn 18:40 after Smith Jn l. 138'],
  ['smith_nihil', 'Smith', () => S('Nihil.', 'final'), 'jh_ih gf', 'Lk 22:35 after Smith Lk l. 49 and the book Non sum'],
  ['smith_sufficit', 'Smith', () => X('Súfficit:', 'med'), 'de_fg_fEDC_e d d', 'Mk 14:41 after Smith Mk l. 100 and the book Sítio'],
  ['smith_satis_est', 'Smith', () => X('Satis est.', 'final'), 'de_fg_fEDC_e d d', 'Lk 22:38 after Smith Lk l. 66'],
  ['smith_venit_hora_head', 'Smith', () => X('Venit hora:', 'med'), 'de_fg g fEDC_e d', 'a sentence head: the final, as the book Tu dixísti'],
  ['smith_venit_hora_member', '-', () => X('venit hora:', 'med', {incipit: false}), 'd e fg f'],
  ['smith_quia_scriptum', '-', () => X('quia scriptum est:', 'med', {incipit: false}), 'd e fg f f'],
  // 4. Lamentation tone, p. 440
  ['lam_altera', 440, () => T.lamentation('altera'),
    'f g h h h h h h h h h ixi g h f g h h h h h h h h h h h h h h h h ixhi g fe g f'],
  ['lam_illi', 440, () => T.lamentation('illi'),
    'f g h h h h h h h ixh i h h g h f g h h h hi g fe g g ghFED_fg_gf'],
  // shapes the book does not print must be refused, not invented
  // Joseph's answers of 2 Dec 2026 (Q9-Q12), after Fr Smith's Mark
  ['q9_final_mono_after_mono', 'Q9', () => C('Respóndit ei: Non est.', 'final'), 'h h h e gxf gf ed', 'non est = three times (Smith p. 15)'],
  ['q9_final_mono_after_poly', 'Q9', () => C('Fílius Dei sum.', 'final'), 'h e gxf g f ed', 'Dé-i sum: dactyl'],
  ['q9_final_mono_compressed', 'Q9', () => C('et dixit illis in te.', 'final'), 'h h h h e gxf gFED', 'in te = and wept (Smith p. 15)'],
  ['q9_christ_compressed', 'Q9', () => C('Et dixit ei Jesus in me:', 'christ'), 'h h h h gxh gi h h gFE_gFE_ef', 'said = he said: (Smith p. 8)'],
  ['q9_turba_compressed', 'Q9', () => C('Dicunt omnes ad me:', 'turba'), 'h h h h i hd', 'and said: (Smith p. 13)'],
  ['q10_christ_dactyl', 'Q10', () => C('Et ait illis Dóminus:', 'christ'), 'h h gxh gi h gFE_gFE e ef', 'said to them (Smith p. 8)'],
  ['q10_clamor_dactyl', 'Q10', () => C('At illi clamábant, dícite:', 'clamor'), 'h h h h i j i h h'],
  ['q10_xp_med_dactyl', 'Q10', () => X('Amen dico vobis, quia unus vestrum me tradet in mánibus,', 'med'), 'de_fh_giHGFE e e e e e e e e e e e e e d e fg f f'],
  ['q9_xp_med_mono', 'Q9', () => X('Amen dico vobis, quia unus vestrum me traditúrus est,', 'med'), 'de_fh_giHGFE e e e e e e e e e e e e d e fg f f', 'rus est: two after the accent'],
  ['q11_tu_dicis', 'Q11', () => X('Tu dicis.', 'final'), 'de fEDC_e d', 'You say so (Smith p. 15)'],
  ['q11_et_dixit', 'Q11', () => C('Et dixit:', 'christ'), 'gxgih gFE_gFE ef', 'Then he said (Smith p. 8); the h kept when no syllable is between (Smith "said(gih) to", book "Hoc(hg iHGFE"), 2 Dec'],
  ['q11_quod_est', 'Q11', () => C('Quod est interpretátum:', 'christ'), 'h h gxh gi h gFE_gFE ef', 'secondary accent'],
  ['q11_exspiravit', 'Q11', () => C('Jesus autem, emíssa voce magna, exspirávit.', 'end'), 'h h h h h h h h h h h hi_jk_,_kJIH gxgh ih h', 'breathed his last (Smith p. 21)'],
  ['q11_sed_non_ego', 'Q11', () => S('sed non ego.', 'final'), 'i j hih gf', 'as Barábbam'],
  ['q9_turba_interr_monos', 'Q9', () => S('Quid vobis vidétur ad nos?', 'interr'), 'i i i i i h f gji', 'ad nos (book)'],
  ['q12_eloi', 'Q12', () => T.sing('Eloi, Eloi, lamma sabactháni?', 'X', 'interr'), 'i_jk_,_kJIHGF_h i i i_jk_,_kJIHGF_h i i e f g h gf hi'],
  ['q12_eloi_vel', 'Q12', () => T.sing('Eloi, Eloi, lamma sabactháni?', 'X', 'interr', {vel: true}), 'g_gFD_fg g g jki_iHGFE_f g g c d e f ed fg'],
  // 2 Dec (second pass): before Christ with no syllable between the accents; the book's Hoc est compression; the end
  // cadence reaching back to a stressed monosyllable; the Lamentation tone (adapted) reproducing p. 440
  ['christ_adjacent', 'Smith', () => C('Qui ait:', 'christ'), 'gxgih gFE_gFE ef', 'He said(gih) to(gFE gFE) them(ef), Smith Lk'],
  ['christ_two_syllables', 438, () => C('Dixit:', 'christ'), 'gxhg_iHGFE_,_gFE ef', 'the book Hoc(hg iHGFE , gFE) est(ef)'],
  ['end_mono_haec', '436-437', () => C('et mulíeres, quæ secútæ eum erant a Galilǽa, hæc vidéntes.', 'end'),
    'h h h h h h h h h h h h h h h h h h hi_jk_,_kJIH gxgh ih h', 'Lk 23:49, the last words before the Lamentation (as Contra sepúlcrum, Mt 27:61)'],
  ['lam_med_sepulcrum', 440, () => T.lamTone('Illi autem abeúntes, muniérunt sepúlcrum,', 'med', {intone: true}), 'f g h h h h h h h h ixi h h g h'],
  ['lam_med_parasceven', 440, () => T.lamTone('Altera autem die, quæ est post Parascevén,', 'med', {intone: true}), 'f g h h h h h h h h h ixi g h',
    'with the book\'s accent Parascevén'],
  ['lam_full_dicentes', 440, () => T.lamTone('convenérunt príncipes sacerdótum, et Pharisǽi ad Pilátum, dicéntes:', 'full', {intone: true}),
    'f g h h h h h h h h h h h h h h h h ixhi g fe g f'],
  ['lam_last_custodibus', 440, () => T.lamTone('signántes lápidem, cum custódibus.', 'last', {intone: true}), 'f g h h h hi g fe g g ghFED_fg_gf'],
  ['end_magna_dicens', '-', () => C('et clamávit voce magna dicens.', 'end'), 'h h h h h h hi_jk_,_kJIH gxgh ih h', 'magna dicens'],

];

let pass = 0, fail = 0;
const results = [];
function compile(name, gabc) {
  const f = OUT + name + '.gabc';
  fs.writeFileSync(f, gabc);
  try { cp.execFileSync('gregorio', ['-o', name + '.gtex', f], {cwd: OUT, stdio: 'pipe'}); return null; }
  catch (e) { return (e.stderr || e.stdout || e.message).toString(); }
}
cases.forEach(([name, page, fn, exp, note]) => {
  let r, err = null;
  try { r = fn(); } catch (e) { err = e; }
  if (exp === null) {   // must be refused
    if (err && err.unprinted) { pass++; console.log('ok   ' + name + '  refused: ' + err.message); }
    else { fail++; console.log('FAIL ' + name + ' should be UNPRINTED, got ' + (err ? err.message : r.gabc)); }
    return;
  }
  if (err) { fail++; console.log('FAIL ' + name + ' threw ' + err.message); return; }
  const got = r.syl.map(x => x.n.replace(/ /g, '_')).join(' ');
  const want = exp.replace(/_+/g, '_');
  if (got !== want) { fail++; console.log('FAIL ' + name + ' (p. ' + page + ')\n  want ' + want + '\n  got  ' + got + '\n  ' + r.gabc); return; }
  const gabc = T.score([{r, bar: '::', sign: true}], {name: name, commentary: 'test: Processionarium O.P. 1913 p. ' + page + (note ? ', ' + note : '')});
  const ce = compile(name, gabc);
  if (ce) { fail++; console.log('FAIL ' + name + ' gregorio: ' + ce.slice(0, 300)); return; }
  pass++; results.push(r);
  console.log('ok   ' + name + '  ' + r.gabc);
});
// one score mixing the voices and clefs (Mt 26:1-2 opening), to check clef changes compile
const mix = T.score([
  {r: C('Pássio Dómini nostri Jesu Christi', 'med'), bar: ':'}, {r: C('secúndum Matthǽum.', 'final'), bar: '::'},
  {r: C('In illo témpore:', 'med'), bar: ':'}, {r: C('Dixit Jesus discípulis suis:', 'christ'), bar: '::'},
  {r: X('Scitis | quia post bíduum Pascha fíet,', 'med'), bar: ':', sign: true},
  {r: X('et Fílius hóminis tradétur ut crucifigátur.', 'final', {incipit: false}), bar: '::'},
  {r: C('At illi magis clamábant, dicéntes:', 'clamor'), bar: '::', sign: true},
  {r: T.sing('Crucifigátur.', 'S'), bar: '::', sign: true},
  {r: T.sing('Eli, Eli, lamma sabactháni?', 'X', 'interr', {vel: true}), bar: '::', sign: true},
  {r: T.lamentation('altera'), sign: false}, {r: T.lamentation('illi')}
], {name: 'mixed voices'});
const ce = compile('mixed', mix);
if (ce) { fail++; console.log('FAIL mixed gregorio: ' + ce.slice(0, 300)); } else { pass++; console.log('ok   mixed score (clef changes c3 / cb3 / c2 / cb2 / c4)'); }
console.log('\n' + pass + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
