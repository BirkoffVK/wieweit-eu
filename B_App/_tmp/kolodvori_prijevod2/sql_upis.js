// SQL: prijevodi iz izlaz/<jezik>/ + kopije au/cae→en, bef→fr. node sql_upis.js az bg ...  (bez jezika = samo kopije)
const fs=require('fs');const P=JSON.parse(fs.readFileSync('posao.json','utf8'));
const byId=Object.fromEntries(P.redovi.map(r=>[r.id,r]));const jez=process.argv.slice(2);
const rows=[];if(!jez.length)for(const k of P.kopija)rows.push({k:k.k,o:k.o,s:k.s,t:k.t});
for(const c of jez)for(const f of fs.readdirSync('izlaz/'+c))for(const l of fs.readFileSync(`izlaz/${c}/${f}`,'utf8').replace(/^﻿/,'').split(/\r?\n/)){
 const i=l.indexOf('\t');if(i<0)continue;const id=l.slice(0,i),t=l.slice(i+1).trim();const r=byId[id];if(!r||!t)continue;rows.push({k:r.k,o:r.o,s:c,t});}
fs.mkdirSync('sql',{recursive:true});const oz=jez.length?jez.join('_'):'kopija';const K=1500;
for(let n=0;n*K<rows.length;n++){const data=JSON.stringify(rows.slice(n*K,(n+1)*K)).replace(/'/g,"''");
 fs.writeFileSync(`sql/${oz}_${String(n+1).padStart(2,'0')}.sql`,"-- Opisi kolodvora novih karata: prijevod na jezike igrača (Haiku agenti iz pretplate + Claudeov pregled), 16. 12. 2026.\nbegin;\n"+
 `insert into public.netz_texte (karta, ort, sprache, gruss, text, qa)\nselect x.k, x.o, x.s, '', x.t, 'ki' from jsonb_to_recordset('${data}'::jsonb) as x(k text, o text, s text, t text)\n`+
 "on conflict (karta, ort, sprache) do update set text = excluded.text, geaendert = now() where coalesce(public.netz_texte.text, '') = '';\ncommit;\n");}
console.log('redaka',rows.length);
