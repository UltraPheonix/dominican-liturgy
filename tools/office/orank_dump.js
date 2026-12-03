// node tools/office/orank_dump.js 2027 [MM-DD] : the Office engine (js/orank.js) for a year or one day
global.window = {};
require('../../data/kalendar39.js');
var O = require('../../js/orank.js')(window.KAL39, require('../../js/mrank.js'));
var y = +process.argv[2], one = process.argv[3], out = [];
for (var d = new Date(y, 0, 1); d.getFullYear() === y; d.setDate(d.getDate() + 1)) {
  if (one && O.day(d).date.slice(5) !== one) continue;
  out.push(O.day(d));
}
console.log(one ? JSON.stringify(out[0], null, 1) : JSON.stringify(out));
