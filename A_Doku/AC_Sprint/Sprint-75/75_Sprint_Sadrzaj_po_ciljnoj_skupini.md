# Sprint 75 – Sadržaj po ciljnoj skupini igrača

Složeno 9. 12. 2026. Status: **75-01 … 75-06 izvedeni 9. 12. (čeka deploy fahrt + igre + Workera + admina); ostaci 75-06 (doseg partnera po skupini, Worker sponzori, Editor › Duel) kasnije; Lernen se ne dira (Kresimir).**

## Zašto
Revizija 9. 12. (agent, samo čitanje; nalazi u razgovoru, sažetak dolje): igrač nema ciljnu skupinu – u profilu je samo jezik, igra i server
režu jezik na dva slova (`hr`), pa se skupina svuda pogađa po jeziku. Posljedice: hr-DACH dobiva hr-HR; čim de-AT dobije pitanja, dobili bi ih
svi njemački igrači; dan bez pitanja skupine → de-DE prijevod ili njemački izvornik; Reisen, statistika, Fahrtenbuch, moderacija, duel i
sponzori ne razlikuju skupine.

## Odluke Kresimira (9. 12.)
| Tema | Odluka |
|---|---|
| Ključ | Sav sadržaj po ciljnoj skupini (hr-HR, hr-DACH, de-DE, de-AT …) – ključ cijele aplikacije. Šifre zajedničke, sadržaj lokaliziran. |
| Master | **Nema mastera ni zamjene.** Kad sadržaja za skupinu nema, to je rupa – nikad njemački ni tuđa skupina. |
| Sučelje | **Ne dira se.** Oba izbora u Putniku (jezik sučelja, jezik pitanja) ostaju kakvi jesu; mijenja se samo sadržaj. |
| Izbornik „jezik pitanja“ | Isto mjesto i izgled; vrijednosti = aktivne ciljne skupine (da hr-DACH bude izbor). |
| Gost | Skupina iz jezika i države uređaja (hr-HR → hr-HR, hr-DE/AT/CH → hr-DACH …). Jezik koji ne nudimo → zadano **engleski (en-GB)**, gost bira jednu od ponuđenih kombinacija. |
| Nema pitanja | Igra pokaže prepoznatu skupinu i da za nju pitanja još nema (ne prijevod druge skupine). Admin vidi upozorenje. |
| Izlazak | Tek kad su gotovi njemački, hrvatski, YU područje i engleski. |
| Lernen | Kresimir misli da je riješen – provjera kasnije. |

## Podsprintovi
| # | Što | Stanje |
|---|---|---|
| 75-01 | Ciljna skupina igrača: izbornik pitanja = aktivne skupine; profil prima skupinu; gost: uređaj → skupina (zadano en-GB); igra šalje skupinu serveru; Edge i dani igre biraju po skupini | ✅ izveden 9. 12., čeka deploy |
| 75-02 | Bez zamjene: dan bez pitanja skupine → poruka „danas nema pitanja za …“; upozorenje u Stanju igre za aktivne skupine bez pitanja | ✅ izveden 9. 12., čeka deploy |
| 75-03 | Moderacija (`admin_frage`), Odgovori dana (`admin_antworten_tag`), Fahrtenbuch po skupini vožnje; preračun ne smije upisati izvorni (njemački) naziv | ✅ izveden 9. 12., čeka deploy |
| 75-04 | Statistika, lige (`katalog_antwort_text` bez pitanja), Reisen i stranice kolodvora po skupini | ✅ izveden 9. 12. |
| 75-05 | Indikatori u adminu po skupini (spremnost za izlazak: de, hr, YU, en) | ✅ izveden 9. 12. |
| 75-06 | Duel po skupini (kad Kresimir pripremi izdanja), teme duela iz `gruppen_namen`, sponzori po skupini; Erfolgi bez zamjene na njemački | ✅ izveden 9. 12. (ostaci zapisani) |

## 75-01 – izvedeno 9. 12.
- SQL `Done/20261209230000_sprint75_01_skupina_igraca.sql`: `zielgruppe_waehlen(izbor, jezici_uređaja[])` (izbor → točna skupina; uređaj:
  točna aktivna skupina, jezik + DE/AT/CH → `<jezik>-DACH`, samo jezik → prva aktivna; inače en-GB) – provjereno: hr-HR → hr-HR, de-AT → de-DE
  (de-AT još nije aktivan), fr-FR → en-GB, izbor hr-DACH → hr-DACH. `inhalt_sprache_setzen` prima ciljne skupine (prije samo xx-YY).
  `tage_gruppe_zg(spiel, skupina)` – pitanja dana točno te skupine.
