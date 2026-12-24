// node tools/office/hymntones54.js [--list] [--dry]
// The tune of each hymn of the 1954 Office, by the Hour, the season, the rank and the octave: Antiphonarium S.O.P. 1933,
// pp. 14-15, "IX - De tono Hymnorum", with the rubrics at their places (page given with every choice). Writes "ht" into the
// day files: {Hour: [score, mode, page, first letters of the hymn]}; js/office.js sets the page's own strophes under that tune.
// Proper hymns keep the melody printed with them ("numquam mutant suum proprium cantum"; "illum semper retinent") and are not
// touched. Compline (Te lucis) is js/office.js teLucisTune, by the Completorium of 1949.
global.window = {};
var fs = require('fs'), path = require('path'), R = path.join(__dirname, '..', '..');
require(R + '/data/kalendar39.js');
var O = require(R + '/js/orank.js')(window.KAL39, require(R + '/js/mrank.js'));
var LIST = process.argv.indexOf('--list') >= 0, DRY = process.argv.indexOf('--dry') >= 0;
var DIR = R + '/data/office', C = JSON.parse(fs.readFileSync(DIR + '/common.json')); C = C.b || C;
var add = function (d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); };
function easter(y) {
  var a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3),
    h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451);
  return new Date(y, Math.floor((h + l - 7 * m + 114) / 31) - 1, ((h + l - 7 * m + 114) % 31) + 1);
}
var key = function (t) { return t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/æ|ǽ/g, 'ae').replace(/œ/g, 'oe').replace(/j/g, 'i').replace(/[^a-z]/g, ''); };
var plain = function (l) { return l.replace(/<[rnk]>[\s\S]*?<\/[rnk]>/g, '').replace(/<[^>]+>/g, '').trim(); };
// the tunes: key -> [score, mode]
var F = {};
'nat:4 i:7 tdii:4 td:7 d:3 sd:8 cc:8 tri:1 scj:1 spd:7 ros:6 os:1 bvma:1 bvmb:2 alb:8 aug:8 ang:8 mm:2 pb:8 domtr:7 mdol:2 med:8 fra:5 ter:2 ber:6 ck:1 crc:6 tom:1 dom:8'.split(' ')
  .forEach(function (x) { x = x.split(':'); F[x[0]] = ['C49-telucis-' + x[0], x[1]]; });
F.pas = ['C11-telucis-pas', '1']; F.pmt = ['C11-telucis-pmt', '1'];
'vox:1 adc:1 pam:8 pent:7 dom6:2 fer:8 agn:5 ant:7 comp:2 istd:1 isd:1 issd:8 smtd:7 smd:2 ave:1 avesab:7 ecd:4 ecf:4'.split(' ')
  .forEach(function (x) { x = x.split(':'); F[x[0]] = ['A33-hy-' + x[0], x[1]]; });

// feasts whose own hymn is of the metre of the hymns of the Hours: "idemque tonus, nisi aliter notetur, dicitur ad omnes Horas
// Festi, si fuerit ejusdem metri" (p. 15). [title, tune, page of the hymn or of the rubric]
var OWN = [
  [/Margarit(æ|ae) ab Hung/, 'aug', 'Addenda, p. 3'], [/Septem .*Fundator/, 'alb', 'p. 711: ad Horas tono Laudum'], [/Catharin(æ|ae) de Ric/, 'crc', 'p. 715'],
  [/Thom(æ|ae) (de )?Aq/, 'tom', 'p. 722'], [/Compassi/, 'comp', 'p. 614'], [/Agnetis de Monte/, 'agn', 'p. 763'], [/Coron(æ|ae) [Ss]pin/, 'spd', 'p. 770'],
  [/Petri Mart/, 'pmt', 'p. 779'], [/Pii V/, 'ber', 'p. 809'], [/Antonini/, 'ant', 'p. 817'],
  [/(S\. P\. N\.|Sancti Patris Nostri) Dominici|S\. Dominici Conf/, 'spd', 'p. 880'], [/Pretiosissimi Sanguinis/, 'pb', 'p. 854'], [/Mari(æ|ae) Magdalen/, 'mm', 'p. 867'],
  [/Transfiguratio/, 'domtr', 'p. 887'], [/S\. Laurentii Mart/, 'spd', 'p. 894'], [/S\. Hyacinthi/, 'bvma', 'p. 907'],
  [/^S\. (P\. N\. )?Augustini Ep/, 'aug', 'pp. 916, 918: ad Horas tono Laudum'], [/Ros(æ|ae) (a Lima|Liman)/, 'aug', 'p. 927: ad Horas ut in Vesperis'],
  [/Septem Dolor/, 'mdol', 'p. 939: ad Horas ut in Laudibus'], [/Rosari(i|um)/, 'ros', 'p. 952'], [/Angelorum Custodum/, 'ang', 'pp. 962, 964: ad Horas tono Laudum'],
  [/^S\. P\. N\.? ?Francisci/, 'fra', 'p. 967'], [/Ludovici Bertrand/, 'ber', 'p. 980'], [/Teresi(æ|ae) Virg/, 'ter', 'p. 989 (Compl. 1949, pp. 111-112)'],
  [/Christi Regis/, 'ck', 'pp. 998, 1000: ad Horas ut in Laudibus'], [/Omnium Sanctorum O/, 'os', 'p. 1025'], [/Omnium Sanctorum/, 'os', 'p. 1006'], [/Alberti Magni/, 'alb', 'pp. 1035, 1037: ad Horas tono Laudum'],
  [/Mediatric/, 'med', 'Addenda, p. 17']];
