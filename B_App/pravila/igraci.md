# Račun, lige, duel, nagrade, pretplata

Preseljeno doslovno iz `B_App/CLAUDE.md` 22. 12. 2026. Noviji datum vrijedi ispred starijeg.

## Fahrtenbuch (Sprint 06a, odluke Kresimira 20. 11. 2026)

- Detalji vožnji starijih od jučer samo s pravom `fahrtenbuch_archive` (tablica `entitlements`; RLS + Edge funkcija).
  Detalji: `A_Doku/AC_Sprint/Done/06_Sprint_Meine_Fahrtenbuch_Pretplata.md`.

## Abo i proba (Sprint 06b, odluke Kresimira 20. 11. 2026)

- **Wie weit? Abo 3,99 €/mj ili 29,99 €/god** (CHF isto) preko **Paddlea** (račun dabrory.games); proba **14 dana** bez
  kartice, jednom po računu, 1 Regio liga po izboru ali ne domaća (Heimat). Otkaz jednim klikom (Paddle portal).
- **23. 11. 2026: Regio lige besplatne uz prijavu** (`recht` 'spiel' = prijavljen; migracija `…150000_regio_kostenlos.sql`) –
  „ako smo besplatni, onda smo besplatni“ (posjete → sponzori na vozilima). Što ostaje u Abou, odlučuje se u fazi pretplate.
- Pitanje „smije li?“ samo preko baze: `public.recht(user, 'fahrtenbuch' | 'spiel' + spiel | 'premium')`; igra čita
  `mein_status()`. Prava: `entitlements` (`abo` iz webhooka, `probe`, staro `fahrtenbuch_archive` za test).
- Webhook: Edge funkcija `paddle` (potpis) → `paddle_ereignis()` (idempotentno po event_id, redoslijed po occurred_at).
- Tajne `PADDLE_API_KEY`, `PADDLE_WEBHOOK_SECRET` (+ `PADDLE_UMGEBUNG=live` za pravi račun) samo u Supabase secrets;
  u `web/.env.local` samo javno: `NEXT_PUBLIC_PADDLE_CLIENT_TOKEN`, `NEXT_PUBLIC_PADDLE_PREIS_MONAT`, `…_JAHR`.
- Fahrtenbuch je mjesečni kalendar (`?ansicht=fahrgast&fahrt=JJJJ-MM-DD`); stariji dani bez Aboa: samo km.

## Privatne lige i pozivnice (Sprint 13, odluke Kresimira 20. 11. 2026)

**Sprint 18 (odluke Kresimira 22. 11. 2026):** prijatelji = privatne lige (nema zasebne liste prijatelja); netko može biti
u više liga; bez pretplate osnovati 3 / član u 10 (pretplata 20 / 50, `liga_grenzen`) – prosječni igrač bez pretplate;
„Deine Mitspieler“ (`meine_mitspieler`), blokiranje (`blockiert`, jednosmjerno, blokirani ostaje u tablici zajedničke
lige), oznaka online samo uz dozvolu (`profiles.online_zeigen`, zadano isključeno). Član vidi ime, Heimat, zajedničke
lige – nikad e-poštu. Detalji: `A_Doku/AC_Sprint/Done/18_Sprint_Freundesligen.md`.

- Ligu i dvoboj smije kreirati/organizirati svaki prijavljeni član; gost ulazi preko pozivnice. Bez pretplate danas i
  jučer; pretplata = više dana i više liga (`liga_grenzen`). Liga do 100 članova, tablica nad Bundesligom.
- Sve preko funkcija baze (`liga_*`, `einladung_*`, `meine_ligen`); igrači nemaju izravan pristup tablicama.
- Pozivnica: kod 6 znakova, poveznica `…/?einladung=KOD`; prikaz `web/components/Ligen.tsx` (navigacija 👥 Freunde).
- **Naziv za igrača (odluka Kresimira 20. 11. 2026): „Freundesliga“ / „Freundesligen“** (Bundesliga = glavna igra,
  Regio-Liga = regionalna); u kodu, bazi i URL-u ostaje `ligen`/`liga_*`.

