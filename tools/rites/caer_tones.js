#!/usr/bin/env node
/* The prayers of the daily Chapter, the elections and the refectory in the tone of the prayers at the Hours (Processionarium O.P. 1913, pp. 407-408, "Orationes ad Horas, et quotiescumque aliquæ aliæ Orationes
   quæ non sunt de corpore Officii et Missæ cantandæ fuerint"), set by the site's own engine for that tone (js/mtones.js, orationProc 'hours'), pointed as the books print them: ":" the elevation, ";" the flexa.
   python3 tools/rites/caer.py tones   writes the texts to caer_tones.json and runs this. 22 Dec 2026. */
'use strict';
const fs = require('fs'), path = require('path'), SITE = path.resolve(__dirname, '..', '..'), F = process.argv[2] || path.join(__dirname, 'caer_tones.json');
globalThis.window = globalThis; globalThis.self = globalThis;
require(path.join(SITE, 'js/psalm.js')); require(path.join(SITE, 'js/mtones.js'));
const T = globalThis.OPMassTones, D = JSON.parse(fs.readFileSync(F, 'utf8'));
for (const t0 of Object.keys(D)) {
  let g; const t = t0.replace(/\bN\. /, 'Nomen ');   // (the Pope's name: any name, on the reciting note)
  if (/Per Christum Dóminum nostrum\.$/.test(t)) g = T.orationProc(t, {tone: 'hours', dv: false, oremus: false, pointing: 'book', amen: false});
  else g = T.orationProc(t.replace(/\.$/, ';'), {tone: 'hours', dv: false, oremus: false, pointing: 'book', final: 'flex', amen: false}).replace(/;\((\w+)\) \(::\)$/, '.($1) (::)');
  D[t0] = g.replace('No(h)men(h)', 'N.(h)');
}
fs.writeFileSync(F, JSON.stringify(D, null, 1) + '\n');
