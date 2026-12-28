#!/usr/bin/env python3
"""covers.py: the painting over each page of the site, written into the page itself, so that it is there from the first moment and nothing jumps
when the scripts come (Joseph, 25 Dec 2026: "Also again make the whole website stunning", "The whole thing"). One list for all: which painting,
where it is held in a wide and in a narrow room, the second name of the page, the painting's colour. js/shell.js (OPCover) and js/rites.js read
it from <body data-cov>. Run after any program that writes a page anew (tools/push_files.sh does); a second run changes nothing.
The names and makers of the paintings: art/pd/CREDITS.md."""
import re, os, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = {   # page: painting, wide, narrow, second name, colour
    'psalms.html': ('met467417', '50% 30%', '40% 40%', 'The psalms, sung', '#5a3b46'),
    'prayers.html': ('met436511', '50% 48%', '50% 60%', 'Prayers for the priest', '#4c4238'),
    'processions.html': ('aic16231', '50% 30%', '50% 22%', 'From the Order’s Processionarium', '#3a2a14'),
    'rubrics.html': ('met471924', '50% 14%', '50% 8%', '', '#4a3626'),
    'breviary-rubrics.html': ('nga33268', '50% 88%', '50% 100%', '', '#6b4a3c'),
    'caeremoniale.html': ('aic80906', '50% 27%', '55% 40%', '', '#4c4650'),
    'about.html': ('met435616', '50% 58%', '86% 60%', '', '#6e463d'),
    'status.html': ('met435809', '50% 45%', '78% 60%', '', '#5c4626'),
    'library.html': ('aic45507', '50% 12%', '40% 0%', '', '#8d8468'),
    'meditation.html': ('aic55565', '50% 36%', '50% 40%', 'A meditation for each day', '#7a5a38'),
    'rites.html': ('met437298', '62% 24%', '62% 40%', '', '#5c4426'),
}
ROOM = {'rites.html': (92, 98), 'library.html': (123, 134), 'rubrics.html': (92, 0), 'breviary-rubrics.html': (92, 0), 'caeremoniale.html': (92, 0), 'prayers.html': (80, 0), 'meditation.html': (80, 0)}   # what the scripts will put under the name (a search, a choice): its room is kept, on a phone and on a computer
WAIT = "<script>if(location.hash.length>1){document.body.classList.remove('ph-cv');document.currentScript.previousElementSibling.classList.add('cov-wait')}</script>"
# the rites and the blessings are one page: the painting by the address
RITES = "<script>(function(c,h){var b=h==='#blessings',i=c.querySelector('img');if(h.length>1&&!b&&h!=='#all'){document.body.classList.remove('ph-cv');c.classList.add('cov-wait');return}if(b){c.querySelector('h1').textContent='Blessings';c.classList.add('rt-tondo');i.style.cssText='--cw:50% 11%;--cn:50% 25%'}i.src='art/pd/w/'+(b?'met437061':i.getAttribute('data-f'))+'.webp'})(document.currentScript.previousElementSibling,location.hash)</script>"
def pic(k, w, n, col): return '<div class="cov-pic hide-print" aria-hidden="true" style="--c:%s"><img alt="" decoding="async" data-f="%s" src="art/pd/w/%s.webp" style="--cw:%s;--cn:%s"></div>' % (col, k, k, w, n)
for f, (k, w, n, s, col) in C.items():
    p = os.path.join(R, f); t = old = open(p, encoding='utf-8').read()
    assert os.path.exists(os.path.join(R, 'art/pd/w', k + '.webp')), k
    t = re.sub(r'<div class="ph-bcov cov[^>]*>.*?</div>(<h1.*?</h1>)(?:<p class="cov-s[^>]*>[^<]*</p>)?</div>(?:<script>(?:if\(location\.hash|\(function\(c,h\)).*?</script>)?', r'\1', t, flags=re.S)   # (what an earlier run wrote)
    m = re.search(r'<body([^>]*)>', t); a = re.sub(r'\s*data-cov="[^"]*"', '', m[1]); cl = re.search(r'class="([^"]*)"', a); L = cl[1].split() if cl else []
    L += [x for x in ('shell', 'ph-cv') if x not in L]; a = re.sub(r'class="[^"]*"', 'class="%s"' % ' '.join(L), a) if cl else ' class="%s"' % ' '.join(L) + a
    t = t[:m.start()] + '<body%s data-cov="%s">' % (a, '|'.join((k, w, n, s, col))) + t[m.end():]
    i = t.index('<div class="content">'); h = re.search(r'<h1.*?</h1>', t[i:], re.S); x, y = i + h.start(), i + h.end()
    o = ROOM.get(f); p0 = pic(k, w, n, col); p0 = p0.replace(' src="art/pd/w/%s.webp"' % k, '') if f == 'rites.html' else p0
    t = t[:x] + ('<div class="ph-bcov cov cov-0" style="--pn:%dpx%s">' % (o[0], ';--pw:%dpx' % o[1] if o[1] else '') if o else '<div class="ph-bcov cov">') + p0 + h[0] + ('<p class="cov-s hide-print">%s</p>' % s if s else '') + '</div>' + (RITES if f == 'rites.html' else WAIT) + t[y:]
    if t != old: open(p, 'w', encoding='utf-8').write(t); print('cover written:', f)

