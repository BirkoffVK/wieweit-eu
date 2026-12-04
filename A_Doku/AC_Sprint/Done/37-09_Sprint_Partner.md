# 37-09 — Sprint: Partner (prodaja vozila po tjednima, logo, brojke, izvještaji)

> **Stanje:** potvrđeno 26. 11. 2026 (19:48, Kresimir: „ostalo je sve ok“) i **izvedeno isti dan** (Claude); **SQL izvršen, admin „Partner“ i logo u igri testirani (26. 11., 20:13)** – otvoreno:
> PDF/CSV, Mediadaten, standardni TKP (odj. 9 i 10). Naslovnica (vozila iznad karte, bez km, ime partnera) riješena 27. 11. (odj. 11).
> Prethodi: Sprint 23 (sponzori na vozilima), 37-08 (logo partnera umjesto ikone vozila).

## 1. Odluke Kresimira 26. 11. 2026
- „Vozila bih prodavao po tjednima. Kada je prodano, umjesto naše ikone bit će logo partnera za period.“ (19:25)
- Prodaja i učitavanje logotipa preko **admina**: „može, slažem se“ (19:34). Logotipi u Supabase Storageu (prijedlog Claude, prihvaćen).
- **Model cijene: kombinacija** – „svakako, i onda možemo kombinirati kako nas je volja“: fiksna tjedna cijena, TKP (cijena za 1.000
  prikaza) i jamstvo prikaza – koristi se što odgovara.
- **Račune ne izdajemo mi**, ali pripremamo sve podatke: iz admina **PDF i CSV**.
- **Podaci za privlačenje partnera** (Mediadaten) – „svakako nam trebaju“.
- **Vozila ispod karte na naslovnici** (19:39): „premjestiti na vidljivije mjesto kako si predložio“; tu će biti logo partnera.
- **Brojati drugačije** prikaze na naslovnici (jednom po igraču i danu) od prikaza u vožnji (po odgovoru) – „ok“.
- **Zaključavanje:** preračun ionako ide samo do dana −1 (Kresimir, točno – `game_date >= danas − 1`); dovoljno je da se dnevne brojke
  od dana −2 upišu jednom i ne prepisuju (brisanje računa / „Zeitraum neu berechnen“ ih ne mijenjaju). Bez nove tipke.

## 2. Naslovnica: vozila ispod karte
- Legenda (8 vozila, „+km“) seli **odmah ispod karte**: jedan red, ikone ~44 px, „+km“ ispod; računalo – lijevi stupac ispod karte,
  mobitel – odmah ispod karte. Ne ostaje dvaput na stranici.
- Prodano vozilo toga dana → **logo partnera** na mjestu ikone (već radi preko `FahrzeugBild`), sitno „Anzeige“ ispod reda.
- „Dein Logo hier? Sponsor werden“ ostaje kako je odlučeno u Sprintu 27 (na početnoj bez njega).

## 3. Admin „Partner“
- **Raspored po tjednima:** tablica vozila po ligi × kalendarski tjedni (KW, ponedjeljak–nedjelja): slobodno / prodano (ime partnera, boja).
- **Novi zakup** (dodir na slobodno polje): partner, link, od KW, broj tjedana, **logo** (upload u Storage, pregled u krugu, u retku i u
  legendi), **tjedna cijena**, **TKP**, **jamstvo prikaza** (sve neobavezno – kombinacija po volji), bilješka.
- **Pravila (provodi baza, kao Sprint 23):** zakup se nikad ne briše; isto vozilo se ne preklapa u vremenu; kad zakup počne, ne mijenjaju se
  vozilo, liga, početak ni logo (smiju: ime, link, kraj); otkaz prije početka = „storniert“; „ne prikazivati u starim vožnjama“.
- **Logo:** kvadratni (preporuka ≥ 256 × 256, prozirna pozadina; svg, png, webp), najviše ~300 KB; svaka datoteka jednom (ime iz zakupa),
  nikad se ne prepisuje. Storage bucket `partner` – čitanje javno, upis samo admin (`is_admin()` + 2FA).
- `content/sponsoren.yaml` ostaje samo za testni zakup (Musterfirma); stvarni zakupi samo iz admina.

