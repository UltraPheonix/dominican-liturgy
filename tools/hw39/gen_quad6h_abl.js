#!/usr/bin/env node
/* Maundy Thursday 1939, the washing of the altars (Quad6h_abl.src; task W-B3, items 20+): the versicles and prayers
   "Antiphonæ, Versiculi et Orationes in Altarium ablutione cantandæ" of the Officium Triduo ante Pascha O.P. (1927),
   pp. 93-111, set to the Dominican tones of the Processionarium O.P. (1913).
   - Versicles: Regulae Art. II § IV 3° (Proc. pp. 395-396: "... et in Processionibus, et quotiescumque dicitur V. a
     Sacerdote"): tenor h, the syllables after the last accent fall to f. The Triduum prints every ℣ and ℟ here with the
     flexa sign at its end (‡). Where it prints "etc." the ℟ is the .src's (Ut digni efficiámur ... as printed in full
     on p. 95).
   - Prayers: tone III (Proc. pp. 407-408, "aliae Orationes quae non sunt de corpore Officii et Missae"), with Orémus
     (the book prints "Orémus ‡" before each). The book points each prayer for singing (‡ = flexa, ":" = metrum); the
     marks were OCR'd from the 300-dpi scan and every page was then read by eye (2 Dec 2026); the pointed texts are
     tools/hw39/abl_pointing.json (key = the prayer's line in Quad6h_abl.src). The book abbreviates the conclusions; they
     are written out in the short form the same book prints in full: "Per Christum Dóminum nostrum ‡ ℟. Amen." (p. 112,
     and here pp. 97, 103, 109), "Qui vivis et regnas per ómnia sǽcula sæculórum ‡" (pp. 74, 121).
   The commons with "N." (lines 276, 285, 303, 309, 320, 326, 332): see NAMED below (the name box of js/hwnames.js).
   node tools/hw39/gen_quad6h_abl.js [--write] [--insert]   SHOW=1 prints the gabc */
'use strict';
const fs = require('fs'), path = require('path');
const SITE = path.resolve(__dirname, '..', '..'), HW = __dirname, SRC = path.join(HW, 'Quad6h_abl.src');
globalThis.window = globalThis; globalThis.self = globalThis;
require(path.join(SITE, 'js/psalm.js')); require(path.join(SITE, 'js/mtones.js')); require('./tonepunct.js');   // keep the Missal's ' :' under the notes (Holy Week QC)
const T = globalThis.OPMassTones, P = globalThis.OPPsalm;
const args = process.argv.slice(2), WRITE = args.includes('--write'), INSERT = args.includes('--insert');
const toI = g => g.replace(/j/g, 'i').replace(/J/g, 'I');
const nrm = w => w.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/j/g, 'i').replace(/æ/g, 'ae').replace(/œ/g, 'oe');
const wl = t => (t.match(/[A-Za-zÀ-ÿæœǽÆŒǼ]+/g) || []).map(nrm);
const PT = JSON.parse(fs.readFileSync(path.join(HW, 'abl_pointing.json'), 'utf8'));
// The commons with "N." (Triduum pp. 109-111, each read on the 300-dpi scan; abl_pointing.json lacks the flexa after
// "confidéntem" of p. 109, written here as printed): Joseph, 2 Dec 2026, "the saint of the chosen House's altars where known,
// otherwise a name box (the name typed in fills text and chant)". No House has altar data yet, so js/hwnames.js puts a
// name box beside each: the gabc carries "N.(h)" on the tenor (never at a cadence in these prayers), which the page
// replaces with the typed name, one syllable per note on the tenor. The book's alternatives in brackets are separate
// files, chosen beside the box: "-pl" (vel Apostolórum tuórum NN. patrocíniis), "-pt" (atque Pontíficis / atque
// Pontífice, si fuerit Pontifex). The base file sings the text without the bracketed words.
const NAMED = {
  276: {'': 'Prótege, Dómine, pópulum tuum: et Apóstoli tui N patrocínio confidéntem ‡ perpétua defensióne consérva: Per Christum Dóminum nostrum.',
        pl: 'Prótege, Dómine, pópulum tuum: et Apostolórum tuórum N patrocíniis confidéntem ‡ perpétua defensióne consérva: Per Christum Dóminum nostrum.'},
  285: {'': 'Adésto, Dómine, supplicatiónibus nostris: ut qui ex iniquitáte nostra reos nos esse cognóscimus ‡ beáti N Mártyris tui intercessióne liberémur: Per Christum Dóminum nostrum.',
        pt: 'Adésto, Dómine, supplicatiónibus nostris: ut qui ex iniquitáte nostra reos nos esse cognóscimus ‡ beáti N Mártyris tui atque Pontíficis intercessióne liberémur: Per Christum Dóminum nostrum.'},
  303: {'': 'Exáudi, Dómine, preces nostras: et interveniénte beáto N Confessóre tuo ‡ supplicatiónes nostras placátus inténde: Per Christum Dóminum nostrum.',
        pt: 'Exáudi, Dómine, preces nostras: et interveniénte beáto N Confessóre tuo atque Pontífice ‡ supplicatiónes nostras placátus inténde: Per Christum Dóminum nostrum.'},
  309: {'': 'Deus, qui pópulo tuo ætérnæ salútis beátum N minístrum tribuísti: præsta, quǽsumus, ut quem Doctórem vitæ habúimus in terris ‡ intercessórem habére mereámur in cælis: Per Christum Dóminum nostrum.'},
  320: {'': 'Indulgéntiam nobis, quǽsumus, Dómine, beáta N Virgo et Martyr implóret: quæ tibi grata semper éxstitit ‡ et mérito castitátis, et tuæ professióne virtútis: Per Christum Dóminum nostrum.'},
  326: {'': 'Exáudi nos, Deus salutáris noster: ut sicut de beátæ N Vírginis tuæ commemoratióne gaudémus ‡ ita piæ devotiónis erudiámur afféctu: Per Christum Dóminum nostrum.'},
  332: {'': 'Tuórum corda fidélium, Deus miserátor, illústra: et beátæ N précibus gloriósis fac nos próspera mundi despícere ‡ et cælésti semper consolatióne gaudére: Per Christum Dóminum nostrum.'}};