// (not the Chairs of S. Peter: pp. 666-667 send Lauds and the Hours to the Common of a Confessor; so the Antiphonary of 1862, t. II p. *24)
var APOST = /\bApp?\.|Apost|Evang|Petri et Pauli|Joannis ante Portam|Petri ad Vincula/;
function isBVM(n) {
  n = n.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/æ/g, 'ae');
  return /B(eatae|\.) ?(M\. ?V\.|Mariae (V\.|Virg|~|$))|Mariae Virgin|Sanctae Mariae (in )?Sabbato|S\. Mariae ad Nives|Immaculat|Nominis Mariae|Domus Lauretan|B\. M\. V\./.test(n) && !/(Matris|Patris|Sponsi|Servorum) B\./.test(n);
}
var TD = /^(TD1|TD2|TD)$/, DUP = /^(TD1|TD2|TD|D)$/;
var solemn = function (c) { return /^(INOCT|OCTD)$/.test(c.cls) && /solem/.test(c.grade || ''); };

// the common tone "pro qualitate diei" (pp. 46*-49*, 92-94)
function common(c) {
  if (c.cls === 'TD1') return ['i', 'p. 46*'];
  if (c.cls === 'TD2') return ['tdii', 'p. 47*'];
  if (c.cls === 'TD') return APOST.test(c.title) && !/^Dedicatio/.test(c.title) ? ['tdii', 'p. 32*'] : ['td', 'p. 48*'];
  if (c.cls === 'OCTD') return solemn(c) ? ['td', 'p. 15: in die Octavæ solemnis'] : ['d', 'p. 15: in die Octavæ simplicis'];
  if (c.cls === 'INOCT') return solemn(c) ? ['d', 'p. 15: infra Octavam solemnem'] : ['sd', 'p. 15: infra Octavam simplicem'];
  // "Si vero Octava solemnis cantum proprium ejusdem metri non habuerit ... ceteris diebus infra Octavam cum tono communi ut in Festo Duplici"
  if (c.inSolOct && /^(D|SD|S|3L)$/.test(c.cls)) return ['d', 'p. 15: infra Octavam solemnem'];
  if (c.cls === 'D') return ['d', 'p. 49*'];
  return ['sd', 'p. 49*'];
}
// a hymn of the metre of Jam lucis (8.8.8.8), in an Office c of the day d; H = the Hour
function iamb(c, d, H) {
  var f = Math.round((d - easter(d.getFullYear())) / 864e5), md = (d.getMonth() + 1) * 100 + d.getDate(), t = c.title || '';
  var sun = /^(SUN|SUN1|SUN2)$/.test(c.cls), fer = /^(FER|FERM|FERP|VIG)$/.test(c.cls), hours = /^(Prima|Tertia|Sexta|Nona)$/.test(H);
  var own = OWN.filter(function (o) { return o[0].test(t); })[0];
  // from Christmas to the Octave of the Epiphany, whatever the rank of the feast (pp. 15, 337, 371, 382, 663)
  if (md >= 1225 || md <= 105) return ['nat', 'p. 337'];
  if (md <= 113) return ['nat', 'p. 371'];
  if (own && (!/^(INOCT|OCTD)$/.test(c.cls) || solemn(c))) return [own[1], own[2]];   // (an octave day of a simple octave takes the common tone at the Hours)
  var mary = isBVM(t) || c.cls === 'BVM', maryTune = function () { return /^(TD1|TD2)$/.test(c.cls) || (c.cls === 'OCTD' && solemn(c)) ? ['bvma', 'p. 8*'] : ['bvmb', 'p. 9*']; };
  // Eastertide: "a Sabbato in Albis usque ad primas Vesperas Ascensionis exclusive" (p. 15), the feasts of the I class excepted
  if (f >= 7 && f <= 38) {
    if (mary) return maryTune();
    if (c.cls === 'TD1') return ['i', 'p. 46*'];
    if (sun && hours) return ['adc', 'p. 14: tono Vesperarum'];
    if (DUP.test(c.cls) || c.cls === 'OCTD' || solemn(c) || c.inSolOct) return ['adc', 'pp. 15, 119*'];
    return ['pam', 'pp. 144, 120*'];
  }
  // the Ascension, its octave, and the two days after it (pp. 15, 505)
  if (f >= 39 && f <= 48) return mary ? maryTune() : c.cls === 'TD1' && c.key !== 'Asc' && !/^Ascensio/.test(t) ? ['i', 'p. 46*'] : ['cc', 'p. 505: tonus Ascensionis'];
  if (f >= 49 && f <= 55) return ['pent', 'p. 517'];
  if (f >= 56 && f <= 59) return mary ? maryTune() : c.cls === 'TD1' && f > 56 ? ['i', 'p. 46*'] : ['tri', 'p. 531'];
  if (f >= 60 && f <= 67) return mary ? maryTune() : c.cls === 'TD1' && f > 60 ? ['i', 'p. 46*'] : ['cc', 'p. 542'];
  if (f >= 68 && f <= 75) return mary ? maryTune() : c.cls === 'TD1' && f > 68 ? ['i', 'p. 46*'] : ['scj', 'Suppl. p. 4**'];
  // the Sundays and the ferias (pp. 14, 23, 30, 32, 143, 452)
  if (hours && (sun || fer)) {
    var lent = f >= -46 && f < 0;
    if (/^Vigilia Nativ/.test(t) || md === 1224) return ['vox', 'p. 23: et in Vigilia Nativitatis'];
    // every day: p. 451-452 say 'usque ad Cenam Domini' of the versicle and the hymn of Lauds in the same way (against the general
    // rule of p. 14, 'Ferialibus ... numquam variatur, nisi tempore Paschali', which the Antiphonary of 1862, t. I p. 75, keeps in Passiontide)
    if (f >= -14 && f <= -4) return ['pas', 'p. 452: usque ad Cenam Domini'];
    if (fer) return ['fer', 'p. 143'];
    if (lent && f >= -42) return ['alb', 'p. 30: in Dominicis Quadragesimæ'];
    var x = new Date(d.getFullYear(), 11, 25), adv = add(x, -((x.getDay() || 7) + 21));
    if (d >= adv) return ['vox', 'p. 23: in Dominicis Adventus'];
    return /Prima|Tertia/.test(H) ? ['ang', 'pp. 32, 41'] : ['dom6', 'pp. 49, 56'];
  }
  if (c.cls === 'TD1' && !mary) return ['i', 'p. 46*'];
  // solemn octaves: "omnes Hymni ejusdem metri non habentes cantum proprium cantantur in quibuscumque Festis occurrentibus sub tono Festi cujus est Octava"
  if (mary) return maryTune();
  var oct = c.inSolOct ? c.solOctTitle || '' : '';
  if (oct && isBVM(oct) && !/Rosar/.test(oct)) return c.cls === 'OCTD' ? ['bvma', 'p. 15: in die Octava sub tono Festi'] : ['bvmb', 'pp. 9*, 15: infra Octavas B. M. V.'];
  if (oct) { var oo = OWN.filter(function (o) { return o[0].test(oct); })[0]; if (oo) return [oo[1], oo[2] + ', p. 15: infra Octavam']; }
  return common(c);
}
// "In Festo Toto Duplici", "In Festo Duplici", "In Festo Semiduplici et infra" (pp. 74*-77*, 89*-92*, 105*), with no exception for octaves
function sapph(c) { return TD.test(c.cls) ? ['istd', 'p. 74*'] : c.cls === 'D' || c.cls === 'OCTD' ? ['isd', 'p. 76*'] : ['issd', 'p. 77*']; }
var HY = [
  [/^olivaebinae/, function () { return ['aur', 'p. 840: a strophe of Aurea luce, sung to its tune']; }],
  [/^(iamlucisorto|nuncsancte|rectorpotens|rerumdeustenax|deustuorummilitum|exsultetcaelumlaudibus|martyrdeiqui|aeternachristimunera|iesuredemptoromniumcorona|iesucoronavirginum|piamateret)/, iamb],
  [/^ogloriosadomina/, function (c, d, H) { return isBVM(c.title || '') ? iamb(c, d, H) : ['bvmb', 'p. 9*']; }],
  [/^(isteconfessordomini|virginisproles|huiusobtentu)/, sapph],
  [/^(sanctorummeritis|quaevoxquaepoterit)/, function (c) { return TD.test(c.cls) ? ['smtd', 'p. 60*'] : ['smd', 'p. 62*']; }],
  [/^avemarisstella/, function (c) { return c.cls === 'BVM' ? ['avesab', 'p. 130*'] : ['ave', 'p. 5*']; }],
  [/^eccei?amnoctistenuatur/, function (c) { return /^SUN/.test(c.cls) ? ['ecd', 'p. 24'] : ['ecf', 'p. 140']; }],
  [/^luciscreatoroptime/, function (c, d, H, own) { return /^SUN/.test(c.cls) || own.getDay() === 0 ? ['dom', 'p. 74'] : ['fer2', 'p. 166']; }]];
