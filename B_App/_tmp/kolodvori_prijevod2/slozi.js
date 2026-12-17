// Ulaz za prijevod opisa kolodvora novih karata (16. 12. 2026): ulaz/<jezik>/dio_NN.txt
const fs=require('fs');
const B=JSON.parse(fs.readFileSync('baza.json','utf8'));
const J='az bg bs cs da de el en es et fi fr ga hr hu hy is it ka lt lv mk mt nb nl pl pt ro ru sk sl sq sr sv tr uk'.split(' ');
const BAZA={au:'en',cae:'en',bef:'fr'};
const id={},kopija=[];let n=0;
for(const r of B){r.id='K'+String(++n).padStart(4,'0');r.t=r.t.replace(/[\t\r\n]+/g,' ').trim();}
const posao={};
for(const c of J){posao[c]=[];for(const r of B){const b=BAZA[r.s]||r.s;if(b===c){if(r.s!==c)kopija.push({k:r.k,o:r.o,s:c,t:r.t});continue;}posao[c].push(r);}}
fs.rmSync('ulaz',{recursive:true,force:true});
let uk=0;
for(const c of J){const L=posao[c];uk+=L.length;fs.mkdirSync('ulaz/'+c,{recursive:true});
 for(let i=0;i<L.length;i+=100)fs.writeFileSync(`ulaz/${c}/dio_${String(i/100+1).padStart(2,'0')}.txt`,L.slice(i,i+100).map(r=>[r.id,r.s,r.n,r.t].join('\t')).join('\n')+'\n');}
fs.writeFileSync('posao.json',JSON.stringify({redovi:B,kopija}));
console.log('prijevoda',uk,'kopija',kopija.length,J.map(c=>c+':'+posao[c].length).join(' '));