- Igra `web/lib/server.ts`: `inhaltGruppeLaden` / `inhaltGruppe` (jednom po učitavanju), `zielgruppenLaden`; `tageLaden` po skupini
  (`tage_gruppe_zg`); svaki poziv `fahrt` nosi `zielgruppe`. `components/Fahrgast.tsx`: izbornik „jezik pitanja“ – isto mjesto, popis = aktivne
  ciljne skupine (naziv iz `zielgruppen`, 🌍 za DACH), zadana opcija pokazuje prepoznatu skupinu. Ostali izbornici (sučelje, materinji) netaknuti.
- Edge `fahrt`: `gruppeAus(b)`; `gruppeWaehlen(offer, jezik, skupina)` – točno skupina iz zahtjeva (ako za dan ima pitanja i nije glavna),
  bez nje stari izbor po jeziku; `tagLadenVoll(…, wunsch)` na svim mjestima koja učitavaju dan iz zahtjeva.
- Još (75-02): kad skupina za dan nema pitanja, server i igra i dalje daju glavnu skupinu s prijevodom – to se mijenja u 75-02.
- **Čeka: deploy funkcije fahrt + igre.**

## 75-02 – izvedeno 9. 12. (bez zamjene)
- SQL `Done/20261209240000_sprint75_02_bez_zamjene.sql`: `tage_gruppe_zg` vraća `{ haupt, tage }`; `admin_gruppen_luecken(spiel)` – aktivne
  skupine (ne glavna) i budući dani bez vlastitih pitanja. Sada: nema rupa (hr-HR pokriven do 08. 01.; noćno slaganje dodaje hr-HR za nove dane).
- Igra `lib/server.ts` `tageLaden`: glavna skupina → pitanja dana kakva jesu; ostale → samo njihova pitanja, ostali dani `fragen = []` +
  `ohne_gruppe` (`lib/typen.ts`, kopija u `_shared/lib/typen.ts`); bez prijevoda glavne skupine. `Spiel.tsx`: „Za {skupina} danas još nema pitanja.“
  (`spiel.keine_fragen_gruppe`, naziv skupine `inhaltGruppeName`). Stari put s prijevodom ostaje samo bez skupine (lokalni prototip).
- Edge `fahrt`: `gruppeStatus` (haupt / da / fehlt) – `fehlt` → greška `keine_fragen_gruppe` (`server.keine_fragen_gruppe`), `haupt` → bez
  prijevoda; `aktionFahrt` i `aktionKandidat` i tada prikazuju odvoženu vožnju (skupina vožnje). Stari izbor po jeziku samo bez `zielgruppe` u zahtjevu.
- Admin Stanje igre: upozorenje po skupini „{skupina}: N dana bez pitanja od … – složi ih u Planu pitanja gore“ (`admin.app_gen_p_gruppe`).
- Tekstovi igre `spiel.keine_fragen_gruppe`, `server.keine_fragen_gruppe` (de-DE.json + baza de/hr/en; ostali jezici kroz Übersetzung › Batch).
- Poznato za 75-03: Fahrtenbuch čita pitanja iz `D.tage` – za stare vožnje hr igrača (prije 09. 12., odvožene na prevedenom de-DE danu) ti dani
  sada nemaju pitanja u `D.tage`; Fahrtenbuch mora uzeti pitanja vožnje (skupina vožnje).
- **Čeka: deploy funkcije fahrt + igre + admina.**

## 75-03 – izvedeno 9. 12.
- SQL `Done/20261209250000_sprint75_03_moderacija_po_skupini.sql`: `admin_frage` traži pitanje i u `daily_offer_gruppe_content`
  (pitanja skupina, npr. `kat_hrhr_*`), bez prijevoda, vraća `zielgruppe`; `admin_antworten_tag(datum, igra, jezik, skupina)` – pitanja i vožnje
  samo te skupine (zadano glavna; stare vožnje bez skupine = glavna), vraća `zielgruppe` i `gruppen` (skupine dana s brojem vožnji).
  Provjereno: hr-HR danas 8 hrvatskih pitanja, glavna de-DE 8 njemačkih.
- Admin `TagesAntworten.tsx`: izbornik ciljne skupine (s brojem vožnji) uz postojeći izbor jezika.
- Edge `fahrt` preračun (`voznjaPreracunati`): kad je odgovor prepoznat po izvornom nazivu, `raw_answer` i `normalized` ostaju igračev upis
  (prije: upis zamijenjen izvornim njemačkim nazivom).
- Fahrtenbuch: provjereno – pitanja vožnje dolaze sa servera (`aktionFahrt` → skupina vožnje, 75-02), ne iz `D.tage`; nalaz revizije A7 otpada.
- **Čeka: deploy funkcije fahrt + admina.**

