import fs from 'node:fs';const P=JSON.parse(fs.readFileSync('posao.json','utf8'));
const S={mk:'cyr',bg:'cyr',ru:'cyr',uk:'cyr',el:'grc',hy:'arm',ka:'geo'};
const R={cyr:/[Ѐ-ӿ]/,grc:/[Ͱ-Ͽἀ-῿]/,arm:/[԰-֏]/,geo:/[Ⴀ-ჿ]/,cjk:/[぀-鿿가-힯]/,ar:/[؀-ۿ]/};
const A={mk:'абвгдѓежзѕијклљмнњопрстќуфхцчџшѐѝ',bg:'абвгдежзийклмнопрстуфхцчшщъьюяѝ',ru:'абвгдеёжзийклмнопрстуфхцчшщъыьэюя',uk:'абвгґдеєжзиіїйклмнопрстуфхцчшщьюя'};
const br=s=>(s.match(/\d+/g)??[]).filter(x=>x.length>1).sort().join();
let los=0;for(const c of process.argv.slice(2)){const e=[];if(!fs.existsSync(`izlaz/${c}.tsv`)){console.log(c,'NEMA');los++;continue}
const L=fs.readFileSync(`izlaz/${c}.tsv`,'utf8').replace(/^\uFEFF/,'').split(/\r?\n/).filter(Boolean).map(l=>l.split('\t'));
if(L.map(x=>x[0]).join()!==P.map(x=>x.id).join())e.push(`ID-jevi ne odgovaraju (${L.length}/57)`);
let naz=0;for(const l of L){const p=P.find(x=>x.id===l[0]);if(!p)continue;if(l.length!==3){e.push(l[0]+': stupaca '+l.length);continue}const[,n,t]=l,m=S[c]??'lat';if(n.trim())naz++;
if(!t.trim())e.push(l[0]+': prazan opis');if(t===p.text)e.push(l[0]+': neprevedeno');if(m!=='lat'&&!n.trim())e.push(l[0]+': fali naziv');
for(const[k,rx]of Object.entries(R))if(k!==m&&rx.test(n+t))e.push(l[0]+': strano pismo '+k);
if(m!=='lat'&&/[A-Za-z]/.test(n+t))e.push(l[0]+': latinica '+(n+' '+t).match(/[A-Za-z]+/g).join(' '));
if(A[c]){const x=[...new Set([...(n+t).toLowerCase()].filter(z=>/[Ѐ-ӿ]/.test(z)&&!A[c].includes(z)))].join('');if(x)e.push(l[0]+': tuđa slova '+x)}
if(/[()[\],;:]/.test(n))e.push(l[0]+': znak u nazivu '+n);if(br(t)!==br(p.text))e.push(`${l[0]}: brojke ${br(p.text)} → ${br(t)}`);
if(t.length<p.text.length*.55||t.length>p.text.length*1.7)e.push(`${l[0]}: duljina ${p.text.length} → ${t.length}`)}
console.log(c,L.length,'naziva',naz,e.length?'\n  '+e.join('\n  '):'u redu');los+=e.length}process.exitCode=los?1:0;
