s=open('cc_new.html',encoding='utf-8').read()
def R(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:100]); s=s.replace(a,b)
R("""<td class="small num" style="white-space:nowrap">'+(j.status=='running'""","""<td class="small num hide-m" style="white-space:nowrap">'+(j.status=='running'""")
R("MB':'')+'</td><td>'+jobActs(j)+'</td></tr>'}","MB':'')+'</td><td class=\"wide\">'+jobActs(j)+'</td></tr>'}")
# reading queue: what is left first, the finished books folded, plain names
i=s.index(" $('rqTable').innerHTML="); j=s.index(" var cb=books.filter(function(b){return b.id==S.current})[0];\n $('rNow')")
s=s[:i]+""" var row=function(b){
  var isL=b.kind=='label',p=b.total?pc(b.done,b.total):0,cur_=b.id==S.current&&S.main=='running',fin=fin_(b);
  var a=function(x,icon,tip,dis){return '<button class="ib" data-rq="'+esc(b.id)+'" data-ra="'+x+'" title="'+tip+'" aria-label="'+tip+'"'+(dis?' disabled':'')+'>'+ic(icon)+'</button>'};
  return '<tr><td><div class="t1">'+esc(bookName(b.name))+(cur_?' '+chip('running','Now'):'')+(b.hold?' '+chip('held'):'')+'</div><div class="t2">'+(isL?'labelling · from '+esc(bookName(b.source))+(b.sourceRead?'':' (not read yet)'):'')+(b.fails?' <span style="color:var(--bad)">'+b.fails+' failed pages</span>':'')+'</div></td><td class="small num">'+n(b.done)+(fin?'':' / '+n(b.total))+(isL?' feasts':' pages')+'</td>'+(fin?'':'<td class="wide">'+bar(p,'')+'</td>')+'<td class="small muted">'+(isL?'':b.vision>=b.total?'read twice':b.vision?'second reading '+n(b.vision)+' / '+n(b.total)+(b.visionNow?' · running':''):'read once')+'</td><td class="wide"><div class="acts">'+(fin?'':a('top','top','Next in the queue')+a('up','up','Up')+a('down','down','Down')+(b.hold?a('unhold','hold','Release'):a('hold','hold','Hold')))+(isL||!b.fails?'':a('retry','again','Try failed pages again'))+(isL||b.vision>=b.total?'':a('vision','eye','Second reading with Vision'))+'</div></td></tr>'};
 var fin_=function(b){return b.total>0&&b.done+(b.fails||0)>=b.total},todo=books.filter(function(b){return !fin_(b)}),dn=books.filter(fin_),open_=$('rqTable').querySelector('details');open_=open_&&open_.open;
 $('rqSub').textContent=todo.length?todo.length+' to do':'everything is read';
 $('rqTable').innerHTML=(todo.length?'<table class="tbl rows">'+todo.map(row).join('')+'</table>':'<div class="empty">Every book and labelling job in the queue is finished.</div>')+(dn.length?'<details class="fin"'+(open_?' open':'')+'><summary>'+dn.length+' finished: '+dn.filter(function(b){return b.kind!='label'}).length+' books, '+dn.filter(function(b){return b.kind=='label'}).length+' labelling jobs</summary><table class="tbl rows">'+dn.map(row).join('')+'</table></details>':'');
"""+s[j:]
R("// reading\nfunction drawReading()","""// reading
var BOOKS={breviarium_1909_v1:'Breviary of 1909, vol. 1',breviarium_1909_v2:'Breviary of 1909, vol. 2',breviarium_1924:'Breviary of 1924',martyrologium_1890:'Martyrology of 1890',triduo_1927:'Triduum of 1927',hebdomada_sancta_1890:'Holy Week of 1890',horae_diurnae_1903:'Day Hours of 1903',completorium_1911:'Compline of 1911',completorium_1849:'Compline of 1849',vesperale_1900:'Vesperal of 1900',supplementum_vesperarum_1923:'Vespers supplement of 1923',officium_bmv_1895:'Office of Our Lady of 1895',antiphonarium_1862_t1:'Antiphonary of 1862, vol. 1',antiphonarium_1862_t2:'Antiphonary of 1862, vol. 2'};
function bookName(x){var k=String(x||'').replace(/ /g,'_');return BOOKS[k]||(/^ordo_\\d+$/.test(k)?'Ordo of '+k.slice(5):x)}
function drawReading()""")
R("<dt>Book</dt><dd>'+esc(cb?cb.name:'—')","<dt>'+(S.main=='running'?'Book':'Last book')+'</dt><dd>'+esc(cb?bookName(cb.name):'—')")
R("<b>'+esc(cb?cb.name:S.current)+'</b>, '+n(S.curleft)","<b>'+esc(cb?bookName(cb.name):S.current)+'</b>, '+n(S.curleft)")
R("esc((S.bionic||[]).join(', ')||'not answering')","(S.bionic?(S.bionic.indexOf('dots.mocr')>=0?'on, dots.mocr ready':'on, without dots.mocr'):'off')")
# processes on the phone
R("""</div></td><td class="small">'+esc(p.job||'')+'</td><td class="num small">'+p.pid+'</td><td>'+chip(""","""</div></td><td class="small hide-m">'+esc(p.job||'')+'</td><td class="num small hide-m">'+p.pid+'</td><td>'+chip(""")
R("""</td><td class="num">'+p.cpu+'%</td><td class="num">'+n(p.mem)+' MB</td><td class="small num">'+esc(p.etime)+'</td><td><div""","""</td><td class="num small">CPU '+p.cpu+'%</td><td class="num small">'+n(p.mem)+' MB</td><td class="small num hide-m">'+esc(p.etime)+'</td><td class="wide"><div""")
# settings: how to open it elsewhere
i=s.index("""<div class="card s6"><div class="card-h"><h3>This page</h3>""")
s=s[:i]+"""<div class="card s6"><div class="card-h"><h3>Open it on your phone</h3></div><div class="card-b"><div class="addr" id="addr"></div><p class="small muted" style="margin:12px 0 0">In Safari, use Share, then Add to Home Screen, to keep it like an app. It answers only while the Mac is awake.</p></div></div>
      """+s[i:]