const namedG = t => {
  const g = T.orationProc(t.replace(/\s*‡/g, ';'), {tone: 'hours', dv: false, oremus: true, pointing: 'book'});
  if ((g.match(/ N\(h\) /g) || []).length !== 1) throw new Error('placeholder: ' + t.slice(0, 40));
  return g.replace(/ N\(h\) /, ' N.(h) ');
};
// St Vincent (line 186, p. 103) ends "... in cælis: Christum Dóminum nostrum ‡": not a slip, the Missal prints the same
// collect so (App. p. 133*, the blessing of the cincture: "... in cælis Christum Dóminum nostrum. ℟. Amen."; the Mass of 5 April, p. 408:
// "... in cælis: Dóminum nostrum Jesum Christum..."), Christ being the Judge he announced. Sung with the short
// conclusion's notes (nos(h)trum(f), ℟. Amen, Proc. p. 408), without "Per".
const CONC = {'Per Christum': 'Per Christum Dóminum nostrum.', 'Per Christum Dóminum nostrum': 'Per Christum Dóminum nostrum.',
  'Per eúndem Christum': 'Per eúndem Christum Dóminum nostrum.', 'Qui vivis': 'Qui vivis et regnas per ómnia sǽcula sæculórum.',
  'Christum Dóminum nostrum': 'Per Christum Dóminum nostrum.'};

