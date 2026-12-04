# 37-05 — Sprint: Gruppenfahrscheine, vremenski prozori i nova raspodjela besplatnih Fahrscheina

> **Stanje:** dogovoreno 26. 11. 2026 (razgovor Kresimir – Claude, 08:24–09:20), **izvedeno 26. 11. (Claude), SQL izvršen (26. 11.), test u tijeku** – odjeljci 8 i 9.
> Mijenja dijelove 37-04 (besplatna dodjela, zaliha, Abo-dodjela). Otvoreno: odjeljak 7 (pregledi).

## 1. Gruppenfahrschein – grupni izazov unutar Freundeslige (odluke Kresimira 26. 11.)
- **Zasebna vrsta karte i zasebno brojanje** – ne troši obične Fahrscheine.
- **Samo u Freundesligama** (ne Regio).
- **1 Gruppenfahrschein pokriva do 5 protivnika**; cijena = ⌈broj izazvanih ÷ 5⌉.
  Primjeri: liga 6 članova, izazvano 5 → 1; liga 58 članova, izazvano 57 → 12.
- **Nema povrata** – tko ne odigra, ne odigra.
- **Izazivač bira 2 teme × 5 pitanja = 10 pitanja**; izazivač igra odmah, svi izazvani dobivaju ista pitanja
  (samo tok „cijeli duel odjednom“, bez igranja po rundama).
- **Elo se ne računa nikako.**
- **Statistika:** nova kartica u Freundeslizi, paralelna pojedinačnim duelima – isti izgled i isti podaci (pitanja, tko je što
  odgovorio, rezultat, statistika), ali iz grupnih izazova.
- Riješena dva otvorena pitanja iz 37-04 odj. 6 (Elo, teme).

## 2. Besplatna dodjela – nova (odluke Kresimira 26. 11., 08:57–09:00; zamjenjuje 37-04 odj. 1 za besplatne)
Načelo: besplatno mora pokriti **povremenog igrača**; tko želi puno igrati, ide na Abo („malo gurati prema pretplati,
fer za većinu“).

| | Kada (vrijeme igre po zoni igrača) | Uvjet | Daje |
|---|---|---|---|
| Početak | jednom, prijavljen | – | 5 običnih + 2 grupne |
| Osnova | bilo kad | sve službene vožnje dana | **+1 obična** |
| Frühzug | **05:00–05:09** | sve vožnje dana **započete i završene** u prozoru | osnova ×3 = **+3 obične** |
| Pendlerzug | **07:01–07:13** | isto | osnova ×2 = **+2 obične** |
| Mittagszug | 12:31–12:43 (prijedlog, postavka) | završiti jedan duel (pokrenut ili primljen) | **+1 grupna** |
| Feierabendzug | 18:47–18:59 (prijedlog, postavka) | završiti jedan duel | **+1 grupna** |

- Granice: 05:00:00–05:08:59 (9 min) i 07:01:00–07:12:59 (12 min) – namjerno „knap“, izvan punog sata. Tko žuri, uzima karte i
  riskira rezultat – svatko bira.
- Službena vožnja je jedna na dan → u danu se može uhvatiti samo **jedan** od dva jutarnja prozora (Frühzug ili Pendlerzug).
- **Dosadašnji +1 za odigrani duel izlazi** (duel nagrađuju grupni prozori).
- „Sve vožnje dana“ = Bundesliga + Regio lige otvorene taj dan (kao u 37-04).
- **Zaliha besplatnih:** najviše **10 običnih i 5 grupnih**, rok 7 dana (isto za obje vrste); višak propada.
  Besplatne se troše prve (prvo one kojima rok najprije istječe).
- Bonus su samo karte – **ništa ne utječe na rang, Bahnpunkte ni rezultat.** Nagrada onima koji igraju u „gluho doba“.
- Procjena (Claude): povremeni igrač (4 dana tjedno navečer) ≈ 4 obične tjedno + početnih 5/2 – dovoljno za jedan duel po posjetu;
  primljeni izazovi uvijek besplatni. Kresimir 26. 11.: „povremeni ima dovoljno“.

## 3. Vremenska zona igrača
- **Zona prema IP adresi** (Cloudflare `request.cf.timezone`, vrijeme servera) – igrača se ništa ne pita, bez usporedbe s
  preglednikom (odluka 26. 11.). Određuje se pri prijavi i sprema za sesiju/konto.
- Vrijedi samo za prozore; promjena dana igre ostaje po zoni matične zemlje jezika (odluka 25. 11.).

