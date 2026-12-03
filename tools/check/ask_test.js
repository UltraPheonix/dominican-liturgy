// The search's request reader (js/ask.js) in node, without the engine: dates come from the words (and S-keys).
// usage: node tools/check/ask_test.js     (now = Thu 3 Dec 2026, 18:00)
const fs = require('fs'), vm = require('vm');
const c = {console}; c.self = c; c.window = c; vm.createContext(c);
vm.runInContext(fs.readFileSync('js/ask.js', 'utf8'), c);
vm.runInContext(fs.readFileSync('data/search.js', 'utf8'), c);
const now = new Date(2026, 11, 3, 18, 0), ix = c.SEARCH;
const T = [
  // [text, expected href of the first 'Do' (or Answer) row, or null = no action]
  ['booklets for sunday', 'booklet.html#&d=2026-12-06&ordo=sung'],
  ['Build a set of booklets for today', 'booklet.html#&d=2026-12-03&ordo=sung'],
  ['choir booklet next sunday', 'booklet.html#&d=2026-12-06&ordo=sung&view=choir'],
  ['choir booklet this sunday low mass', 'booklet.html#&d=2026-12-06&ordo=low&view=choir'],
  ['I need the choir booklet for this Sunday', 'booklet.html#&d=2026-12-06&ordo=sung&view=choir'],
  ['print the peoples booklet for tomorrow', 'booklet.html#&d=2026-12-04&ordo=sung&view=cong'],
  ['worship aid for 8 dec', 'booklet.html#&d=2026-12-08&ordo=sung'],
  ['booklets for dec 25 solemn', 'booklet.html#&d=2026-12-25&ordo=solemn'],
  ['priest missal friday', 'booklet.html#&d=2026-12-04&ordo=sung&view=priest'],
  ['readings booklet sunday sung', 'booklet.html#&d=2026-12-06&ordo=sung&view=read'],
  ['bookelts for sunday', 'booklet.html#&d=2026-12-06&ordo=sung'],
  ['Vespers tonight', 'office.html#Vespera&d=2026-12-03'],
  ['vespres tonight', 'office.html#Vespera&d=2026-12-03'],
  ['evening prayer', 'office.html#Vespera&d=2026-12-03'],
  ['can you show me vespers for tonight', 'office.html#Vespera&d=2026-12-03'],
  ['compline tomorrow', 'office.html#Completorium&d=2026-12-04'],
  ['night prayer on saturday', 'office.html#Completorium&d=2026-12-05'],
  ['lauds tomorrow', 'office.html#Laudes&d=2026-12-04'],
  ['morning prayer sunday', 'office.html#Laudes&d=2026-12-06'],
  ['matins for christmas', 'office.html#Matutinum&d=2026-12-25'],
  ['pray none', 'office.html#Nona&d=2026-12-03'],
  ['prime', 'office.html#Prima&d=2026-12-03'],
  ['what should I pray now', 'office.html#Vespera&d=2026-12-03'],
  ['which hour is it', 'office.html#Vespera&d=2026-12-03'],
  ['mass tomorrow', 'index.html#&d=2026-12-04'],
  ['low mass next friday', 'index.html#&d=2026-12-04&ordo=low'],
  ['said mass on monday', 'index.html#&d=2026-12-07&ordo=low'],
  ['high mass sunday', 'index.html#&d=2026-12-06&ordo=sung'],
  ['mass in 3 days', 'index.html#&d=2026-12-06'],
  ['mass in two weeks', 'index.html#&d=2026-12-17'],
  ['the sunday after next', 'index.html#&d=2026-12-13'],
  ['mass on 2027-02-02', 'index.html#&d=2027-02-02'],
  ['3rd of january mass', 'index.html#&d=2027-01-03'],
  ['december 8th', 'index.html#&d=2026-12-08'],
  ['dec 8 1939', 'index.html#&d=2026-12-08&cal=1939'],
  ['christmas midnight 1939', 'index.html#Dec25_1&d=2026-12-25&cal=1939'],
  ['choir booklet christmas midnight', 'booklet.html#Dec25_1&d=2026-12-25&ordo=sung&view=choir'],
  ['choir booklet Christmas midnight 1939', 'booklet.html#Dec25_1&d=2026-12-25&ordo=sung&view=choir&cal=1939'],
  ['booklets for candlemas', 'booklet.html#S0202&d=2027-02-02&ordo=sung'],
  ['booklets candelmas', 'booklet.html#S0202&d=2027-02-02&ordo=sung'],
  ['when is candlemas', 'today.html?ask=when%20is%20candlemas'],
  ['when is st dominic', 'today.html?ask=when%20is%20st%20dominic'],
  ['when is the immaculate conception', 'today.html?ask=when%20is%20the%20immaculate%20conception'],
  ['booklets for st dominic sung', 'booklet.html#S0804&d=2027-08-04&ordo=sung'],
  ['the mass for my patron st joseph', 'index.html#S0319&d=2027-03-19'],
  ['all souls booklets', 'booklet.html#S1102&d=2027-11-02&ordo=sung'],
  ['requiem mass tomorrow', 'index.html#C114s&d=2026-12-04'],
  ['a mass for the dead tomorrow', 'index.html#C114s&d=2026-12-04'],
  ['vespers of the immaculate conception', 'office.html#Vespera&d=2026-12-08'],
  ['what feast is tomorrow', null, 'answer-needs-engine'],
  ['processions', 'processions.html'],
  ['holy week', 'holyweek.html#Quad6'],
  ['sunday 1960', 'index.html#&d=2026-12-06&cal=1960'],
  ['christmas mass at dawn', 'index.html#Dec25_2&d=2026-12-25'],
  ['solemn mass christmas day', 'index.html#Dec25_3&d=2026-12-25&ordo=solemn'],
  ['epiphany booklets', 'booklet.html#Epi&d=2027-01-06&ordo=sung'],
  ['tomorrow', 'index.html#&d=2026-12-04'],
  ['today', 'index.html#&d=2026-12-03'],
  ['next week', 'today.html'],
  ['in 10 days', 'index.html#&d=2026-12-13'],
  // (in node there is no engine: a question goes to the Today page, which answers it; tested in the browser)
  // no action: the ordinary search answers these
  ['kyrie iv', null], ['gloria', null], ['prostration', null], ['candlemas', null], ['asperges', null], ['salve regina', null],
  ['lauda sion', null], ['benedicamus domino', null], ['st francis xavier', null], ['immaculate conception', null],
  ['vidi aquam', null], ['the confiteor', null], ['ite missa est', null], ['caeremoniale', null], ['rubrics of the incense', null],
  ['pange lingua', null], ['dies irae', null], ['alleluia verse', null], ['the canon', null], ['tract', null],
];
let ok = 0, bad = [];
for (const [q, exp, note] of T) {
  let r; try { r = c.OPAsk.parse(q, now, ix); } catch (e) { bad.push(q + ' THREW ' + e.message); continue; }
  const first = r.filter(x => x[0] === 'Do' || x[0] === 'Answer')[0];
  const got = first ? first[3] : null;
  if (note === 'answer-needs-engine') { ok++; continue; }
  if (got === exp) ok++; else bad.push(JSON.stringify(q) + '\n    expected ' + exp + '\n    got      ' + got + (first ? '  (' + first[1] + ')' : ''));
}
console.log('ask_test: ' + ok + '/' + T.length + ' ok');
bad.forEach(b => console.log('  FAIL ' + b));
process.exit(bad.length ? 1 : 0);
