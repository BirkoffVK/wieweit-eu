# 57 — Sprint: Karte za Hrvatsku i UK (nove glavne igre `hr` i `gb`)

> **Nastavak 9. 12. 2026 (Kresimir: „to kasnije je danas – karte za Hrvatsku i GB s približno 80 kolodvora“).**
> Prilagodba današnjem stanju: izvor istine je baza (Sprint 64) – `orte_<igra>.yaml` služi samo za **prvo punjenje**
> (`tools/netz.py <igra>` → `netz_<igra>.yaml` → `npm run supabase:netz -- --spiel <igra>`), dalje admin Sadržaj › Mreža / Rute;
> igra = redak u `spiele` (land HR / GB, zielgruppe hr-HR / en-GB, pravila trase, dan 1); **regionalne igre otpadaju** (ukinute u Sprintu 60) –
> regije ostaju samo za boje polja na karti (`land` kolodvora, obris regija u `karte_<igra>.json`).
> **Izvedeno 9. 12.:** nacrt kolodvora za pregled – `B_App/content/routen/orte_hr.yaml` (82: DA 24 · IK 17 · SL 15 · SR 14 · SJ 12; 9 trajekata)
> i `orte_gb.yaml` (83: SC 19 · MW 18 · NE 17 · LS 15 · SW 14; 2 trajekta, bez Sjeverne Irske). **Čeka pregled Kresimira**, zatim 57-02
> (mreža s trajektima: `tools/netz.py` – popis `faehren`, najdulja veza po zemlji; obris i regije iz Natural Eartha → `karte_hr.json` / `karte_gb.json`),
> 57-03 (igre `hr` / `gb` u bazi: pravila trase, dan 1, zielgruppe; prvo punjenje mreže; rute iz admina).
>
> **Odluke Kresimira 9. 12. (pregled):** popis u redu; Hrvatska – rute mogu biti kraće (mjerilo ~8 kolodvora po ruti); Neum = obična veza;
> **Sjeverna Irska u karti** (trajekt Cairnryan/Stranraer – Belfast) → gb = Ujedinjeno Kraljevstvo, 6. regija NI.
> **Pravilo rada:** Claude u bazu / igru unosi samo karte i popise kolodvora (prvo punjenje, podaci s Wikipedije / Wikidate); igru, pravila,
> aktivaciju, rute i dane radi Kresimir u adminu – opcije koje nedostaju dodaju se u admin.
>
> **Izvedeno 9. 12. (57-02):**
> - `orte_hr.yaml` 83 kolodvora (+ Gračac: kopnena veza Lika – Dalmacija; Senj → SR, Gračac → DA po županijama), trajekti + stvarne linije
>   (Prizna – Žigljen, Biograd – Tkon, Hvar – Korčula, Valbiska – Merag, most Osor), 12 zabranjenih veza preko mora;
>   `orte_gb.yaml` 91 (+ 8 Sjeverna Irska; Peterborough → LS), trajekti Portsmouth / Southampton – Wight, Thurso – Orkney, Stranraer – Belfast, 5 zabrana.
> - `tools/netz.py`: popis `faehren` (veza uvijek), najdulja veza hr 110 / gb 150 km → `netz_hr.yaml` (83 / 140, povezano), `netz_gb.yaml` (91 / 169, povezano).
> - `web/scripts/karte_land.py` (novi; stdlib, spajanje jedinica u regije bez vanjskih biblioteka) → `web/data/karte_hr.json` (5 regija, 8 susjeda,
>   698×686) i `karte_gb.json` (6 regija, Irska / Francuska, jezera Lough Neagh, Loch Ness, Lough Erne; 602×960); iso regija `HR-SR` … / `GB-SC` ….
>   Provjera: svi kolodvori u svojoj regiji osim obalnih točaka na samoj liniji obale (Split, Zadar, Hvar, Senj, Bournemouth, Ullapool – mjerilo
>   Natural Eartha) i Plitvica (granica županija u NE podacima).
> - Trajekti: baza (`netz_kanten`) i karta nemaju oznaku trajekta – zasad crtaju kao obična veza.
>
> **Izvedeno 9. 12. (57-03 admin):** `Done/20261209310000_sprint57_03_nova_igra.sql` (+ tekstovi `…310100`): `admin_spiel_neu` (oznaka, naziv,
> kratko ime, zemlja, jezik, zona, Dan 1 ≥ danas, raspon rute, glavna skupina; neaktivna, pfad `/<id>/`, reihenfolge iza `de`);
> `admin_spiel_speichern` + zemlja, glavna skupina, aktivna (samo uz mrežu i skupinu – `admin:spiel_nicht_bereit`), skupine na karti;
> **`spiel_zielgruppen`** (ostale skupine po karti; de ↔ hr-HR) – `tag_erstellen` i `admin_gruppen_luecken` samo te skupine, Plan pitanja
> skupinu sam veže uz kartu; `admin_netz` vraća land / zielgruppe / aktiv / gruppen. Admin Sadržaj › Mreža: sklopljeno „Nova igra (karta)“
> (`components/SpielNeu.tsx`), postavke igre: zemlja, glavna skupina, ostale skupine (kvačice), aktivna. **Čeka: deploy admina; Kresimir pravi igre hr / gb.**
>
> **Izvedeno 9. 12. (57-03b, 57-04):** igre `hr` (HR, hr-HR, Europe/Zagreb) i `gb` (GB, en-GB, Europe/London) SQL-om (Kresimir: „napravi SQL-om te dvije
> igre“; `Done/20261209320000_sprint57_03b_igre_hr_gb.sql`), neaktivne, Dan 1 = 10. 12. 2026.; redak u `content/spiele.yaml` samo za alat.
> Prvo punjenje mreže (`npm run supabase:netz -- --spiel hr|gb`): hr 83 kolodvora (63 smiju biti polazište / cilj) i 140 veza; gb 91 (72) i 169.
> Wikidata (`Done/20261209330000_sprint57_04_wikidata_hr|gb.sql`, skripta u scratchpadu po člancima hr / en Wikipedije): svih 174 s Q-brojem i
> koordinatama, stanovnici hr 79 / gb 87 (parkovi bez), visina hr 76 / gb 36; provjera: nijedno odstupanje > 10 km od nacrta.
> Duljine veza iznova iz novih koordinata (`…330100`): prosjek hr 31 km (max 83), gb 57 km (max 130).
> **Raspon rute za ~8 kolodvora (preporuka za admin):** hr ~200 / 300 / 120 km, gb ~400 / 550 / 250 km (upisano pri stvaranju 350/550/150 i
> 550/850/300 bilo je procjena prije stvarne mreže).
>
> **Sljedeće (podsprintovi):**
> - **57-03 admin:** „Nova igra“ (danas `admin_spiel_speichern` samo mijenja) – id, naziv, zemlja (land), jezik, zona, dan 1, raspon rute, glavna
>   ciljna skupina, neaktivna; uz to **koje ciljne skupine igraju koju kartu** (danas `tag_erstellen` dodaje pitanja svih aktivnih skupina u svaku igru).
> - **57-04 prvo punjenje (Claude):** kad Kresimir u adminu napravi igre hr / gb → `supabase:netz -- --spiel hr|gb` (+ redak u `content/spiele.yaml`
>   samo za alat), podaci kolodvora s Wikidate (Q-broj, stanovnici, koordinate).
> - **57-05 kod za više karata:** rute igre `/hr/`, `/gb/` (statični export), Worker po igri (Reisen, kolodvori, sitemap), Edge `spieldaten` za
>   hr / gb (+ sync, deploy), zona po igri (Edge `heute()`), fiksni `de` u komponentama (BahnhofLink, Proslava, Navi, Spiel, Statistik, regionen,
>   „Nach Bundesland“), regije `region.HR_*` / `region.GB_*` u tekstovima, admin `RutenKarte` (karte hr / gb), manja mjesta (putokaz) za HR / GB.
> - **57-06 Kresimir u adminu:** pravila igre, rute (Generator), Plan pitanja, aktivacija.
>
> **57-05 izvedeno (9. 12. 2026, čeka build/deploy):** stranice igre `web/app/hr/`, `web/app/gb/`; `ligaAusUrl` prepoznaje igru po prvom dijelu
> putanje; Navi „Reisen“ na putanji igre (`/hr/reisen/`); Statistik regije `HR|SR` / `GB|SC`; build `land` po igri (manja mjesta za putokaz iz
> iste zemlje); `spiel_daten_lesen` vraća `land` (`…340100`); tekstovi `region.HR_*`, `region.GB_*`, `land.HR`, `land.GB` (`…340000`); admin
> `RutenKarte` s kartama hr / gb. Worker: Reisen po glavnoj igri (`/<igra>/reisen/`, `archiv/`, `<datum>/` prema `spiele.pfad`), osnovna karta
> `/de/reisen/karte-<igra>.svg`; **kolodvori i Erfolgi ostaju zajednički na `/de/bahnhof/`, `/de/erfolge/`** (stranica kolodvora već zbraja sve
> igre). Worker podatke i karte uzima samo od aktivnih igara – hr / gb se pojave nakon aktivacije + build.
> **57-07 izvedeno (9. 12. 2026):** tekstovi kolodvora (`netz_texte`) hr 83 + gb 91 × de/hr/en u bazi (`…350000`, qa = 'ki', pozdrav prazan –
> upisuje se kasnije u adminu). Pravilo (Kresimir): izvornik s Wikipedije zemlje (hr.wikipedia / en.wikipedia), prijevod na ostala dva jezika;
> najviše 150 znakova po jeziku (njemački tekstovi igre 81–167, kartica grada u vožnji nema ograničenje visine). Pilot 10 hr (Claude), ostalo
> agenti (Sonnet, 9 paketa) + Claudeova kontrola uz izvor iz članka (18 ispravaka). Radne datoteke: `content/routen/texte_neu/`.
> **57-08 izvedeno (9. 12. 2026, čeka build/deploy):** stranice kolodvora po jeziku `/de/bahnhof/`, `/hr/kolodvor/`, `/en/station/`
> (`worker/src/sprachpfad.ts`). Stranica je na jeziku adrese; posjetitelj s kolačićem de/hr/en na adresi drugog jezika ide (302) na adresu
> svog jezika; jezici bez vlastite adrese (es …) ostaju na `/de/bahnhof/` po kolačiću; tražilica (bez kolačića) vidi jezik adrese. Poveznice
> unutar stranica, izbor jezika (vodi na istu stranicu drugog jezika), sitemap (sve tri adrese), hreflang (de-DE/AT/CH + x-default, hr-HR,
> en-GB/US/AU/CA). Igra: poveznica kolodvora po jeziku sučelja igrača (BahnhofLink, Fahrgast). Wikipedia preko Wikidate na jeziku stranice
> (`Special:GoToLinkedPage`, Q-broj iz `netz_orte.wikidata` kroz build); schema.org `addressCountry` = zemlja karte. Reisen i Erfolgi ostaju na `/de/`.
> **Admin 9. 12. 2026 (uz 57-06):** Izdanja – pregled brži (18 s → 3 s, `…370000`); pitanja hr/gb odobrena i izdanja gotova (Vožnja en-GB,
> Duel hr-HR i en-GB, `…380000`); **Dan 1 bira admin** (Mreža › igra; prenumerira rute i dane, zabranjeno kad igra već ima vožnji) i **Plan
> pitanja i za prošle dane** (`…390000`, Netz.tsx, PlanPitanja.tsx).
> **57-09 izvedeno (9. 12. 2026, čeka build/deploy):** dan igre po vremenskoj zoni karte – jedno polje, Admin › Mreža › „Vremenska zona“
> (`spiele.zeitzone`). Edge `fahrt`: zone iz baze (`zonenLaden`, 60 s), `heute(spiel)` / `gestern(spiel)`, zatvaranje dana, arhiva, Tagesstand,
> preračun, noćni zaključak „jučer“ po igri, ruta jednog dana. Baza (`…400000`): funkcije s `p_spiel` (Reisen, kolodvori, lige, statistika,
> dani i plan) koriste `game_today(p_spiel)`, `reisen_offen(datum, spiel)`; završetak vožnje (`complete_hin`) i kandidati / preračun po igri dana.
> Worker: Reisen „danas / jučer / privremeno“ i skripta stranice po zoni igre (`ligaZone`, `zeitzone` iz builda). Igra je zonu aktivne igre
> imala već od Sprinta 37. Po glavnoj igri ostaju: noćni poslovi, Fahrscheine (zona igrača), Erfolgi, napredak, admin pregledi, sat e-pošte.
> **57-10 izvedeno (9. 12. 2026):** karte prorijeđene (Kresimir: „manje kolodvora, ali razmaknuti barem 30–50 km“) – najmanje 40 km,
> ikonska mjesta uvijek ostaju (hr: Zagreb, Split, Rijeka, Osijek, Zadar, Pula, Dubrovnik, Šibenik, Varaždin, Plitvice, Hvar, Korčula, Krk,
> Vukovar; gb: London, Edinburgh, Glasgow, Manchester, Liverpool, Birmingham, York, Oxford, Cambridge, Bath, Inverness, Belfast, Cardiff,
> Stonehenge, Loch Ness, Skye, Lake District, Canterbury, Giant's Causeway, Snowdonia), ostali po veličini. hr 83 → 26 (38 veza), gb 91 → 62
> (111 veza). Izbačeni u bazi `aktiv = false`; nove zabranjene veze preko mora (Krk, Imotski); rute hr/gb obrisane (`…420000`) → nove u adminu.
> **57-10b (9. 12.):** hr iznova na najmanje 25 km (Kresimir: „više mjesta, Vinkovci i Ilok“) – 48 kolodvora, 86 veza; Vinkovci i Ilok obvezni
> (Vinkovci–Vukovar 17 km); trajekt Makarska–Hvar (Drvenik – Sućuraj), zabrana Labin–Krk; rute hr obrisane (`…430000`).
> **9. 12. kasno:** prava service_role na 31 tablicu (`…440000`, uzrok „Offline“); **aktivacija hr i gb** + hr-HR s njemačke karte (`…450000`,
> admin funkcijom); Hrvatska radi u igri. Admin: prekidač „Aktivna (u igri)“ velik (Netz.tsx, admin.css).
> **57-11 izvedeno (čeka deploy fahrt + admin):** Rute › „Nove rute po trenutnim pravilima“ – Edge `trassen_ersetzen { spiel, ab }`: rute od dana
> `ab` iznova (dani s vožnjama ostaju, složeni dani `tag_erstellen` ersetzen – ista pitanja); generator bez rute → `regeln_zu_streng` (i u `trassen`).
> Simulacija hr: 350–800 km / zračno 350 zapne nakon 24 dana; / 300 → prosjek 465 km (preporuka).
> **Za razgovor:** prolazni kolodvori (veliki se računaju, mali samo prolazni) – vidi NASTAVAK_2026-12-10.
> **Još otvoreno:** trajekti nemaju oznaku u bazi ni na karti. Worker „/“ šalje preglednike na hrvatskom na `/hr/` čim je hr aktivna.

> **Stanje:** dokument 2. 12. 2026, nije započet. Redoslijed (odluka Kresimira 2. 12. 2026): **56 sučelje → 57 karte → 58 kraj vožnje**.
> Povod: Kresimir 2. 12. – „nešto što nam svakako treba su karte za Hrvatsku i UK“; uz Lernen na hr/en (Sprint 52) i
> prostornu pripadnost pitanja (Sprint 54) to je put do prve igre izvan Njemačke.
> Okvir nove glavne igre bez izmjene koda: Sprint 44-07 (`content/spiele.yaml`, komentar uz `spielPfade`).

## 1. Dogovoreno (Kresimir, 2. 12. 2026)

- **Hrvatska prva, zatim UK** (engleski se radi najprije na UK).
- **5 regija u Hrvatskoj** (za Regio karte i lige): Sjeverna Hrvatska · Slavonija · Središnja Hrvatska i Zagreb · Istra i Kvarner · Dalmacija.
- **Otoci kao pruge:** trajektne linije (npr. Split – Supetar/Brač, Split – Hvar, Zadar – Preko, Rijeka – Cres/Lošinj, Dubrovnik – …)
  ulaze u mrežu kao obične veze; na karti isprekidano, u igri vrijede kao pruga.
- Postupak kao za Njemačku, bez agenata – Claude radi sam, Kresimir gleda nacrt.

## 2. Što nastaje (po igri, putanje iz 44-07)

| Datoteka | Sadržaj | Alat |
| --- | --- | --- |
| `content/routen/orte_hr.yaml` | ~81 kolodvor (gradovi, mjesta, turističke/ikonske točke), polja kao `orte.yaml` (`id, name, lat, lon, land` = regija, `typ`, `einwohner_tsd`, `wikipedia`) + `verbotene_verbindungen` (preko mora bez trajekta, preko BiH) | GeoNames + ručni izbor |
| `content/routen/netz_hr.yaml` | mreža (Gabrielov graf, najdulja veza prilagođena zemlji) + **trajektne veze** | `tools/netz.py hr` – dopuna: popis `faehren` u `orte_hr.yaml` ulazi u mrežu bez obzira na graf |
| `web/data/karte_hr.json` | obris Hrvatske, regije, susjedi sivo (SI, HU, RS, BA, ME, IT preko mora), more | Natural Earth (javna domena), kao `karte_de.json` – nova mala skripta `tools/karte_land.py` (iz izvornika, ne iz karte DE) |
| `web/data/karte_hr-regio-<regija>.json` + `netz_hr-regio-*.yaml` | 5 Regio karata, ~50 kolodvora po regiji (`orte_regio.yaml` s `regio`) | `tools/karte_regio.py`, `tools/netz.py` |
| `content/spiele.yaml` | `hr` (`pfad: /hr/`, `sprache: hr-HR`, `zeitzone: Europe/Zagreb`, `dreieck: {…}`) + 5 Regio igara `hr-regio-*` | ručno |
| `routen/texte_hr.yaml` | tekstovi ruta/kolodvora na hrvatskom | ručno |

Isto za UK: `orte_gb.yaml`, `karte_gb.json`, regije (prijedlog niže), `pfad: /en/`, `sprache: en-GB`, `zeitzone: Europe/London`.

## 3. Koraci (mali podsprintovi; nakon svakog Kresimir gleda)

| Korak | Što |
| --- | --- |
| **57-01** | Hrvatska: popis ~81 kolodvora po 5 regija + trajektne linije (tablica za pregled prije karte) |
| **57-02** | Karta `karte_hr.json` (obris, regije, susjedi, more, otoci) + mreža `netz_hr.yaml` s trajektima; prikaz u igri lokalno (`npm run data`) |
| **57-03** | Igra `hr` u `spiele.yaml`: trokut dana prilagođen veličini zemlje, provjera plana (`npm run plan -- --spiel hr`), Lernen linije na hr karti (kasnije) |
| **57-04** | 5 Regio karata i mreža za Hrvatsku |
| **57-05 … 08** | UK isto: kolodvori, karta, mreža (trajekti za otoke po potrebi), igra `gb`, Regio karte |

Pitanja za te igre nisu dio ovog sprinta: koja pitanja vrijede gdje daje Sprint 54 (klasifikacija), prijevod po pravilu Master 0.

## 4. Otvoreno (odluka Kresimira pri nacrtu)

1. **Trokut dana za Hrvatsku:** Njemačka ima trase 700–1000 km; Hrvatska je dugačka ~500 km zračno. Prijedlog: `dreieck: { min_km: 350, max_km: 550, min_luft: 180 }`
   i manji `ziel_km` – odluka nakon prvog plana.
2. **Oznake kolodvora:** postojeći kolodvori imaju id po imenu (`muenchen`); ranije predložene šifre `HR-ZAG` / `GB-LON` – prijedlog:
   id ostaje po imenu (isti format, alati rade bez izmjene), šifra zemlje dolazi iz igre.
3. **Regije UK:** prijedlog 5 – Scotland · North England · Midlands & Wales · South West · London & South East (Sjeverna Irska uz Škotsku ili kasnije).
4. **BiH koridor (Neum):** veza Dalmacija – Dubrovnik ide obalom kroz Neum (zračna udaljenost) – prihvatljivo kao pruga?