// Matins. The hymns of the Commons take the tune of their Vespers, by the rank of the day: "Hymnus Iste Confessor, ut supra ad Vesperas, pro
// qualitate diei" (Antiphonary of 1862, t. I p. *76), "Hymnus Sanctorum, ut supra" (*58), "Virginis proles, ut supra" (*96), "Hujus obtentu, ut
// supra" (*108), "Exultet, ut supra" (*26); the Holy Innocents "ibid., incipiendo ad stropham Quæ vox" (p. 468). Quem terra: the Matutinum of
// 1936, p. 186, prints the first tone of Our Lady (Antiph. 1933, p. 8*), and the other tone is for the lesser feasts (p. 9*; 1862, t. I p. *117:
// "Hymnus Quem terra, cum 2º tono"). The hymn of Christmas as the Matutinum of 1936 prints it, every strophe to its notes (the Antiphonary of
// 1862, t. I p. 194, has a flat at 'Solus', which 1936 leaves out). The other hymns of Matins keep the melody tied to their words.
var MAT = [[/^christeredemptoromniumexpatre/, function () { return ['m36nat', 'Matutinum 1936, p. 25', 1]; }],
  [/^quemterrapontus/, function (c, d, H) { return isBVM(c.title || '') || c.cls === 'BVM' ? iamb(c, d, H) : ['bvmb', 'p. 9*']; }],
  // the proper hymns of Matins printed without notes: "Hymnus cum tono ut supra", the tune of the first Vespers (Antiphonary of 1862, t. II; the
  // tunes themselves as in the Antiphonary of 1933, at the feasts)
  // the newer feasts, whose hymn of Matins no book prints with notes: "Hymni proprii ... idemque tonus, nisi aliter notetur, dicitur ad omnes Horas Festi, si fuerit
  // ejusdem metri; alioquin ... assumitur alius tonus, videlicet de Octava, vel de Communi" (p. 15): Lourdes, the Sacred Heart, Christ the King; the Holy Family, the Seven Founders
  [/^(tedicimus|auctorbeate|aeternaimago)/, iamb],
  [/^(sacraiamsplendent|sicpatresvitam)/, sapph],
  [/^agnetisortum/, function () { return ['agn', 'Ant. 1862, t. II p. 337: cum tono ut supra']; }],
  [/^atraenoctis/, function () { return ['ant', 'Ant. 1862, t. II p. 389: cum tono ut supra']; }],
  [/^antradeserti/, function () { return ['utq', 'Ant. 1862, t. II p. 411: cum tono ut supra']; }],
  [/^christifidelis/, function () { return ['hyac', 'Ant. 1862, t. II p. 513: cum tono ut supra']; }],
  [/^limanaregum/, function () { return ['rosl', 'Ant. 1862, t. II p. 543: cum tono ut supra']; }],
  [/^inmonteolivis/, function () { return ['rosv', 'Ant. 1862, t. II p. 586: cum tono ut supra']; }],
  [/^nocturnacaeli/, function () { return ['ludb', 'Ant. 1862, t. II p. 623: cum tono ut supra']; }]].concat(HY);