- **Uklonjeni član (25. 12. 2026):** ne može natrag poveznicom, kodom ni pozivom (`liga_ausschluss`) dok ga organizator ne pusti (popis „Uklonjeni članovi“ u
  ligi). Zabrana prelazi i na račun kad se gost prijavi. Tko sam izađe, smije natrag.

## Prijava Googleom (Sprint 25-0, odluka Kresimira 23. 11. 2026)
- **Google Cloud projekt „Wie weit“ (broj 474959070044) je na računu dabrory.games@gmail.com**, ne na nova.rjesenja@. Naziv i logotip potvrđeni su 29. 12. 2026. (Google je odmah nakon potvrde još prikazivao stari oblik „Wie weit?“), stanje „In production“ (Google Auth Platform › Branding / Audience; „Back to testing“ ne dirati). Jedina povratna adresa je `https://auth.wieweit.com/auth/v1/callback`. Promjena naziva, logotipa ili adresa traži novu potvrdu; dabrory.games@ mora ostati vlasnik domene u Search Consoleu.
- Uz e-poštu s kodom: gumb „Mit Google anmelden“ (`components/Konto.tsx`); Apple slijedi kad bude Apple Developer račun.
- Isti tok kao e-pošta: gost → `linkIdentity` (isti identitet postaje račun; u Supabaseu mora biti uključen „Allow manual linking“);
  Google-račun već ima račun → prijava + `zusammenfuehren()`. Kod: `lib/server.ts` (`oauthStarten`, `oauthRueckkehr`).
- U preglednicima unutar aplikacija (Instagram, TikTok, Facebook) gumb se ne prikazuje – ondje ostaje e-pošta.
- Googleov znak je iznimka od pravila „bez tuđih marki“: samo službena, nepromijenjena datoteka `public/anmelden/google-g.png`.
- Adrese za povratak moraju biti u Supabase → Authentication → URL Configuration → Redirect URLs; Client Secret samo u Supabaseu.
- **Apple (24. 12. 2026):** gumb „Mit Apple anmelden“ ispod Googleova, isti tok (`oauthStarten("apple")`), vidi se i u preglednicima unutar aplikacija. Services ID `com.wieweit.web`, App ID `com.wieweit.quiz`; tajna u Supabaseu vrijedi 6 mjeseci – nova: `node tools/apple/tajna.mjs` (ključ .p8 izvan repozitorija). Znak: samo službene, nepromijenjene datoteke `public/anmelden/apple-logo-white.svg` i `apple-logo-black.svg` (iz Appleova paketa „Logo-Sign-in-with-Apple“: „Left White / Black Logo Medium“, znak za gumbe s tekstom), nikad crtež. Gumb po Appleovim pravilima: crn (u tamnoj temi bijel), sistemski font, visina 44 px uz slova 19 px (233 %), znak visok kao gumb.
- Detalji i testna lista: `A_Doku/AC_Sprint/Done/25-0_Sprint_Prijava_Google_Apple.md` (Apple dio → `AC_Sprint/ZZ_kasnije/43_Sprint_Prijava_Apple.md`).

## Još jedan način prijave i spajanje dvaju računa (26. 12. 2026, plan izdanja C5b)
- **Povod:** tko se prijavi Appleom i sakrije adresu, a kasnije kodom ili Googleom na pravu adresu, dobije dva računa. Skrivena Appleova adresa
  (`…@privaterelay.appleid.com`) se ne prikazuje: piše „Angemeldet mit Apple (E-Mail verborgen)“ (`Konto.verborgen`).
- **Dodaj način prijave** (Fahrgast → Konto, prijavljeni račun): gumbi Google / Apple za ono što račun još nema (`oauthZusatz` → `linkIdentity`;
  isti službeni gumbi i tekstovi kao pri prijavi) i, samo uz skrivenu adresu, polje za e-poštu s kodom (`emailZusatzSenden` / `emailZusatzBestaetigen`
  → `updateUser` + `email_change`). U Supabaseu mora biti **isključen „Secure email change“** (inače traži i kod sa stare, skrivene adrese).
