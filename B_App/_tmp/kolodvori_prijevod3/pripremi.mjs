import fs from 'node:fs';
const t=fs.readFileSync(process.argv[2],'utf8');const R=JSON.parse(t.slice(t.indexOf('{'))).rows;
const JEZ=["az","bg","bs","cs","da","de","el","en","et","fi","fr","ga","hr","hu","hy","is","it","ka","lb","lt","lv","mk","mt","nb","nl","pl","pt","ro","ru","sk","sl","sq","sr","sv","tr","uk"];
const q=`SELECT ?q ?l WHERE { VALUES ?q { ${R.map(x=>'wd:'+x.wikidata).join(' ')} } ?q rdfs:label ?l . FILTER(LANG(?l) IN (${[...JEZ,'sr-el','sr-latn'].map(j=>`"${j}"`).join(',')})) }`;
const r=await fetch('https://query.wikidata.org/sparql',{method:'POST',headers:{Accept:'application/sparql-results+json','Content-Type':'application/x-www-form-urlencoded','User-Agent':'station-name-lookup/1.0'},body:new URLSearchParams({query:q})});
if(!r.ok)throw new Error(r.status);const W={};for(const b of (await r.json()).results.bindings)(W[b.q.value.split('/').pop()]??={})[b.l['xml:lang']]=b.l.value;
fs.writeFileSync('posao.json',JSON.stringify(R.map(({id,mx_id,name,wikidata,text})=>({id,mx_id,name,wikidata,text})),null,1));
for(const j of JEZ){const red=R.map(x=>{const w=W[x.wikidata]??{};const l=(j==='sr'?(w['sr-el']??w['sr-latn']??w.sr):w[j])??'';return [x.id,x.name,l.replace(/\s*\(.*\)$/,'').split(',')[0],x.text].join('\t')});fs.writeFileSync(`ulaz/${j}.tsv`,red.join('\n')+'\n');console.log(j,red.filter(l=>l.split('\t')[2]).length)}