## 4. Brojke
- **Prikaz u vožnji** = igrač je u službenoj vožnji dobio to vozilo (jednom po odgovoru) – kao dosad.
- **Prikaz na naslovnici** = igrač je otvorio početni zaslon dana (jednom po igraču, danu i ligi) – novo; igra javlja bazi, baza broji.
- **Doseg** = broj različitih igrača koji su vidjeli logo (vožnja i naslovnica odvojeno i zajedno).
- **Klikovi** – kao dosad (po danu).
- Ne broje se: testni računi, admin, Testmodus.
- Dnevne brojke za dan −2 i starije upisuju se jednom i ne prepisuju.

## 5. Izvještaji (admin)
- **Po zakupu – PDF** (za partnera): razdoblje, vozilo, liga, prikazi u vožnji i na naslovnici po danu, doseg, klikovi, % klikova,
  jamstvo ispunjeno / manjak; bez podataka o igračima.
- **Po zakupu – osnova za račun (PDF + CSV):** partner, razdoblje, dogovor (tjedna cijena / TKP / jamstvo), stvarni prikazi, iznos po
  dogovoru, eventualni manjak (nadoknada ili popust – odlučuješ ti). Račun izdaješ u knjigovodstvenom programu.
- **CSV svih zakupa** za razdoblje (za knjigovodstvo).
- **Mediadaten PDF – dopuna:** prognoza prikaza po vozilu i ligi za sljedeće tjedne (prosjek zadnja 4 tjedna), tjedni doseg, udio
  mobitel / računalo i doba dana, regije, slobodni termini, primjer prikaza u igri, cjenik po vozilu i tjednu (iz TKP-a koji upišeš).

## 6. Izvan sprinta / kasnije
- Javna stranica „Partner werden“ (Worker) – nakon prvih partnera.
- Logo partnera u „Alle Antworten“ i na Wegweiseru (zasad naše ikone).

## 7. Odgovori Kresimira (19:48)
1. Tjedan = **ponedjeljak–nedjelja** (KW) – da.
2. Vrsta uređaja (mobil / desktop) uz prikaz naslovnice – „ako može, spremimo i taj podatak, super“.

## 8. Izvedba (Claude, 26. 11. 2026)
- **Baza:** `supabase/migrations/Done/20261127150000_sprint37_09_partner.sql` (nakon 37-08; lokalno dvaput izvedeno):
  - `sponsor_buchungen` + `preis_woche`, `tkp`, `garantie`, `notiz`, `logo_url`, `abschluss`, `abgeschlossen`; `sponsor_konfig.tkp_standard`.
  - Naslovnica: `partner_start` (igrač, dan, liga, mobil/desktop, sat; briše se s profilom), `statistik_start_tag` (dnevni zbroj, sati),
    `startseite_gesehen(spiel, geraet)` (samo prijavljeni ili gost sa sesijom; admin se ne broji).
  - Vožnja: `statistik_fahrzeuge_werte` + doseg (`spieler`), bez admina i vožnji s `hin_result.testdaten`.
  - Zaključavanje: `statistik_fahrzeuge_berechnen` – dan −2 i stariji `fest`, više se ne prepisuje (ni „Zeitraum neu berechnen“);
    `partner_abschliessen()` u noćnom poslu (`statistik_nacht`): zakup kraj + 2 dana → `abschluss` (izvještaj se više ne mijenja).
  - Admin: `admin_partner(von, wochen)` (raspored, zakupi, prognoza 4 tjedna, uređaji, sati, tjedni doseg), `admin_partner_speichern(p)`
    (pon–ned, bez preklapanja, započet zakup samo ime/link/kraj/dogovor/bilješka, zaključan se ne mijenja; id iz imena + vozila + lige + KW),
    `admin_partner_storno` (samo prije početka), `admin_partner_bericht`, `admin_partner_konfig` (standardni TKP).
  - Igra: `sponsoren(spiel)` vraća i `logo_url`. Storage bucket `partner` (javno čitanje, upis samo admin, ≤ 300 KB, png/svg/webp/jpg).
  - Testni korisnici iz `npm run testdaten` i dalje se broje (da izvještaji u dev-u imaju brojke) – ionako se brišu prije objave.
- **Igra:** 8 vozila ispod karte u okviru karte (`Partie.tsx`, `.start-legende`), `StartZaehler` (jednom po danu i ligi, samo pravi
  današnji dan – ne dan iz Testmodusa), `lib/sponsoren.ts` (logo iz Storagea), `lib/server.ts` (`startseiteGesehen`).