- **Spoji dva računa:** ako taj Google / Apple / adresa već ima svoj račun, igra pita „Beide zusammenlegen?“. Igrač drugi račun dokazuje prijavom
  na njega (Google / Apple: još jedan odlazak pružatelju, `kontenStarten`; e-pošta: kod u zasebnom klijentu, `kontenCodeSenden`). **Ostaje račun
  s kojeg je krenuo**, drugi se briše. Edge `fahrt` radnja `konten_verbinden { anderes_token, bleibt }` → baza `konto_merge(p_weg, p_bleibt)`
  (jedna transakcija) → `deleteUser(weg)` → po potrebi nova adresa → `fortschritt_sicher`.
- **Što prelazi:** pretplata i obitelj, vožnje (isti dan: ranija ostaje službena), lige, dueli, Učenje, uvjeti, favoriti, kupljene i zamijenjene
  vozne karte, osvojene razine Erfolga, zabrana, Google / Apple kao način prijave (`auth.identities`). Profil i rang duela: vrijedi račun koji
  ostaje, prazno se dopuni. Adresa računa koji ostaje mijenja se samo kad je njegova skrivena, ili kad se kodom prijavljivao samo drugi račun.
- **Odbija se** (`zwei_abos`, tekst `server.zwei_abos`): oba računa imaju aktivnu pretplatu ili su u obitelji – tada spaja Kresimir ručno
  (`select public.konto_merge(weg, bleibt)` nakon što jedna pretplata završi, zatim brisanje računa `weg` u Supabaseu). Admin-račun se ne spaja.
- Gost → račun ide i dalje starim putem (`zusammenfuehren`); novi put traži dva prava računa.

## Duell (Sprint 19, odluke Kresimira 20. i 22. 11. 2026)
- Igraju i gosti (odluka 23. 11. 2026, prekidač `duell_konst()->'gaeste'`; gost → račun zadržava duele).
- **Tok (odluka 23. 11. 2026):** izazivač odmah igra cijeli duel (5 rundi × 3 pitanja, sam bira područja), protivnik dobiva
  izazov tek tada i igra ista pitanja kad hoće; 20 s po pitanju, bez odgovora = netočno (prekidač `zeitlimit`); rezultat
  i tuđi odgovori tek kad su oba gotova; rok 24 h po igraču; Elo za sve duele. Nakon duela: Revanche (`duell_revanche`),
  Teilen, poziv u Freundesligu u igri (`liga_direkt_einladungen`, `duell_liga_einladen`, `liga_einladung_antworten`).
- Protivnik: član zajedničke Freundeslige (izazov) ili nasumično među online igračima uz potvrdu; otvoreni duel odmah (bez čekanja).
- Pitanja (od 63-01): izvor `content/duell-master/`, u bazi `duell_fragen` / `duell_optionen` / `duell_texte`; prvo punjenje `npm run supabase:duell` u web/.
  Stari tijek (`content/duell/` + `npm run duell`) arhiviran u `_arhiva/content/` (5. 12. 2026).
- Baza: migracija 19b, sve preko funkcija `duell_*` (RPC), brojke u `duell_konst()`; rješenje pitanja nikad ne ide u
  preglednik prije odgovora. Detalji: `A_Doku/AC_Sprint/Done/19_Sprint_Duell.md`.
- Igra (19c): `components/Duell.tsx` u prikazu 👥 Freunde (Ligen.tsx); `useDuellDran` (Spiel.tsx) → broj na Freunde
  (`Navi` prop `marke`); `DUELL_EVENT` nakon svake radnje; ⚔️ u Fahrtenbuchu (`duell_fahrtenbuch`).