## 75-04 – izvedeno 9. 12.
- SQL `Done/20261209260000_sprint75_04_reisen_lige_statistik.sql`: `reisen_fragen` – jezik stranice (Worker) → ciljna skupina
  (`zielgruppe_waehlen`), pitanja te skupine bez prijevoda (glavna = full_day, ostale = `daily_offer_gruppe_content`, bez pitanja = prazno),
  najčešći odgovori među igračima jezika skupine. Provjereno danas: hr-HR → 8 hrvatskih pitanja, de-DE → njemačka, fr-FR (→ en-GB) → 0.
  `liga_antworten` i `wissen_eintrag_sprache` (Statistik › Wissen): naziv odgovora uz pitanje (`katalog_antwort_text(…, pitanje)`).
- Javne stranice na engleskom zasad bez pitanja (engleski sadržaj još ne postoji) – po pravilu bez zamjene.
- `bahnhof_seite` (lokalna pitanja kolodvora) nije dirana: odnosi se na stara „routenfrage“ pitanja kojih u formatu dana 3 nema.

## 75-05 – izvedeno 9. 12.
- SQL `Done/20261209270000_sprint75_05_spremnost_skupina.sql` + ispravak `…270100_sprint75_05b`: `admin_zielgruppen_bereit()` – po skupini:
  sučelje (kod skupine ili kod istog jezika koji je skupina, npr. sr-DACH → sr-RS), Vožnja (gotova izdanja, dani do), nazivi grupa (n/168),
  duel / kolodvori / Erfolgi (njemački = osnovna tablica) / Lernen na jeziku skupine.
- Admin Prijevod › Jezici u igri: nova tablica **Spremnost po ciljnoj skupini** (`components/ZielgruppenBereit.tsx`) iznad postojeće
  (koja ostaje netaknuta). Tekstovi `admin.zb_*`.
- Stanje 9. 12.: de-DE i hr-HR – ed_02, dani do 08. 01., 168 naziva grupa, duel i kolodvori ✓; hr-DACH – sučelje/duel/kolodvori ✓, Vožnja i
  grupe –; sr/bs – samo sučelje; en – sučelje, kolodvori, Erfolgi, Lernen; nema Vožnje, grupa ni duela.

## 75-06 – djelomično 9. 12.
- Teme duela (01–24) iz naziva grupa skupine igrača: `lib/server.ts` `gruppenName` (učitava `gruppen_namen` uz skupinu), `Duell.tsx`
  `bereichName` (Duel, izbor teme), `Statistik.tsx`, `SpielerKarte.tsx`. Bez naziva u skupini → dosadašnji tekst sučelja (jezik sučelja).
- **Čeka Kresimira:** izdanja duela po skupini (sadržaj se priprema izvan admina) → tada `duell_fragen` / `duell_texte` po skupini i bazen
  po skupini igrača; **sponzori po skupini** (`sponsor_buchungen.spiel` → skupina) – odluka o prodaji po skupini; Erfolgi bez zamjene na njemački.

## Odluke Kresimira za duel (9. 12. navečer)
- Duel ed_02 hr-HR upisan u bazu (druga sesija): 11.841 novih hrvatskih pitanja, `duell_fragen.zielgruppe = 'hr-HR'`, **neaktivna**.
- **Duel između igrača različitih skupina nije moguć.** Pitanja bira skupina onoga tko pokreće duel; pridružiti se mogu samo igrači iste
  skupine (jezik + zemlja).
- **Odobrenje duel-pitanja po istom principu kao Vožnja** (izdanje po skupini: u pripremi → odobreno → gotovo, Izdanja po skupini).

## Što još nedostaje do kraja Sprinta 75
| # | Što |
|---|---|
| 75-06a | Duel po skupini: izbor pitanja iz skupine pokretača (`duell_frei`, `duell_runde_vorbereiten`, grupni duel), pridruživanje / izazov samo unutar iste skupine (poruka inače), tekst bez zamjene |
| 75-06b | Izdanja duela po skupini kao Vožnja: status i odobrenje (`katalog_izdanje_status` ili ekvivalent za duel), Izdanja › Duel po skupini (bez „master“), uključivanje izdanja |
| 75-06c | Izdanja: „još ni u jednoj igri“ kod aktivne skupine (hr-HR je u igri preko `zielgruppen.aktiv`, ne `spiele.zielgruppe`) |
| 75-06d | **Sponzori po skupini** – odluka Kresimira 9. 12.: prodaje se po skupini igrača istog govornog i zemljopisnog područja (zakup = skupina, prikaz samo igračima te skupine, izvještaj po skupini) |
| 75-06e | Lernen bs/sr → hr, ostali → en – objašnjenje Kresimiru, odluka čeka; **Erfolgi: svi moraju imati prijevode** (odluka 9. 12.) – nedostajući prijevodi Erfolga za svaki jezik skupine + bez njemačke zamjene |

