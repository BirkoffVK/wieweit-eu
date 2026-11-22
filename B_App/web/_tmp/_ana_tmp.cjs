const fs=require("fs"),path=require("path"),y=require("js-yaml");
function walk(d){let o=[];for(const e of fs.readdirSync(d,{withFileTypes:true})){const p=path.join(d,e.name);if(e.isDirectory())o.push(...walk(p));else if(e.name.endsWith(".yaml")&&!e.name.endsWith(".neu.yaml"))o.push(p)}return o}
for (const root of ["../content/katalog","../content/katalog-regio","../content/kategorien","../content/routenfragen"]) {
  const fs_=walk(root); let n=0, ant=[], typ={}, kompl=0, status={}, gruppen={}, statusK={};
  for(const f of fs_){let k;try{k=y.load(fs.readFileSync(f,"utf8"))}catch(e){continue}
    if(!k||!k.antworten&&!k.eintraege&&!k.answers) continue; const a=k.antworten||k.eintraege||k.answers; if(!Array.isArray(a))continue;
    n++; ant.push(a.length); typ[k.typ]=(typ[k.typ]||0)+1; if(k.komplett)kompl++; status[k.status]=(status[k.status]||0)+1; statusK[k.status_katalog]=(statusK[k.status_katalog]||0)+1;}
  ant.sort((a,b)=>a-b); const q=p=>ant[Math.floor(ant.length*p)]||0;
  console.log(root, "pitanja", n, "odgovora: min",ant[0],"med",q(.5),"p90",q(.9),"max",ant[ant.length-1], "≥20:",ant.filter(x=>x>=20).length,"≥50:",ant.filter(x=>x>=50).length, "typ",JSON.stringify(typ),"komplett",kompl,"status",JSON.stringify(status),"status_katalog",JSON.stringify(statusK));
}
