# Prototip 1 – specifikacija

Stanje: 16. 11. 2026, prijedlog za odobrenje.

## Cilj

Isprobati osjećaj igre kod kuće: tempo (30 + 5 s), prepoznavanje odgovora, vozila i kalibraciju km, igru na mobitelu. Nije cilj: prijava, lige, statistika igrača, dizajn do kraja.

## Opseg

| Ulazi | Ne ulazi (kasnije) |
| --- | --- |
| Jedna ruta: Von der Förde zum Bodensee (Flensburg → Lindau, 2 raskrižja) | Ostale rute, AT, CH |
| Samo Hinfahrt | Rückfahrt (prvo trebaju njegova pitanja) |
| 8 pitanja dnevno, 14 dana (`?tag=1…14` za test) | Pravi kalendar i ponoć |
| Rijetkost iz `seltenheit_start` | Rijetkost iz odgovora igrača (Supabase) |
| Rezultat u pregledniku (localStorage) | Prijava, lige, ljestvica |
| Tekst za dijeljenje (emoji) | OG slika po rezultatu |
| `noindex`, testiramo kod kuće | SEO, javni deploy |

## Tehnika

- Next.js (App Router, TypeScript), `output: "export"` = statične datoteke, bez servera.
- `B_App/web/`. Prije builda skripta pretvara YAML iz `content/` u JSON (`web/data/`): kategorije, pitanja s rute, ruta, točke, tekstovi gradova, pravila.
- Raspored dana: skripta generira `content/plan/de/tag-01…14.yaml` (po jedna kategorija iz svakog od 8 područja, najviše jedna `offen`; pitanje s rute nasumično zamjenjuje jednu, uzima se iz točaka rute koje imaju pitanja).
- Karta: obris Njemačke i granice Bundesländer iz Natural Eartha (javna domena), projicirano u SVG pri buildu. Ruta i točke iz naših koordinata.
- CSS bez frameworka. Font Poppins (OFL, već postoji u dabrory.games).

## Izgled (vizualni jezik dabrory.games)

- Tamna pozadina, teal `#1C6E8C` za mrežu i rutu, žuta `#F4B41E` = igrač (kao žuta točka u logu).
- Motiv: točke spojene zaobljenim crtama (kao logo) = gradovi i dionice. Pređeni dio rute svijetli, ostatak je prigušen.
- Vozila kao emoji. Nikakve tuđe marke. U podnožju: „Ein Spiel von dabrory.games“.
- Mobile first (375 px), radi i na desktopu.

## Tok igre

1. **Start:** naziv, ruta dana (Flensburg → Lindau, 1.000 km), pravila u tri retka, gumb „Los geht's“.
2. **Pitanje** (8×):
   - 5 s čitanje: pitanje + granice (što vrijedi).
   - 30 s štoperica, polje za unos, „Senden“. Neograničeno pokušaja.
   - Pogodak: vozilo + km, ide dalje. Neispravno: „Nicht auf der Liste“. Već upisano: napomena.
   - Tipfeler (Levenshtein 1, od 6 znakova): „Meinst du X?“ – Ja / Nein.
   - Isteklo vrijeme: 0 km, „Zu Fuß stehen geblieben“.
3. **Karta poslije svakog pitanja:** žuta točka vozi rutom; kad prođe grad, oblačić s pozdravom i tekstom grada.
4. **Raskrižje:** kad igrač stigne do točke raskrižja, bira jedan od dva kraka (oba vrijede isto km).
5. **Kraj:** ukupno km i gdje je stao, vozilo po pitanju, za svako pitanje 3 najčešća i 3 najrjeđa odgovora, tekst za dijeljenje, gumb „Nochmal (Test)“.

## Bodovanje

- Vozilo prema `seltenheit_start` i pragovima iz `regeln.yaml`; km × (ziel_km rute / 1000).
- Položaj na karti: km igre preračunati u položaj duž rute (km točaka iz YAML rute), linearno između točaka.
- Normalizacija odgovora prema `B_App/CLAUDE.md` (mala slova, ä→ae, članci, interpunkcija); aliasi vrijede kao odgovor.

## Pokretanje kod kuće

- Treba Node.js LTS na računalu.
- `cd B_App/web` → `npm install` → `npm run dev` → http://localhost:3000
- Na mobitelu u kućnoj WLAN mreži: `npm run dev -- -H 0.0.0.0`, pa na mobitelu `http://<IP računala>:3000`.

## Gotovo kad

- Svih 14 dana se može odigrati od početka do kraja bez greške, na mobitelu i desktopu.
- 8 × Flugzeug stiže točno u Lindau.
- Testeri kod kuće odigraju barem 3 dana i zapišemo dojmove (tempo, prelagano/preteško, nejasni odgovori).
