# 40 — Sprint: automatsko osvježavanje na novu verziju

> **Stanje:** potvrđeno 27. 11. 2026 („može da za sva tri“) i **izvedeno isti dan** (Claude) – čeka build + deploy i test (odj. 7).
> Povod: 39b – nakon deploya telefon (otvorena kartica / PWA) i dalje vrti stari kod dok se aplikacija potpuno ne zatvori.

## 1. Odluke Kresimira 27. 11. 2026
- „Slažem se, napravi to kao sljedeći sprint po redu“ – prijedlog: **provjera verzije bez service workera**, **tiho osvježavanje**
  („može i tiho osvježavanje što se mene tiče“), samo na sigurnom mjestu.
- Service worker / rad bez mreže: ne sada (igra ionako treba server; zaglavljeni service worker bio bi gori problem od ovog).

## 2. Što igrač dobiva
- Nakon deploya igra se **sama prebaci na novu verziju** – bez poruke, bez gumba, bez ručnog zatvaranja aplikacije.
- Nikad usred nečega: vožnja, duel, prijava, plaćanje, uređivanje i proslava se nikad ne prekidaju; tada igra pričeka prvi siguran trenutak.
- Bez novog teksta za igrača (ništa novo u `de-DE.json`).

## 3. Kada se osvježava (za potvrdu)

**Provjera** (je li na serveru nova verzija):
- kad se aplikacija vrati u prvi plan (povratak iz pozadine, povratak u karticu);
- svakih **15 min** dok je otvorena i vidljiva;
- neuspjela provjera (slaba mreža, tunel) se tiho preskače.

**Osvježavanje** – kad je nova verzija poznata, u prvom od ova dva trenutka, **ako nijedno stanje iz popisa „nikad“ nije aktivno**:
1. aplikacija se vraća iz pozadine (za igrača to izgleda kao „otvaram aplikaciju“);
2. igrač prelazi na drugi prikaz (Heute · Freunde · Duell · Reisen · Fahrgast · Statistik · Erfolge …).

**Sigurno (smije se osvježiti):**
- Heute **prije vožnje** (izbor polazišta / odredišta se gubi – jedan dodir; prihvatljivo) i **nakon vožnje** (Tagesbilanz);
- Freunde (popis liga, tablica, stanje dana), Duell **popis** (bez otvorenog duela), Reisen, Karte, Erfolge, Statistik, Regeln / Hilfe;
- Fahrgast **bez otvorenog uređivanja**.

**Nikad (osvježavanje čeka):**
| Stanje | Zašto |
|---|---|
| vožnja: pitanje, čitanje, vožnja vlaka, karta između pitanja (`Partie` faze `lesen`, `frage`, `fahrt`, `karte`) | prekinulo bi pitanje i sat |
| duel u igri (pitanja s 20 s), traženje protivnika, grupni izazov u igri | isto; traženje drži rezerviran Fahrschein |
| prijava: upisan e-mail / čeka se kod, povratak s Googlea | kod bi se izgubio |
| Paddle naplata otvorena | plaćanje u tijeku |
| uređivanje imena, Heimata, osnivanje / uređivanje Freundeslige, poziv | nespremljen unos |
| otvorena proslava Erfolga ili drugi dijalog | prekid usred prikaza |
| polje za unos s fokusom (bilo gdje) | igrač tipka |

**Zaštita od petlje:** najviše **jedno osvježavanje po verziji** (oznaka u `sessionStorage`). Ako i nakon osvježavanja stara stranica ostane
(cache), igra odustaje do sljedećeg otvaranja – nikad ne osvježava u krug.

## 4. Kako (tehnički)
- **Oznaka verzije:** pri `npm run build` jedna oznaka (vrijeme builda) ide u kod (`NEXT_PUBLIC_VERSION`) i u datoteku `out/version.json`.
  Lokalni razvoj (`npm run dev`) i lokalni način bez servera: provjera isključena.
- **Provjera:** `fetch("/version.json?…", { cache: "no-store" })` – nekoliko desetaka bajtova; usporedba s oznakom u kodu.
- **Blokade:** mali modul `lib/version.ts` s brojačem „zauzeto“ i hookom `useOsvjezavanjeSperre(aktiv)`; komponente iz tablice u odj. 3 ga
  uključuju dok traje stanje. Osvježavanje = `location.reload()` (adresa s `?ansicht=…` ostaje, pa igrač ostaje na istom prikazu).
