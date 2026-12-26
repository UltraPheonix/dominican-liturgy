#!/usr/bin/env node
/* The scripts and styles as the phones download them (Joseph, 25 Dec 2026: "work on speeding the website up").
   js/*.js and the *.css at the root are the sources, with their notes: every change is made THERE. This writes min/*, the same code without
   notes and spaces, about half the size, and the pages load min/*. tools/push_files.sh runs it on the very tree that is pushed, so what is
   live always comes from the sources that are live. For trying things out: python3 tools/speed/serve.py 8791 (makes min/ afresh by itself).

     node tools/speed/min.js            writes what has changed
     node tools/speed/min.js --check    says what is out of date, changes nothing (exit 1) */
const fs = require('fs'), path = require('path'), R = path.resolve(__dirname, '..', '..');
let E; for (const d of [__dirname, '/tmp/op-esbuild']) { try { E = require(require.resolve('esbuild', {paths: [d]})); break; } catch (e) {} }
if (!E) {   // first run on a new machine
  fs.mkdirSync('/tmp/op-esbuild', {recursive: true}); fs.copyFileSync(path.join(__dirname, 'package.json'), '/tmp/op-esbuild/package.json');
  require('child_process').execSync('npm install --silent --no-audit --no-fund', {cwd: '/tmp/op-esbuild', stdio: 'ignore'}); E = require(require.resolve('esbuild', {paths: ['/tmp/op-esbuild']}));
}
const check = process.argv.includes('--check'), rd = f => fs.readFileSync(path.join(R, f), 'utf8'), has = f => fs.existsSync(path.join(R, f));
const JS = fs.readdirSync(path.join(R, 'js')).filter(f => /\.js$/.test(f) && !/\.min\.js$/.test(f)), CSS = fs.readdirSync(R).filter(f => /\.css$/.test(f));
const out = {}, target = ['es2018', 'safari13'];
// a script that asks for another by its name gets the small one too
const names = s => s.replace(/(["'`])js\/([\w-]+\.js)\1/g, (m, q, f) => JS.includes(f) ? q + 'min/' + f + q : m);
for (const f of JS) out['min/' + f] = E.transformSync(names(rd('js/' + f)), {loader: 'js', minify: true, target, legalComments: 'none', charset: 'utf8'}).code;
// the pictures and fonts a style sheet names stand beside the source, one folder up from min/
for (const f of CSS) out['min/' + f] = E.transformSync(rd(f).replace(/url\(\s*(["']?)(?!["']|data:|https?:|#|\/)/g, 'url($1../'), {loader: 'css', minify: true, target: ['safari13', 'chrome80'], legalComments: 'none', charset: 'utf8'}).code;
let old = 0;
const put = (f, t) => { if (has(f) && rd(f) === t) return; old++; if (check) console.log('out of date: ' + f); else { fs.mkdirSync(path.dirname(path.join(R, f)), {recursive: true}); fs.writeFileSync(path.join(R, f), t); } };
for (const f in out) put(f, out[f]);
if (has('min')) for (const f of fs.readdirSync(path.join(R, 'min'))) if (!out['min/' + f]) { old++; if (check) console.log('no source: min/' + f); else fs.unlinkSync(path.join(R, 'min', f)); }
// the pages, and the list of the service worker, name the small ones (a page made by a tool may still name the source)
for (const f of fs.readdirSync(R).filter(f => /\.html$/.test(f) || f === 'sw.js')) {
  let t = rd(f);
  t = t.replace(/((?:src|href)=")js\/([\w-]+\.js)(?=["?])/g, (m, a, b) => JS.includes(b) ? a + 'min/' + b : m).replace(/(href=")([\w-]+\.css)(?=["?])/g, (m, a, b) => CSS.includes(b) ? a + 'min/' + b : m);
  t = f === 'sw.js' ? names(t).replace(/'([\w-]+\.css)'/g, (m, b) => CSS.includes(b) ? "'min/" + b + "'" : m)
    : t.replace(/<script>[\s\S]*?<\/script>/g, m => names(m));
  put(f, t);
}
const kb = L => Math.round(L.reduce((n, s) => n + Buffer.byteLength(s), 0) / 1024);
console.log(`min: ${JS.length} scripts, ${CSS.length} styles, ${kb(Object.values(out))} KB (sources ${kb([...JS.map(f => rd('js/' + f)), ...CSS.map(rd)])} KB); ${old} ${check ? 'out of date' : 'written'}`);
if (check && old) process.exit(1);