R("$('here').textContent=location.origin;","$('here').textContent=location.origin;var A=(D.project||{}).addr||{};$('addr').innerHTML=(A.lan||[]).map(function(x){return '<div><span class=\"small muted\">On the same Wi-Fi, or when the Mac uses your phone’s hotspot</span><a href=\"http://'+esc(x)+':8765\">http://'+esc(x)+':8765</a></div>'}).join('')+(A.tailscale?'<div><span class=\"small muted\">From anywhere, with Tailscale</span><a href=\"http://'+esc(A.tailscale)+':8765\">http://'+esc(A.tailscale)+':8765</a></div>':'<div class=\"small muted\">From anywhere: Tailscale is off on the Mac. Open Tailscale there to use it.</div>');")
R("if(e.key>='1'&&e.key<='8')","if(e.key>='1'&&e.key<='9')")
i=s.index(" <kbd>1</kbd><span>Overview</span>"); j=s.index(" <kbd>P</kbd><span>Pause all")
s=s[:i]+' <kbd>1</kbd><span>Overview</span><kbd>2</kbd><span>Tasks</span><kbd>3</kbd><span>Reading</span><kbd>4</kbd><span>Review words</span><kbd>5</kbd><span>Chant reader</span><kbd>6</kbd><span>Mac</span><kbd>7</kbd><span>Processes</span><kbd>8</kbd><span>Activity</span><kbd>9</kbd><span>Settings</span>\n'+s[j:]
s=s.replace("$('title').textContent=SECS.filter(function(s){return s[0]==sec})[0][1];refresh(true)","$('title').textContent=SECS.filter(function(s){return s[0]==sec})[0][1];if(D.status)draw();refresh(true)")
open('cc/control_centre.html','w',encoding='utf-8').write(s); print(len(s))