## 4. Abo i paket
- **Abo:** 300 običnih + **60 grupnih**, dodjeljuju se **na dan sklapanja pretplate** (datum iz Paddlea), ne 1. u mjesecu;
  vrijede do sljedećeg datuma obračuna. Uskladiti i postojeću dodjelu 300 običnih (37-04 dodjeljuje „kad nema važećih mjesečnih“).
- **Paket (isti kao u 37-04):** 2000 običnih + **600 grupnih** za ~30 €, bez roka; uvjeti prikaza poveznice kao u 37-04.
- Kresimir: Abo mora biti dovoljan za normalno i zanimljivo igranje; paket samo za one koji jako puno igraju.

## 4b. Proba (odluke Kresimira 26. 11., 09:20)
- **Naša proba, bez Paddlea**: jednom po kontu, **7 dana** (prije 14), bez kartice, ističe sama, ništa ne naplaćuje.
- **Pokazuje statistike i ostale preglede** kao Abo (Fahrtenbuch svi dani, Freundesliga povijest i odgovori članova svih dana,
  puna duel-statistika, detalji na kartici igrača).
- **Inače se ponaša kao obični Konto:** Freundesliga **3 / 10** (osnovati / član), bez mjesečnih Fahrscheina i Gruppenfahrscheina,
  bez paketa – ništa od karata što nudi Abo.
- **Makniti kao nepotrebno:** izbor Regio lige pri pokretanju probe i provjeru „Heimat-Liga“ (Regio je besplatan uz prijavu),
  stupac `entitlements.regio` za probu ostaje u bazi neiskorišten (ništa se ne briše); e-poruku pred kraj probe (`probeErinnern`,
  `erinnert_at`) – e-pošta samo za kod za prijavu (odluka 22. 11.); u Paddleu se proba ne postavlja.
- Tehnički (prijedlog Claude): `recht()` dobiva odvojeno „pregledi“ (abo + probe) i „abo“ (samo pravi Abo: granice liga,
  karte, paket); `liga_grenzen` prelazi na „abo“.

## 5. Postavke
Sve brojke u `fahrschein_einstellungen` (mijenja se bez deploya): početak 5/2, osnova +1, vremena i množitelji prozora,
grupni prozori (+1), zaliha 10/5, rok 7 dana, Abo 300/60, paket 2000/600, 5 protivnika po Gruppenfahrscheinu, 2 × 5 pitanja.
**Odluka Kresimira 26. 11.:** u adminu stranica **„Einstellungen“** – sve ove vrijednosti podešavaju se poljima i spremaju u bazu
(bez SQL-a).

## 6. Prikaz (prijedlog za izvedbu)
- Redak Fahrscheina (Duell, početna) dobiva i grupne: „🎫 7 · 👥 3“; Details po vrsti i roku.
- Na početnoj jedan redak sljedećeg prozora (npr. „🌅 Frühzug 05:00 · 3× 🎫“) s ⓘ (pravilo 1.9); bez e-pošte i push-obavijesti.
- Freundesliga: gumb „Gruppe herausfordern“ (izbor članova, cijena u Gruppenfahrscheinima prije slanja), kartica grupnih izazova.

## 7. Otvoreno
- Točan mjesečni broj u Abou (300/400) – nakon puštanja u rad.
- DSGVO izvoz podataka (`daten_export`) još ne sadrži grupne izazove ni Fahrscheine – dopuniti prije objave (Sprint 35).
- Bahnpunkte/Erfolgi za grupne izazove – nisu dogovoreni (sada ništa).

## 8. Izvedba (26. 11. 2026)
**Baza** – `B_App/supabase/migrations/Done/20261126100000_sprint37_05_gruppen_fahrscheine.sql` (idempotentna; lokalno izvedena dvaput nakon
svih migracija i isprobana: dodjela, prozori, grupni izazov s 4 igrača, istek, Abo, proba, zona, admin):
- `fahrschein_einstellungen` + stupci `typ`, `bereich`, `reihenfolge`, `geaendert`; novi ključevi (početak grupnih, zaliha 5, 4 prozora,
  Abo/paket grupne, grupni izazov, `probe_tage`); `tag_fahrten` = osnova; `tag_duell` se više ne koristi (u adminu skriven).
- `fahrscheine.gruppe` i `.fenster`; grund `fenster`; nova jedinstvena pravila (početak po vrsti, dan, prozor); `fahrschein_buchungen.gruppe_duell_id`.
- `fahrscheine_auffuellen` (nova dodjela), `fs_fahrten_fenster`, `fs_duell_fenster`, `fs_im_fenster`, `fs_zone`; `fahrschein_abbuchen` samo
  obične; `fs_gruppe_abbuchen` (grupne, bez povrata); `fahrscheine_stand` (+ grupne, prozori, zona, ovaj mjesec); `paddle_ereignis` (paket + 600).
