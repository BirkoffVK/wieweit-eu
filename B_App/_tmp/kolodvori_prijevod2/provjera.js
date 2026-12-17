// Provjera izlaza: ID-jevi i redoslijed, prazni, neprevedeni, strano pismo. node provjera.js az bg ...
const fs=require('fs');
const SKR={mk:'cyr',bg:'cyr',ru:'cyr',uk:'cyr',el:'grc',hy:'arm',ka:'geo'};
const R={cyr:/[Ѐ-ӿ]/,grc:/[Ͱ-Ͽἀ-῿]/,arm:/[԰-֏]/,geo:/[Ⴀ-ჿ]/,cjk:/[　-鿿가-힯]/,ar:/[؀-ۿ]/};
for(const c of process.argv.slice(2)){
 let n=0,krive=[],prazne=0,ist=0,t={},prim=[];
 if(!fs.existsSync('ulaz/'+c))continue;
 for(const f of fs.readdirSync('ulaz/'+c).sort()){
  const A=fs.readFileSync(`ulaz/${c}/${f}`,'utf8').split('\n').filter(Boolean).map(l=>l.split('\t'));
  let B;try{B=fs.readFileSync(`izlaz/${c}/${f}`,'utf8').replace(/^﻿/,'').split(/\r?\n/).filter(Boolean).map(l=>{const i=l.indexOf('\t');return i<0?[l,'']:[l.slice(0,i),l.slice(i+1)]});}catch(e){krive.push(f+':nema');continue;}
  n+=B.length;
  if(B.map(x=>x[0]).join()!==A.map(a=>a[0]).join())krive.push(f+`(${B.length}/${A.length})`);
  const src=Object.fromEntries(A.map(a=>[a[0],a[3]]));
  for(const [i,tx] of B){if(!tx.trim()){prazne++;continue}
   if(tx.trim()===(src[i]||'').trim())ist++;
   const moje=SKR[c]||'lat';
   for(const [s,rx] of Object.entries(R))if(s!==moje&&rx.test(tx)){t[s]=(t[s]||0)+1;prim.push(i+':'+s)}
   if(moje!=='lat'){const lat=(tx.match(/[A-Za-z]/g)||[]).length;if(lat>tx.length*0.25){t.lat=(t.lat||0)+1;prim.push(i+':lat')}}}
 }
 console.log(c,n,'krive',krive.join(' ')||'-','prazne',prazne,'neprev',ist,JSON.stringify(t),prim.slice(0,6).join(' '));
}
