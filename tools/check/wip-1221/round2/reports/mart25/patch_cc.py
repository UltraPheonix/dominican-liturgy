import re
s=open('control_centre.html',encoding='utf-8').read()
def R(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]); s=s.replace(a,b)
R('<meta name="theme-color" content="#f6f3ee"','<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Control centre">\n<meta name="theme-color" content="#f6f3ee"')
# ---- style
i=s.index('@media (max-width:860px)'); j=s.index('</style>')
s=s[:i]+'''/* 21 Dec 2026 (Joseph: "improve the web view a lot"): what is going on now comes first; empty boxes are gone; the phone has its own layout */
.off-bar{display:none;gap:10px;align-items:center;margin:0 0 14px;padding:12px 14px;border-radius:10px;background:var(--badbg);color:var(--bad);font-weight:600}.off-bar.on{display:flex}
body.gone .sec{opacity:.55}
.pj-top{display:flex;align-items:center;gap:14px;padding:14px 16px 4px}.pj-top b{font-size:22px;font-weight:650;font-variant-numeric:tabular-nums}.pj-top .bar{flex:1}
.pj{list-style:none;margin:0;padding:6px 0 8px}
.pj li{display:grid;grid-template-columns:22px minmax(0,1fr) auto;gap:10px;align-items:start;padding:9px 16px;border-top:1px solid var(--line2)}.pj li:first-child{border-top:0}
.pj .dot{width:18px;height:18px;margin-top:1px;border-radius:50%;display:grid;place-items:center;background:var(--mutebg);color:var(--ink2)}.pj .dot svg{width:11px;height:11px}
.pj .run .dot{background:var(--runbg);color:var(--run)}.pj .run .dot::after{content:"";width:8px;height:8px;border-radius:50%;background:currentColor;animation:pulse 1.6s infinite}
.pj .done .dot{background:var(--okbg);color:var(--ok)}.pj .stopped .dot{background:var(--badbg);color:var(--bad)}
.pj .nm{font-weight:600}.pj .nt{color:var(--ink2);font-size:13px;margin-top:1px;overflow-wrap:anywhere}.pj .rt{font-size:12.5px;color:var(--ink3);white-space:nowrap;padding-top:1px}
.fact{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:3px 12px;padding:9px 0;border-top:1px solid var(--line2);font-size:13.5px}.fact:first-of-type{border-top:0;padding-top:0}
.fact b{font-weight:600;font-variant-numeric:tabular-nums;text-align:right}.fact .bar{grid-column:1/-1}
.linkrow{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}.linkrow a{text-decoration:none;color:var(--ink)}
details.fin{border-top:1px solid var(--line2)}details.fin summary{padding:12px 16px;cursor:pointer;color:var(--ink2);font-weight:550;list-style:none;display:flex;gap:8px;align-items:center}
details.fin summary::before{content:"›";transition:transform .15s;color:var(--ink3)}details.fin[open] summary::before{transform:rotate(90deg)}details.fin summary::-webkit-details-marker{display:none}
.addr{display:grid;gap:8px;margin:0}.addr div{display:grid;gap:2px}.addr a{font-family:var(--mono);font-size:13px;overflow-wrap:anywhere}
#moreBtn{display:none}
:focus-visible{outline:2px solid var(--run);outline-offset:2px}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
@media (max-width:860px){
 body{padding-bottom:calc(66px + env(safe-area-inset-bottom))}
 .app{display:block}.brand,.side-foot,.nav kbd{display:none}
 .side{position:fixed;inset:auto 0 0 0;z-index:15;height:auto;padding:4px 6px calc(4px + env(safe-area-inset-bottom));border-right:0;border-top:1px solid var(--line);background:var(--panel);box-shadow:0 -4px 18px rgba(0,0,0,.06)}
 .nav{display:grid;grid-template-columns:repeat(5,1fr);gap:0}
 .nav button{position:relative;flex-direction:column;gap:3px;min-height:52px;padding:7px 2px;justify-content:center;text-align:center;font-size:11px;font-weight:600;border-radius:10px}
 .nav button svg{width:21px;height:21px}.nav button span:not(.badge){max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
 .nav button[aria-current=true]{background:none;box-shadow:none;color:var(--accent)}
 .nav .badge{position:absolute;top:3px;left:calc(50% + 6px);margin:0;min-width:9px;height:9px;padding:0;font-size:0;line-height:0;background:var(--run)}.nav .badge.bad{background:var(--bad)}
 .nav button:not([data-m]){display:none}#moreBtn{display:flex}
 .side.more .nav button:not([data-m]):not(#moreBtn){display:flex;order:-1;border-bottom:1px solid var(--line2);border-radius:0}
 main{padding:0 12px 20px}
 .top{position:sticky;top:0;flex-wrap:wrap;gap:8px 10px;padding:calc(10px + env(safe-area-inset-top)) 0 10px;background:var(--bg)}.top h1{font-size:22px}
 .top #lockBtn{display:none}.top .btn{height:40px;padding:0 15px;margin-left:auto;order:2}.state-pill{order:1}
 .chips{order:3;flex:1 0 100%;flex-wrap:nowrap;overflow-x:auto;margin:0 -12px;padding:0 12px;justify-content:flex-start;scrollbar-width:none}.chips::-webkit-scrollbar{display:none}
 .grid{gap:12px}.sec-h{margin-bottom:10px}
 .btn{height:40px}.btn.sm{height:34px;font-size:13px}.ib{width:40px;height:40px}.ib svg{width:18px;height:18px}.field{height:42px!important;font-size:16px}
 .toolbar>.field,.card-h .tools .field{width:100%!important;max-width:none!important;margin-left:0!important}
 .seg{max-width:100%;overflow-x:auto;scrollbar-width:none;margin-left:0!important}.seg button{padding:10px 13px;white-space:nowrap}
 .card-h{flex-wrap:wrap}.card-h .tools{flex-wrap:wrap}
 /* tables become cards */
 .tbl.rows,.tbl.rows tbody{display:block}.tbl.rows tr{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px 12px;align-items:center;padding:13px 16px;border-bottom:1px solid var(--line2)}
 .tbl.rows tr:last-child{border-bottom:0}.tbl.rows tr:has(th){display:none}.tbl.rows td{display:block;padding:0;border:0}.tbl.rows td.hide-m,.tbl.rows td:empty{display:none}.tbl.rows td.wide{grid-column:1/-1}
 .tbl .t2{display:none}.acts{flex-wrap:wrap;justify-content:flex-start}
 .doubt{grid-template-columns:1fr}.feed li{grid-template-columns:52px minmax(0,1fr)}.feed .src{display:none}
 .logbox{height:55vh}.toast{bottom:calc(78px + env(safe-area-inset-bottom));width:max-content;max-width:92vw}.drawer{width:100vw}
 .modal{align-items:flex-start;padding-top:18vh}.modal .box{width:min(360px,92vw)!important}}
'''+s[j:]
# ---- overview markup
i=s.index('    <div class="grid">\n      <div class="card s8"><div class="card-h"><h3>What’s going on'); j=s.index('  </section>\n\n  <!-- TASKS -->')
s=s[:i]+'''    <div class="grid">
      <div class="card s8" id="pjCard" hidden><div class="card-h"><h3 id="pjTitle"></h3><span class="sub" id="pjSub"></span></div><div class="card-b flush" id="pjBody"></div></div>
      <div class="card s4" id="siteCard"><div class="card-h"><h3>The website</h3><span class="sub" id="siteSub"></span></div><div class="card-b" id="siteBody"></div></div>
      <div class="card s8" id="runCard"><div class="card-h"><h3>Running on this Mac</h3><span class="sub" id="runSub"></span><div class="tools"><button class="btn sm" data-go="tasks">All tasks</button></div></div><div class="card-b flush" id="running"></div></div>
      <div class="card s8"><div class="card-h"><h3>This Mac, in words</h3><span class="sub" id="sayTime"></span></div><div class="card-b"><ul class="say" id="say"></ul></div></div>
      <div class="card s4"><div class="card-h"><h3>Mac</h3><span class="sub" id="macSub"></span><div class="tools"><button class="btn sm" data-go="mac">Details</button></div></div><div class="card-b" id="macMini"></div></div>
      <div class="card s12" id="nextCard"><div class="card-h"><h3>Up next</h3><span class="sub" id="nextSub"></span></div><div class="card-b flush" id="upnext"></div></div>
      <div class="card s12"><div class="card-h"><h3>Recent activity</h3><div class="tools"><button class="btn sm" data-go="activity">All activity</button></div></div><div class="card-b flush"><ul class="feed" id="feedMini"></ul></div></div>
    </div>
'''+s[j:]
R('  <div id="alerts"></div>','  <div class="off-bar" id="offBar" role="alert"><span></span></div>\n  <div id="alerts"></div>')
R('<table class="tbl" id="tTable">','<table class="tbl rows" id="tTable">'); R('<table class="tbl" id="rqTable"></table>','<div id="rqTable"></div>'); R('<table class="tbl" id="pTable">','<table class="tbl rows" id="pTable">')
# ---- navigation: four places and More on the phone
R('''return '<button data-sec="'+s[0]+'">'+ic(s[2])''','''return '<button data-sec="'+s[0]+'"'+(/^(overview|tasks|reading|mac)$/.test(s[0])?' data-m':'')+'>'+ic(s[2])''')
R("<kbd>'+(i+1)+'</kbd></button>'}).join('');","<kbd>'+(i+1)+'</kbd></button>'}).join('')+'<button id=\"moreBtn\" data-m aria-expanded=\"false\"><svg viewBox=\"0 0 20 20\"><circle cx=\"4\" cy=\"10\" r=\"1.7\" fill=\"currentColor\"/><circle cx=\"10\" cy=\"10\" r=\"1.7\" fill=\"currentColor\"/><circle cx=\"16\" cy=\"10\" r=\"1.7\" fill=\"currentColor\"/></svg><span>More</span></button>';\nvar SIDE=document.querySelector('.side');function more(on){SIDE.classList.toggle('more',on);$('moreBtn').setAttribute('aria-expanded',on)}\n$('moreBtn').onclick=function(e){e.stopPropagation();more(!SIDE.classList.contains('more'))};document.addEventListener('click',function(e){if(!e.target.closest('#moreBtn'))more(false)});")
s=s.replace("'Book reading & labels','book'","'Reading','book'").replace("'Activity & logs','act'","'Activity','act'")
R("$('title').textContent=SECS.filter","$('moreBtn').setAttribute('aria-current',!/^(overview|tasks|reading|mac)$/.test(sec));$('title').textContent=SECS.filter")
# ---- is the Mac really answering?
R('''var want=['status','vitals','jobs'];''','''var want=['status','vitals','jobs','project'],good=0;''')
R("return get('/'+k).then(function(d){D[k]=d}).catch(function(){})})).then(function(){\n  busy=false;lastOK=Date.now();conn(true);","return get('/'+k).then(function(d){D[k]=d;good++}).catch(function(){})})).then(function(){\n  busy=false;if(!good){conn(false);return}lastOK=Date.now();conn(true);")
R("function conn(ok){","function conn(ok){document.body.classList.toggle('gone',!ok);var o=$('offBar');o.classList.toggle('on',!ok);if(!ok)o.firstElementChild.textContent='The Mac isn’t answering. It may be asleep, or on another network. '+(lastOK?'What you see is from '+new Date(lastOK).toLocaleTimeString('en-GB',{hour:'2-digit',minute:'2-digit'})+'.':'')+' Trying again every '+every+' s.';\n ")
R("var every=+lsg('ccEvery','5');var timer=null;","var timer=null;")
R("var lastOK=0,busy=false;","var lastOK=0,busy=false,every=+lsg('ccEvery','5');\ndocument.addEventListener('visibilitychange',function(){if(!document.hidden)refresh(true)});   // back from another app: fresh at once")
# ---- drawing: the project first
R("function summary(){","""function projItems(){return ((D.project||{}).check||{}).items||[]}
function projRunning(){return projItems().filter(function(i){return i.state=='run'}).length}
var TICK='<svg viewBox="0 0 12 12"><path d="M2 6.5l2.6 2.6L10 3.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
function drawProject(){var P=D.project||{},C=P.check,W=P.site||{},X=W.status||{};
 $('pjCard').hidden=!(C&&C.items&&C.items.length);
 if(C&&C.items){var it=C.items,dn=it.filter(function(i){return i.state=='done'}).length;$('pjTitle').textContent=C.title||'';$('pjSub').textContent=C.updated?'updated '+ago(C.updated):'';
  $('pjBody').innerHTML='<div class="pj-top"><b>'+dn+' of '+it.length+'</b><span class="muted">finished</span>'+bar(100*dn/it.length,'ok')+'</div>'+(C.note?'<div class="small" style="padding:4px 16px 8px;color:var(--ink2)">'+esc(C.note)+'</div>':'')+'<ul class="pj">'+it.map(function(i){return '<li class="'+esc(i.state)+'"><span class="dot">'+(i.state=='done'?TICK:'')+'</span><span><span class="nm">'+esc(i.name)+'</span><div class="nt">'+esc(i.note||'')+'</div></span><span class="rt">'+({run:'Checking',done:'Done',wait:'Waiting',stopped:'Stopped'}[i.state]||'')+'</span></li>'}).join('')+'</ul>'}
 var o=X.o54_days||{},p=X.o09_parts||{},q=X.o54_questions||{},f=function(l,v,pp){return '<div class="fact"><span>'+l+'</span><b>'+v+'</b>'+(pp!=null?bar(pp,pp>=100?'ok':''):'')+'</div>'};
 $('siteSub').innerHTML=W.up===undefined?'':chip(W.up?'done':'failed',W.up?'Online':'Not answering');
 $('siteBody').innerHTML=X.version?f('Version',X.version+(X.updated?' · '+clock(Date.parse(X.updated)/1000):''))+(o.total?f('1954 Office: days from the 1924 book',n(o.b24a)+' of '+n(o.total),pc(o.b24a,o.total)):'')+(p.days?f('1909 Office: days complete',n(p.days-p.days_with_placeholder)+' of '+n(p.days),pc(p.days-p.days_with_placeholder,p.days)):'')+(q.settled!=null?f('Rubric questions settled',n(q.settled)+' of '+n(q.settled+q.open),pc(q.settled,q.settled+q.open)):'')+
  '<div class="linkrow"><a class="btn sm" href="https://dominicanrite.com/" target="_blank" rel="noopener">Open the site</a><a class="btn sm" href="https://dominicanrite.com/status.html" target="_blank" rel="noopener">Status page</a></div>':'<div class="empty">Asking dominicanrite.com…</div>'}
function summary(){""")
R("else if(!paused)out.push(['','No task is running.'+(q.length?'':' The queue is empty.')]);","else if(!paused&&S.main!='running'&&(S.labelling||{}).state!='running')out.push(['','None of the Mac’s own tasks is running'+(q.length?'.':', and none is waiting.')]);\n var B=S.bionic;if(B)out.push([B.indexOf('dots.mocr')>=0?'ok':'warn',B.indexOf('dots.mocr')>=0?'The page reader (Bionic, dots.mocr) is on and answering.':'Bionic is on, but the page reader (dots.mocr) is not in its list.']);else if(D.status)out.push(['','The page reader (Bionic) is off.']);")
R("nrun=jobsOf(['running']).length+","nchk=projRunning(),nrun=jobsOf(['running']).length+")
R("paused?'Paused':nrun?nrun+' running':'Idle'","paused?'Paused':nchk?nchk+' checking'+(nrun?', '+nrun+' running':''):nrun?nrun+' running':'Idle'")
R("(paused?'pause':nrun?'run':'idle')","(paused?'pause':nrun||nchk?'run':'idle')")
R("'% ⚡':'')" if "'% ⚡':'')" in s else "(S.charging=='charging'?' ⚡':'')","(S.charging=='charging'?' ⚡':''),+S.battery<=20&&S.charging!='charging'")
i=s.index(" var J=jobsOf();var c=function(s){return jobsOf(s).length};"); j=s.index(" var run=jobsOf(['running','paused']);$('running')")
s=s[:i]+" drawProject();var c=function(s){return jobsOf(s).length};\n"+s[j:]
R("$('runSub').textContent=run.length?","$('runCard').style.display=run.length?'':'none';$('runSub').textContent=run.length?")
R("$('nextSub').textContent=c(['queued','waiting'])+' waiting';","$('nextCard').style.display=nx.length?'':'none';$('nextSub').textContent=c(['queued','waiting'])+' waiting';")
# ---- tasks: cells for the phone
R("""<td class="num muted">'+j.n+'</td><td><div class="t1">'+esc(j.title)+'</div><div class="t2">'+esc(j.group||'')""","""<td class="num muted hide-m">'+j.n+'</td><td><div class="t1">'+esc(j.title)+'</div><div class="t2">'+esc(j.group||'')""")
R("""<td><span class="kind">'+esc(j.kind)+'</span></td><td>'+chip(j.status)+'</td><td>'+bar(""","""<td class="hide-m"><span class="kind">'+esc(j.kind)+'</span></td><td>'+chip(j.status)+'</td><td class="wide">'+bar(""")
open('cc_new.html','w',encoding='utf-8').write(s); print('ok1',len(s))