- Abo: obične i grupne s oznakom razdoblja (`bezug = abo:<id>:<mjesec>`), od `starts_at` pretplate; dok vrijedi mjesečni paket iz 37-04,
  obične se ne dodjeljuju dvaput.
- `recht('abo')` novo; `liga_grenzen` na 'abo'; `probe_starten` – 7 dana, bez Regio lige.
- Zona: `profiles.zeitzone`, `server_geheimnisse` (tajna `zone_worker` nastaje sama), `zeitzone_melden`.
- Grupni izazov: tablice `gruppen_duelle`, `gruppen_teilnehmer`, `gruppen_antworten`; funkcije `gruppe_angebot`, `gruppe_erstellen`,
  `gruppe_frage`, `gruppe_antworten`, `gruppe_detail`, `gruppe_ablehnen`, `liga_gruppen`, `liga_gruppen_statistik`, `gruppe_dran`,
  `gruppe_ablauf` (lijeno), okidač `fs_nach_gruppe` (grupni prozor); spajanje gost → Konto (`gruppe_merge` u `ligen_merge`).
- Admin: `admin_einstellungen`, `admin_einstellung_setzen` (provjera broja / vremena, „od“ prije „do“), `admin_fahrscheine`.

**Igra (`web/`):** `components/Fahrscheine.tsx` (obične + grupne, današnja dodjela s prozorom, `FensterZeile`, Details s mjesecom,
`FahrgastFahrscheine`); **`components/Gruppe.tsx`** (novo: kartica „Gruppe“ – popis, statistika, novi izazov, igranje 20 s, rezultat);
`Ligen.tsx` (4. kartica „Gruppe“); `Spiel.tsx` (oznaka na 👥 Freunde = grupni izazovi na redu); `Fahrgast.tsx` (kartica karata ispod
Bahnpunkte); `spiel/HeuteDuell.tsx` (redak sljedećeg prozora na početnoj); `Abo.tsx` (proba bez izbora lige, `ProbeWahl` uklonjen);
`Duell.tsx` (izvoz `bereichText`, `fristText`); `lib/server.ts` (tipovi, `gruppe*`, poruke `gruppe:*`, zona → `/api/zone`);
`texte/de-DE.json` (`fenster.*`, `gruppe.*`, `fahrscheine.*`, `tipp.*`, `admin.es_*`, `admin.fs_*`; maknuti tekstovi izbora Regio lige
za probu); `scripts/texte-pruefen.mjs` (dinamički `gruppe.fehler_`, `admin.es_*`); CSS na kraju `globals.css`.
**Worker:** `POST /api/zone` (zona iz `request.cf.timezone`, tajna `WIEWEIT_ZONE_GEHEIM`). **Edge `fahrt`:** e-poruka pred kraj probe uklonjena.
**Admin:** kartica **Einstellungen** (`admin/einstellungen.js`, `index.html`, `admin.js`, `admin.css`), Statistik → blok „Fahrscheine“;
`admin/texte.js` iznova (`npm run texte:admin`). **`B_App/CLAUDE.md`:** novi odjeljak.
Provjere: `tsc` (web, worker) prolazi, `npm run texte:pruefen` „Sve u redu“, `node --check` admin skripti. Build i preglednik nisu pokretani.
Kopije prije izmjena: `B_App/_tmp/37-05-vorher-2026-11-26/`.

## 9. Što testirati (Kresimir)
Prije: **SQL Editor** → `20261126100000_sprint37_05_gruppen_fahrscheine.sql` → Run. Kasnije (nije hitno): deploy `fahrt`
(samo uklonjen podsjetnik probe). Lokalno nema Workera, pa vrijedi **Europe/Berlin** (zona iz IP-a tek online – Sprint 36:
`select wert from server_geheimnisse where schluessel = 'zone_worker';` → `npx wrangler secret put WIEWEIT_ZONE_GEHEIM`).
1. **Duell:** redak „🎫 n Fahrscheine · 👥 2 Gruppenfahrscheine“, oba ⓘ; „Details“: obične, zatim grupne s rokom, „Diesen Monat …“.
2. **Fahrgast:** ista kartica ispod Bahnpunkte.
3. **Početna:** ispod trake Duell (C1) / u kartici (C2) jedan redak sljedećeg prozora, npr. „☀️ Mittagszug 12:31–12:43 · Duell +1 👥“;
   dok je prozor otvoren zeleno „… jetzt bis …“; kad su vožnje dana gotove, jutarnji prozori se više ne nude.
