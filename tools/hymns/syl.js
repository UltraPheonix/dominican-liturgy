// the syllables of Latin words, as js/psalm.js divides them (for tools/hymns/build_full.py): stdin JSON [line, ...] -> [[[syl, ...] per word], ...]
global.window = global; global.self = global;
require('vm').runInThisContext(require('fs').readFileSync(__dirname + '/../../js/psalm.js', 'utf8'));
const lines = JSON.parse(require('fs').readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify(lines.map(l => l.split(/\s+/).filter(w => /[A-Za-zÀ-ÿæœǽ]/.test(w)).map(w => { const el = /\[[a-zæœ]+\]/.test(w); const sy = OPPsalm.syllabify(w.replace(/[\[\]]/g, '')); if (el) sy[sy.length - 1] += '\u203F'; return sy; }))));
