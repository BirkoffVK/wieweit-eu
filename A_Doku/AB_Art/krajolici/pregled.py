# Pregled svih krajolika (Sprint 86-B4): svaka zemlja u svojoj paleti iz kataloga, svijetlo i tamno, širina računala i mobitela.
# Boje slojeva su PRIJEDLOG za igru (dio A): k1/k2/k3 = boja A sve jače pomiješana s podlogom, k4 = boja B (ako je B preblijeda → A),
# kv = plavkasto uz boju A, ks = gotovo bijela. Preblijeda B (svjetlina > 0,45) → k4 = A potamnjena (inače se kuće ne vide). Mobitel: 390 × 195 px, preserveAspectRatio="xMidYMax slice" (vidi se sredina ~400 jedinica).
import json, os, html

CSS = """
body{font:14px/1.4 system-ui,sans-serif;margin:0;background:#ECEAE4;color:#222}
header{padding:16px 20px;background:#fff;border-bottom:1px solid #ddd;position:sticky;top:0;z-index:2}
header h1{font-size:18px;margin:0 0 4px} header p{margin:2px 0;color:#555;font-size:13px}
nav a{margin-right:8px;font-size:12px}
h2{margin:28px 20px 8px;font-size:16px}
.kart{background:#fff;margin:10px 20px;border-radius:10px;padding:10px 12px;box-shadow:0 1px 3px #0002}
.kart b{font-size:14px} .kart .meta{color:#666;font-size:12px;margin-left:6px}
.red{display:flex;gap:10px;flex-wrap:wrap;margin-top:8px;align-items:flex-end}
.okvir{border-radius:8px;overflow:hidden;position:relative;background:var(--bg)}
.okvir.pc{width:540px;height:100px} .okvir.mob{width:195px;height:98px}
.okvir svg{position:absolute;left:0;bottom:0;width:100%;height:100%;display:block}
.svj{--bg:#F6F4EF} .tam{--bg:#16191E}
.k1{fill:color-mix(in srgb,var(--a) 16%,var(--bg))} .k2{fill:color-mix(in srgb,var(--a) 30%,var(--bg))}
.k3{fill:color-mix(in srgb,var(--a) 46%,var(--bg))} .k4{fill:color-mix(in srgb,var(--b4) 72%,var(--bg))}
.kv{fill:color-mix(in srgb,color-mix(in srgb,var(--a) 35%,#6C9CC8) 38%,var(--bg))} .ks{fill:color-mix(in srgb,#fff 82%,var(--a))}
.tam .k1{fill:color-mix(in srgb,var(--a) 26%,var(--bg))} .tam .k2{fill:color-mix(in srgb,var(--a) 38%,var(--bg))}
.tam .k3{fill:color-mix(in srgb,var(--a) 50%,var(--bg))} .tam .k4{fill:color-mix(in srgb,var(--b4) 80%,var(--bg))}
.tam .kv{fill:color-mix(in srgb,color-mix(in srgb,var(--a) 35%,#6C9CC8) 40%,var(--bg))} .tam .ks{fill:color-mix(in srgb,#fff 58%,var(--bg))}
.greska{color:#B00;font-weight:600}
.reg{font-size:11px;color:#777;margin-top:4px}
.boje span{display:inline-block;width:12px;height:12px;border-radius:3px;margin-left:3px;vertical-align:-2px;border:1px solid #0002}
"""

JS = """
function lum(h){const c=[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4);return .2126*c[0]+.7152*c[1]+.0722*c[2]}
const box=document.getElementById('sadrzaj');let skup='';
for(const k of POPIS){
  if(k.skupina!==skup){skup=k.skupina;const h=document.createElement('h2');h.textContent=skup;h.id='s'+skup.length;box.appendChild(h)}
  const d=document.createElement('div');d.className='kart';
  const b4=lum(k.boje[1])>0.45?`color-mix(in srgb,${k.boje[0]} 78%,#000)`:k.boje[1];
  d.style.cssText=`--a:${k.boje[0]};--b4:${b4}`;
  const mob=k.svg.replace('<svg ','<svg preserveAspectRatio="xMidYMax slice" ');
  const pc=k.svg.replace('<svg ','<svg preserveAspectRatio="xMidYMax slice" ');
  d.innerHTML=`<b>${k.naziv} – ${k.podrucje?k.podrucje:'osnovni'}</b><span class="meta">${k.datoteka} · tema ${k.tema} · ${k.kb} KB</span>
   <span class="boje">${k.boje.map(c=>`<span style="background:${c}"></span>`).join('')}</span>
   ${k.greske.length?`<span class="greska"> ${k.greske.join(', ')}</span>`:''}
   ${k.regije.length?`<div class="reg">regije: ${k.regije.join(', ')}</div>`:''}
   <div class="red"><div class="okvir pc svj">${pc}</div><div class="okvir mob svj">${mob}</div></div>
   <div class="red"><div class="okvir pc tam">${pc}</div><div class="okvir mob tam">${mob}</div></div>`;
  box.appendChild(d)}
"""


def napravi(base, popis):
    n_osn = sum(1 for p in popis if not p['podrucje']); n_pod = len(popis) - n_osn
    podaci = [{k: p[k] for k in ('kod', 'naziv', 'skupina', 'boje', 'datoteka', 'tema', 'podrucje', 'regije', 'greske', 'kb', 'svg')} for p in popis]
    skupine = []
    for p in popis:
        if p['skupina'] not in skupine: skupine.append(p['skupina'])
    nav = ''.join(f'<a href="#s{len(s)}">{html.escape(s)}</a>' for s in skupine)
    out = ('<!DOCTYPE html><html lang="hr"><head><meta charset="utf-8"><title>Krajolici – pregled (Sprint 86)</title>'
           f'<style>{CSS}</style></head><body><header><h1>Krajolici – pregled (Sprint 86-B)</h1>'
           f'<p>{n_osn} osnovnih krajolika (zemlje iz kataloga paleta) + {n_pod} krajolika po području za 8 aktivnih karata. '
           'Gore svijetlo, dolje tamno; lijevo računalo (cijela širina), desno mobitel (sredina, ~400 jedinica).</p>'
           '<p>Boje slojeva su prijedlog za igru (paleta zemlje A/B/C iz kataloga) – u igri ih daje dio A. Područja su prijedlog – čekaju potvrdu.</p>'
           f'<nav>{nav}</nav></header><div id="sadrzaj"></div>'
           f'<script>const POPIS={json.dumps(podaci, ensure_ascii=False)};{JS}</script></body></html>')
    open(os.path.join(base, 'pregled.html'), 'w', encoding='utf-8').write(out)