# The first moment of every page (25 Dec 2026): the paper, the colours and the painting of the day as they were on the last visit today (js/shell.js theme()
# keeps them: localStorage thDay), and the look of the page itself, before any script has come; until then a page stood in the site's old cream for as long
# as the line was slow, and then turned.
FIRST = ("<script>/* the first moment: tools/theme/covers.py */(function(){var h=document.documentElement,b=document.body,T={},n=new Date(),m=matchMedia('(max-width: 767px)').matches,t=b.classList.contains('pg-today');"
  "try{T=JSON.parse(localStorage.getItem('thDay')||'{}')}catch(e){}if(T.d!==[n.getFullYear(),n.getMonth()+1,n.getDate()].join('-'))T={h:T.h||'20',s:T.s||'34%'};h.style.setProperty('--th-h',T.h);h.style.setProperty('--th-s',T.s);"
  "if(T.a){var u=function(q){return'url(\"'+new URL('art/pd/'+q+'/'+T.a+'.webp',document.baseURI).href+'\")'};h.style.setProperty('--th-art',u(m&&!t?'thumb':'w'));h.style.setProperty('--th-pos',T.p);if(b.classList.contains('ph-index')&&!/[#&](d|key)=|#\\w/.test(location.hash))h.style.setProperty('--art',u('w'))}"
  "h.classList.add('th-day');b.classList.add('th-day');if(t&&m)b.classList.add('ph-themed');"
  # the painting that is touched grows into the painting of the next page (the other half: js/ui.js, pageswap; the look: shell.css, "Living light")
  "window.OPCov=function(){var L=document.querySelectorAll('.cov:not(.cov-wait),.rt-hero,#mhead,.ph-ohero,.td-day'),i,r;for(i=0;i<L.length;i++){r=L[i].getBoundingClientRect();if(r.width>240&&r.height>120&&r.top<innerHeight*.5&&r.bottom>90)return L[i]}};"
  "addEventListener('pagereveal',function(e){var v=e.viewTransition,c=v&&OPCov();if(c){c.style.viewTransitionName='cover';v.finished.finally(function(){c.style.viewTransitionName=''})}})})()</script>")
PAGES = ['today', 'index', 'office', 'holyweek', 'rites', 'shelves', 'library', 'rubrics', 'breviary-rubrics', 'caeremoniale', 'psalms', 'prayers', 'meditation', 'processions', 'about', 'status', 'ordo', 'settings', 'emergency']
for n in PAGES:
    p = os.path.join(R, n + '.html'); t = old = open(p, encoding='utf-8').read(); m = re.search(r'<body([^>]*)>(?:<script>/\* the first moment.*?</script>)?', t, re.S); a = m[1]
    cl = re.search(r'class="([^"]*)"', a); L = cl[1].split() if cl else []; L += [x for x in ('shell', 'ph-app', 'ph-' + n) if x not in L]
    a = re.sub(r'class="[^"]*"', 'class="%s"' % ' '.join(L), a) if cl else ' class="%s"' % ' '.join(L) + a
    t = t[:m.start()] + '<body%s>%s' % (a, FIRST) + t[m.end():]
    if t != old: open(p, 'w', encoding='utf-8').write(t); print('first moment written:', n)

# One experience (28 Dec 2026): the same opening, the same button and sheet, on every page but the three that have their own (Today, the Office, the Library's front page): one.css, js/one.js
OWN = ('today', 'office', 'shelves')
ALONE = "<script>/* not in a frame */if(window!==top||/[?&](embed|print|autoprint|b)=/.test(location.search))document.body.classList.remove('one')</script>"   # (the booklets lay these pages out in frames)
for n in [x for x in PAGES if x not in OWN] + ['booklet', 'holyweek-set']:
    p = os.path.join(R, n + '.html'); t = old = open(p, encoding='utf-8').read(); m = re.search(r'<body([^>]*)>', t); a = m[1]; cl = re.search(r'class="([^"]*)"', a); L = cl[1].split() if cl else []
    if 'one' not in L: L.append('one')
    a = re.sub(r'class="[^"]*"', 'class="%s"' % ' '.join(L), a) if cl else ' class="%s"' % ' '.join(L) + a; t = t[:m.start()] + '<body%s>' % a + t[m.end():]
    if '/* not in a frame */' not in t: t = re.sub(r'(<body[^>]*>(?:<script>/\* the first moment.*?</script>)?)', lambda q: q[1] + ALONE, t, count=1, flags=re.S)
    if 'min/one.css' not in t: t = t.replace('</head>', '  <link rel="stylesheet" href="min/one.css">\n</head>', 1)
    if 'min/one.js' not in t: t = t[:t.rindex('</body>')] + '<script src="min/one.js"></script>\n' + t[t.rindex('</body>'):]
    if t != old: open(p, 'w', encoding='utf-8').write(t); print('one experience written:', n)