4. **Osnova:** sve vožnje dana izvan prozora → „Fahrten +1 ✓“, broj +1.
5. **Frühzug / Pendlerzug:** u adminu → Einstellungen postavi npr. `pendlerzug_von/bis` na sljedećih 15 minuta, odvezi **sve** vožnje dana
   unutar prozora → „Pendlerzug ×2 ✓“, +2. Za ponovni pokušaj istog dana (Testmodus „heute löschen“ + u SQL-u
   `delete from fahrscheine where grund = 'fahrten' and datum = current_date and user_id = '<id>';`).
6. **Grupni prozor:** postavi `mittagszug_*` na sada, završi duel (ili grupni izazov) → „👥 +1 ✓“, grupne +1.
7. **Zaliha:** besplatnih najviše 10 / 5 (višak se ne dodaje).
8. **Freundesliga → kartica „Gruppe“ → „Gruppe herausfordern“:** svi članovi označeni („Alle / Keine“), izbor 2 teme (treći dodir mijenja
   prvu), redak cijene („Kostet 1 Gruppenfahrschein · du hast 2“); s 5 protivnika 1 karta, sa 6 – 2; premalo → gumb isključen.
9. „Herausfordern & spielen“ → 10 pitanja, 20 s, objašnjenja kao u duelu → rezultat „Verschickt an n Mitspieler.“; grupne −k (bez povrata).
10. **Drugi račun:** broj na 👥 Freunde; kartica „Gruppe“ → „Du bist dran · noch … Std.“ → igra ista pitanja; ili „Ablehnen“ (samo prije
    prvog pitanja); rezultat: mjesta (pogoci, zatim vrijeme), „Fragen und Antworten“ tek kad si gotov.
11. **Statistik** (u kartici „Gruppe“): 3 pločice s ⓘ, tablica po članu (Gespielt, Siege, Treffer, Ø Zeit), „Deine Themen“.
12. **Istek:** u SQL-u `update gruppen_teilnehmer set frist = now() - interval '1 minute' where user_id = '<id>';` → „abgelaufen“.
13. **Gost** (bez Konta): u kartici „Gruppe“ poruka „… mit Konto“; primljeni grupni izazov može igrati.
14. **Abo** (pravi): +300 i +60 „Abo · bis <dan pretplate + 1 mjesec>“; **proba** (u SQL-u
    `insert into entitlements (user_id, entitlement_key, status, starts_at, ends_at, source) values ('<id>', 'probe', 'active', now(), now() + interval '7 days', 'promo');`):
    Fahrtenbuch i statistike kao Abo, Freundesliga granice 3 / 10, bez karata iz Aboa.
15. **Admin → Einstellungen:** promjena broja („Gespeichert …“, vrijeme promjene), krivo vrijeme / „od“ poslije „do“ → poruka, ništa spremljeno;
    **Statistik → Fahrscheine:** u optjecaju, igrači, tablica po danu (podijeljeno, potrošeno, povrat, prozori, grupni izazovi).
16. **Dopuna (odluka Kresimira 26. 11., 10:05) – Tagesbilanz:** u retku ispod „Duell starten“ uz „Freunde einladen“ po gumb za svaku ligu
    koja je danas otvorena, a još nije odvežena („🚆 Regio Ost fahren“, i „Bundesliga fahren“ kad si u Regio ligi); dodir otvara tu ligu.
    **Odvežena liga ostaje** kao zeleni gumb „✓ Regio Ost“ i otvara Tagesbilanz te lige (odluka Kresimira 26. 11., 10:13).
    Jedan gumb „🗺️ Regio-Ligen“ samo kad danas nema drugih otvorenih liga. „Odvezeno“ = na ovom uređaju ili na serveru (Konto).
    (`LigaWahl.tsx` → `useOffeneLigenHeute`, `spiel/Tagesbilanz.tsx` → `NochLust`, tekst `bilanz.liga_fahren`.)
17. **C2 uklonjen (odluka Kresimira 26. 11., 10:11):** nakon vožnje početna je uvijek **Tagesbilanz** (bez kartice „Jetzt ein Duell?“ i
    retka „Fahrt erledigt“; „Duell starten“ je u Tagesbilanzu, puna širina, ispod njega redak sljedećeg prozora). Prije vožnje ostaje C1.
    „Heute“ u navigaciji nakon vožnje vodi na Tagesbilanz; poveznica „‹ Heute“ u Tagesbilanzu otpada. (`spiel/Partie.tsx`, `HeuteDuell.tsx`.)
18. **Naziv lige u Tagesbilanzu (odluke Kresimira 26. 11., 10:15 i 12:54):** gore lijevo naslov „Bundesliga“ / „Regio Ost“ …, desno
    odbrojavanje; riječ „Tagesbilanz“ više se ne prikazuje (`spiel/Tagesbilanz.tsx`, klasa `.bilanz-liga`).
