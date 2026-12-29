import fs from 'node:fs';
// node ispravi.mjs <datoteka.json>: [[jezik,id,staro,novo],…]
let lose=0;for(const[j,id,a,b]of JSON.parse(fs.readFileSync(process.argv[2],'utf8'))){const f=`izlaz/${j}.tsv`;let n=0;
 const t=fs.readFileSync(f,'utf8').split('\n').map(l=>{if(l.startsWith(id+'\t')&&l.includes(a)){n++;return l.replace(a,()=>b)}return l}).join('\n');
 if(n!==1){lose++;console.log('NIJE',j,id,a)}else fs.writeFileSync(f,t)}
console.log('loših',lose);