## Bahnpunkte i Erfolge (Sprint 20; preuređeno u 37-06, odluke Kresimira 26. 11. 2026)
- **Jedna riječ = jedna stvar:** vozila (zu Fuß … Rakete) samo za odgovore u vožnji; razina igrača = **„Stufe“ + broj**
  (prag n = `stufe_basis · (n − 1)^stufe_exponent`); razine Erfolga = **materijali** Holz · Stein · Kupfer · Bronze · Silber ·
  Gold · Platin · Diamant (`stufe_mat.1…8`).
- **Erfolg = obitelj s TOČNO 8 razina** (37-07, „uniformnost“; `erfolg_familien`: gruppe, metrik, stufen[8], punkte[8], text_eins, ikona);
  **zbirka Andenken** = Erfolg čija je metrika **zbroj svih događaja** stavki (37-07b: prag 1 = svaki put, prag > 1 = jednom; `andenken_anzahl`;
  razine 1 · 10 · 25 · 50 · 100 · 200 · 500 · 1000; stavke = retci sa `sammlung = 'andenken'`, 1 prag, bez Bahnpunkte, tajne s `hinweis`). Dosegnute razine `erfolg_stufen_erreicht` (nikad se ne brišu). Sve zajedno za sve lige. Katalog 15 + zbirka:
  `A_Doku/AC_Sprint/Done/37-07_Sprint_Erfolge_Katalog_v2.md` (pragovi iz simulacije prosječnog igrača). Preračun svih: u obrocima (`fortschritt_teil`).
- **Brojke i tekstovi Erfolga žive u bazi** i podešavaju se u adminu („Erfolge“: `admin_erfolge`, `admin_erfolg_setzen`,
  `admin_bp_setzen`; „Alle neu berechnen“ ukinut 29. 11. 2026). `content/erfolge.yaml` je samo početno punjenje
  (`npm run supabase:erfolge` dodaje nove, `-- --ueberschreiben` prepiše). Nazivi Erfolga nisu u datoteci jezika.
  **Po jeziku (44-09, O3):** osnova (de-DE) u `erfolg_familien`, prijevodi u `erfolg_texte` (prazno = osnova); tekst uvijek preko
  `erfolg_text(familie, jezik, polje)` – igrač na svom jeziku sučelja (`ui_sprache_von`; bez izbora jezik nacionalne igre, ne Europe – 106-17), javna stranica na jeziku zahtjeva (`erfolge_oeffentlich(p_sprache)`),
  admin uređuje po izabranom jeziku (`admin_erfolg_setzen` s `sprache`).
- **Guthaben** = zarađeno − zamijenjeno (`bahnpunkte_tausch`); `bahnpunkte_tauschen(art, anzahl)`: 200 = 1 Fahrschein,
  500 = 1 Gruppenfahrschein (`fahrscheine.grund = 'tausch'`, vrijede kao besplatne: rok i zaliha). Greške `bp:xxx` → `erfolge.fehler_xxx`.
- Grupni izazov: +10 odigran, +20 1. mjesto (od 3 gotova), najviše 3 dnevno (izvor `gruppe`).
- **Proslava (37-08): najviše jedna dnevno** – `ProslavaHost` (`components/Proslava.tsx`) pita `erfolge_neu()` (najviša nova razina +
  „weitere“), nakon prikaza `erfolge_gefeiert(bis)`; baza pamti `profiles.erfolge_gesehen` i `profiles.proslava_tag`. Okidači: otvaranje,
  promjena prikaza, povratak u karticu, duel, `ERFOLGE_PRUEFEN` (Tagesbilanz). Usred vožnje ne. Teilen → `/de/erfolge/<id>/`.
- **Javna stranica Erfolga (37-08, Worker):** `/de/erfolge/`, `/de/erfolge/<id>/` iz `erfolge_oeffentlich()` (katalog + udio igrača,
  zbirno, i anon; tajne stavke bez imena) – `worker/src/erfolge.ts`; u sitemapu.