- **Admin „Partner“:** `admin/partner.js` (novo), `index.html` (kartica, sekcija), `admin.js` (prikaz), `admin.css`, `_headers` (slike iz
  Storagea i pregled loga). Raspored lige × vozila × tjedni (prognoza i cijena po tjednu iz standardnog TKP-a), obrazac zakupa s uploadom
  i pregledom loga (krug 44/40/28 px), popis zakupa; PDF: izvještaj za partnera, osnova za račun, Mediadaten; CSV: zakup (s danima i
  dogovorom), svi zakupi. Stari blok „Sponsoren“ u Statistici ostaje.
- **Tekstovi:** `admin.partner`, `admin.pa_*` (oko 110, njemački). `tsc` (web, worker), `texte:pruefen` „Sve u redu“, `texte:admin`.
  Stare datoteke: `B_App/_tmp/admin_vor_37_09/`. Igra i admin nisu pokretani.

## 9. Za Kresimira (test)
1. SQL Editor: `20261127150000_sprint37_09_partner.sql` → Run. U Supabaseu (Storage) mora postojati bucket **partner** (public).
2. Admin (Ctrl+F5) → **Partner**: raspored tjedana; „+“ na slobodnom polju → partner, link, tjedni, logo (pregled u krugu), cijena / TKP /
   jamstvo → Speichern; isto mjesto u istom tjednu → greška „schon gebucht“; storno prije početka.
3. Igra (Ctrl+F5): na početnoj 8 vozila ispod karte; u tjednu zakupa na tom vozilu logo partnera (početna, vožnja, Tagesbilanz, Fahrtenbuch).
4. Admin → Partner → zakup: **Bericht (PDF)**, **Rechnungsgrundlage (PDF)**, **CSV**; gore **Mediadaten (PDF)** i **Alle Buchungen (CSV)**.
   Prikazi naslovnice rastu od sutra (danas tek prvi upisi); prognoza treba podatke zadnja 4 tjedna.
5. Standardni TKP gore → cijena po tjednu u rasporedu i Mediadaten.

## 10. Test Kresimira 26. 11. 2026 (20:13)
- SQL 37-09 izvršen; admin „Partner“ radi – raspored tjedana, zakup s **logom učitanim kroz admin** (Storage), logo partnera u igri
  (pitanje, Fahrtenbuch) umjesto ikone vozila. Dorade: drugi logo u retku „präsentiert von“ skriven; razmak između odgovora i imena
  partnera u Fahrtenbuchu.
- Otvoreno za sutra: PDF/CSV izvještaji, Mediadaten, proslava (37-08).

## 11. Dopuna 27. 11. 2026 – naslovnica (odluka Kresimira: „znakove vozila stavi iznad karte i smanji kartu malo po visini“)
- 8 vozila **iznad karte** (u istom okviru; rub ispod reda), karta niža: računalo `max-height` −120 px, mobitel 34dvh (prije 40dvh).
- **Prazan prostor desno** (gost i prijavljeni): red liga (`.liga-leiste`, `flex: 1 1 auto` iz vremena zaglavlja) rastezao se u stupcu
  `.seite` (min-height 100dvh) i gurao Tagesdreieck prema dolje – sada `flex: 0 0 auto`, razmak 10 px.
- Kod: `components/spiel/Partie.tsx`, `app/globals.css`; stare datoteke `B_App/_tmp/start_legende_vor_2026-11-27/`. `tsc` ✓.
- **Test:** računalo i mobitel, gost i prijavljen – Tagesdreieck odmah ispod reda liga; vozila iznad karte, logo partnera i „Anzeige“; karta niža.
- **Dopuna 08:15 (odluka Kresimira):** ispod vozila **bez „+km“** (na mobitelu nepotreban red) – naziv i km samo u tooltipu i za čitač
  zaslona (`spiel/Teile.tsx` → `Legende`); **ime partnera ograničeno** na širinu stupca (1/8, s „…“, puno ime u tooltipu) – dugo ime
  (Musterfirma) više ne pomiče ostala vozila; na ≤ 420 px „Anzeige“ sitnije (10 px). `tsc`, `texte:pruefen` ✓.
  **Test (mobitel 360–420 px):** red vozila bez km, svi stupci jednako široki, „Muster…“ + „Anzeige“ ispod loga, tooltip s punim imenom.
- **Test Kresimira 27. 11. 2026 (08:18):** naslovnica – „to je riješeno“.
- **Test Kresimira 27. 11. 2026 (08:22):** brojanje naslovnice radi – `select count(*) from partner_start;` = 3.
