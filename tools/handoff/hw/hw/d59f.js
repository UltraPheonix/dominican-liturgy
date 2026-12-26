global.window={};require('/tmp/wt-push2/data/holyweek.js');const D=window.HOLYWEEK[process.argv[2]];let n=0;
for(const s of D.sections){console.log('--',s.at,s.la,'|',s.en);for(const l of s.lines){n++;console.log(n,l.g?'G '+l.g+' | '+(l.n||''):l.r?'R '+l.r:l.read?'READ '+l.read:(l.w||'')+' '+l.la+' == '+l.en)}}