- **„Samo dodaj“ (45-P2, odluka Kresimira 29. 11. 2026):** Erfolgi i Bahnpunkte se upisuju jednom, pri događaju (`fortschritt_fahrt`,
  `fortschritt_duell`, `fortschritt_gruppe_*`, `fs_trg_fenster`, `fs_liga_werte`); osvojeno ostaje, ništa se ne ispravlja unatrag; moderacija i
  preračun vožnje ne pokreću ništa. Noću `fortschritt_nacht` samo za zatvoren dan (Einsamer Wolf, Rarität, Tagesbester, pobjeda u ligi, priznati
  odgovori). Puni izračun `fortschritt_berechnen` zove još samo spajanje gosta s postojećim računom (jednom, Edge `fahrt`) i brisanje testnog dana;
  gumb „Alle neu berechnen“ je ukinut – cijela baza se nikad ne preračunava, promjene pragova vrijede za buduće događaje. **Novi okidač ili funkcija u bazi:
  nikad puni izračun ni čitanje povijesti igrača pri događaju; ništa teško često.** Specifikacija: `A_Doku/AC_Sprint/45_…` („45-P1 … P3“). Igra čita `mein_fortschritt`, `spieler_info`, `liga_monat`, `fahrt_punkte`; značke `abzeichen_setzen`
  (`familie@spiel`, do 3).
- **Ikone (Blender):** izvor `A_Doku/AB_Art/blender/` (`ikone_svg.py` → `render_ikone.py`); u igri `web/public/erfolge/<ikona>.webp`
  (podloga u boji skupine + slika), `erfolge/rand/<1–8>.webp` (rub = razina, slaže se preko), `ikonen/` (stufe, bahnpunkte,
  fahrschein …), `fahrzeuge/`. Prikaz: `components/Erfolge.tsx` (`Abzeichen`, `StufeZeichen`, `StufeMarke`, stranica Erfolge,
  `FahrtPunkte`, `LigaMonatTabelle`). Detalji: `A_Doku/AC_Sprint/Done/37-06_Sprint_Erfolge_Bahnpunkte.md`.

## Fahrscheine, Gruppenfahrscheine i prozori (Sprint 37-04 / 37-05, odluke Kresimira 24.–26. 11. 2026)
- **Fahrschein** = jedan duel koji igrač pokreće (plaća samo pokretač; primljeni izazov uvijek besplatan); **Gruppenfahrschein** =
  grupni izazov u Freundeslizi, 1 karta za do 5 protivnika, bez povrata, **bez Elo** (`gruppen_duelle`, `gruppen_teilnehmer`,
  `gruppen_antworten`; funkcije `gruppe_*`, `liga_gruppen*`; prikaz `components/Gruppe.tsx`, kartica „Gruppe“ u Freundeslizi).
- Besplatno: početak 5 + 2; osnova +1 za sve službene vožnje dana; **Frühzug / Pendlerzug** (sve vožnje dana započete i završene u
  prozoru) množe osnovu; **Mittagszug / Feierabendzug** (završen duel u prozoru) +1 grupna; zaliha 10 / 5, rok 7 dana.
  Abo 300 + 60 od dana sklapanja pretplate; paket 2000 + 600 bez roka. Proba: 7 dana, pregledi kao Abo, inače Konto.
- **Prava:** `recht('premium')` = pregledi (Abo + proba); `recht('abo')` = samo pravi Abo (granice liga, karte iz Aboa, paket).
- **Sve brojke i vremena** u `fahrschein_einstellungen` – mijenjaju se u adminu (**Einstellungen**, `admin/einstellungen.js`,
  `admin_einstellung_setzen`), nikad u kodu. Pregled karata: admin → Statistik → „Fahrscheine“ (`admin_fahrscheine`).
- **Vremenska zona igrača** (za prozore): Worker `POST /api/zone` uzima `request.cf.timezone` (IP) i upisuje `profiles.zeitzone`
  preko `zeitzone_melden` s tajnom (`WIEWEIT_ZONE_GEHEIM` u Workeru = `server_geheimnisse.zone_worker` u bazi); bez nje Europe/Berlin.
- Sve računa baza (`fahrscheine_auffuellen`, `fahrscheine_stand`, okidači); igra samo prikazuje (`components/Fahrscheine.tsx`).
  Detalji: `A_Doku/AC_Sprint/Done/37-04_Sprint_Fahrscheine.md`, `37-05_Sprint_Gruppenfahrscheine_Zeitfenster.md`.