function noPer(c, g) {
  if (c !== 'Christum Dóminum nostrum') return g;
  if (!/ Per\(h\) Chris\(h\)tum\(h\) Dó\(h\)mi\(h\)num\(h\) nos\(h\)trum\.\(f\) \(::\) <sp>R\/<\/sp>\. A\(g\)men\.\(h\) \(::\)$/.test(g)) throw new Error('Vincent ending');
  return g.replace(/ Per\(h\) Chris\(h\)tum/, ' Chris(h)tum');
}
function vflex(t) {
  const s = P.analyse(t); let A = -1; s.forEach((x, i) => { if (x.acc) A = i; });
  if (A < 0) A = Math.max(0, s.length - 2);
  return s.map((x, i) => x.t + '(' + (i > A ? 'f' : 'h') + ')' + (x.last ? ' ' : '')).join('').trim();
}
// the line numbers (keys of abl_pointing.json, HELD) count the .src WITHOUT this generator's own G: lines, so a re-run
// after --insert still finds them; --insert rewrites the file once, putting each G: line just above its own T line.
const OWN = /^G: op-hw-quad6h-a[ov]\d/;
const L = fs.readFileSync(SRC, 'utf8').split('\n').filter(l => !OWN.test(l));
const GL = {};
let altar = '', page = 93;
const items = [];
let nv = 0, no = 0;
L.forEach((l, i) => {
  if (l.startsWith('F: Ad ')) altar = l.slice(3).split('|')[0].trim();
  const m = /^T: \{℣\.\} (.*?) \{℟\.\} (.*)$/.exec(l);
  if (m) {
    nv++;
    items.push({id: 'op-hw-quad6h-av' + String(nv).padStart(2, '0'), line: i + 1, at: l, kind: 'v', altar,
      name: '℣. ' + m[1].replace(/\.$/, '') + ' (' + altar + ')', short: '℣. ' + m[1].replace(/\.$/, '') + ' ℟. ' + m[2].replace(/\.$/, ''), g: '(f3) <sp>V/</sp>. ' + vflex(m[1]) + ' (::) <sp>R/</sp>. ' + vflex(m[2]) + ' (::)'});
  }
  if (l.startsWith('T: ^') && L[i - 2] === 'L: Orémus') {
    no++;
    const k = i + 1, id = 'op-hw-quad6h-ao' + String(no).padStart(2, '0');
    if (NAMED[k]) {
      // the .src words without the bracketed alternatives, and with N. for N, must be the base text's
      const base = NAMED[k][''], src0 = l.slice(4).replace(/\s*\([^)]*\)/g, '').replace(/\s*Per Christum( Dóminum nostrum)?\.?$/, '');
      const a = wl(src0), b = wl(base.replace(/:?\s*Per Christum Dóminum nostrum\.$/, '')), x = a.findIndex((w, j) => w !== b[j]);
      if (a.length !== b.length || x >= 0) throw new Error(k + ': words differ at ' + x + ': ' + a.slice(x, x + 3) + ' | ' + b.slice(x, x + 3));
      const vars = Object.keys(NAMED[k]).filter(v => v);
      vars.forEach(v => wl(NAMED[k][v].replace(/:?\s*Per Christum Dóminum nostrum\.$/, '')).forEach(w => { if (!wl(l).includes(w)) throw new Error(k + ' ' + v + ': ' + w + ' not in the .src'); }));
      const short = base.split(' ').slice(0, 4).join(' ').replace(/[,:;]$/, '');
      items.push({id, line: k, at: l, kind: 'o', altar, named: true, name: 'Orémus. ' + short + ' ... (' + altar + ')', short: 'Orémus · ' + short + ' ... (N.: the name typed in the box)',
        g: namedG(base), vars: vars.map(v => ({v, g: namedG(NAMED[k][v])}))});
      return;
    }
    const pt = PT[k]; if (!pt) throw new Error('no pointing for line ' + k);
    const cm = /\s*(Per Christum Dóminum nostrum|Per Christum|Per eúndem Christum|Qui vivis|Christum Dóminum nostrum)$/.exec(pt);
    if (!cm) throw new Error('conclusion ' + k);
    const src = l.slice(4).replace(/\s*(Per (eúndem )?Christum( Dóminum nostrum)?|Qui vivis|Christum Dóminum nostrum)\.?$/, '');
    const a = wl(src), b = wl(pt.slice(0, cm.index)), x = a.findIndex((w, j) => w !== b[j]);
    if (a.length !== b.length || x >= 0) throw new Error(k + ': words differ at ' + x + ': ' + a.slice(x, x + 3) + ' | ' + b.slice(x, x + 3));
    const text = pt.slice(0, cm.index) + ' ' + CONC[cm[1]];
    items.push({id, line: k, at: l, kind: 'o', altar, name: 'Orémus. ' + text.split(' ').slice(0, 4).join(' ').replace(/[,:;]$/, '') + ' ... (' + altar + ')', short: 'Orémus · ' + text.split(' ').slice(0, 4).join(' ').replace(/[,:;]$/, '') + ' ...',
      g: noPer(cm[1], T.orationProc(text.replace(/\s*‡/g, ';'), {tone: 'hours', dv: false, oremus: true, pointing: 'book'}))});
  }
});
const VT = 'the Dominican tone of the Versicles, Regulae Art. II § IV 3° (Processionarium O.P. (1913), pp. 395-396: "Subscripto modo dicantur Versiculi ad Memorias et ante Laudes, et in Processionibus, et quotiescumque dicitur V. a Sacerdote"): tenor h, the syllables after the last accent fall to f, as the printed example Dignáre me laudáre te, Virgo sacráta';
const OT = 'the Dominican tone of the Orations at the Hours and of "aliae Orationes quae non sunt de corpore Officii et Missae" (Processionarium O.P. (1913), pp. 407-408), Orémus h h f, flexa at the book\'s sign, metrum at its colon, the short conclusion with its flexa (nos(h)trum(f), sæculó(h)rum(f))';
for (const it of items) {
  const head = ['name:' + it.name.replace(/;/g, ',') + ';', 'office-part:' + (it.kind === 'v' ? 'Versiculus' : 'Oratio') + ';',
    'occasion:Feria V in Cena Domini, ad altaria abluenda (Officium Triduo ante Pascha O.P. 1927, pp. 93-111);',
    'book:set to ' + (it.kind === 'v' ? VT : OT).replace(/;/g, ',') + ', text and pointing of the Officium Triduo ante Pascha O.P. (1927), pp. 93-111;',
    'commentary:Triduum p. 87: the Candle-bearers say the versicle and the Prior the prayer "voce mediocri (in qua totum hoc Officium fieri debet)", sung in its proper tone by Joseph\'s ruling ("sine nota" / low voice keeps the tone, with the rubric above).' + (it.kind === 'o' ? ' The book prints "Orémus ‡" before each prayer.' : ' The book prints the flexa sign at the end of each ℣ and ℟.') + ';',
    'transcriber:generated by tools/hw39/gen_quad6h_abl.js with OPMassTones (js/mtones.js), Holy Week task W-B3, 2026-12-02;', '%%'].join('\n');
  const g = toI(it.g);
  const nhead = it.named ? head.replace(/\ntranscriber:/, '\ncommentary:"N." is replaced on the page by the name typed in the box beside the prayer (js/hwnames.js), each syllable on the tenor, Joseph 2 Dec 2026.;\ntranscriber:') : head;
  if (WRITE) fs.writeFileSync(path.join(SITE, 'gabc', it.id + '.gabc'), nhead + '\n' + g + '\n');
  if (WRITE && it.vars) it.vars.forEach(x => fs.writeFileSync(path.join(SITE, 'gabc', it.id + '-' + x.v + '.gabc'),
    nhead.replace(/^name:([^;]*);/, 'name:$1 [' + (x.v === 'pl' ? 'plurium Apostolorum' : 'si fuerit Pontifex') + '];') + '\n' + toI(x.g) + '\n'));
  if (process.env.SHOW) console.log(g);
  const gline = 'G: ' + it.id + '|' + it.short + (it.kind === 'v' ? ' · in the tone of the Versicles (Processionarium O.P. 1913, pp. 395-396)' : ' · in the tone of the Orations at the Hours (Processionarium O.P. 1913, pp. 407-408)');
  if (L[it.line - 1] !== it.at) throw new Error(it.id + ': line ' + it.line + ' moved');
  GL[it.line - 1] = gline;
  console.log(it.id + (WRITE ? ' written' : '') + '  before line ' + it.line + '  ' + it.name.slice(0, 70));
}
if (INSERT) {
  const S = fs.readFileSync(SRC, 'utf8').split('\n').filter(l => !OWN.test(l));
  if (S.join('\n') !== L.join('\n')) throw new Error('Quad6h_abl.src changed during the run');
  const out = []; S.forEach((l, j) => { if (GL[j]) out.push(GL[j]); out.push(l); });
  fs.writeFileSync(SRC, out.join('\n'));
  console.log('Quad6h_abl.src: ' + Object.keys(GL).length + ' G: lines in place');
}
