// Generate tools/proc/gabc/sa_*.gabc and tone_sa_*.gabc: the chant of tools/proc/proc_saints.py (Processionarium O.P. 1913, pp. 96-123).
//   node tools/proc/gen_saints.js
// Read from the page images staff by staff, 22 Dec 2026 (every staff enlarged, with the letters of its lines), and checked with the reader of note heads and strokes
// (tools/proc/heads.py) and with the files the site has of the same pieces (named below; from the Antiphonarium of 1933). The notes are those of the page of 1913.
// Strokes, as in tools/rites/chant.py: ":" the full bar, ";" two spaces long; the shorter ones are drawn with the Dominican bars of the renderer, always a space and a half long:
//   ";4" between the two middle lines, ";6" above, ";2" below, ";1" and ";3" in between (the page has them one space, or a space and a half, long).
// Flats: "Effectus ejusmodi signi se extendit usque ad finem lineae, nisi prius quadro" (Regulae Cantus, p. 329): the flat holds to the end of the printed staff. The lines of the site
//   end elsewhere, so the flat stands again in every syllable it still governs, and a natural stands where the next staff of the book has none. These signs are named in each file.
const fs = require('fs'), path = require('path'), cp = require('child_process');
global.window = {};
const H = __dirname, R = path.join(H, '..', '..');
const P = require(path.join(R, 'js', 'psalm.js'));
const D = JSON.parse(cp.execFileSync('python3', ['-c', 'import sys, json; sys.path.insert(0, sys.argv[1]); import proc_saints as d; print(json.dumps({"hymns": d.HYMNS, "prayers": d.PRAYERS}))', H]).toString());
const OUT = path.join(H, 'gabc');
// a word may be divided at the end of a line: the flat stands in each syllable of the word that has the flat B (as gabc/op-proc-olumen, c23cada0)
function flats(g) {
  const clef = /^\((c4|c3|c2|f3)\)/.exec(g.trim()); if (!clef) return g;
  const B = {c4: 'i', c3: 'g', c2: 'e', f3: 'k'}[clef[1]], any = new RegExp('[' + B + B.toUpperCase() + '](?![xy])'), sign = new RegExp(B + '[xy]', 'g');
  let on = false;
  return g.replace(/([^()]*)\(([^)]*)\)/g, (m, t, n) => {
    if (/^\s/.test(t) || /^[;:,]/.test(n)) on = false;
    const s = n.match(sign);
    if (s) on = s[s.length - 1][1] === 'x';
    else if (on && any.test(n)) return t + '(' + B + 'x' + n + ')';
    return m;
  });
}
function write(file, name, part, mode, book, comm, gabc) {
  gabc = flats(gabc.trim());
  const c = s => s.replace(/;/g, ',');
  fs.writeFileSync(path.join(OUT, file + '.gabc'), 'name:' + c(name) + ';\noffice-part:' + part + ';\nmode:' + mode + ';\nbook:Processionarium O.P. (Cormier), 1913, ' + c(book) + ';\ntranscriber:read from the scan of the Processionarium O.P. 1913 for this site, 22 Dec 2026;\ncommentary:' + c(comm) + ';\n%%\n' + gabc.trim() + '\n');
}
// ---- syllables of a text (js/psalm.js), with the letters as they stand in it. The type of 1913 leaves some accents out: they are put in for the count and taken out again
const FIX = [['fidei', 'fídei'], ['filius', 'fílius'], ['infidum', 'infídum'], ['sæcul', 'sǽcul'], ['quæsumus', 'quǽsumus'], ['Quæsumus', 'Quǽsumus'], ['cælic', 'cǽlic'], ['præmi', 'prǽmi'], ['tympanis', 'týmpanis'], ['cymbalis', 'cýmbalis'], ['martyrii', 'martýrii']];
function analyse(text) {
  let t = text; FIX.forEach(([a, b]) => { t = t.replace(new RegExp('(^|[^a-záéíóúæœ])' + a, 'g'), (m, x) => x + b); });
  const s = P.analyse(t); let i = 0;
  s.forEach(x => { while (text[i] === ' ') i++; const n = x.t.length; x.t = text.slice(i, i + n); i += n; });
  // one syllable where the page has one: Ray-mun-di, Hya-cin-thi
  return s.filter((x, k) => { const n = s[k + 1]; if (/^(Ra|Hy)$/.test(x.t) && n && /^[ya]$/.test(n.t) && !x.last) { n.t = x.t + n.t; n.acc = n.acc || x.acc; return false; } return true; });
}
// ---------------------------------------------------------------- the hymns: the notes of the first strophe, verse by verse (one group for each syllable), and the strokes after them
const HY = {
 dominicus: {m: 7, clef: 'c3', p: 'p. 97, toni vij', n: ['e fvED e f e f!ghg gf fe', 'g iji h gf e fe d e', 'g i i j i h g fge', 'e fvED e f e f!ghg fe e'], b: [';', ':', ';'],
  c: 'The same notes in the site file op/4696 (Antiphonarium 1933, p. 880) and in GregoBase 4587 (this page).'},
 petrus: {m: 1, clef: 'c4', p: 'p. 98, toni j', n: ['d ixhiHG f ed c f g h', 'h j k ixjvIH g j ixihi h', 'j k j hgh f g gfg h', 'd f!gh g fvED c f ede d'], b: [';', ':', ';'],
  c: 'The same notes in op/5373 (Antiphonarium 1933, p. 779). Flat again at -lú- (the flat of the first staff still holds).'},
 joannes: {m: 6, clef: 'f3', p: 'p. 99, toni vj', n: ['e e f g g f g h g f e', 'e g h i i ;6 i j k j j i', 'i i h g h ;6 g f e f g f', 'g h g f e'], b: [';', ':', ':'], first: 5,
  c: 'The same notes in op/5824 (Antiphonarium 1933, p. 860).'},
 pius: {m: 6, clef: 'c4', p: 'p. 100, toni vj', n: ['f ghg f e f g e f', 'ixhj ixi h g h jkj iyi j', 'j h f g h ixih g h', 'h j fe f gh g f f'], b: [';', ':', ';'],
  c: 'The same notes in op/6387 (Antiphonarium 1933, p. 809). The natural before -ga- is printed.'},
 antoninus: {m: 8, clef: 'c3', p: 'p. 101, toni viij', n: ['e ef g gf e f!ghg fe e', 'e g h i iji g h i', 'g i j i g h fe e;4f!ghg', 'e e!fh h hg fe fg fe e'], b: [';', ':', ';'], first: 5,
  c: 'The same notes in op/5548 (Antiphonarium 1933, p. 817).'},
 thomas: {m: 1, clef: 'c4', p: 'p. 102, toni j', n: ['d hvGF ed c fvEDe c d d', 'f g h g j ih g h', 'k jvIH g f e d fvED c', 'd ef h gf ede f e d'], b: [';', ':', ';'],
  c: 'The same notes in op/5310 (Antiphonarium 1933, p. 722).'},
 vincentius: {m: 2, clef: 'f3', p: 'p. 103, toni ij', n: ['f e fh hg fg f f e f h h', 'ih i j ih hi ; h g f g f e', 'f!ghg f e h h ; i j i h ivHG f', 'h g h gvFE f'], b: [';', ':', ':'], first: 5,
  c: 'The same notes in op/5968 (Antiphonarium 1933, p. 754).'},
 hyacinthus: {m: 1, clef: 'c4', p: 'p. 104, toni j', n: ['d dh h ixhiHG f e g h', 'f f!gh g fvED c d efe ed', 'h g h iyh!ijIG e f evDC de', 'g f gh g fvED c d!ef ed'], b: [';', ':', ';'], first: 2,
  c: 'The same notes in op/5363 (Antiphonarium 1933, p. 907). A natural at pul- (the second staff has no flat).'},
 raymundus: {m: 2, clef: 'f3', p: 'p. 105, toni ij', n: ['f e fh hg fg f f e f h h', 'ih i j ih hi ; h g f g f e', 'f!ghg f e h h ; i j i h ivHG f', 'h g h gvFE f'], b: [';', ':', ':'], first: 5,
  c: 'The same notes in op/6531 (Antiphonarium 1933, p. 680).'},
 ludovicus: {m: 6, clef: 'c4', p: 'p. 106, toni vj', n: ['f ghg f e f g e f', 'ixhj ixi h g h jkj iyi j', 'j h f g h ixih g h', 'h j fe f gh g f f'], b: [';', ':', ';'], first: 5,
  c: 'The same notes in op/5168 (Antiphonarium 1933, p. 980). A natural at -de- (the second staff has no flat; the edition of 1930, p. 106, prints it).'},
 catharina: {m: 1, clef: 'c4', p: 'p. 107, toni j', n: ['dh h f gf ed c d f g f!gh h', 'k j k jvIHG h ; h f g g fe d', 'f d c fg f ; h j k k ji h', 'hf g hd e d'], b: [':', ':', ':'], first: 5,
  c: 'The same notes in op/6587 (Antiphonarium 1933, p. 787).'},
 rosa: {m: 8, clef: 'c4', p: 'p. 108, toni viij', n: ['g hi j ih g h f g', 'i k j i k ji h g', 'g h f g e fe d c', 'g hi j ih g h f g'], last1: 'g hi j ih g g h f g', b: [';', ':', ';'],
  c: 'The same notes in op/4943 (Antiphonarium 1933, p. 925). The first strophe has a note more in the last verse (ortu ad Hésperum), as printed.'},
 agnes: {m: 5, clef: 'c3', p: 'p. 109, toni v', n: ['d fh e gxg fd e d d', 'h hi j k jk i h h', 'k k h hi h gxg f f', 'h ihi j k h gxgvFEe d d'], b: [';', ':', ';'],
  c: 'The same notes in op/6678 (Antiphonarium 1933, p. 763). The three flats are printed.'},
 ricci: {m: 6, clef: 'c4', p: 'p. 110, toni vj', n: ['f cf f ixgh ixivHG hg f g;4g/gf', 'f h ixi jj j iykj i j', 'j j k jj h ixih g h', 'f g gf ixgi ixivHG hg f g;4g/gf'], b: [';', ':', ';'],
  c: 'The same notes in op/6018 (Antiphonarium 1933, p. 715). Flat again at -mus (the flat of the first staff still holds); the natural at Vír- is printed in the edition of 1930 (p. 110), the second staff of 1913 has no flat.'},
};
// Amen after the hymns: Regulae Cantus, 1913, p. 401 (by the tone of the hymn, written at the pitch of its clef)
const AMEN = {'1c4': 'ded cd', '2f3': 'fgf ef', '5c3': 'ded cd', '6f3': 'fgf ef', '6c4': 'fgf ef', '7c3': 'efe de', '8c3': 'efe de', '8c4': 'ghg fg'};
const TIE = '‿';
function syllables(verse) {   // the syllables of a verse: [text, end of a word]
  const amen = /\sAmen\.$/.test(verse), v = verse.replace(/\sAmen\.$/, ''), out = [];
  v.split(' ').forEach(w => {
    const joined = w.split('_').map(p => {   // · splits
      const parts = []; p.split('·').forEach(q => {
        const j = q.indexOf('~'), s = analyse(q.replace('~', '')).map(x => x.t); let n = 0;   // ~: the syllable that ends there and the next are sung as one
        if (j >= 0) for (let i = 0; i < s.length; i++) { n += s[i].length; if (n === j) { s.splice(i, 2, s[i] + s[i + 1]); break; } }
        parts.push(...s); });
      return parts;
    });
    let s = joined[0]; joined.slice(1).forEach(n => { s = s.slice(0, -1).concat([s[s.length - 1] + TIE + n[0]], n.slice(1)); });
    s.forEach((x, i) => out.push([x, i === s.length - 1]));
  });
  return {s: out, amen};
}
function hymn(k, key, opening) {
  const h = HY[k]; let g = '(' + h.clef + ')';
  D.hymns[key].forEach((st, si) => {
    if (si) g += ' ' + (si + 1) + '.';
    st.forEach((v, vi) => {
      const {s, amen} = syllables(v), notes = (si === 0 && vi === 3 && opening && h.last1 || h.n[vi]).split(' ');
      const k0 = notes.filter(x => x[0] !== ';').length;
      if (s.length !== k0) { console.error('SYLLABLES', key, si + 1, vi + 1, s.length, k0, s.map(x => x[0]).join('-')); process.exitCode = 1; return; }
      let j = 0, n = 0, wordStart = true;
      notes.forEach(x => {
        if (x[0] === ';') { g += ' (' + x + ')'; return; }
        let t = s[j][0]; if (si === 0 && vi === 0 && j === 0 && opening) t = t.toUpperCase();
        g += (wordStart ? ' ' : '') + t + '(' + x + ')'; wordStart = s[j][1]; j++;
        // the cantors' beginning: the double bar after it stands in the first strophe only
        if (si === 0 && vi === 0 && opening && j === (h.first || 2)) g += ' (::)';
      });
      if (vi < 3) g += ' (' + h.b[vi] + ')'; else g += ' (::)';
      if (amen) { const a = AMEN[h.m + h.clef].split(' '); g += ' A(' + a[0] + ')men.(' + a[1] + ') (::)'; }
    });
  });
  return g;
}
const FIRST = {dominicus: 2, petrus: 2, joannes: 5, pius: 2, antoninus: 5, thomas: 3, vincentius: 5, hyacinthus: 2, raymundus: 5, ludovicus: 5, catharina: 5, rosa: 3, agnes: 3, ricci: 3};
Object.keys(HY).forEach(k => { HY[k].first = FIRST[k]; });
const STR = ' The book prints the first strophe with the notes and the others as text; they are set here to the same notes, a syllable to each group; two vowels that meet where the verse has a syllable too many are sung as one (marked ‿).';
Object.entries(HY).forEach(([k, h]) => {
  write('sa_' + k, D.hymns[k][0][0].replace(/[,_·~]/g, ''), 'Hymnus', h.m, h.p, h.c + STR + (k === 'ricci' ? ' No Amen in the book.' : ' Amen: Regulae Cantus, p. 401.'), hymn(k, k, true));
  if (D.hymns[k + '_asc']) write('sa_' + k + '_asc', 'Tu esto nostrum gaudium (tempore Ascensionis)', 'Hymnus', h.m, h.p.replace(/,.*/, '') + ' (text)', 'The two strophes of the time of the Ascension, set to the notes of the hymn on the same page.' + STR, hymn(k, k + '_asc', false));
});
// ---------------------------------------------------------------- the responsories and antiphons
const PIECES = {
 vosestis: ['Vos estis lux mundi', 'Responsorium', 1, 'pp. 111-112, toni j', 'Compared with op/6716 (Antiphonarium 1933, p. 29*): the same notes. Flats again at (dh/ig) and at edátis (the flats of their staves still hold); a natural at -én- (its staff has no flat).',
  '(c4) VOS(d) e(d)stis(dfd/dc) (::) lux(f!gh) (;4) mun(ixhvGF/ghg/hi)di,(h) (;) di(fg)cit(gf/fvED;2fgfgFE) (;2) Dó(ed)mi(de/fef)nus,(ed) *(::) Qui(e) in(ggh) pa(d)ti(e)én(iygh!ivHGh;ji/jkJIHi)ti(g)a(ge) (;4) ve(g!hi)stra(h) (;) pos(hj/jk)si(gh)dé(hvGF)bi(ed/ef)tis(ed) (;) á(d)ni(dh)mas(ixhiGF/gh) (;) (dh/ixig/ge;2ge/fd/evDC;2eg!hv) (;) ve(evDC//d!ef)stras.(ed) (::) ' +
  '<sp>V/</sp>. Et(e!gh) (;4) e(h)go(h) (;4) di(h)spó(h)no(h) vo(gh)bis(g) (;) si(g)cut(g) di(g)spó(g)su(g)it(g) (;4) mi(gh)hi(g) (;) Pa(h)ter(gf) me(gh)us(gh) (;4) re(ixhih)gnum,(h) (:) ut(f) e(g)dá(ixh!ij)tis(h) (;3) et(g) bi(g)bá(gh)tis(g) (;) su(h)per(gf) men(gh)sam(gh) (;4) me(ixhih)am(h) (;) in(hvGFEDC) (;2) re(e)gno(gh) (;4) me(efd)o.(d) *(::) Qui(e) in.(ggh) (::)'],
 beati: ['Beati eritis', 'Antiphona', 1, 'pp. 112-113, toni j', 'Compared with op/6750 (Antiphonarium 1933, p. 33*): the same notes. The flat is printed.',
  '(f3) BE(e)á(f)ti(h) (::) é(hg)ri(fg)tis(fe) (;) cum(kxhi/jk) vos(j) (;6) ó(ji)de(hg)rint(hiHG) hó(f)mi(ef)nes,(f) (:) et(f) cum(f/ihi) se(f)pa(fi)rá(h)ve(hg)rint(fe) vos,(e!fg/gf) (;) et(e) ex(f)pro(hg)brá(fg)ve(fe)rint,(e) (;) et(g) e(fe)jé(f)ce(f)rint(gh) (;4) no(i)men(ij) ve(ivHG)strum(f) (;4) tam(h)quam(h) ma(gvFE)lum(e) (;) pro(e)pter(ef) Fí(fe)li(g)um(hg) hó(f)mi(ef)nis:(f) (:) ' +
  'gau(hj)dé(j)te(i) (;3) et(hg) ex(hi)sul(hg)tá(fg)te;(fe) (:) ec(g)ce(fe) e(fg)nim(f) (;) mer(hg)ces(h) ve(ij)stra(ijIHGFE) (;) mul(h)ta(ih) est(gf) (;4) in(ghg) cæ(f)lo.(f) (::)'],
 gloriosus: ['Gloriosus Dei amicus', 'Responsorium', 1, 'pp. 113-114, toni j', 'Compared with op/5106 (Antiphonarium 1933, p. 45*): the same notes but at N., where that file has a note less at the end. The natural at confes- is printed. Flat again at túris (the flat of its staff still holds).',
  '(c4) GLO(d)ri(d)ó(fgf)sus(d/efED/dc) (::) De(ixfg/hi)i(h) (;4) a(ghg)mí(fe/fg)cus(f!ghg) (;) <i>N.</i>(c!df/gvFED/cd/d) (:) Je(dh)su(hg) (;4) Dó(ixhvGF/ghg/hi)mi(h)ni(h) (;) con(hk)fes(iykj/jvIH;g/igh)si(d)ó(e!fg)ne(efd) (;2) fun(cd)dá(de/fef)tus,(ed) (:) in(df/gh)ter(fvED) (;1) tor(d>)men(f!gh)tó(hvGFg)rum(f) (;) sup(fh)plí(hg)ci(fvED)a(d/fd/dc) (;) ste(cd//f!gh)tit(gf) (;4) im(f)per(f!gh>)tér(fvED)ri(cd)tus:(d) *(::) ' +
  'Ac(hgh) de(jk)mum(k) (;3) tri(g)um(hj)phá(jvIHi)li(gh) (;) mor(hg/hvGF)te(ed) (;2) in(cd)sí(de/fef)gnis,(ed) (:) cæ(de/fg)los(gf) (;4) pe(fe)tí(ghg/hvGFg)vit(gf) (;) sán(ixhiHG/egFED;2ce/g/gf~)gui(gh)ne(h) (;) lau(h)re(hg/hf;4gvFE)á(de/fef)tus.(ed) (::) ' +
  '<sp>V/</sp>. Fe(h)lí(h)ci(hghg/gf) (;4) com(g)mér(gh)ci(g)o(g) (;) pro(g) ter(g)ré(hf)nis(gh) (;3) cæ(gh)lé(h)sti(ixhih)a,(h) (:) pro(gf) per(gh)i(hg)tú(ixhi)ris(h) (;) æ(h)tér(hghg)na(gf) (;4) com(f!gh)mú(hvGFE/gh)tans.(gf) *(::) Ac(hgh) de(jk)mum.(k) (::)'],
 hicest: ['Hic est vere Martyr', 'Antiphona', 7, 'p. 114, toni vij', 'Compared with op/4941 (Antiphonarium 1933, p. 50*): the same notes.',
  '(c3) HIC(e) est(e) ve(g)re(h) (::) Mar(ij)tyr,(i) (;) qui(i) pro(i) Chri(j)sti(k) nó(l)mi(kj)ne(i) (;) sán(j)gui(i)nem(gh) su(ih)um(f) fu(e)dit:(e) (:) qui(f) mi(h)nas(h) jú(h)di(h)cum(h) non(h) tí(f)mu(h)it,(g) (;) nec(g) ter(h)ré(ij)næ(i) di(h)gni(h)tá(hg)tis(f) (;4) gló(e)ri(f)am(g) quæ(f)sí(e)vit,(e) (:) sed(f) ad(d) cæ(f)lé(h)sti(g)a(f) re(i)gna(e) (;) fe(g)lí(i)ci(hf)ter(g) per(f)vé(e)nit.(e) (::)'],
 laverunt: ['Laverunt stolas suas', 'Responsorium', 7, 'pp. 114-115, toni vij', 'Compared with op/6297 (Antiphonarium 1933, p. 59*): the same notes. At fecé- the page of 1913 prints the oblique stroke without the note above its end: that note (the last of kjk) is given from the edition of 1930 (p. 115), as in 1933.',
  '(c3) LA(ef)vé(e/df;4hi/jhi;ef/hg;4hvGFE)runt(e) (::) sto(fe)las(de) su(ef/hfg)as,(fe) (:) et(i) cán(h)di(i)das(i) (;6) e(ik)as(kj) (;6) fe(hi)cé(ij/kjk)runt(ji) *(::) In(i) sán(li;6jkJIHi;li;6jkJIHi:ei!jvIH;4hvGFE)gui(fe)ne(de) (;) A(ef/hfg)gni.(fe) (::) ' +
  '<sp>V/</sp>. I(ef!hvFDe;h!iji)sti(hi) sunt,(i) (:) qui(i) ve(h)né(gf;4hi)runt(hvGFE) (;4) ex(ef) ma(e)gna(d) (;) tri(d)bu(fh)la(hg)ti(fe)ó(fge)ne,(e) (:) et(ih~) la(f)vé(hg;4hi)runt(ie) (;2) sto(fe)las(de) (;) su(ef/hfg)as.(fe) *(::) In(i) sánguine.(li) (::)'],
 gaudent: ['Gaudent in caelis', 'Antiphona', 6, 'p. 115, toni vj', 'Compared with op/5590 (Antiphonarium 1933, p. 64*): the same notes.',
  '(c2) GAU(f)dent(f) (::) in(gh) cæ(fvDCf)lis(f) (;4) á(fg)ni(f)mæ(gh) san(gh>)ctó(fgf)rum,(f) (:) qui(f) Chri(fc)sti(f) (;4) ve(gi)stí(ih)gi(gh)a(hvGFE) sunt(g) se(ghg)cú(f)ti:(f) (:) et(f) qui(fc)a(fg) (;) pro(f) e(hi)jus(j) (;6) a(i)mó(ih)re(gf) (;) sán(g)gui(fi)nem(ih) (;4) su(gvFE)um(g) fu(ghg)dé(f)runt,(f) (:) íd(f)e(gh)o(hg) (;4) cum(i) Chri(ih)sto(gf) (;) re(g)gná(f!gh)bunt(hvGFE) (;4) in(g) æ(ghg)tér(f)num.(f) (::)'],
 sancte: ['Sancte N., Christi Confessor', 'Responsorium', 2, 'pp. 115-116, toni ij', 'Compared with op/6075 (Antiphonarium 1933, p. 73*): the same notes. At the end both editions (1913, 1930) print the notes of Et a third too low (dcdfefg on the staff): here as at the first Et.',
  '(f3) SAN(f/fvEC/ef~)cte(f) (::) <i>N.,</i>(fg/hi;6ivHGF;2eg/hf/ef/f) (:) Chri(fvEC)sti(ef) (;) Con(fg/hi/ivHGFE;2ghf)fés(ef)sor,(f) (:) au(fj/jvIHGF;4g!hi)di(hg) (;) ro(ef)gán(f)tes(eh) (;4) sér(hiHGF/gf)vu(ef)los:(f) *(::) Et(fe/fh/g!hi) (;6) im(ij)pe(hi)trá(ih)tam(g!hi) (;6) cæ(ivHF)li(gvFE)tus(e) (;) tu(gf) de(hig/hvGFEf)fer(f) (;) in(hg)dul(hih~)gén(gf;4ghGF/gf)ti(ef)am.(f) (::) ' +
  '<sp>V/</sp>. O(fg) san(gf/f)cte(e) (;1) <i>N.,</i>(fg/h/gf/f) (;) si(hg)dus(hi) áu(gh)re(gf)um,(f) (:) Dó(gh/ij)mi(i)ni(ivHG) (;4) grá(gi)ti(hg)a,(gfgf/fe) (:) ser(gf~)vó(fh)rum(g!hi) (;4) gé(gh)mi(gf)tus(f) (;) só(fg)li(gf)ta(ef) (;4) sús(g!hi/ivHG)ci(hg)pe(fg) (;) cle(g)mén(gf/f)ti(ef)a.(f) *(::) Et.(fe/fh/g!hi) (::)'],
 confessor: ['Confessor Domini', 'Antiphona', 1, 'pp. 116-117, toni j', 'Compared with op/7239 (Antiphonarium 1933, p. 79*): the same notes. A natural at vi- (its staff has no flat).',
  '(c4) CON(dc)fés(d)sor(fe) (::) Dó(de)mi(dc)ni(c) (;) <i>N.,</i>(f/ixfg/hi/h/h) (:) ad(h)stán(h)tem(g) ple(h)bem(gf) (;4) cor(ghg)ró(f)bo(fe)ra(dc) (;) san(g)cta(f!ghGFg) (;) in(c)ter(d)ces(fe)si(fgFE)ó(d)ne:(d) (:) ut,(hg) qui(h) vi(iyji)ti(jk)ó(ji)rum(hg) (;) pón(hg)de(i)re(ji) pré(h)mi(gh)mur,(h) (;) be(h)a(hk)ti(j)tú(j)di(ji)nis(hi) tu(h)æ(g) (;) gló(ik)ri(i)a(ji) sub(h)le(gh)vé(h!ijh)mur,(h) (:) et(hg) te(hg) du(fe)ce(dc) (;) æ(g)tér(g)na(f) præ(gh)mi(gf)a(fg) (;) con(cd)se(fgFE)quá(d)mur.(d) (::)'],
 regnum: ['Regnum mundi', 'Responsorium', 5, 'p. 117, toni v', 'Compared with op/6544 (Antiphonarium 1933, p. 88*): the same notes. Flat again at ornátum, Dómini, Jesu, vidi, quem amávi (the flats of their staves still hold).',
  '(c3) RE(d)gnum(fh) (::) mun(hvFEh)di(ih) (;) et(hi/jkJIH) (;4) o(gxg)mnem(hiHF) (;) or(gxg)ná(f)tum(gxgh) (;4) sæ(gxgf)cu(ed)li(ef) (;2) con(ef>)tém(ded)psi(d) (:) pro(d)pter(d) a(d)mó(d)rem(fh) (;4) Dó(gxhg)mi(hvGF)ni(ef) (;4) me(gxfgFE/fd)i(d) (;) Je(gxhg)su(hih) Chri(f)sti:(f) *(::) Quem(hi/jkJIH) (;4) vi(gxhhg)di,(f) (;) quem(gxgf~) a(gxgh)má(gxfgFE)vi,(d) (;) in(f) quem(fe) cré(f)di(e)di,(dc) (;) quem(ef) di(ef)lé(ded)xi.(d) (::) ' +
  '<sp>V/</sp>. E(d)ru(fh)ctá(hvFEh)vit(ih) (;) cor(hi/jk) me(jvIH)um(h) (;) ver(kj~)bum(ij) bo(jvIH)num,(h) (:) di(d)co(fh) (;4) e(hvFEh)go(ih) (;) ó(gxfh;4hvGF)pe(g)ra(e) (;2) me(d)a(ef) (;1) Re(ded)gi.(d) *(::) Quem.(hi/jkJIH) (::)'],
 ista: ['Ista est virgo sapiens', 'Antiphona', 8, 'p. 160, toni viij (p. 117: ut infra)', 'The same notes as the piece velista of tools/rites/chant.py (this page) and op/6853 (Antiphonarium 1933, p. 94*); the strokes measured again.',
  '(c3) I(efe)sta(de) est(e) (::) vir(hg~)go(f) sá(hg)pi(fe)ens,(e) (;) quam(df) Dó(h)mi(hi)nus(i) (;6) vi(iji)gi(h)lán(hg)tem(fe) in(de)vé(e)nit:(e) (:) quæ(h) ac(i)cép(j)ta(i) lám(j)pa(hg)de(f) (;) sump(i)sit(e) se(fg)cum(f) ó(e)le(de)um,(e) (:) et(e) ve(fgf)ni(e)én(fe~)te(d) (;4) Dó(gxf!gh)mi(gvFE)no(ef) (;) in(e)tro(b)í(de)vit(ed) (;1) cum(df) e(hig/hvFED)o(f) (;) ad(fgf) núp(e)ti(de)as.(e) (::)'],
 fallax: ['Fallax gratia', 'Responsorium', 6, 'pp. 117-118, toni vj', 'Compared with op/Nc155c (Nocturnale, not the Processionarium): that file has another end of laudábitur (four notes less). Flats again at vana and at the first Múlier (the flats of their staves still hold); a natural at suárum (its staff has none).',
  '(c2) FAL(exf/fvEDe!fg)lax(f) (::) grá(fg/hi)ti(hvGF)a,(f) (;) et(ghf) va(exd!ef)na(fgf) est(f) (;4) pul(f!ghg)chri(f)tú(exef)do:(f) *(::) Mú(ivHG/hvGF)li(exef)er(f) (;4) ti(f!gh)mens(ih) De(gf)um(f) (;) i(fh/ijIH)psa(gf) (;4) lau(ivHGh/jf;4ivHGh;fhGF)dá(exd!ef)bi(gf)tur.(f) (::) ' +
  '<sp>V/</sp>. Da(f)te(f) e(f!gi)i(ih;6ivHG/hg) (;) de(i) fru(hi/jk)ctu(j) (;) má(j)nu(jvIH)um(i) (;6) su(ghg)á(eyfe/gh)rum:(gf) (:) et(c) lau(d)dent(f) e(f)am(f) in(f) por(fg)tis(f) (;4) ó(ghf)pe(fe)ra(f!gi) (;) e(ig/hiHG)jus.(ghGF/gf) *(::) Mú(ivHG/hvGF)li(exef)er.(f) (::)'],
 veni: ['Veni electa mea', 'Antiphona', 6, 'p. 118, toni vj', 'Compared with GregoBase 18467 (Antiphonarium 1933, p. 105*): the same notes.',
  '(c4) VE(f)ni(efd/dc) (::) e(gf)lé(g)cta(ghg) me(f)a,(f) (;) et(f!ghg) po(ixi)nam(ih) (;4) in(g) te(gf) thro(g)num(ghg) me(f)um:(f) (:) qui(f)a(f) con(g)cu(f)pí(f)vit(efd~) rex(dc) (;) spé(gf)ci(g)em(ghg) tu(f)am.(f) (::)'],
 congregati: ['Congregati sunt', 'Responsorium', 1, 'pp. 118-119, toni j', 'Compared with op/J2-255-2 (Antiphonarium 1862): not the same in every place (illos, Dómine); the page of 1913 is followed, and the edition of 1930 (pp. 119-120) agrees with it. The flat at -gá- and the natural at nostri are printed. Flat again at eos (the flat of its staff still holds).',
  '(c4) CON(c)gre(d)gá(ixed/hi)ti(h) sunt(h) (::) in(h)i(hg)mí(h)ci(hg) (;4) no(hg)stri,(iyghj/jv/hih) (;) et(fh) glo(hvGF)ri(gh)án(gf~)tur(fg!hvGFE/fvED/ed) (;) in(fe) vir(fg)tú(gf)te(ef/ghf/gvFE) (;2) su(de/fef)a:(ed) (:) cón(dgf/gh)te(g)re(g) (;4) for(g)ti(gh)tú(h/hg)di(f)nem(f!gh/hg) (;4) il(g)ló(h)rum(g) (;) Dó(jij)mi(jh/jgh)ne,(gf) (:) et(f) di(ghg)spér(hg)ge(fg) (;4) il(ixgiHG/hi)los:(hg) *(::) ' +
  'Ut(f) co(gh)gnó(hg/hfg)scant,(fgFD) (;) qui(fe)a(f) non(ghf) est(fe) (;4) á(f!gh)li(hvGFE/fgfg)us,(gf) (;) qui(h) pu(gf)gnet(g) pro(f) no(fe)bis,(d) (;) ni(fe)si(fg) tu,(dc;1f/fgf/fvED) (;) De(ed)us(cd) (;2) no(de/fef)ster.(ed) (::) ' +
  '<sp>V/</sp>. Di(h)spér(h)ge(hghg/gf) (;4) il(gh)los(g) (;4) in(g) vir(hf)tú(gh)te(gh) tu(ixhih)a:(h) (:) et(gf) de(gh)pó(h)ne(hg) e(ixhi)os,(h) (;) pro(h)té(h)ctor(h) no(hghg)ster,(gf) (;3) Dó(f!gh)mi(hvGFE/gh)ne.(gf) *(::) Ut(f) co(gh)gnó(hg/hfg)scant.(fgFD) (::)'],
};
Object.entries(PIECES).forEach(([k, [name, part, mode, p, c, g]]) => write('sa_' + k, name, part, mode, p, c, g));
// ---------------------------------------------------------------- the Te Deum: the verses of tools/rites/chant.py (td13: this book, pp. 120-123, read there from three books), numbered as the page numbers them
const TD = JSON.parse(fs.readFileSync(path.join(R, 'data', 'rites', 'chant.json'), 'utf8')).td13.v;
let td = []; TD.forEach(v => { td.push(v); });
const san = td.findIndex(v => /^\s*San\(ghj\)ctus/.test(v));   // verses 5, 6, 7 stand on one line there
const p5 = td[san].split(/\s*\(::\)\s*/).filter(Boolean); td.splice(san, 1, ...p5.map(x => x + ' (::)'));
if (td.length !== 31) { console.error('TE DEUM verses', td.length); process.exitCode = 1; }
const num = (a, b) => (a > 1 ? '(c4) ' : '') + td.slice(a - 1, b).map((v, i) => (a + i > 1 ? (a + i) + '. ' : '') + v.trim()).join(' ');
const TC = 'The notes and strokes of td13 in tools/rites/chant.py: read there note by note from this book (pp. 120-123), the edition of 1930 (pp. 120-124) and the Antiphonarium of 1933 (pp. 140*-143*), the same notes in all three. The numbers of the verses are those of the page.';
write('sa_tedeum1', 'Te Deum (1-21)', 'Hymnus', 4, 'pp. 120-122, toni iv', TC, num(1, 21).replace('Te(e) De(gh)um(h)', 'TE(e) De(gh)um(h)'));
write('sa_tedeum2', 'Te Deum (22)', 'Hymnus', 4, 'p. 122, toni iv', TC, num(22, 22));
write('sa_tedeum3', 'Te Deum (23-31)', 'Hymnus', 4, 'pp. 122-123, toni iv', TC, num(23, 31));
// ---------------------------------------------------------------- the versicles and prayers, to the tones of the Regulae Cantus (the same rules as in gen_tones.js)
const lastAcc = s => { let a = -1; s.forEach((x, i) => { if (x.acc) a = i; }); return a < 0 ? Math.max(0, s.length - 2) : a; };
const render = (s, f) => s.map((x, i) => x.t + '(' + f(i) + ')' + (x.last ? ' ' : '')).join('').trim();
const clean = t => t.replace(/\s*†/g, '');
const recto = t => render(analyse(clean(t)), () => 'h');
const flex = t => { const s = analyse(clean(t)), A = lastAcc(s); return render(s, i => i > A ? 'f' : 'h'); };
const metrum = t => { const s = analyse(clean(t)), A = lastAcc(s); let k = 2; if (A >= 4 && !s[A - 3].acc && s[A - 4].acc && s[A - 4].word === s[A - 3].word && s[A - 3].word === s[A - 2].word) k = 3; return render(s, i => i >= A ? 'h' : i === A - 1 ? 'f' : i >= A - k ? 'g' : 'h'); };
const allel = t => recto(t.replace(/\.$/, ',')) + ' (,) ' + flex('allelúia.');   // the short stroke before alleluia, p. 396
const VT = 'Versicle: Regulae Cantus, Art. II § IV 3° (pp. 395-396, Versiculi ... in Processionibus): tenor h, the syllables after the last accent fall to f, where the page has the sign of the flexa. As tone_salve_dominice.';
const OT = 'Prayer: Regulae Cantus, Art. III § III (pp. 407-408, Orationes ad Horas, et quotiescumque aliquae aliae Orationes quae non sunt de corpore Officii et Missae cantandae fuerint): the flexa and the metrum where the page has their signs. As tone_salve_dominici.';
Object.entries(D.prayers).forEach(([k, p]) => {
  const r = p.r || 'Ut digni efficiámur promissiónibus Christi.';
  let g = '(f3) <sp>V/</sp>. ' + flex(p.v) + ' (::) <sp>R/</sp>. ' + flex(r) + ' (::)';
  if (p.tp) g += ' <i>T. P.</i>(::) <sp>V/</sp>. ' + allel(p.v) + ' (::) <sp>R/</sp>. ' + allel(r) + ' (::)';
  write('tone_sa_' + k + '_v', p.v, 'Versiculus', '', p.p + ' (text)', VT + (p.tp ? ' T. P.: with the alleluia, as the edition of 1930 prints this versicle, sung as in the example on p. 396.' : ''), g);
  g = '(f3) O(h)ré(h)mus.(f) (::) ';
  p.o.forEach((t, i) => { g += i === p.o.length - 1 ? flex(t) + ' (::) ' : /†$/.test(t) ? flex(t) + ' (:) ' : metrum(t) + ' (:) '; });
  write('tone_sa_' + k + '_o', p.o[0].replace(/ †$/, '').split(',')[0] + ' (oratio)', 'Oratio', '', p.p + ' (text)', OT, g + '<sp>R/</sp>. A(g)men.(h) (::)');
});
console.log('hymns', Object.keys(HY).length, 'pieces', Object.keys(PIECES).length, 'prayers', Object.keys(D.prayers).length);