## Statistika igrača (Sprint 37-10, odluke Kresimira 27. 11. 2026)
- Jedna stranica **Statistik** (`components/Statistik.tsx`, prikaz `statistik`, natrag na Fahrgast); pločice u Fahrgastu otvaraju odjeljak
  (`statistikOeffnen(odjeljak, liga)`). Čipovi „Alle · lige“ (zadano sve lige; karta / „erobert“ tada Bundesliga).
- Sve brojke iz baze: `meine_statistik(p_spiel)`; razine provjerava baza – gost ništa, Konto pregled + Wissen ukratko (ostalo zaključano
  s gumbom „Mit Abo freischalten“ / „7 Tage gratis testen“), Abo i proba (`recht('premium')`) sve. Zaključani dijelovi se ne šalju.
- „Abo se ne reklamira“ = bez iznenadnih skočnih prozora; gumb za Abo na zaključanom sadržaju je u redu (Kresimir 27. 11.).
- Detalji: `A_Doku/AC_Sprint/Done/37-10_Sprint_Statistik_Spieler.md`.

## Rokovi brisanja (Sprint 105-05, 25. 12. 2026)
- Rokovi i prekidači su u tablici `loesch_fristen`, mijenjaju se samo u adminu (Rad › Sustav). Briše `loeschfristen_lauf()` noću; uključuje isključivo Kresimir nakon popisa.
- Nova tablica u kojoj gost ostavlja trag korištenja ide i u `gast_letzte_nutzung()`. Nova tablica s podacima o plaćanju ide u `loeschfrist_liste('zahlung')`.

## Uvjeti i potvrda 16+ (Sprint 105-06, 25. 12. 2026)
- Što je igrač vidio i potvrdio piše u `recht_bestaetigung`, samo preko `recht_merken()`. Svako novo mjesto gdje nastaje račun mora imati `Ab16` i prije toga `ab16Merken()`.
- Nova verzija uvjeta: najmanje 30 dana unaprijed; nepovoljna promjena uz pristanak (kvačica pri objavi).

**Obavijest o mjeri (105-07):** uklonjen nadimak i preimenovana liga idu u `massnahmen`, a igra ih javi jednom (`MassnahmenHinweis` u `Sperre.tsx`). Ograničenje, i tiho, vidi i gost. Nova mjera prema igraču = poruka igraču (uvjeti, točka 5); bilješka admina mu se ne šalje.

**Zemlje (105-12):** popis zatvorenih zemalja je u adminu (`laender_gesperrt`); čita ga Worker (`gesperrteLaender`), igra se ne mijenja. Nova javna adresa koja mora raditi i u zatvorenoj zemlji ide u `immerOffen` (`worker/src/index.ts`). Québec: pravna stranica najprije na francuskom, drugi jezik samo uz `?wahl=1` iz izbornika na stranici.

**Pravne stranice do otvaranja igre (Kresimir 25. 12. 2026):** sve je verzija 1, koliko god se puta mijenjala; ispravak ide SQL-om u verziju 1 i u datoteke `Pravne-stranice`, ne kao nova verzija. Datum i rokovi (30 dana) teku tek od otvaranja (`Kod-otvaranja/105_02…`).
**Učenje bez pretplate (Kresimir 25. 12. 2026):** samo prva stanica na prve tri linije izbornika (`stationFrei` u `web/lib/lernen.ts`); ostalo uz Abo ili probu.

## Gost i provjera robota (109-05, 28. 12. 2026)

- Račun gosta nastaje tek kad je zemlja izabrana; ništa na ekranu izbora zemlje ne smije trebati sesiju.
- Svaki novi poziv `signInAnonymously`, `signInWithOtp`, `signInWithPassword` ili `resend` mora poslati token iz `web/lib/turnstile.ts`, i u adminu; inače ga Supabase odbija kad je zaštita uključena.
