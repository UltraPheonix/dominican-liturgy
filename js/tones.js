/* The common tones of the Office of the Order of Preachers: opening of the Hours, versicles, chapter,
   prayers and their conclusions, Benedicamus Domino.
   Sources: Antiphonarium S.O.P. (1933), Toni communes I and VI; Regulae tonorum communium O.P. (1965), art. III.
   Every function returns GABC for exsurge. */
(function () {
  'use strict';
  var P = window.OPPsalm;

  // ---------------------------------------------------------------- fixed melodies
  var FIXED = {
    // Completorium O.P. 1949 pp. 1-4 (measured from the page images: F clef on the 3rd line, as printed);
    // the same formulas as the Antiphonarium 1933, Toni communes I: Modus inchoandi Horas
    deus: "(f3) <sp>V/</sp>. De(h)us,(h) in(h) ad(h)ju(h)tó(i)ri(h)um(h) me(h)um(h) in(h)tén(g)de.(h) (::) " +
          "<sp>R/</sp>. Dó(h)mi(h)ne,(h) ad(h) ad(h)ju(h)ván(h)dum(h) me(h) fe(h)stí(g)na.(h) (::) " +
          "Gló(h)ri(h)a(h) Pa(h)tri,(h) et(h) Fí(h)li(g)o,(g) (,) et(g) Spi(g)rí(g)tu(g)i(g) Sanc(g)to.(h) (:) " +
          "Si(h)cut(h) e(h)rat(h) in(h) prin(h)cí(h)pi(h)o,(h) et(h) nunc,(h) et(h) sem(h)per,(g) (,) et(g) in(g) sǽ(h)cu(h)la(h) sæ(h)cu(h)ló(h)rum.(h) A(h)men.(g) (::)",
    alleluia: "Al(h)le(hi)lú(hg)ia.(g) (::)",
    laus: "(f3) Laus(h) ti(h)bi,(h) Dó(h)mi(g)ne,(g) (,) Rex(g) æ(g)tér(h)næ(h) gló(h)ri(g)æ.(g) (::)",
    converte: "(f3) <sp>V/</sp>. Con(h)vér(h)te(h) nos,(h) De(h)us,(h) sa(h)lu(h)tá(h)ris(h) no(g)ster.(h) (::) " +
              "<sp>R/</sp>. Et(h) a(h)vér(h)te(h) i(h)ram(h) tu(h)am(h) a(h) no(g)bis.(h) (::)",
    // Regulae 1965, art. III § III: before the prayer
    dvSol: "(f3) <sp>V/</sp>. Dó(g)mi(h)nus(h) vo(gh)bís(hg)cum.(g.) (::) <sp>R/</sp>. Et(g) cum(h) spí(h)ri(g)tu(g) tu(h)o.(h.) (::)",
    dvSim: "(f3) <sp>V/</sp>. Dó(h)mi(h)nus(h) vo(h)bís(h)cum.(f.) (::) <sp>R/</sp>. Et(g) cum(g) spí(g)ri(g)tu(g) tu(g)o.(h.) (::)",
    deSol: "(f3) <sp>V/</sp>. Dó(g)mi(h)ne,(h) ex(h)áu(h)di(h) o(h)ra(h)ti(h)ó(g)nem(h) me(hg)am.(g.) (::) " +
           "<sp>R/</sp>. Et(g) cla(h)mor(h) me(h)us(h) ad(g) te(g) vé(h)ni(h)at.(h.) (::)",
    deSim: "(f3) <sp>V/</sp>. Dó(h)mi(h)ne,(h) ex(h)áu(h)di(h) o(h)ra(h)ti(h)ó(h)nem(h) me(h)am.(f.) (::) " +
           "<sp>R/</sp>. Et(h) cla(h)mor(h) me(h)us(h) ad(h) te(h) vé(f)ni(g)at.(g.) (::)",
    oremusSol: "(f3) O(h)ré(gh)mus.(h.) (::)",
    oremusSim: "(f3) O(h)ré(h)mus.(f.) (::)",
    amen: "<sp>R/</sp>. A(g)men.(h.) (::)",
    // Antiphonarium 1933, Toni communes VI: at the end of the Hours
    // Matins (Fr Thompson's Antiphonale, Toni communes: Modus incohandi Officii lectionum)
    labia: "(f3) <sp>V/</sp>. Dó(h)mi(h)ne,(h) lá(h)bi(h)a(h) me(h)a(h) a(h)pé(g)ri(g)es.(h) (::) <sp>R/</sp>. Et(h) os(h) me(h)um(h) an(h)nun(h)ti(h)á(h)bit(h) lau(h)dem(h) tu(g)am.(h) (::)",
    // Regulae 1965, art. III § IV: asking the blessing
    iube: "(f3) <sp>V/</sp>. Ju(g)be,(g) dom(h)ne,(h) be(h)ne(f)dí(g)ce(c)re.(c) (::)",
    // Completorium O.P. 1949 p. 19: the Kyrie of the Preces (cantor, then choir)
    kyrieC: "(f3) Ký(h)ri(h)e,(h) e(h)léi(h)son.(i.) (::) Chri(h)ste,(h) e(h)léi(h)son.(i) (,) Ký(h)ri(h)e,(h) e(h)léi(hg)son.(g) (::)",
    // p. 20: Vitam aeternam. Amen.
    vitamC: "<sp>R/</sp>. Vi(h)tam(h) æ(h)tér(h)nam.(g) A(f)men.(h) (::)",
    // Completorium O.P. 1949 p. 1: the blessing of Compline
    noctem: "(f3) Noc(h)tem(h) qui(h)é(h)tam(h) et(h) fi(h)nem(h) per(h)féc(h)tum(h) trí(h)bu(h)at(f) (;) no(h)bis(h) om(h)ní(h)po(h)tens(h) et(h) mi(h)sé(h)ri(h)cors(h) Dó(h)mi(f)nus.(f) (::) <sp>R/</sp>. A(g)men.(h) (::)",
    // Completorium O.P. 1949, pp. 2: the short lesson of Compline and the Adjutorium, as notated in the book
    lectioCompl: "(f3) Fra(h)tres:(h) Só(h)bri(h)i(h) es(h)tó(h)te(h) et(h) vi(h)gi(h)lá(h)te:(f) (,) qui(h)a(h) ad(h)ver(h)sá(h)ri(h)us(h) ve(h)ster(h) " +
      "di(h)á(h)bo(h)lus(h) (,) tam(h)quam(h) le(h)o(h) rú(h)gi(h)ens(h) (,) cír(h)cu(h)it,(h) quæ(h)rens(g) quem(f) dé(h)vo(h)ret:(h) (,) " +
      "cu(h)i(h) re(h)sí(h)sti(h)te(h) for(h)tes(h) in(f) fi(g)de.(c) (:) Tu(h) au(h)tem,(h) Dó(h)mi(f)ne,(f) (,) mi(h)se(h)ré(h)re(f) no(g)stri.(c) (::) " +
      "<sp>R/</sp>. De(g)o(g) grá(g)ti(g)as.(h) (::)",
    adjutorium: "(f3) <sp>V/</sp>. Ad(h)ju(h)tó(h)ri(h)um(h) no(h)strum(h) in(h) nó(h)mi(h)ne(h) Dó(h)mi(f)ni.(f) (::) " +
      "<sp>R/</sp>. Qui(h) fe(h)cit(h) cæ(h)lum(h) et(h) ter(h)ram.(f) (::)",
    iubeD: "(f3) <sp>V/</sp>. Ju(g)be,(g) Dó(h)mi(h)ne,(h) be(h)ne(f)dí(g)ce(c)re.(c) (::)",
    // Regulae 1965 p. 43 (= C49 p. 2; Processionarium 1913 p. 412): the end of every lesson
    // Processionarium 1913 p. 413, 10° (= 1930 p. 426): the end of the lessons of the Prophets
    haecDicit: "Hæc(h) di(h)cit(h) Dó(h)mi(h)nus(h) De(h)us:(f) (,) Con(h)ver(h)tí(h)mi(h)ni(g) ad(f) me,(h) (;) et(h) sal(h)vi(f) é(g)ri(c)tis.(c) (::)",
    tuAutem: "<sp>V/</sp>. Tu(h) au(h)tem,(h) Dó(h)mi(f)ne,(f) (,) mi(h)se(h)ré(h)re(f) no(g)stri.(c) (::)",
    deoGr: "<sp>R/</sp>. De(g)o(g) grá(g)ti(g)as.(h) (::)",
    benFin: "(f3) <sp>V/</sp>. Be(h)ne(h)di(h)cá(h)mus(h) Dó(h)mi(f)no.(f) (::) <sp>R/</sp>. De(g)o(g) grá(g)ti(g)as.(h) (::)"
  };
  // Benedicamus at Lauds and Vespers (Antiphonarium 1933, Toni communes VI), GregoBase transcriptions
  var BEN = {I: '4206', BVM: '4227', II: '7984', domMaior: '7985', III: '7986', domMinor: '7986', simplex: '7993', feria: '7994'};

  // ---------------------------------------------------------------- recitation on a tone
  function plain(s) { return String(s).replace(/<[^>]+>/g, '').replace(/[✠✙]/g, '').replace(/\s+/g, ' ').trim(); }
  // words of a text fitted to a cadence on a tenor: GABC (without clef)
  function recite(text, cad, tenor, opts) {
    opts = opts || {};
    text = plain(text);
    if (!text) return '';
    var syl = P.analyse(text), f;
    if (cad) f = P.fit(syl, P.parseCadence(cad), tenor);
    else f = {notes: syl.map(function () { return tenor; })};
    if (opts.tail) {                                   // fixed notes on the last syllables (e.g. a melisma)
      var t = opts.tail.split(' ');
      for (var i = 0; i < t.length && i < syl.length; i++) f.notes[syl.length - t.length + i] = t[i];
    }
    var out = '';
    syl.forEach(function (s, i) { out += s.t.replace(/[()]/g, '') + '(' + f.notes[i] + ')' + (s.last ? ' ' : ''); });
    return out.trim();
  }
  // split a text into members at colons and semicolons (and question marks)
  function members(text) {
    var t = plain(text), out = [], re = /[^:;?]+[:;?]?/g, m;
    while ((m = re.exec(t))) if (m[0].trim()) out.push(m[0].trim());
    return out;
  }
  var FLEX = "'h fr f", ELEV = "g f 'h hr h";
  // chapter (Processionarium 1913 pp. 402-404): members at colons and semicolons, never at a question mark ("Ad punctum
  // interrogativum in Capitulo non fit modulatio"; Mulíerem fortem quis invéniet? Procul...), alternately flexio and mediatio back
  // from the end. Flexio inside: none after a monosyllable or a Hebrew name; mediatio: MI RE FA on the last three syllables there
  // (Je-rú-sa-lém); the end: RE MI on the last two there (or-ta est, A-men)
  function chapter(text) {
    var M = window.OPMassTones && window.OPMassTones._proc, t = plain(text), ms = [], re = /[^:;]+[:;]?/g, m, g = '(f3) ';
    while ((m = re.exec(t))) if (/[A-Za-zÀ-ÿ]/.test(m[0])) ms.push(m[0].trim());
    ms.forEach(function (x, i) {
      var back = ms.length - 1 - i, fl = back % 2 === 0;
      if (back === 0) g += endCh(x, M) + ' (::) ';
      else g += (M ? (fl ? M.flexL(x) : M.medL(x)) : recite(x, fl ? FLEX : ELEV, 'h')) + (fl ? ' (;) ' : ' (:) ');
    });
    return g + '<sp>R/</sp>. De(g)o(g) grá(g)ti(g)as.(h.) (::)';
  }
  // the end of a chapter: flexio, but RE MI on the last two syllables of a monosyllable or a Hebrew name (Amen is one)
  function endCh(x, M) {
    if (!M) return recite(x, FLEX, 'h');
    var s = M.syls(x), L = s.length - 1;
    if (L >= 1 && (s[L].mono || (s[L].a && s[L].heb))) return s.map(function (y, i) { return y.t + '(' + (i === L ? 'g' : i === L - 1 ? 'f' : 'h') + ')' + (y.last ? ' ' : ''); }).join('').trim();
    return M.flexL(x);
  }
  // the body of a prayer: alternate flexio and elevatio, the last being an elevatio
  function prayerBody(text) {
    var ms = members(text), g = '';
    ms.forEach(function (m, i) {
      var cad = /;$/.test(m) && i < ms.length - 1 ? FLEX : ELEV;   // C49 p. 20: a colon takes the metrum, a semicolon the flexa
      // a long member takes a flexa at its last comma (C49 p. 20: habitatiónem í(h)stam,(f) ... custó(h)di(f)ant,(f))
      var cut = -1, re = /,\s+/g, mm, nsyl = function (x) { return P.analyse(plain(x)).length; };
      if (cad === ELEV && nsyl(m) >= 24) while ((mm = re.exec(m))) { if (nsyl(m.slice(0, mm.index)) >= 10 && nsyl(m.slice(mm.index)) >= 8) cut = mm.index + 1; }
      if (cut > 0) g += recite(m.slice(0, cut), FLEX, 'h') + ' (,) ' + recite(m.slice(cut).trim(), cad, 'h') + ' (:) ';
      else g += recite(m, cad, 'h') + (cad === FLEX ? ' (;) ' : ' (:) ');
    });
    return g;
  }
  // conclusions of prayers (Regulae art. III § III, 3)
  function conclusion(text, solemn) {
    var t = plain(text), g = '';
    var finalCad = solemn ? "h 'hg g" : "h 'h f";  // C49 p. 21: sæculó(h)rum(f)
    var m = /^(.*?(?:Fílium tuum|Deo Patre))[,:]?\s*(.*?(?:Spíritus Sancti,? Deus)[,:]?)\s*(per ómnia sǽcula sæculórum\.?)$/i.exec(t);
    if (m) {
      g += recite(m[1], FLEX, 'h') + ' (;) ';
      g += recite(m[2], ELEV, 'h') + ' (:) ';
      g += recite(m[3], finalCad, 'h');
    } else if (/sæculórum\.?$/.test(t)) {
      g += recite(t, finalCad, 'h');
    } else {
      g += recite(t, "i h g 'hg g", 'h');               // Per Christum Dóminum nostrum
    }
    return g + ' (::) ' + FIXED.amen;
  }
  // a prayer with its conclusion and Amen: the tone of Lauds, Vespers and Mass, or that of the other Hours (Processionarium 1913
  // pp. 404-408 = Regulae 1965 pp. 33-39), by js/mtones.js; without that file, the simple tone above
  function prayer(body, concl, solemn, orem) {
    var sc = function (x) { return x && x.replace(/sæcula (?=sæcul)/g, 'sǽcula '); };
    body = sc(body); concl = sc(concl);
    var T = window.OPMassTones;                               // (Vísita, quǽsumus is pointed as C49 p. 20 prints it)
    // Vísita, quǽsumus: its own pointing, with its notes in the Completorium of 1911, pp. 15-16 (flexio istam, elevatio repélle, flexio
    // custódiant, elevatio semper), the conclusion in the same line or not
    if (T && T.orationProc && /^Vísita/.test(body)) {
      var vb = (body + (concl ? ' ' + concl : '')).replace(/istam,/, 'istam;').replace(/repélle[;:,]/, 'repélle:').replace(/custódiant,/, 'custódiant;').replace(/semper[.,:]/, 'semper:');
      return T.orationProc(vb, {tone: 'hours', oremus: !!orem, pointing: 'book'}).replace(/^\(f3\) /, '');
    }
    // the three prayers after Fidélium at Lauds and Vespers are not "de corpore Officii" (p. 407): the tone of the Hours
    if (/^Prótege,? Dómine,? fámulos tuos subsídiis/.test(body)) solemn = false;
    if (T && T.orationProc) return T.orationProc(body + (concl ? ' ' + concl : ''), {tone: solemn ? 'mass' : 'hours', oremus: !!orem, points: window.OPPoint || {}}).replace(/^\(f3\) /, '');
    return (orem ? (solemn ? FIXED.oremusSol : FIXED.oremusSim).replace(/^\(f3\) /, '') + ' ' : '') + prayerBody(body) + (concl ? conclusion(concl, solemn) : FIXED.amen);
  }
  // a lesson (Regulae p. 40: "Tono Lectionis cantantur Lectiones in Officio et in Missa, Martyrologium et Lectiones in mensa")
  function lesson(text, last) {
    var T = window.OPMassTones;
    if (!T || !T.lessonProc) return null;
    return T.lessonProc(plain(text).replace(/\s*\([^)]*\)/g, ''), {end: last ? 'semi' : 'term'});
  }
  // the blessing before a lesson: two clauses of one accent each (Regulae art. III § IV, 1)
  var HALF = /^(.*?(?:Benedictióne perpétua|Unigénitus Dei Fílius|Spíritus Sancti grátia|Deus Pater omnípotens|Ad gáudia Paradísi|Ignem sui amóris|Ille nos benedícat|Evangélica léctio|Divínum auxílium|Ad societátem cívium supernórum|Reguláribus disciplínis),?)\s+(.*)$/;
  function blessing(text) {
    var hm = HALF.exec(plain(text));                          // Matutinum O.P. 1936, p. 20: where the flexa stands
    if (hm) return '(f3) ' + recite(hm[1], "'h fr f", 'h') + ' (;) ' + recite(hm[2], "'h fr f", 'h') + ' (::) ' + FIXED.amen;
    var syl = P.analyse(plain(text)), half = Math.floor(syl.length / 2), cut = 0, best = 99;
    syl.forEach(function (s, i) { if (s.last && i < syl.length - 2 && Math.abs(i + 1 - half) < best) { best = Math.abs(i + 1 - half); cut = i + 1; } });
    var words = plain(text).split(/\s+/), wc = syl.slice(0, cut).filter(function (s) { return s.last; }).length;
    return '(f3) ' + recite(words.slice(0, wc).join(' '), "'h fr f", 'h') + ' (;) ' + recite(words.slice(wc).join(' '), "'h fr f", 'h') + ' (::) ' + FIXED.amen;
  }
  // versicles (Processionarium 1913 pp. 395-396; 1930 pp. 406-407; Antiphonarium 1933 p. 5). solemn: after the hymn at Lauds, Vespers and
  // Compline, before the lessons of Matins, after the responsories of the Hours: MI on the last syllable, then FA MI RE DO RE MI FA RE.
  // 'dead': before the lessons in the Triduum and in the Office of the Dead: a semitone down on the last accent and after it. Otherwise
  // simple: RE after the last accent; when a monosyllable or a Hebrew name ends it ("Item alia differentia") MI RE FA
  function versicle(v, r, solemn) {
    var M = window.OPMassTones && window.OPMassTones._proc;
    function one(x) {
      if (/^Amen\.?$/.test(plain(x))) return 'A(g)men.(h)';                        // "In fine Orationum et Benedictionum", p. 401
      if (solemn === true) return recite(x, null, 'h', {tail: 'g.,hGFE/fg/hf.'});
      if (M && solemn === 'dead') return M.semiL(plain(x));
      if (M) { var s = M.syls(plain(x)), L = s[s.length - 1]; if (L && L.a && (L.mono || L.heb)) return M.medL(plain(x)); }
      return recite(x, "'h fr f", 'h');
    }
    return '(f3) <sp>V/</sp>. ' + one(v) + ' (::)' + (r ? ' <sp>R/</sp>. ' + one(r) + ' (::)' : '');
  }

  // ---------------------------------------------------------------- segments of a Latin cell
  var SKIP_VS = /^(Deus ✠? ?in ad[ij]utórium|Dómine,? exáudi|Benedicámus|Fidélium|Glória Patri|Dóminus vobíscum|[IJ]ube,? D?d?[óo]mi?ne|Tu autem|Ad[ij]utórium nostrum|Convérte nos|Benedícat|Divínum auxílium)/;
  function isV(l) { return /^<r>℣\.<\/r>/.test(l); }
  function isR(l) { return /^<r>℟\.<\/r>/.test(l); }
  function body(l) { return plain(l.replace(/^<r>[^<]*<\/r>\s*/, '')); }

  // ctx: {hour, solemn (Lauds/Vespers), priest, title, rank (1..4), sunday, bvm, paschal, seasonLaus}
  function segments(lines, head, ctx) {
    var segs = [], n = lines.length, i, j;
    var inComm = false;
    for (i = 0; i < n; i++) {
      var l = lines[i], t = body(l);
      if (/^<r>Commemoratio/.test(l)) { inComm = true; continue; }
      // Prime, in chapter: Deus in adjutorium three times, then Gloria Patri (the formula of the opening of the Hours)
      // (a rubric of bearing may stand before the Gloria Patri, "Ad Glória Patri inclinant": it stays as text between the two scores)
      if (isV(l) && /^Deus ?✠? ?in ad[ij]utórium/.test(t) && i + 6 < n && isR(lines[i + 1]) && /^Deus ?✠? ?in ad[ij]utórium/.test(body(lines[i + 2])) &&
          /^Deus ?✠? ?in ad[ij]utórium/.test(body(lines[i + 4]))) {
        var gk = i + 6; while (gk < n && /^<n>/.test(lines[gk])) gk++;
        if (gk < n && /^Glória Patri/.test(body(lines[gk]))) {
          var gi = FIXED.deus.indexOf('Gló(h)'), vr = FIXED.deus.slice(0, gi).replace(/^\(f3\) /, ''), ge = /Sicut erat/.test(plain(lines[gk])) ? gk + 1 : gk + 2;
          var gp = FIXED.deus.slice(gi).replace(/A\(h\)men\.\(g\) \(::\)$/, 'A(h)men.(g) (::)');
          if (gk === i + 6) segs.push({s: i, e: ge, kind: 'inc', gabc: '(f3) ' + vr + vr + vr + gp});
          else { segs.push({s: i, e: i + 6, kind: 'inc', gabc: '(f3) ' + vr + vr + vr}); segs.push({s: gk, e: ge, kind: 'inc', gabc: '(f3) ' + gp}); }
          i = ge - 1; continue;
        }
      }
      // Kyrie of the chapter office of Prime (as in the Preces, C49 p. 19)
      if (/^K[yý]rie,? eléison\. Christe,? eléison\. K[yý]rie,? eléison\.$/.test(t)) { segs.push({s: i, e: i + 1, kind: 'vs', gabc: FIXED.kyrieC}); continue; }
      // Sancta Maria et omnes Sancti (Prime, after Pretiosa): the simple tone of prayers, with its conclusion
      // (prayers "quæ non sunt de corpore Officii": the simple tone, Processionarium 1913 p. 407)
      if (/^(Sancta María et omnes Sancti|Dirígere et sanctificáre)/.test(t) && !/^</.test(l.replace(/^<c>[A-Z]<\/c>/, ''))) {
        for (j = i + 1; j < n && !isR(lines[j]) && plain(lines[j]); ) j++;
        if (j < n && isR(lines[j]) && /Amen/.test(body(lines[j]))) {
          segs.push({s: i, e: j + 1, kind: 'or', gabc: '(f3) ' + prayer(lines.slice(i, j).map(plain).join(' '), null, false, false)}); i = j; continue;
        }
      }
      // the blessing before the Rule or the Gospel at Prime (no 'Benedictio.' label in the text)
      if (isV(l) && /^[IJ]ube,? D?d?[óo]mi?ne/.test(t) && i + 2 < n && !/^</.test(lines[i + 1]) && isR(lines[i + 2]) && /Amen/.test(body(lines[i + 2]))) {
        segs.push({s: i, e: i + 3, kind: 'bl', gabc: (/^[IJ]ube,? D?d?ómine/.test(t) ? FIXED.iubeD : FIXED.iube) + ' ' + blessing(plain(lines[i + 1])).replace(/^\(f3\) /, '')}); i += 2; continue;
      }
      // opening of the Hour
      if (isV(l) && /^Deus ?✠? ?in ad[ij]utórium/.test(t)) {
        j = i + 1;
        while (j < n && !/^(Allelúia|Laus tibi)/.test(plain(lines[j]))) j++;
        if (j >= n) continue;
        var laus = /^Laus/.test(plain(lines[j]));
        segs.push({s: i, e: j + 1, kind: 'inc', gabc: FIXED.deus + ' ' + (laus ? FIXED.laus.replace(/^\(f3\) /, '') : FIXED.alleluia)});
        i = j; continue;
      }
      if (isV(l) && /^Dómine,? lábia/.test(t) && i + 1 < n && isR(lines[i + 1])) {
        segs.push({s: i, e: i + 2, kind: 'inc', gabc: FIXED.labia}); i++; continue;
      }
      if (isV(l) && /^[IJ]ube,? D?d?[óo]mi?ne/.test(t) && i + 2 < n && /^<r>Benedictio\.<\/r>/.test(lines[i + 1]) && isR(lines[i + 2])) {
        segs.push({s: i, e: i + 3, kind: 'bl', gabc: (/^[IJ]ube,? D?d?ómine/.test(t) ? FIXED.iubeD : FIXED.iube) + ' ' + (/^Noctem quiétam/.test(body(lines[i + 1])) ? FIXED.noctem : blessing(body(lines[i + 1]))).replace(/^\(f3\) /, '')}); i += 2; continue;
      }
      // the versicles of the Preces are sung to the simple tone (Completorium O.P. 1949 pp. 19-20)
      if (/^<r>Cantor:<\/r> K[yý]rie,? eléison\./.test(l)) { segs.push({s: i, e: i + 1, kind: 'vs', gabc: FIXED.kyrieC}); continue; }
      if (isV(l) && /^Carnis resurrectiónem/.test(t) && i + 1 < n && isR(lines[i + 1]) && /^Vitam ætérnam\. Amen/.test(body(lines[i + 1]))) {
        segs.push({s: i, e: i + 2, kind: 'vs', gabc: versicle(t, null, false).replace(/ \(::\)$/, ' (::) ') + FIXED.vitamC}); i++; continue;
      }
      if (isV(l) && /^(Et ne nos indúcas|In pace in idípsum|Vivet ánima mea|Errávi sicut ovis|Réspice,? Dómine,? in servos|Osténde nobis|Carnis resurrectiónem|Dignáre,? Dómine,? (nocte|die) ist)/.test(t) && i + 1 < n && isR(lines[i + 1])) {
        segs.push({s: i, e: i + 2, kind: 'vs', gabc: versicle(t, body(lines[i + 1]), false)}); i++; continue;
      }
      if (/^Te Deum laudámus/.test(plain(l))) {
        j = i;
        while (j + 1 < n && plain(lines[j + 1])) j++;
        segs.push({s: i, e: j + 1, kind: 'td', file: 'Ta1-5'}); i = j; continue;
      }
      if (/^Fratres: Sóbrii estóte/.test(plain(l)) && i + 1 < n && isR(lines[i + 1]) && /Deo grátias/.test(plain(lines[i + 1]))) {
        segs.push({s: i, e: i + 2, kind: 'cap', gabc: FIXED.lectioCompl}); i++; continue;
      }
      if (isV(l) && /^Ad[ij]utórium nostrum ?✠? ?in nómine/.test(t) && (ctx.hour === 'Completorium' || ctx.hour === 'Prima') && i + 1 < n && isR(lines[i + 1])) {
        segs.push({s: i, e: i + 2, kind: 'inc', gabc: FIXED.adjutorium}); i++; continue;
      }
      if (isV(l) && /^Convérte nos/.test(t) && i + 1 < n && isR(lines[i + 1])) {
        segs.push({s: i, e: i + 2, kind: 'inc', gabc: FIXED.converte}); i++; continue;
      }
      // Dominus vobiscum / Domine exaudi, Oremus, the prayer, its conclusion, Amen
      if (isV(l) && /^(Dóminus vobíscum|Dómine,? exáudi)/.test(t) && i + 1 < n && isR(lines[i + 1])) {
        var dv = /^Dóminus/.test(t), sol = ctx.solemn;
        var pre = dv ? (sol ? FIXED.dvSol : FIXED.dvSim) : (sol ? FIXED.deSol : FIXED.deSim);
        // is a prayer coming?
        j = i + 2;
        var noOr = j < n && /^<c>[A-Z]<\/c>/.test(lines[j]) && !/Orémus/.test(plain(lines[j]));   // Prime in chapter: the prayer without Oremus
        if (j < n && (/Orémus/.test(plain(lines[j])) || noOr)) {
          var k = noOr ? j : j + 1, bodyTxt = [], concl = null;
          while (k < n && !isR(lines[k]) && plain(lines[k])) {
            if (/^<n>/.test(lines[k])) { k++; continue; }                    // a rubric between the prayers is shown, not sung
            if (/^<r>[^<]*<\/r>$/.test(lines[k])) break;                       // prayers to choose from, each under its heading: in letters
            var pl = plain(lines[k]);
            if (/^(Per |Qui vivis|Qui tecum|Qui cum Patre|Qui vivit)/.test(pl) && /sæculórum|nostrum\.?$/.test(pl)) concl = pl;
            else bodyTxt.push(pl);
            k++;
          }
          if (k < n && isR(lines[k]) && /Amen/.test(plain(lines[k]))) {
            var g = pre + ' ' + prayer(bodyTxt.join(' '), concl, sol, !noOr);
            segs.push({s: i, e: k + 1, kind: 'or', gabc: g}); i = k; continue;
          }
        }
        segs.push({s: i, e: i + 2, kind: 'vs', gabc: pre}); i++; continue;
      }
      // a prayer without a preceding versicle (commemorations): Oremus ... Amen
      if (/^(<c>O<\/c>)?rémus\.?$|^Orémus\.?$/.test(plain(l)) || plain(l) === 'Orémus.') {
        var k2 = i + 1, bt = [], cc = null;
        while (k2 < n && !isR(lines[k2]) && plain(lines[k2])) {
          if (/^<n>/.test(lines[k2])) { k2++; continue; }
          if (/^<r>[^<]*<\/r>$/.test(lines[k2])) break;
          var p2 = plain(lines[k2]), mi = /^(.*[:;,.]) (Qui vivis et regnas in sǽcula sæculórum\.)$/.exec(p2);
          if (mi) { bt.push(mi[1]); cc = mi[2]; k2++; continue; }
          if (/^(Per |Qui vivis|Qui tecum|Qui cum Patre|Qui vivit)/.test(p2) && /sæculórum|nostrum\.?$/.test(p2)) cc = p2; else bt.push(p2);
          k2++;
        }
        if (k2 < n && isR(lines[k2]) && /Amen/.test(plain(lines[k2])) && bt.length) {
          var sol2 = ctx.solemn;
          segs.push({s: i, e: k2 + 1, kind: 'or', gabc: '(f3) ' + prayer(bt.join(' '), cc, sol2, true)});
          i = k2; continue;
        }
      }
      // Benedicamus Domino
      if (isV(l) && /^Benedicámus Dómino(\.?|(, allelúia){1,2}\.?)$/.test(t) && i + 1 < n && isR(lines[i + 1])) {
        var bq = benedicamus(ctx, t);
        if (bq) { segs.push({s: i, e: i + 2, kind: 'ben', ben: bq}); i++; continue; }
      }
      // the chapter, under its reference
      if (/Capitulum/.test(head || '') && !/^</.test(l) && plain(l) && i + 1 < n && isR(lines[i + 1]) && /Deo grátias/.test(plain(lines[i + 1]))) {
        segs.push({s: i, e: i + 2, kind: 'cap', gabc: chapter(l)}); i++; continue;
      }
      // a lesson: its title ("De Isaía Prophéta", "Homilía sancti Augustíni Epíscopi"), its text, Tu autem and Deo grátias; the chapter
      // of Scripture and what stands in brackets is not read aloud
      // the Lamentations of the Triduum have a melody of their own, not the tone of a lesson (Officium Triduo ante Pascha 1927, pp. 7-13,
      // 139-145 and 217-223; tools/chant/lament). The Holy Week book of 1890 prints no notes; its words are the same, so the 1909 Office has these too
      if (ctx.hour === 'Matutinum' && /^Lectio (j|ij|iij)$/.test((head || '').trim()) && /in Cena D|Parasc[eé]ve|Sabbato Sancto/i.test(ctx.title || '') && plain(l) && !/^<n>/.test(l)) {
        segs.push({s: i, e: n, kind: 'les', file: 'op-ten-h-l0' + ({j: 1, ij: 2, iij: 3}[head.trim().split(' ')[1]] + (/in Cena D/i.test(ctx.title) ? 0 : /Parasc[eé]ve/i.test(ctx.title) ? 3 : 6))});
        return segs;
      }
      if (/^Lectio|^Evangelium|^Martyrolog|^Commemoratio [Dd]ef/.test(head || '') && plain(l) && !isV(l) && !isR(l) && !/^<[nh]>/.test(l)) {
        var ti = /^<r>([^<]*)<\/r>$/.exec(l.trim());
        if (ti) {
          if (/^(De |Ex |Léctio|Lectio |Incip|Sermo|Homil|Secúndum |Sequéntia|Séquitur)/.test(ti[1]) && lesson(ti[1])) segs.push({s: i, e: i + 1, kind: 'les', gabc: lesson(ti[1].replace(/\.?\s+(?:Cap|C|c)\.\s.*$/, '.'))});
          continue;
        }
        var txt = plain(l), ta = /^(.*?)\s*Tu autem,? Dómine,? miserére nostri\.$/.exec(txt), nx = i + 1, q, more = false, g0;
        for (q = i + 1; q < n; q++) if (plain(lines[q]) && !/^<n>/.test(lines[q])) { more = !isR(lines[q]); break; }
        if (ta) txt = ta[1];
        if (!txt) { segs.push({s: i, e: i + 1, kind: 'les', gabc: '(f3) ' + FIXED.tuAutem}); continue; }
        var isTu = q < n && /^Tu autem/.test(body(lines[q] || '')), dg = q < n && isR(lines[q]) && /Deo grátias/.test(body(lines[q]));
        var hd = /^(.*?)\s*Hæc dicit Dóminus Deus: Convertímini ad me, et salvi éritis\.$/.exec(txt);
        if (hd) g0 = (hd[1] ? lesson(hd[1], false) + ' ' : '(f3) ') + FIXED.haecDicit;
        else g0 = lesson(txt, !more && !ta && !isTu);
        if (!g0) continue;
        if (ta) g0 += ' ' + FIXED.tuAutem;
        if (dg && q === nx) { g0 += ' ' + FIXED.deoGr; nx++; }
        segs.push({s: i, e: nx, kind: 'les', gabc: g0}); i = nx - 1; continue;
      }
      if (isV(l) && /^Tu autem/.test(t) && i + 1 < n && isR(lines[i + 1])) { segs.push({s: i, e: i + 2, kind: 'les', gabc: '(f3) ' + FIXED.tuAutem + ' ' + FIXED.deoGr}); i++; continue; }
      // versicle and response
      if (isV(l) && i + 1 < n && isR(lines[i + 1]) && !SKIP_VS.test(t) && !/^Dómine,? ad ad[ij]uvándum/.test(body(lines[i + 1]))) {
        // Regulae 1965 p. 30: the solemn tone after the hymn at Lauds, Vespers and Compline, before the lessons of Matins and after the
        // short responsory; the simple one for Memoriae, before Lauds, in processions and whenever a priest says it
        var solV = !inComm && !/^(Incipit|Invitatorium|Versus ante|Memoria|Commemoratio|Conclusio|Ad Pretiosa|Preces|Oratio|Salve Regina|Lectio|Quando)/.test(head || '');
        // at Prime only the versicle of the short responsory, at Compline only that of the hymn: the others are the Hebdomadary's or belong to
        // the procession ("Ora pro nobis, beáte Pater Domínice", Completorium 1911 p. 26)
        if (ctx.hour === 'Prima' && !/^Exsúrge,? Dómine,? ádjuva nos/.test(t)) solV = false;
        if (ctx.hour === 'Completorium' && !/^Custódi nos/.test(t)) solV = false;
        if (solV && (ctx.hour === 'Defunctorum' || (ctx.hour === 'Matutinum' && /in Cena D[oó]mini|in Parasc[eé]ve|S[aá]bbato Sancto|Fid[eé]lium Defunct/.test(ctx.title || '')))) solV = /^Requiéscant/.test(t) ? false : 'dead';
        segs.push({s: i, e: i + 2, kind: 'vs', gabc: versicle(t, body(lines[i + 1]), solV)}); i++; continue;
      }
      if (isV(l) && /^Fidélium ánimæ/.test(t) && i + 1 < n && isR(lines[i + 1])) {
        if (ctx.hour === 'Completorium' && ctx.rite === '1909') { i++; continue; }      // "dicatur sine nota" (Completorium 1911 p. 27)
        segs.push({s: i, e: i + 2, kind: 'vs', gabc: versicle(t, body(lines[i + 1]), false)}); i++; continue;
      }
    }
    return segs;
  }
  // Eastertide (Processionarium 1913 pp. 400-401 = Antiphonarium 1933 pp. 12-13): with two Alleluias on feasts from the Simplex up, on
  // Sundays and within the solemn octaves; with one on ferias, feasts of three lessons and within the other octaves. The text of the day
  // says which
  var BENP = {
    two: '(c4) <sp>V/</sp>. Be(g)ne(g)di(g)cá(g)mus(g) Dó(g)mi(g)no,(h) (;) al(g)le(f)lú(g)ia,(h) (;) al(h)le(gjIHG/h)lú(f)ia.(g) (::) <sp>R/</sp>. De(g)o(g) grá(g)ti(g)as,(h) (;) al(g)le(f)lú(g)ia,(h) (;) al(h)le(gjIHG/h)lú(f)ia.(g) (::)',
    one: '(f3) <sp>V/</sp>. Be(f)ne(g)di(h)cá(ij)mus(i) Dó(hg)mi(fg)no,(gvFE) (;) al(f)le(fhf)lú(g)ia.(g) (::) <sp>R/</sp>. De(f!gh/ij)o(i) grá(hg)ti(fg)as,(gvFE) (;) al(f)le(fhf)lú(g)ia.(g) (::)'
  };
  // 1909: the feasts equal to those of the I and of the II class (Breviary 1909, Rubr. gen. § XI n. 2, pp. xlij-xliij; the octaves § XVIII, pp. xlvj-xlvij)
  var F09_1 = /^(In )?(Nativitate Domini|Epiphania Domini|die sancto Pasch|Dominica Pentecostes|Festo SS\. Trinitatis|Festo Corporis Christi|Ascensione Domini)|^Festum SS\. Cordis Jesu|^Purific[aá]tio B|^Annunti[aá]tio B|^Ass[uú]mptio B|Rosarii B|^Conc[eé]ptio immacul|^Nat[ií]vitas S\. Jo[aá]nnis Bapt|^S\. Joseph Conf\. Sponsi|^SS\. Petri et Pauli Ap|^S\. P\. N\. (Dom[ií]nici|Franc[ií]sci) Conf\.|^S\. Thom[æǽ] Aquin[aá]tis Conf|[ÓO]mnium Sanct[oó]rum ~|Dedicati/;
  var F09_2 = /Circumcisione|Ap[oó]st|Evangel[ií]st|SS\. Innoc[eé]nti|Patrocinium S\. Joseph|^S\. Annæ|^S\. J[oó]a[cƈ]him|^Exalt[aá]tio sanct|^Feria (Secunda|Tertia) \[?infra Hebdomadam (Pasch|Pentec)|^S\. August[ií]ni Ep|^S\. Cathar[ií]næ|^Nat[ií]vitas B|^Visit[aá]tio B|^S\. Laur[eé]ntii|^S\. Mart[ií]ni|^S\. Micha[eé]lis|^S\. Mar[ií]æ Magdal|^S\. Petri M[aá]rtyris|^SS\. Jo[aá]nnis O\.P|^S\. Pii Quinti|^S\. Anton[ií]ni|^S\. Vinc[eé]ntii|^S\. Hyac[ií]nthi|^S\. Raym[uú]ndi Conf|^S\. Ludov[ií]ci Bertr|^S\. Agn[eé]tis de Monte|^S\. Rosæ|^S\. St[eé]phani/;
  var F09_BVM = /B\. ?Mar[ií]æ|B\. ?M\. ?V|Dom[uú]s Laur|Comp[aá]ssio B/, F09_NOT = /Aux[ií]lium|N[oó]minis Mar|Purissimi Cordis|Carm[eé]lo|Merc[eé]de|Sponsi|Patris B|Matris B/;
  // which melody: 1909, Processionarium 1913 pp. 399-400; 1954, Antiphonarium 1933 pp. 11-12
  function benId(ctx) {
    var p = String(ctx.title || '').split('~'), t = p[0].trim(), rk = (p[1] || '').trim(), full = t + ' ~ ' + rk, ves = ctx.hour === 'Vespera', md = ctx.md || 0, wd = ctx.wd;
    if (ctx.rite === '1909') {
      var td = /^Totum/i.test(rk);
      if ((td && F09_1.test(full) && !/Translat|Octava/i.test(t.replace('(translatum)', ''))) ) return BEN.II;                        // "In festis Solemnissimis et Solemnibus"
      var natOct = (md >= 1226 && md <= 1231) || md === 101, except = /^S\. St[eé]phani|^S\. Jo[aá]nnis Ap/.test(t);
      if (td && !(natOct && !except && md !== 101) && !/Transl[aá]tio|Commemor[aá]tio|Invent|Appar[ií]tio/.test(t) && (F09_2.test(t) || (F09_BVM.test(t) && !F09_NOT.test(t)))) return BEN.domMaior;   // Apostles, "et in ceteris ejusdem dignitatis"
      if (td || /^Dominica|Octava Epiphani|Solemnissimum|infra Oct\. (Corp|Nativ)|^In Octava|^Octava .*~ Solemnis/.test(full) && !/Octava S\. (Steph|Joan)|Octava SS\. Innoc/.test(t) || natOct || (ves && wd === 6)) return BEN.III;
      if (/^(Duplex|Simplex)|Infra Octavam Solemnem/.test(rk) || ctx.inSol || (md >= 102 && md <= 112)) return BEN.simplex;
      return BEN.feria;
    }
    if (/^Dominica (major|minor)/.test(rk)) return /major/.test(rk) || ctx.inSol ? BEN.domMaior : BEN.domMinor;
    if (/\bI classis/.test(rk)) return ctx.bvm ? BEN.BVM : BEN.I;
    if (/\bII classis/.test(rk)) return BEN.II;
    if (/^Totum Duplex|^Dies Octava \(solemn/.test(rk)) return BEN.domMaior;
    if (/^Duplex|^Infra Octavam \(solemn/.test(rk) || ctx.inSol) return BEN.III;
    if (/^(Semiduplex|Simplex|Dies Octava|Infra Octavam)|in Sabbato/.test(rk)) return BEN.simplex;
    return BEN.feria;
  }
  function benedicamus(ctx, t) {
    if (!ctx.solemn) return {gabc: FIXED.benFin};
    if (/allelúia/i.test(t || '')) return {gabc: /allelúia\W+allelúia/i.test(t) ? BENP.two : BENP.one};
    return {id: benId(ctx)};
  }

  window.OPTones = {segments: segments, benId: benId, FIXED: FIXED, BEN: BEN, recite: recite, chapter: chapter, versicle: versicle, conclusion: conclusion};
})();
