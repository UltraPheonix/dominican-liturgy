// the syllables of the versicles and prayers of the receptions and elections, for chant_rec.py: reads a list of texts, writes {text: [[syllable, accented, end of a word, word], ...]} (the site's own splitter, js/psalm.js)
global.window = {}; const P = require(require('path').join(__dirname, '../../js/psalm.js')); const T = JSON.parse(require('fs').readFileSync(0, 'utf8')), O = {};
T.forEach(t => { O[t] = P.analyse(t).map(x => [x.t, x.acc ? 1 : 0, x.last ? 1 : 0, x.word]); }); process.stdout.write(JSON.stringify(O));
