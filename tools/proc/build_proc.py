"""Build processions.html from tools/proc/proc_data.py (Processionarium O.P., 1913). The notation is shown as printed
(page images in art/proc/<page>.png, from the CMAA scan) until it is transcribed; nothing is inferred."""
import os, re, html, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); sys.path.insert(0, H)
from proc_data import SECTIONS
E = html.escape
shell = open(R + '/prayers.html', encoding='utf8').read()
head = shell[:shell.index('<div class="content">')]
head = head.replace('Prayers of the Priest', 'Processions').replace('aria-current="page"', '')
tail = shell[shell.index('</main>'):]
# Page-only layout (README Phase 2 item 7). Kept here, not in style.css, so the page and the service-worker shell need
# nothing new; colours and fonts are the style.css variables used by the Mass and Holy Week pages.
STYLE = """<style>
/* processions.html layout (tools/proc/build_proc.py) */
.pr main.prose > .pr-pair, .pr .pc-piece { max-width: none; }
.pr .pr-pair p { max-width: none; }
/* rubrics: red italic, a size smaller than the sung text, like the Holy Week page; English beside or below */
.pr .pr-pair.pr-rub { margin: 22px 0 12px; gap: 6px 32px; }
.pr .pr-rub p { font-size: 16px; line-height: 1.5; }
.pr .pr-rub p.pr-en { opacity: .82; }
/* a piece: its chant and the text printed for it, kept together and spaced from the next */
.pr .pc-piece { margin: 14px 0 30px; }
.pr .pc-piece .chant { margin: 0; }
.pr .pc-piece .chant + .chant { margin-top: 14px; }
.pr .pc-piece .chant .line { margin: 0; }
.pr .pr-pair.pc-txt { margin: 16px 0 0; padding-top: 12px; border-top: 1px solid var(--line); gap: 8px 32px; }
.pr .pc-txt p { font-size: 17px; line-height: 1.55; }
.pr .pc-txt p.pr-en { font-size: 16px; }
.pr .pc-piece + .pr-rub, .pr .pc-piece + .pc-h { margin-top: 30px; }
.pr .pr-rub + .pc-piece { margin-top: 8px; }
.pr h3.pc-h { margin: 34px 0 10px; line-height: 1.25; }
.pr h3.pc-h .pr-h-en { margin-top: 3px; line-height: 1.4; }
.pr h2.pr-ph { line-height: 1.2; }
.pr h2.pr-ph .pr-h-en { margin-top: 4px; line-height: 1.4; }
.pr h2.pr-ph + .pr-rub, .pr h2.pr-ph + .pc-piece, .pr h2.pr-ph + .pc-h { margin-top: 14px; }
.pr .pc-lit { margin: 10px 0 24px; }
.pr .pc-row p { font-size: 17px; }
.pr .pc-row p.pr-en { font-size: 16px; }
@media (max-width: 760px) {
  .pr h2.pr-ph { font-size: 22px; letter-spacing: .04em; margin-top: 44px; padding-top: 18px; }
  .pr h2.pr-ph .pr-h-en { font-size: 16px; }
  .pr .pr-toc { margin-bottom: 20px; }
  .pr .pr-toc li { margin-bottom: 10px; line-height: 1.3; }
  .pr .pr-toc-en { font-size: 15px; margin-top: 2px; }
  .pr .pr-pair.pr-rub { margin: 18px 0 10px; gap: 6px; }
  .pr .pr-rub p { font-size: 15px; }
  .pr .pr-rub p.pr-en { font-size: 14.5px; padding-left: 10px; border-left: 2px solid var(--line); }
  .pr .pc-piece { margin: 10px 0 24px; }
  .pr .pr-pair.pc-txt { gap: 6px; }
  .pr .pc-txt p { font-size: 16.5px; }
  .pr .pc-txt p.pr-en { font-size: 15.5px; padding-left: 10px; border-left: 2px solid var(--line); }
  .pr .pc-row { padding: 6px 0; }
  .pr .pc-row p { font-size: 16.5px; }
  .pr .pc-row p.pr-en { font-size: 15px; }
}
@media print { .pr .pc-piece { break-inside: auto; } .pr .pr-pair.pc-txt { break-inside: avoid; } }
</style>"""
def pair(la, en, cls=''):
    return '<div class="pr-pair%s"><p lang="la">%s</p><p class="pr-en" lang="en">%s</p></div>' % (cls, la, en)
def vr(s): return re.sub(r'(℣\.|℟\.|Ant\.)', r'<span class="r">\1</span>', E(s))
out = ['<div class="content"><div class="inner">', '  <main class="prose">', '    <h1>Processionarium</h1>',
       '    <p class="pr-src">From the <i>Processionarium juxta ritum Sacri Ordinis Praedicatorum</i> (Rome, 1913, ed. Cormier). The chant is typeset '
       'from the book (scan by the Church Music Association of America), note by note; the texts are given beneath in Latin and English.</p>',
       '    <p class="ai-note">The English is an AI translation from the Latin, not yet checked by a human translator.</p>',
       '    <details class="lib-toc hide-print"><summary>Contents</summary><ol class="pr-toc">' + ''.join('<li><a href="#%s">%s <span class="pr-toc-en">%s</span></a></li>' % (s['id'], E(s['la']), E(s['en'])) for s in SECTIONS) + '</ol></details>']
