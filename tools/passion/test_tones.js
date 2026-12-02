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
  ['chr_end_voce', 436, () => C('Voce magna dicens.', 'end'), 'h h hi_jk_,_kJIH gh ih h'],
  ['chr_end_tradidit', 436, () => C('Trádidit spíritum.', 'end'), 'hi_jk_,_kJIH g h i h h'],
  ['chr_end_contra', 437, () => C('Contra sepúlcrum.', 'end'), 'hi_jk_,_kJIH g h ih h'],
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
  ['tb_tu_videris_rule', 439, () => S('Tu víderis.', 'final'), null, 'UNPRINTED by rule (no penultimate accent): only the fixed setting'],
  ['tb_non_sum', 439, () => T.sing('Non sum.', 'S', 'final'), 'jh_ih gf'],
  ['tb_barabbam', 439, () => T.sing('Barábbam.', 'S', 'final'), 'j hih gf'],
  ['tb_tolle', '439-440', () => T.sing('Tolle, tolle, crucifíge eum.', 'S', 'final'), 'i i i i i i lxl kJIH j i'],
  ['tb_crucifige_eum', 440, () => T.sing('Crucifíge eum.', 'S', 'final'), 'i i lxl kJIH j i'],
  ['tb_crucifigatur', 440, () => T.sing('Crucifigátur.', 'S', 'final'), 'i lxl kJIH j i'],
  ['tb_crucifige_crucifige', 'Q', () => T.sing('Crucifíge, crucifíge eum.', 'S', 'final'), null, 'UNPRINTED (Lk 23:21, Jn 19:6)'],
  // 4. Lamentation tone, p. 440
  ['lam_altera', 440, () => T.lamentation('altera'),
    'f g h h h h h h h h h ixi g h f g h h h h h h h h h h h h h h h h ixhi g fe g f'],
  ['lam_illi', 440, () => T.lamentation('illi'),
    'f g h h h h h h h ixh i h h g h f g h h h hi g fe g g ghFED_fg_gf'],
  // shapes the book does not print must be refused, not invented
  ['unp_chr_final_mono', '-', () => C('et non est.', 'final'), null, 'final monosyllable'],
  ['unp_chr_christ_dactyl', '-', () => C('Et ait illis Dóminus:', 'christ'), null, 'dactyl before Christ'],
  ['unp_xp_med_mono', '-', () => X('Amen dico vobis, quia unus vestrum me traditúrus est,', 'med'), null, 'final monosyllable in a Christus mediation'],
  ['unp_xp_med_dactyl', '-', () => X('Amen dico vobis, quia unus vestrum me tradet in mánibus,', 'med'), null, 'dactyl in a Christus mediation'],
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
