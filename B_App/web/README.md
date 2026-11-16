# Wie weit? – web (prototip, Koncept 2: Bahn-Netz)

Statična Next.js igra. Sadržaj dolazi iz `../content` (YAML); prije `dev` i `build` skripta ga pretvara u `data/spiel.json`.

## Pokretanje kod kuće

```
cd B_App/web
npm install        # samo prvi put
npm run dev        # http://localhost:3000
```

Na mobitelu u istoj WLAN mreži: `npm run dev -- -H 0.0.0.0`, pa na mobitelu `http://<IP računala>:3000`
(IP računala: `ipconfig` → IPv4).

Dan za test: izbornik „Testmodus · Tag“ na startu ili `?tag=1…7` u adresi.
„Nochmal (Test)“ briše spremljeni rezultat dana.

## Naredbe

| Naredba | Što radi |
| --- | --- |
| `npm run dev` | lokalni server s automatskim osvježavanjem |
| `npm run build` | statične datoteke u `out/` (za Cloudflare Pages) |
| `npm run plan` | generira dane u `content/plan/de/`: 3 von, 3 nach, 8 + 8 pitanja (postojeće ne dira; `-- --ueberschreiben` za sve) |
| `npm run data` | samo YAML → `data/spiel.json` |

## Struktura

- `app/` – stranica, layout (noindex dok traje prototip), CSS
- `components/Spiel.tsx` – tok igre: Fahrkarte (Von/Nach), Hinfahrt, Endstation, Rückfahrt, Tagesbilanz (Fahrstrecke, Reisebericht)
- `components/Karte.tsx` – Netzplan: cijela mreža, odabrani put, dionice po vozilu, igrač
- `components/ThemeSchalter.tsx` – svijetla/tamna tema
- `lib/erkennen.ts` – normalizacija i prepoznavanje odgovora („Meinst du …?“)
- `lib/netz.ts` – najkraći put kroz mrežu, položaj po km, manja mjesta uz put, vozilo (Rückfahrt: 1 − rijetkost)
- `data/karte_de.json` – obris Njemačke i susjeda (Natural Earth, javna domena), generirano s `scripts/karte_ne.py`
- `data/orte_klein.json` – manja mjesta DE/AT/CH (GeoNames, CC BY 4.0)
- `scripts/` – `plan.mjs`, `build-data.mjs`, `karte_ne.py`
