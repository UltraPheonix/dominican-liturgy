// Tests for tools/hw39/pref_solemn.js: members of the printed solemn Prefaces (M39 Appendix; de Cruce pp. 7-8 read on the
// scan, the others from the proofed gabc/op-m39-praef-*-solemn.gabc) must come out note for note.
// Known printed exceptions to the intonation rule are listed and expected to differ.
'use strict';
const M = require('./pref_solemn.js');
const T = [
  ['in ligno Crucis constituísti:', 'med', 0, 'in(h) li(h)gno(h) Cru(h)cis(h) con(h)sti(g)tu(gf)í(fg)sti:(g)', 'Cruce'],
  ['ut unde mors oriebátur,', 'med', 1, 'ut(f) un(h)de(h) mors(h) o(h)ri(g)e(gf)bá(fg)tur,(g)', 'Cruce'],
  ['et qui in ligno vincébat,', 'med', 1, 'et(f) qui(h) in(h) li(h)gno(g) vin(gf)cé(fg)bat,(g)', 'Cruce'],
  ['in ligno quoque vincerétur:', 'med', 1, 'in(f) li(h)gno(h) quo(h)que(h) vin(h)ce(gf)ré(fg)tur:(g)', 'Cruce'],
  ['per Christum Dóminum nostrum.', 'final', 0, 'per(g) Chri(gh)stum(g) Dó(fe)mi(ef)num(g) no(fg)strum.(f)', 'Cruce'],
  ['adórant Dominatiónes,', 'med', 1, 'a(f)dó(h)rant(h) Do(h)mi(h)na(h)ti(gf)ó(fg)nes,(g)', 'Cruce'],
  ['tremunt Potestátes.', 'final', 0, 'tre(g)munt(fe) Po(ef)te(g)stá(fg)tes.(f)', 'Cruce'],
  ['ac beáta Séraphim,', 'med', 0, 'ac(h) be(h)á(h)ta(gf) Sé(fg)ra(g)phim,(g)', 'Cruce'],
  ['sócia exsultatióne concélebrant.', 'final', 0, 'só(gh)ci(g)a(g) ex(g)sul(g)ta(g)ti(g)ó(fe)ne(ef) con(g)cé(fg)le(f)brant.(f)', 'Cruce'],
  ['ut admítti júbeas deprecámur,', 'med', 0, 'ut(h) ad(h)mít(h)ti(h) jú(h)be(h)as(h) de(h)pre(gf)cá(fg)mur,(g)', 'Cruce'],
  ['súpplici confessióne dicéntes:', 'final', 0, 'súp(gh)pli(g)ci(g) con(g)fes(g)si(g)ó(fe)ne(ef) di(g)cén(fg)tes:(f)', 'Cruce'],
  ['Qui salútem humáni géneris', 'recto', 1, 'Qui(f) sa(f)lú(h)tem(h) hu(h)má(h)ni(h) gé(h)ne(h)ris(h)', 'Cruce'],
  ['Per quem majestátem tuam', 'recto', 1, 'Per(f) quem(h) ma(h)je(h)stá(h)tem(h) tu(h)am(h)', 'Cruce'],
  ['Cum quibus et nostras voces', 'recto', 1, 'Cum(f) qui(h)bus(h) et(h) no(h)stras(h) vo(h)ces(h)', 'Cruce'],
  ['æquum et salutáre,', 'final', 0, 'æ(gh)quum(g) et(fe) sa(ef)lu(g)tá(fg)re,(f)', 'Cruce'],
  ['grátias ágere:', 'med', 0, 'grá(h)ti(g)as(gf) á(fg)ge(g)re:(g)', 'Cruce'],
  ['ætérne Deus:', 'med', 0, 'æ(h)tér(h)ne(gf) De(fg)us:(g)', 'Cruce'],
  ['sed in uníus Trinitáte substántiæ.', 'final', 1, 'sed(f) in(g) u(g)ní(gh)us(g) Tri(g)ni(g)tá(fe)te(ef) sub(g)stán(fg)ti(f)æ.(f)', 'Trinitate'],
  ['et in majestáte adorétur æquálitas.', 'final', 1, 'et(f) in(g) ma(g)je(g)stá(gh)te(g) a(g)do(g)ré(fe)tur(ef) æ(g)quá(fg)li(f)tas.(f)', 'Trinitate'],
  ['et in esséntia únitas,', 'med', 1, 'et(f) in(h) es(h)sén(h)ti(g)a(gf) ú(fg)ni(g)tas,(g)', 'Trinitate'],
  ['hoc de Fílio tuo,', 'med', 1, 'hoc(f) de(h) Fí(h)li(g)o(gf) tu(fg)o,(g)', 'Trinitate'],
  ['atque Archángeli,', 'med', 0, 'at(h)que(g) Ar(gf)chán(fg)ge(g)li,(g)', 'Trinitate'],
  ['qui ábstulit peccáta mundi.', 'final', 0, 'qui(g) áb(gh)stu(g)lit(g) pec(fe)cá(ef)ta(g) mun(fg)di.(f)', 'Paschalis'],
  ['sine fine dicéntes:', 'final', 0, 'si(gh)ne(g) fi(fe)ne(ef) di(g)cén(fg)tes:(f)', 'Paschalis'],
  ['hymnum glóriæ tuæ cánimus,', 'med', 1, 'hym(f)num(h) gló(h)ri(h)æ(h) tu(h)æ(gf) cá(fg)ni(g)mus,(g)', 'Paschalis'],
  ['Ipse enim verus est Agnus,', 'med', 1, 'Ip(f)se(h) e(h)nim(h) ve(h)rus(g) est(gf) A(fg)gnus,(g)', 'Paschalis'],
  ['Te quidem, Dómine, omni témpore,', 'med', 1, 'Te(f) qui(h)dem,(h) Dó(h)mi(h)ne,(h) om(h)ni(gf) tém(fg)po(g)re,(g)', 'Paschalis'],
  ['cumque omni milítia cæléstis exércitus,', 'med', 1, 'cum(f)que(f) om(h)ni(h) mi(h)lí(h)ti(h)a(h) cæ(h)lé(h)stis(g) ex(gf)ér(fg)ci(g)tus,(g)', 'Paschalis', 'exception'],
  // printed exceptions (the rule gives the other reading)
  ['sed in hac potíssimum die', 'recto', 1, 'sed(f) in(f) hac(h) po(h)tís(h)si(h)mum(h) di(h)e(h)', 'Paschalis', 'exception'],
  ['non in uníus singularitáte persónæ,', 'med', 1, 'non(f) in(h) u(h)ní(h)us(h) sin(h)gu(h)la(h)ri(h)tá(h)te(g) per(gf)só(fg)næ,(g)', 'Trinitate'],
];
const notes = a => (a.match(/\(([^)]*)\)/g) || []).join('');
let ok = 0, exc = 0, bad = 0;
for (const [t, ty, i, w, src, ex] of T) {
  const g = M.member(t, ty, i).gabc, same = notes(g) === notes(w);
  if (ex) { exc++; console.log((same ? 'matches ' : 'differs ') + 'exception (' + src + '): ' + w + '\n   rule: ' + g); continue; }
  if (same) ok++; else { bad++; console.log('FAIL (' + src + ') ' + t + '\n  got  ' + g + '\n  want ' + w); }
}
console.log(ok + ' reproduced, ' + bad + ' failed, ' + exc + ' printed exceptions listed');
process.exit(bad ? 1 : 0);