## 75-06 – izvedeno 9. 12. navečer
**06a/b/c – duel po skupini** (`Done/20261209280000_sprint75_06_duel_po_skupini.sql`, tekstovi `…280100`, `…280200`):
- `profiles.zielgruppe` (igra upisuje prepoznatu skupinu pri učitavanju: `zielgruppe_merken`), `spieler_zielgruppe(uid)` (bez upisa = glavna),
  `haupt_zielgruppe()`; `anzeige_sprache()` = jezik skupine igrača.
- `duelle.zielgruppe` / `gruppen_duelle.zielgruppe` = skupina pokretača; okidač `duell_zielgruppe` na svim putovima nastanka → drugi igrač druge
  skupine: greška `duell:andere_gruppe` (igra: `db.duell_andere_gruppe`, de/hr/en). `duell_suchen` spaja samo istu skupinu; grupni duel
  (`gruppe_angebot`, `gruppe_erstellen`) samo članovi iste skupine.
- Izbor pitanja samo iz skupine duela: `duell_frage_passt` u `duell_frei`, `duell_runde_vorbereiten`, `gruppe_angebot`, `gruppe_erstellen`
  (pitanja bez skupine = ed_01 = glavna skupina de-DE). Stari dueli bez skupine igraju dalje ed_01.
- `duell_izdanje_status` (ed_01 de-DE gotovo, ed_02 hr-HR u pripremi), `admin_duell_izdanje_status_setzen` – gotovo (samo ako sva pitanja imaju
  tekst na jeziku skupine) = pitanja aktivna, inače neaktivna; dnevnik. Admin Izdanja › Duel po skupini (status kao izbornik, potvrda, bez „master“).
- 06c: Izdanja – aktivna skupina pokazuje igru (hr-HR „Igra: de“).
**06d – sponzori po skupini** (`Done/20261209300000_sprint75_06d_sponzori_po_skupini.sql`, `…300100_admin_partner`): `sponsor_buchungen.zielgruppe`
(postojeća 2 zakupa → de-DE); zauzetost vozila po skupini; `sponsoren(igra, skupina)` (igra šalje skupinu); `partner_fahrt` broji samo igrače
skupine. Admin Partner: izbornik skupine iznad rasporeda (raspored, popis, novi zakup za izabranu skupinu).
**06e – Erfolgi** (`Done/20261209290000_sprint75_06e_erfolge_prijevod.sql`, `…290100`): Übersetzung › Batch – nova vrsta „Erfolgi“
(`ui_erfolge` → `admin_ui_offen` / `admin_ui_uebersetzung_speichern` područje `erfolge`; šifra `U:erfolge:<familija>.<polje>`; samo nedostajući
prijevodi, provjera `{n}`). Po jeziku 109 tekstova (npr. sr-RS). **Kresimir pokreće Batch za sve jezike** – do tada igra pokazuje njemački izvor.
**Ostaje (kasnije):** doseg / izvještaj partnera po skupini (dnevni brojači `statistik_fahrzeug_tag`, `statistik_start_tag`, `partner_start` su po
igri); javne stranice (Worker `klient.ts`) zovu `sponsoren(igra)` = glavna skupina; Editor › Duel (odobrenje po pitanju – sada samo po izdanju).

## Jezik po modulu (provjera 9. 12., pitanje Kresimira)
Svi podaci su u Supabaseu. Vožnja: „jezik pitanja“ / uređaj → ciljna skupina (75-01). Duel: isti izbor iz profila (ili jezik sučelja), u bazi
rezan na dva slova (`anzeige_sprache()`) – bez skupine do 75-06. Lernen: zasebna postavka „materinji jezik“ (zadano jezik sučelja); bs/sr → hr,
ostali → en (`lib/lernen.ts` `mutterAus`) – **odluka Kresimira**: smije li to tako ostati.

## Nalazi revizije (9. 12.) – za podsprintove
A (igrač): izbor skupine po jeziku (`tag_gruppe_waehlen`); zamjena prijevodom / izvornikom (`tagSprache`, `tag_sprache_texte`, `fragen_texte`,
`tageLaden`); duel bez skupine; Reisen / `bahnhof_seite` uvijek glavna skupina; `katalog_antwort_text` bez pitanja (Statistik, lige); preračun
upisuje `canonical`; Fahrtenbuch po trenutnom jeziku; sponzori po igri; Lernen samo po jeziku (bs/sr → hr, ostali → en).
B (admin): `admin_frage`, `admin_antworten_tag` samo `full_day`; `answer_daily_stats` / `answer_rules` po jeziku za prevedena pitanja;
statistike i sponzori po igri; `Fragen.tsx` „Master“; prijevod / mreža po jeziku.
C (namjerno): pozdrav kolodvora izvoran; nazivi kolodvora po jeziku; tekstovi sučelja i e-pošta po jeziku sučelja.