F.m36nat = ['M36-hy-nat', '1'];
F.aur = ['5016!k.0.113', '1']; F.utq = ['6764!k.0.87', '2']; F.hyac = ['5363!k.0.78', '1']; F.rosl = ['4943!k.0.84', '8']; F.rosv = ['7032!k.0.79', '6']; F.ludb = ['5168!k.0.76', '6'];      // Ut queant laxis; In hoc Hyacinthi; Telluris omnes; Cælestis aulæ; Dum Ludovici
F.fer2 = ['C49-telucis-fer', '8'];      // Lucis Creator on the weekdays, p. 166: the melody of Te lucis on the weekdays
var n = 0, ch = 0, tab = {};
fs.readdirSync(DIR).filter(function (y) { return /^\d{4}$/.test(y); }).forEach(function (y) {
  fs.readdirSync(DIR + '/' + y).sort().forEach(function (fn) {
    var p = DIR + '/' + y + '/' + fn, raw = fs.readFileSync(p, 'utf8'), D = JSON.parse(raw), iso = y + '-' + fn.slice(0, 5), q = iso.split('-').map(Number), d = new Date(q[0], q[1] - 1, q[2]), ht = {}, day = O.day(d);
    ['Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera'].forEach(function (H) {
      (D.h[H] || []).forEach(function (r) {
        var L = ((D.b && D.b[r[0]]) || C[r[0]] || '').split('\n');
        L.forEach(function (l, i) {
          if (!/^<[rh]>Hymnus<\/[rh]>/.test(l.trim())) return;
          var j = i + 1; while (j < L.length && (!L[j].trim() || /^⟦/.test(L[j].trim()) || /^<n>[\s\S]*<\/n>$/.test(L[j].trim()))) j++;
          var k = key(plain(L[j] || '')), h = (H === 'Matutinum' ? MAT : HY).filter(function (x) { return x[0].test(k); })[0]; n++;
          if (!h) return;
          var next = H === 'Vespera' && day.vesperae.of === 'next', dd = next ? add(d, 1) : d, cel = O._celebration(dd);
          var a = h[1](cel, dd, H, d), s = F[a[0]]; if (!s) throw new Error(a[0]);
          ht[H] = [s[0], s[1], a[1], k.slice(0, 14)].concat(a[2] ? [1] : []);   // (1: the book writes every strophe to its notes)
          (tab[a[0]] = tab[a[0]] || []).push(iso + ' ' + H.slice(0, 2) + ' ' + cel.cls + ' ' + cel.title);
          if (LIST) console.log([iso, H, k.slice(0, 18), a[0], a[1], cel.cls + (cel.grade ? '/' + cel.grade : ''), cel.title, cel.inSolOct ? 'oct ' + cel.solOctTitle : ''].join('\t'));
        });
      });
    });
    var old = JSON.stringify(D.ht || null); if (Object.keys(ht).length) D.ht = ht; else delete D.ht;
    if (JSON.stringify(D.ht || null) !== old) { ch++; if (!DRY) fs.writeFileSync(p, JSON.stringify(D) + (/\n$/.test(raw) ? '\n' : '')); }
  });
});
if (!LIST) console.log('hymntones54: hymns ' + n + ', days changed ' + ch + '; ' + Object.keys(tab).map(function (k) { return k + ' ' + tab[k].length; }).join(', '));
