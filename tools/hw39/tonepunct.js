// The Missal prints a space before ":" ";" "?" "!" ("In diébus illis : Dixit Isaías :"). The tone engine
// (js/mtones.js, OPPsalm.analyse) reads a lone " :" as an empty word and drops it, so the sung text under the
// notes lost the Missal's colons ("illis Dixit Isaías Dóminus"). Every Holy Week generator requires this file
// right after js/mtones.js: the marks are joined to the word before them before the text reaches the engine, so
// the pointing is unchanged (it is read from the same marks) and the marks are printed under the notes.
// (Holy Week QC, 2 Dec 2026.)
'use strict';
const T = globalThis.OPMassTones;
const close = s => typeof s === 'string' ? s.replace(/\s+([:;?!])/g, '$1') : s;
['oration', 'reading', 'sequentia', 'orationProc', 'lessonProc', 'readingProc', 'epistleTitleProc', 'epistleProc', 'gospelProc']
  .forEach(k => {
    const f = T[k];
    if (typeof f !== 'function' || f.__punct) return;
    T[k] = function (text, ...rest) { return f.call(this, close(text), ...rest); };
    T[k].__punct = true;
  });
module.exports = {close};
