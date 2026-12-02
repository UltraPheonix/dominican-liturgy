() => {
  const out = {chants: 0, lines: 0, overlaps: [], outside: [], dupes: [], unfit: 0};
  document.querySelectorAll('.chant').forEach((c, ci) => {
    const svgs = Array.from(c.querySelectorAll(':scope > .line > svg'));
    if (!svgs.length) return;
    const r0 = c.getBoundingClientRect(); if (!r0.width) return;
    out.chants++;
    // duplicate renders: the same staff index appearing twice, or stray children
    const idx = svgs.map(s => (s.querySelector('.chantLine') || {getAttribute: () => '?'}).getAttribute('element-index'));
    if (new Set(idx).size !== idx.length || c.querySelectorAll(':scope > :not(.line)').length) out.dupes.push(ci);
    let prev = null;
    svgs.forEach((s, li) => {
      out.lines++;
      const fr = s.getBoundingClientRect();
      // the drawn content: staff lines and every text, in screen coordinates
      let top = Infinity, bot = -Infinity;
      s.querySelectorAll('.staffLine, text, .Notations, path, rect').forEach(e => { const r = e.getBoundingClientRect(); if (r.height || r.width) { top = Math.min(top, r.top); bot = Math.max(bot, r.bottom); } });
      if (!isFinite(top)) return;
      const tol = 3;
      if (top < fr.top - tol || bot > fr.bottom + tol) out.outside.push([ci, li, +(fr.top - top).toFixed(1), +(bot - fr.bottom).toFixed(1)]);
      if (prev && top < prev - tol) out.overlaps.push([ci, li, +(prev - top).toFixed(1)]);
      // a frame much taller than what it draws: big empty gaps
      if ((fr.height - (bot - top)) > 25) { out.unfit++; (out.unfitList = out.unfitList || []).push([ci, li, location.hash, +(fr.height - (bot - top)).toFixed(1), (s.textContent||"").slice(0,40)]); }
      prev = bot;
    });
  });
  return out;
}