for s in SECTIONS:
    out.append('    <h2 class="pr-ph" id="%s">%s<span class="pr-h-en">%s · pp. %s</span></h2>' % (s['id'], E(s['la']), E(s['en']), '%d–%d' % (s['pages'][0], s['pages'][-1]) if len(s['pages']) > 1 else s['pages'][0]))
    # Layout (README Phase 2 item 7): a run of chant blocks and the text printed for them right after it are one
    # "piece" (div.pc-piece), so the text sits with its notes and pieces are spaced apart. Items and order unchanged.
    piece = False
    def close():
        global piece
        if piece: out.append('</div>'); piece = False
    for k, it in enumerate(s['items']):
        prev = s['items'][k - 1][0] if k else ''
        if it[0] == 'rub': close(); out.append(pair(E(it[1]), E(it[2]), ' pr-rub'))
        elif it[0] == 'txt':
            if piece and prev == 'gabc': out.append(pair(vr(it[1]), vr(it[2]), ' pc-txt')); close()
            else: close(); out.append(pair(vr(it[1]), vr(it[2])))
        elif it[0] == 'gabc':
            # ('gabc', file in tools/proc/gabc, label, mode): typeset from the Processionarium, drawn with js/chant.js
            if not piece: out.append('<div class="pc-piece">'); piece = True
            # op-* files (e.g. op-proc-olumen) live in the site's gabc/ folder; the rest in tools/proc/gabc
            g = open((R if it[1].startswith('op-') else H) + '/gabc/' + it[1] + '.gabc', encoding='utf8').read().split('%%', 1)[1].strip()
            out.append('<div class="chant pc-gabc" data-label="%s" data-mode="%s"><script type="text/gabc">%s</script></div>' % (
                E(it[2] if len(it) > 2 else ''), E(str(it[3]) if len(it) > 3 else ''), g.replace('</script', '<\\/script')))
        elif it[0] == 'note': close(); out.append('<p class="ai-note">%s</p>' % E(it[1]))   # a note of this site (not the book's)
        elif it[0] == 'h': close(); out.append('<h3 class="pc-h">%s<span class="pr-h-en">%s</span></h3>' % (E(it[1]), E(it[2])))
        elif it[0] == 'scan':
            close(); pg = it[1]
            out.append('<details class="pc-scan"><summary>The chant as printed · p. %s</summary>%s</details>' % (
                ', '.join(map(str, pg)), ''.join('<img src="art/proc/%d.png" loading="lazy" alt="Processionarium O.P. (1913), page %d" width="800">' % (p, p) for p in pg)))
        elif it[0] == 'lit':
            close(); rows = []
            for la, rl, en, re_ in it[1]:
                if la == '*': rows.append('<div class="pc-row pc-rr"><p lang="la">%s</p><p class="pr-en" lang="en">%s</p></div>' % (E(rl), E(re_))); continue
                rows.append('<div class="pc-row"><p lang="la">%s <span class="pc-resp">%s</span></p><p class="pr-en" lang="en">%s <span class="pc-resp">%s</span></p></div>' % (E(la), E(rl), E(en), E(re_)))
            out.append('<div class="pc-lit">' + ''.join(rows) + '</div>')
    close()
out.append('  ')
# js/names.js: the Pope's name in the text ("fámulum tuum N. quem pastórem", "Thy servant N., whom") and in the chant of the
# prayer for the Pope, p. 134 (OPNames.gabc; Joseph, RULINGS.md 3 Dec 2026 09:05: the chant sings the Pope's name)
RENDER = ('<script src="js/exsurge.min.js"></script><script src="js/chant.js"></script><script src="js/names.js"></script><script>'
          'document.querySelectorAll(".pc-gabc").forEach(function(b){var g=b.querySelector("script").textContent;'
          'if(window.OPNames&&OPNames.gabc)g=OPNames.gabc(g);'
          'OPChant.render(b,g,{label:b.getAttribute("data-label")||"",mode:b.getAttribute("data-mode")||"",keepTP:true,dropCap:!!b.getAttribute("data-label")});});</script>')
if any(it[0] == 'gabc' for s_ in SECTIONS for it in s_['items']):
    # the chant is drawn before js/shell.js runs (as on the live page)
    tail = tail.replace('<script src="js/shell.js"></script>', RENDER + '\n<script src="js/shell.js"></script>', 1) if 'js/shell.js' in tail else tail.replace('</body>', RENDER + '\n</body>', 1)
    head = head.replace('<link rel="stylesheet" href="style.css">', '<link rel="stylesheet" href="versiculum.css">\n<link rel="stylesheet" href="style.css">', 1)
head = head.replace('</head>', STYLE + '\n</head>', 1)
page = head + '\n'.join(out) + tail
page = page.replace('href="processions.html"', 'href="processions.html" aria-current="page"', 1)
open(R + '/processions.html', 'w', encoding='utf8').write(page)
print('processions.html', len(page))
