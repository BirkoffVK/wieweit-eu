# Sprint 68 – Statistika odgovora po jeziku sadržaja

Odluke Kresimira 6. 12. 2026:
- **Opcija B:** udio igrača, „3 najčešća“, Reisen top 3 i „Wissen“ broje se **po jeziku sadržaja** igrača (jezik pitanja koja je igrao,
  `journeys.sprache`, 2 slova; bez jezika = jezik igre). Hrvat vidi Hrvate, Nijemac Nijemce. Prag 20 vožnji vrijedi po jeziku; do tada naša procjena.
- Bodovanje se ne mijenja (45-P4: km uvijek iz popisa).
- Admin **„i ja“ uvijek uključeno** („što meni znači 5000 testnih podataka ako ja admin ne vidim statistike“): admin dobiva testnu vožnju
  svaki prošli dan koji nije sam vozio, na svom jeziku sučelja.

## 68-01 – baza (`migrations/20261207110000_sprint68_01_statistik_sprache.sql`)
- `frage_zaehler_sprache` (vožnje po pitanju i jeziku = nazivnik udjela); `frage_zaehler` ostaje zbroj svih jezika.
- `answer_daily_stats.sprache` + primarni ključ s jezikom; `fahrt_sprache(sprache, spiel)`.
- Pisci po jeziku vožnje: `antwort_zaehler_fahrt`, `stats_berechnen`, `apply_recalc`.
- Čitači: `meine_fahrt_gleich`, `wissen_nacht_fahrt` (jezik vožnje), `reisen_fragen` (jezik stranice), `admin_antworten_tag` (izbor jezika, null = svi;
  nepriznato sada i krivi pokušaji, bez dvostrukog brojanja u istom polju).
- Jednokratno: postojeća statistika ostaje jeziku igre (detalji starijih dana brisani nakon 15 dana – 45-K7 – pa se NE računa iznova iz vožnji);
  premještene samo vožnje drugih jezika (2 vožnje hr). Suhi test u transakciji: zbroj nepromijenjen (28.126 odgovora / 30.640 polja), hr 16 polja.

## 68-02 – Edge, admin, testni podaci
- Edge `fahrt`: `anteilLaden(…, sprache)` – u vožnji jezik zahtjeva, u Fahrtenbuchu `journeys.sprache`.
- Testni podaci (`web/lib/testdaten.ts` → `_shared`, `fahrt/testdaten.ts`): testni igrač dobiva stalan jezik (`testSprache`, admin polje
  „Jezici testnih igrača“, zadano „hr 30, en 10“); upisuje prijevod odgovora po šifri (`tag_sprache_texte`), krivi upisi na njegovu jeziku;
  `journeys.sprache`. Admin uvijek, svaki prošli dan, na `profiles.ui_sprache`.
- Admin Odgovori dana: izbor „Jezik putnika“ (svi / po jeziku s brojem vožnji).

## Stanje 6. 12. 2026
- SQL 68-01 **izveo Claude** i premjestio u `Done/`; provjera: de 12.997 redaka / 28.115 odgovora, hr 8 / 11; nazivnik de 30.624 + hr 16 = 30.640.
- Kod Edge / igre / admina napisan; tipovi igre i admina čisti; `supabase:sync` napravljen. Čeka deploy (koraci 2–4).

## Objava (Kresimir)
1. ~~SQL 68-01 → `Done/`~~ (izvedeno)
2. `npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api` (iz `B_App`; `supabase:sync` već napravljen)
3. igra: `npm run build` (web) → `npm run deploy` (worker); admin: `npm run build` + `npx wrangler@4 deploy`
4. Admin Betrieb › Testdaten: **obriši testne podatke i generiraj iznova** – postojeće testne vožnje su bez jezika (= njemački); dopuna ih ne mijenja.

## 68-03 – testni računi i brojači nakon brisanja (6. 12. 2026, SQL izveden → Done/)
- Admin (kontakt@…) ≠ račun u igri (nova.rjesenja@…): „i ja“ = admin + svi `testmodus_emails` (`tester_konten()`), svaki na svom `ui_sprache`;
  isto za Bahnpunkte/Erfolge pri generiranju i brisanju.
- Brisanje testnih vožnji nije umanjivalo brojače dana (28. 11.: 2.984 polja u brojaču, stvarno 1.464) → `zaehler_neu_aus_fahrten(offer)`
  pri brisanju (dan bez detalja odgovora se preskače); jednom popravljeni svi dani – provjera: brojač = stvarno.
- Fahrgast „Jezik pitanja“: prikazuje jezik na kojem igrač stvarno dobiva pitanja (= jezik sučelja), ⓘ `tipp.fragen_sprache_ui`;
  izbornik tek sa zasebnim igrama po jeziku i zemlji (razgovor o generatorima).
- Čeka: deploy Edge `fahrt`, build igre + Worker; zatim u adminu jednom „Stvori testne podatke“ (dodaje samo vožnje testnih računa).

## 68-05 – izbornik „Jezik pitanja“ (6. 12. 2026, SQL izveden → Done/)
- Kresimir: izbornik vrijedi za cijelu igru, za sva pitanja, kao ostala dva izbornika jezika; smije se mijenjati bilo kada.
- `profiles.inhalt_sprache` (null = kao sučelje), `inhalt_sprache_setzen(p)`; `anzeige_sprache()` uzima njega → duel, grupe, odgovori lige,
  prijave, statistika na jeziku pitanja.
- Igra: `inhaltSprache()` (`lib/texte.ts`, preglednik `wieweit:inhalt_sprache`) – Edge `fahrt` i dani (`tageLaden`) dobivaju jezik pitanja;
  statistika po jeziku (68-01) broji po njemu. Profil vrijedi na svim uređajima (Spiel.tsx). Promjena iznova učita igru.
- Čeka: build igre + Worker.

## Otvoreno
- Ključ `admin.app_td_ich` više se ne koristi (postaje neaktivan pri buildu).
