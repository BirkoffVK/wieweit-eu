"use client";
// Sprint 86-03 (Kresimir 12. 12. 2026, varijanta D): pozadina u bojama zemlje igre – tri sloja iza sadržaja, nikad iza teksta kartica.
//  1. gore desno: mreža zemlje (obris, veze, kolodvori karte iz baze), blijedi prema sredini;
//  2. dolje lijevo: manja karta s vožnjom dana – prijeđeni dio pun, žuta točkica stalno kruži od polazišta do kolodvora igrača;
//     13. 12. (Kresimir): samo dok igrač odgovara na pitanja vožnje (mali distraktor i dekoracija) – prije Abfahrta i nakon vožnje je nema,
//     nakon vožnje animacija je na glavnoj karti (Tagesbilanz, ponavljanje vožnje);
//  3. donji rub: krajolik zemlje, po području kolodvora igrača (pretapanje pri prelasku u drugo područje). Bez krajolika → prazno (bez zamjene);
//     karta bez osnovnog krajolika (IR) prije prve vožnje: nasumični krajolik jednog područja (14. 12.).
// 87-06c: IR karta – i boje prate zemlju kolodvora igrača (karte.farben države, prijelaz u CSS-u); bez vožnje boje IR karte (ili prve države).
// Boje: karte.farben (A, B, C – katalog paleta), tamni način iz istih boja (CSS). Sloj ne prima klik ni fokus, čitač ekrana ga ne vidi.
// Animacija: prekidač u Putniku + „manje kretanja“ sustava (lib/pozadina.ts); bez animacije točkica stoji na kolodvoru igrača.
import { useEffect, useMemo, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { FM, KARTE, L, pozadinaLaden, type PozadinaDaten } from "@/lib/liga";
import { position } from "@/lib/netz";
import { netzAusPfad } from "@/lib/tagNetz";
import { useAnimacija, usePozadinaFahrt } from "@/lib/pozadina";

const KLASE = new Set(["k1", "k2", "k3", "k4", "kv", "ks"]);
const PUT_D = /^[MmLlHhVvCcSsQqTtAaZz0-9.,\s+-eE]+$/;
const SVG_CACHE = new Map<string, Promise<string>>();

// krajolik iz Workera (/krajolici/<ime>.svg) – zadržava se samo <path class="k…" d="…"> (boje daje CSS), sve ostalo se odbacuje
function krajolikLaden(ime: string): Promise<string> {
  let p = SVG_CACHE.get(ime);
  if (!p) {
    p = fetch(`/krajolici/${ime}.svg`)
      .then((r) => (r.ok ? r.text() : ""))
      .then((txt) => {
        if (!txt) return "";
        const doc = new DOMParser().parseFromString(txt, "image/svg+xml");
        return [...doc.querySelectorAll("path")]
          .map((el) => [el.getAttribute("class") ?? "", el.getAttribute("d") ?? ""])
          .filter(([k, d]) => KLASE.has(k) && PUT_D.test(d))
          .map(([k, d]) => `<path class="${k}" d="${d}"/>`)
          .join("");
      })
      .catch(() => "");
    SVG_CACHE.set(ime, p);
  }
  return p;
}

const svjetlina = (hex: string) => {
  const n = parseInt(hex.slice(1), 16);
  return (0.2126 * ((n >> 16) & 255) + 0.7152 * ((n >> 8) & 255) + 0.0722 * (n & 255)) / 255;
};

function Krajolik({ ime }: { ime: string | null }) {
  // pretapanje: novi krajolik dolazi preko starog (0,8–1,2 s)
  const [sloj, setSloj] = useState<{ ime: string; svg: string }[]>([]);
  useEffect(() => {
    if (!ime) return setSloj([]);
    let aktiv = true;
    krajolikLaden(ime).then((svg) => aktiv && setSloj((s) => (s[s.length - 1]?.ime === ime ? s : [...s.slice(-1), { ime, svg }])));
    return () => {
      aktiv = false;
    };
  }, [ime]);
  return (
    <>
      {sloj.map((s, i) => (
        <svg
          key={s.ime}
          className={i === sloj.length - 1 ? "pz-krajolik neu" : "pz-krajolik alt"}
          viewBox="0 0 1080 200"
          preserveAspectRatio="xMidYMax slice"
          dangerouslySetInnerHTML={{ __html: s.svg }}
        />
      ))}
    </>
  );
}

// 90-14: naglasak u boji zemlje – boje karte izabrane igre kao varijable stranice (--land-a/b/c na <html>); bez boja u bazi varijable se uklanjaju
// (CSS tada zadržava običan izgled – bez zamjenske boje). IR karta: boje karte, inače prve države regije.
export function useLandFarben() {
  const karta = L.info.karta ?? "";
  useEffect(() => {
    if (!karta) return;
    let aktiv = true;
    const st = document.documentElement.style;
    const weg = () => ["--land-a", "--land-b", "--land-c"].forEach((k) => st.removeProperty(k));
    pozadinaLaden(karta)
      .then((x) => {
        if (!aktiv) return;
        const f = x?.farben ?? Object.values(x?.laender ?? {})[0];
        try {
          // 90-15: iste boje na stranicama Workera te karte (uz spremljenu pozadinu)
          if (f) localStorage.setItem(`wieweit:land:${karta}`, JSON.stringify(f));
          else localStorage.removeItem(`wieweit:land:${karta}`);
        } catch {}
        if (!f) return weg();
        st.setProperty("--land-a", f.a);
        st.setProperty("--land-b", f.b);
        st.setProperty("--land-c", f.c);
      })
      .catch(() => aktiv && weg());
    return () => {
      aktiv = false;
    };
  }, [karta]);
}

export default function Pozadina({ mitFahrt = true }: { mitFahrt?: boolean }) {
  const fahrt = usePozadinaFahrt();
  const anim = useAnimacija();
  const karta = L.info.karta ?? "";
  const [p, setP] = useState<PozadinaDaten | null>(null);
  const [da, setDa] = useState(false);
  const korijen = useRef<HTMLDivElement>(null);
  // 86-04: nacrtana pozadina ide u preglednik po karti – stranice Workera iste zemlje (Reisen, kolodvori, Erfolgi) pokazuju istu
  useEffect(() => {
    const el = korijen.current;
    if (!el || !karta) return;
    const spremi = () => {
      try {
        localStorage.setItem(`wieweit:pozadina:${karta}`, el.outerHTML);
      } catch {}
    };
    spremi();
    // krajolik stiže naknadno (fetch) – spremi i nakon promjene unutar sloja
    const mo = new MutationObserver(spremi);
    mo.observe(el, { childList: true, subtree: true, attributes: true });
    return () => mo.disconnect();
  });
  useEffect(() => setDa(true), []);
  // 17. 12. 2026: povremeni prolasci (ptice, leptiri, šišmiši, padalice, avion) – ista skripta kao na stranicama Workera (public/pozadina-zivot.js)
  useEffect(() => {
    if (document.getElementById("pz-zivot-js")) return;
    const s = document.createElement("script");
    s.id = "pz-zivot-js";
    s.src = "/pozadina-zivot.js";
    s.async = true;
    document.body.appendChild(s);
  }, []);
  useEffect(() => {
    if (!karta) return;
    let aktiv = true;
    pozadinaLaden(karta)
      .then((x) => aktiv && setP(x))
      .catch(() => aktiv && setP(null));
    return () => {
      aktiv = false;
    };
  }, [karta]);

  const pfad = fahrt?.pfad?.length ? fahrt.pfad : null; // Sprint 102: trasa iz mreže dana (Partie)
  // 14. 12. (Kresimir): karta bez osnovnog krajolika (IR) prije prve vožnje – nasumični krajolik jednog područja, isti do ponovnog učitavanja
  const slucajni = useMemo(() => {
    const k = p?.podrucja.filter((x) => x.krajolik) ?? [];
    const z = k[Math.floor(Math.random() * k.length)];
    return z ? (z.ime ?? `${karta}-${z.kod}`) : null;
  }, [p, karta]);
  if (!da || !p || (!p.farben && !p.laender)) return null;
  const w = KARTE.w, h = KARTE.h;
  const r = w / 150;

  // vožnja: prijeđeni dio do km igrača; kolodvor igrača = zadnji kolodvor trase do tog km
  const km = fahrt?.km ?? 0;
  const mreza = netzAusPfad([pfad], fahrt?.fertig ? Infinity : km);
  const prijedjeno = pfad ? [...pfad.filter((x) => x.km <= km), position(pfad, km)] : [];
  const linija = (pts: { x: number; y: number }[]) => pts.map((q, i) => `${i ? "L" : "M"}${q.x.toFixed(1)} ${q.y.toFixed(1)}`).join("");
  const kod = pfad ? (pfad.filter((x) => x.km <= km + 0.01).pop() ?? pfad[0]).id : null;
  const regija = kod ? FM[kod]?.bl : null;
  const podrucje = regija ? p.podrucja.find((x) => x.regije.some((g) => g === regija || g.split("#")[0] === regija)) : undefined;
  const boje = (regija && p.laender?.[regija.split("-")[0]]) || p.farben || Object.values(p.laender ?? {})[0];
  if (!boje) return null;
  const { a, b, c } = boje;
  const b4 = svjetlina(b) > 0.45 ? `color-mix(in srgb, ${a} 78%, #000)` : b;
  const krajolik = podrucje?.krajolik ? (podrucje.ime ?? `${karta}-${podrucje.kod}`) : p.krajolik ? karta : slucajni;
  const tocka = prijedjeno.length ? prijedjeno[prijedjeno.length - 1] : null;
  const dur = Math.max(2.5, (pfad ? pfad.filter((x) => x.km <= km).length : 1) * 1.1).toFixed(1);

  const obris = KARTE.laender.map((l, i) => <path key={i} d={l.d} className="pz-land" />);

  return createPortal(
    <div
      ref={korijen}
      className="pozadina"
      aria-hidden="true"
      data-anim={anim ? undefined : "0"}
      style={{ "--pz-a": a, "--pz-b": b, "--pz-c": c, "--pz-b4": b4 } as React.CSSProperties}
    >
      {/* 17. 12. 2026: nebo (dan / noć po temi) – zvijezde koje trepere (i) i oblaci (b), izgled u kopf.css */}
      <div className="pz-nebo">
        <i className="pz-zv" />
        <i className="pz-zv" />
        <i className="pz-zv" />
        <i className="pz-zv" />
        <i className="pz-zv" />
        <i className="pz-zv" />
        <b className="pz-oblak" />
        <b className="pz-oblak" />
      </div>
      <svg className="pz-mreza" viewBox={`0 0 ${w} ${h}`}>
        {obris}
        {/* Sprint 102-04 (Kresimir 23. 12. 2026): samo današnja trasa – tijekom vožnje do vlaka, nakon vožnje cijela; bez vožnje samo obris */}
        {mreza.kanten.map(([x, y], i) => {
          const s1 = mreza.orte.find((o) => o.id === x), s2 = mreza.orte.find((o) => o.id === y);
          return s1 && s2 ? <line key={i} x1={s1.x} y1={s1.y} x2={s2.x} y2={s2.y} className="pz-kante" /> : null;
        })}
        {mreza.orte.map((o) => (
          <circle key={o.id} cx={o.x} cy={o.y} r={r * 0.8} className="pz-ort" />
        ))}
      </svg>
      {pfad && mitFahrt && fahrt?.unterwegs && (
        <svg className="pz-dan" viewBox={`0 0 ${w} ${h}`}>
          {obris}
          {prijedjeno.length > 1 && <path d={linija(prijedjeno)} className="pz-trasa" />}
          {pfad
            .filter((x) => x.km <= km)
            .map((x) => (
              <circle key={x.id} cx={x.x} cy={x.y} r={r} className={x.km <= km ? "pz-halt da" : "pz-halt"} />
            ))}
          {tocka &&
            (anim && prijedjeno.length > 1 ? (
              <circle r={r * 1.5} className="pz-tocka">
                <animateMotion dur={`${dur}s`} repeatCount="indefinite" path={linija(prijedjeno)} calcMode="linear" keyPoints="0;1;1" keyTimes="0;0.85;1" />
              </circle>
            ) : (
              <circle cx={tocka.x} cy={tocka.y} r={r * 1.5} className="pz-tocka" />
            ))}
        </svg>
      )}
      <Krajolik ime={krajolik} />
    </div>,
    document.body
  );
}
