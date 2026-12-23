global.window=global;global.self=global;const R=process.env.R||require('path').join(__dirname,'../../../js/');require(R+'psalm.js');require(R+'mtones.js');require(R+'tones.js');
const T=OPMassTones,P=T._proc,O=OPTones;
const notes=g=>(g.match(/\(([^)]*)\)/g)||[]).map(x=>x.slice(1,-1).replace(/\.$/,'')).filter(x=>!/^[:;,]*$|^f3$/.test(x)).join(' ');
module.exports={T,P,O,notes};