- **Worker / Cloudflare:** `version.json` je obična statična datoteka; Cloudflare je revalidira kao i HTML – promjena Workera nije potrebna.
- **Privatnost:** bez kolačića, bez ID-a, ništa osobno; tehnički nužno (nije potrebna privola ni upis u Datenschutz).

## 5. Izvedba (Claude, 27. 11. 2026)
- **Oznaka verzije:** `web/next.config.mjs` (sada funkcija po fazi) – vrijeme builda (UTC, `JJJJMMDDhhmmss`) u `process.env.WIEWEIT_VERSION`
  (isti za sve procese builda) → `env.NEXT_PUBLIC_VERSION` (u kodu) i pri `next build` → `public/version.json` → `out/version.json`.
  `public/version.json` je generiran (`web/.gitignore`).
- **`web/lib/version.ts`:** `versionStarten()` (jednom, `Spiel.tsx`): provjera pri pokretanju, pri povratku u prvi plan (`visibilitychange`
  → provjera → osvježavanje) i svakih 15 min (samo provjera). `versionBeiWechsel()` – nakon promjene prikaza (`ansichtSetzen`, tipka natrag).
  Osvježava se samo ako je `frei()`: nijedna blokada, nema polja s fokusom (input/textarea/select), nema vidljivog dijaloga
  (`role="dialog"`, `aria-modal`, `dialog[open]` – proslava, kartica igrača, Konto-dijalog …). Najviše jednom po verziji
  (`sessionStorage` `wieweit:version-geladen`); bez sessionStoragea se ne osvježava. `npm run dev`: isključeno.
- **Blokade (`useVersionSperre`):** `Partie` (faze `lesen`, `frage`, `fahrt`, `karte` – igra ostaje montirana i na drugim prikazima, pa
  blokada vrijedi i kad igrač usred vožnje ode na Freunde), `Duell` (traženje protivnika; duel s otvorenim pitanjem, izborom područja ili
  slanjem), `Gruppe` (igra grupnog izazova, novi izazov), `Konto` (upisan e-mail / kod, čeka se kod), `Fahrgast` (nespremljeno ime,
  pretraga mjesta, potvrda brisanja), `Ligen` (kartica pozivnice, nova liga / kod, preimenovanje, potvrde, nadimak);
  `lib/abo.ts` – Paddle naplata (`versionSperre("paddle")` od otvaranja do `checkout.closed`).
- Promjena prikaza: forma koju igrač napušta ionako se gubi – osvježavanje u tom trenutku ne gubi ništa više. Zato blokade nespremljenog
  unosa vrijede prije svega za povratak iz pozadine.
- Izbor polazišta na Heute nije blokada (odluka: smije se izgubiti). Tagesbilanz nije okidač (proslava i replay ne smiju se prekinuti) –
  nova verzija dolazi pri sljedećoj promjeni prikaza ili povratku iz pozadine.
- Bez novih tekstova; Worker se ne mijenja. `tsc` ✓, `texte:pruefen` ✓. Igra nije pokretana. Sigurnosne kopije: `B_App/_tmp/vor_40/`.

## 6. Odluke (Kresimir 27. 11. 2026: „može da za sva tri“)
1. Popis „sigurno / nikad“ u odj. 3 – prihvaćen.
2. Provjera svakih 15 min – prihvaćeno.
3. Heute prije vožnje smije se osvježiti i kad je polazište izabrano – prihvaćeno.

## 7. Za Kresimira (test – nakon izvedbe)
1. `npm run build` (web/) → `npm run deploy` (worker/).
2. Telefon: otvoriti igru, ostaviti otvorenu. Na računalu napraviti malu promjenu (npr. bilo koji CSS), build + deploy.
3. Na telefonu aplikaciju poslati u pozadinu i vratiti → nova verzija bez ručnog zatvaranja.
4. Isto usred pitanja → **ništa** se ne događa (ni kad usred vožnje odeš na Freunde); nakon vožnje, pri prelasku na drugi prikaz ili
   povratku iz pozadine → nova verzija.
6. Paddle naplata otvorena (Abo) → ništa; nakon zatvaranja i promjene prikaza → nova verzija.
7. Provjera da je nova verzija stigla: `https://test.wieweit.com/version.json` pokazuje vrijeme zadnjeg builda (UTC).
5. Upisan kod za prijavu / otvoreno uređivanje imena → ništa; nakon spremanja i prelaska na drugi prikaz → nova verzija.
