# Wie weit? – Cloudflare Worker (Sprint 04f)

Odluka Kresimira 19. 11. 2026 (varijanta C, `A_Doku/AC_Sprint/Done/04_…`): **jedan Worker** služi statičnu igru (`../web/out`)
i slaže javne stranice **Reisen** iz baze. Statične datoteke igre imaju prednost; Worker dobiva samo ostale zahtjeve.

| Put | Što | Izvor (Supabase, javni ključ) | Cache |
|---|---|---|---|
| `/de/reisen/` | početna: Heute, Gestern/Zuletzt unterwegs (+ „Deine Fahrt gestern“), Schwerste Frage, zadnjih 7 dana, mjeseci | `reisen_uebersicht()` | 10 min |
| `/de/reisen/YYYY-MM-DD/` | stranica dana: karta trokuta, 3 trase, statistika (od 20 vožnji), Schwerste Frage, pitanja s 5 najčešćih odgovora, okvir „Deine Fahrt“ | `reisen_tag(datum)` (`null` → 404) | 30 min dok se mijenja, 1 dan kad je zamrznut |
| `/de/reisen/archiv/` | svi zatvoreni dani po mjesecima | `reisen_archiv()` | 1 h |
| `/de/regio/<ime>/reisen/`, `…/JJJJ-MM-TT/`, `…/archiv/` | isto za Regio lige (Sprint 17): javno za sve, isti pragovi; dan s karticama kolodvora i „Am selben Tag“; `/de/reisen/` ima i „Regio heute“ | `reisen_*(…, p_spiel)` | kao Bundesliga |
| `/de/bahnhof/` | svih 252 mjesta (Bundesliga + Regio) po saveznim zemljama, oznake liga, 🎫 danas, A–Z; `?liga=<id>` filtar (noindex, dio ključa cachea) – Sprint 05c/16 | `bahnhof_liste(spiel)` za svih 6 liga | 1 h |
| `/de/bahnhof/{slug}/` | jedna stranica po mjestu za sve lige: pozdrav i tekst, „Heute im Spiel“ po ligi, slika s atribucijom, Steckbrief (+ činjenice s izvorom), karta po ligi, statistika po ligi (samo ako je vožen), dani u trokutu (+ polasci/dolasci; Regio dani bez poveznice do Sprinta 17), lokalna pitanja s 3 odgovora, JSON-LD Place; slug = ID s „-“; indeks tek nakon prvog trokuta | `bahnhof_seite(id, spiel)` po ligi mjesta | 1 h |
| `/sitemap.xml`, `/robots.txt` | sitemap (samo dani s ≥ 20 vožnji); robots | `reisen_archiv()` | 1 h |
| `/de/reisen/stil.css`, `fahrt.js`, `karte-de.svg`, `karte-de-regio-<ime>.svg` | stil, okvir „Deine Fahrt“, osnovne karte (Bundesliga, Regio – Sprint 16) | – | dugo |

- Pragovi i „samo zatvoreni dani“ (od 00:15 sljedećeg dana) su **u bazi** (migracija 04c); Worker ih ne može zaobići.
- **„Deine Fahrt“** nikad nije u keširanom HTML-u: preglednik ga puni sesijom iz igre (`localStorage` „wieweit-auth“, isti origin)
  preko funkcije `fahrt`. Sesija se ovdje ne osvježava (rotacija tokena mogla bi odjaviti anonimnog igrača) – ako je istekla,
  poveznica na igru. Stariji dani od jučer: „🔒 Meine Fahrtenbuch“ (prava pristupa na serveru dolaze sa Sprintom 06).
- **`INDEXIEREN`** (`wrangler.jsonc`): jedini prekidač za tražilice (109-04). `"0"` = sve stranice `noindex`, `robots.txt` → `Disallow: /`. `"1"` tek kod
  otvaranja i vrijedi samo za `wieweit.com`; `test.wieweit.com` ostaje skriven. Roboti za učenje modela ostaju isključeni i tada.
- **Najviše 50 upita po zahtjevu** (Cloudflare, besplatni plan); lokalno te granice nema, pa se greška vidi tek uživo. Nikad upit po igri u petlji:
  za sve igre odjednom služi `reisen_alle_igre` (109-03).
- Tajni ključ Worker nikad ne treba. Javni ključ (`sb_publishable_…`) čita se iz `../web/.env.local`.

## Lokalno (Kresimir)

Jednom: `npm install` u `B_App/worker`.

```
cd B_App/web    && npm run build      # igra u web/out (prije toga zaustaviti npm run mobil)
cd ../worker    && npm run dev        # podaci + .dev.vars, zatim wrangler dev → http://localhost:8787
```

- `npm run dev` piše `src/daten.json` (78-00i: samo boje teme / CSS zaglavlja iz igre i verzija objave) i `.dev.vars` (samo javni ključ) – oboje
  je u `.gitignore`. Igre, kolodvori, obrisi, veze, slike, vozila i adrese kolodvora čitaju se iz baze (`worker_daten`, `src/inhalt.ts`) –
  promjena u adminu vidljiva bez deploya (≤ 30 s, verzija područja karte / igre / regeln).
- Igra radi na `http://localhost:8787/`, Reisen na `http://localhost:8787/de/reisen/`. Za mobitel u kućnoj mreži:
  `npx wrangler dev --ip 0.0.0.0` nakon `npm run daten`.
- Lokalni cache zadržava stranice (npr. 1 dan za zamrznut dan): nakon promjene podataka zaustaviti `wrangler dev` i obrisati
  mapu `.wrangler/state`.
- Provjera tipova: `npm run pruefen`.
- **Regio (Sprint 10a):** `/de/regio/…` je rezervirano (stranica „Wie weit? Regio – regionale Spiele kommen bald“, 404, noindex).
  Izdanje igre (`de`, kasnije `de-regio-<ime>`) ide u bazu kao `p_spiel` samo za Regio igre – za `de` se pozivi ne mijenjaju.

## Objava (posao prije objave – samo Kresimir)

1. `cd B_App/web && npm run build:alle` (glavna igra + spremne Regio igre u `web/out/de/regio/<ime>/`; samo glavna: `npm run build`)
2. `cd ../worker && npm run deploy` (podaci + `wrangler deploy` s javnim ključem kao `--var`; prvi put `npx wrangler login`)
   - Tajna `WIEWEIT_ZONE_GEHEIM` (jednom, `npx wrangler secret put WIEWEIT_ZONE_GEHEIM`; vrijednost = `server_geheimnisse.zone_worker`) mora
     postojati u Workeru. Bez nje se tiho ne upisuju ni vremenske zone igrača ni dolasci po izvoru. Provjera: `npx wrangler secret list`.
3. Cloudflare → Worker „wieweit“ → Domains: `wieweit.com` i `www.wieweit.com` (Worker `www` preusmjerava na `wieweit.com`).
4. `INDEXIEREN` je od otvaranja (29. 12. 2026.) `"1"`. Oznake `robots` i `description` igre piše samo Worker (`ljuskaSeite`), nikad `web/app/layout.tsx`: React bi ih pri pokretanju dodao još jednom i Google bi stranicu odbio. Provjeriti uvijek pokrenutu stranicu (DOM), ne samo HTML.
