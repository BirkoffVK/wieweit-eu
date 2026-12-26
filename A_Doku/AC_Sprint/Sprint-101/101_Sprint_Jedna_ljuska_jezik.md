# Sprint 101 – jedna ljuska igre za sve karte, jezik od prve sekunde

Stanje: **u izvedbi** (23. 12. 2026). Preduvjet: Sprint 100 (Worker brz i bez čekanja na bazu).

## Polazište
- Build radi samo tri stranice igre: `web/app/de`, `hr`, `gb` (ostatak Sprinta 57). Sve tri su ista ljuska (`<Spiel />`); karte dodane
  iz admina (Sprint 78-00i: `/at/`, IR, KO …) dobivaju istu ljusku preko Workera.
- Ljuska je napravljena na njemačkom: `<html lang="de">`, naslov, opis, `og:`/`twitter:` oznake, jedini vidljivi tekst „Lädt …“.
  Igra poslije mijenja naslov kartice, ali ne i `lang` – Chrome igraču na hrvatskom nudi „Prevedi s njemačkog“.
- Kresimir (23. 12.): naslov i opis pregleda poveznice na jeziku na kojem igra pošiljatelj; svaka poruka ima poveznicu; duel i liga
  vode na svoju stranicu, sve ostalo na početnu; slika uvijek ista (`og.png`). (Napravljeno 23. 12., ide u objavu s ovim sprintom.)

## Podsprintovi

| # | Što | Gdje |
|---|---|---|
| 101-01 | jedna ljuska: `web/app/hr`, `web/app/gb` → `_arhiva/`; Worker poslužuje ljusku `/de/` za svaku kartu (i `/de/`: `run_worker_first`); bez učitanog sadržaja ljuska se ipak poslužuje (nikad 404 za igru) | `web/app`, `worker/src/index.ts`, `worker/wrangler.jsonc` |
| 101-02 | Worker u ljusku upisuje jezik: `lang`, naslov, opis, `og:`/`twitter:` oznake, `og:locale` i „Lädt …“. Jezik: `?sprache=` iz podijeljene poveznice → kolačić jezika igrača → jezik igre karte | `worker/src/index.ts` |
| 101-03 | igra postavlja `<html lang>` kad se jezik učita ili promijeni (uz naslov kartice) | `web/lib/texte.ts` |
| 101-04 | objava s Sprintom 100: pregled poveznice na jeziku pošiljatelja, nova `og.png`, poveznica u svakoj poruci | već u kodu |

## Izvedba (23. 12. 2026)

| # | Što je napravljeno |
|---|---|
| 101-01 | `web/app/hr`, `web/app/gb` → `B_App/_arhiva/app_hr_gb_2026-12-23/`; `worker/wrangler.jsonc` `run_worker_first: ["/", "/de/"]`; `worker/src/index.ts` ljuska `/de/` za sve karte, i bez učitanog sadržaja (putanja oblika `/xx/` ili `/xx-…/`) |
| 101-02 | `metaNaJeziku`: `lang`, opis, `og:`/`twitter:` naslov i opis, `og:locale`; jezik `?sprache=` → kolačić `wieweit_ui` (bez `xx`) → `spiel.sprache`; de-DE bez prepisivanja. **Ispravak 23. 12.:** `<title>` i „Lädt …“ se ne prepisuju – React uspoređuje tekst s buildom, razlika (greška #418) je rušila igru za ne-njemačke igrače; naslov kartice postavlja igra (101-03) |
| 101-03 | `web/lib/texte.ts` `spracheBereit`: `document.documentElement.lang` uz naslov kartice |
| 101-04 | u kodu od ranije 23. 12.: `web/lib/teilen.ts` (`mitSprache`, `startLink`), Proslava, Tagesbilanz, Duell, Ligen; `og.png` |

Typecheck: igra bez grešaka (stari tipovi u `.next/` za `hr`/`gb` nestaju s buildom); Worker samo stara strana `bilanz.ueber`.

## Pravila
- Ljuska se ne sprema u Cache API (ovisi o kolačiću); preglednik je dobiva kao statičnu (isti `Cache-Control` kao asset).

**Ispravak 24. 12. (čeka objavu):** u WhatsAppu nije bilo slike jer je `og:image` pokazivao na `https://wieweit.com/og.png`, a ta domena još ne postoji. Worker sada upisuje sliku s domene poveznice (`slikaPregleda`). Pozivnica u ligu više ne šalje poveznicu dvaput (`web/lib/teilen.ts`).

**Dopuna 24. 12. (čeka objavu):** rezultat dana, duel, postignuće i poziv u Family vode na kartu pošiljatelja (`/hr/?…`), ne na „/“; „/“ preusmjerava i WhatsApp na računalu tada nije pokazao pregled. `robots.txt` pušta aplikacije za poruke.

**Nova `og.png` 24. 12. (Kresimir odobrio, čeka objavu):** znak, naziv i adresa u srednjem kvadratu, jer WhatsApp na računalu reže na kvadrat. Predložak `B_App/tools/og/og.html`, stara u `_arhiva/kod_2026-12-24/`. Pregled na računalu nastaje tek nekoliko sekundi nakon lijepljenja; poruka poslana odmah ode bez njega.
