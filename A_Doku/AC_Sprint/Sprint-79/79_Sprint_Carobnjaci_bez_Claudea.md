# Sprint 79 – Čarobnjaci bez Claudea

Složeno 10. 12. 2026 na Kresimirov zahtjev („napravimo čarobnjaka i idemo na sprint 79. riješimo sada i ostale, ja radim sam. to je cilj svih
ovih čarobnjaka“). Povod: Nova karta AT stala na koraku 3 „Kolodvore i veze prvi put učitava Claude u chatu“.

## Odluke Kresimira (10. 12. 2026)

1. **Svaki korak čarobnjaka admin radi sam** – nigdje „to radi Claude u chatu“.
2. **Bez Anthropic API-ja u adminu.** Sve što traži AI = **prompt koji admin kopira** u bilo koji LLM, rezultat zalijepi natrag u čarobnjak;
   čarobnjak provjeri oblik i upiše (isti uzorak kao Übersetzung, KI-provjera, Editor KI).
3. **Kolodvori: zadano ~50, najmanji razmak 30 km** (mijenja se u čarobnjaku).

## Gdje čarobnjaci još trebaju Claudea (stanje 10. 12.)

| Čarobnjak / korak | Danas | Sprint 79 |
|---|---|---|
| Nova karta › 3 Kolodvori i veze | Claude (Wikidata, `netz.py`) | **79-01** kandidati GeoNames + Wikidata, izbor po pravilima, veze algoritmom, upis |
| Nova karta › 5 Tekstovi kolodvora | Claude piše s Wikipedije zemlje | **79-02** prompt (Wikipedija na jeziku karte → tekst) → zalijepi → provjera → upis |
| Nova karta › 6 Slike | `tools/bahnhof_medien.py` | **79-03** Wikidata P18 + Commons (autor, licenca) → Storage, odobrenje u Mreži |
| Nova karta › 4 Nazivi po jeziku | Wikidata (64-03b) / prijevod | **79-04** provjera: gumb „nazivi iz Wikidate“ u koraku, ostalo prompt |
| Novi izvor pitanja › prijevod | Claude (Haiku batch po metodi) | **79-05** prompt po paketu (Übersetzung) iz čarobnjaka; Batch izvoz/uvoz ostaje za velike količine |
| Novo izdanje › nova pitanja | Claude uvozi | **79-06** prompt „nova pitanja za izvor X“ → zalijepi → provjera → Editor (status nacrt) |
| Novi jezik sučelja › prijevod | Übersetzung / Claude | **79-05** isto kao izvori |
| Zavičaj nove zemlje (igrači) | `tools/orte_plz.py` | **79-07** Edge GeoNames (poštanski brojevi) → `heimat_*` iz admina |
| Tekstovi čarobnjaka | „Claude u chatu“ | **79-08** svi tekstovi bez Claudea, pomoć |

## 79-01 Kolodvori i veze (Nova karta, korak 3)

- **Kandidati:** Edge `fahrt` akcija `orte_kandidaten { land }` – GeoNames `cities5000` (sva mjesta ≥ 5.000 st.; GeoNames ne dopušta poziv iz
  preglednika, zato Edge). Dijelovi grada (PPLX) i povijesna mjesta izostavljeni. Wikidata sama nije dovoljna (metropolitanska područja kao
  „gradovi“, SAD istekne nakon 60 s) – služi samo za dopunu izabranih: Q-broj, izvorni naziv (jezik karte), članak Wikipedije (upit po GeoNames ID-u, P1566).
- **Izbor (prijedlog):** po stanovnicima, najmanji razmak X km, svaka pokrajina obrisa barem najveće mjesto; ciljni broj N. Pokrajina = točka u
  regiji obrisa karte (`land` = dio iza „AT-“). Popis s kvačicama + karta (obris, točke, veze) – dodaj / izbaci.
- **Veze:** Gabrielov graf + najdulja veza (kao `tools/netz.py`), nepovezani dijelovi spojeni najkraćom vezom; km = zračna udaljenost.
- **Upis:** `admin_netz_uvoz(p_karta, p_orte, p_kanten)` – samo dok karta nema ruta; postojeća mreža se zamjenjuje (uz potvrdu). Dalje Mreža.
- typ po stanovnicima: ≥ 1 mil. metropole, ≥ 100.000 grossstadt, inače stadt; šifra = naziv bez dijakritika (`st_poelten`).

**79-01 izvedeno (10. 12. 2026, čeka deploy Edgea i admina):**
- Edge `fahrt/orte.ts` + akcija `orte_kandidaten` (GeoNames cities5000 raspakira se u Edgeu; AT 164 kandidata u 0,7 s, SAD 7.114).
- Baza: `admin_netz_uvoz` (`Done/20261210420000_sprint79_01_netz_uvoz.sql`), tekstovi `km_*` de/en/hr (`…420100`, `…420200`).
- Admin: `lib/mreza.ts` (pokrajine iz obrisa, zadani razmak po površini, prijedlog, Gabrielov graf + spajanje dijelova, šifre, Wikidata),
  `components/KartaMreza.tsx` u koraku 3 čarobnjaka Nova karta (karta s točkama – dodir bira / miče, popis s kvačicama).
- Wikidata: GeoNames ID (P1566) često stoji na gradskom kotaru ili katastarskoj općini istog imena („Innere Stadt“ za Graz, Villach s 1 jezikom)
  → stavka s najviše jezika; kad se naziv ne slaže ili ima < 10 jezika, traži se mjesto istog imena u zemlji (bez ukinutih, P576).
  Probni prolaz AT (razmak 22 km): 50 kolodvora, sve pokrajine, 87 veza, 49 s Q, 47 s člankom; HR (30 km): 28, svi s Q i člankom.
- Razmak 30 km u AT daje samo 29 kolodvora (planine, mjesta ≥ 5.000) – čarobnjak to javlja („smanji razmak“).
- Deploy: Edge (`npm run supabase:sync` u web, pa `npx supabase functions deploy fahrt …`) i admin (`npm run build`, `npx wrangler@4 deploy`).
- Nakon deploya (Kresimir, AT): „Failed to fetch“ – CSP admina (`admin-app/public/_headers`, connect-src) nije dopuštao `query.wikidata.org` → dodano.
  Bez Wikidate spremanje više ne pada: mreža se upiše bez Q (upozorenje `km_wd_fehler`, `…420300`). Admin ponovno buildan.

## 79-02 … 08 izvedeno (10. 12. 2026, čeka deploy Edgea i admina)

Zajednički korak **`PromptKorak.tsx`**: paket iz baze → prompt (kopiraj) → zalijepi odgovor → provjera po šiframa („?“ = nesigurno) → spremi.

| Podsprint | Što | Baza / Edge | Admin |
|---|---|---|---|
| 79-02 tekstovi kolodvora | Nova karta › 5: izvorni tekstovi na jeziku karte (KI piše 1–2 rečenice uz članak Wikipedije, primjeri Aachen/Augsburg), zatim prijevod na jezike igara karte | `admin_netz_offen_karta` (`Done/…421000`) | `KartaSadrzaj.tsx` › KartaTekstovi; `lib/uebersetzung.ts`: `netzNeuPromptBauen`, izvor kolodvora = svi jezici u paketu (i at, sr) |
| 79-03 slike | Nova karta › 6: Wikidata P18 + Commons (960 px, samo s autorom i licencom) → Storage `bahnhof`, čeka odobrenje (mreža slika s kvačicom, „Odobri sve“); stanovnici s datumom i visina usput | `admin_netz_bild_setzen` (`…421000`) | KartaSlike, `lib/medien.ts`; CSP: www.wikidata.org, commons, upload, thumb.wikimedia.org |
| 79-04 nazivi | Nova karta › 4: „Nazivi iz Wikidate (jezik)“ za svaki jezik igara karte; upisuje samo naziv koji se razlikuje (Wien → Beč); sr = latinica (sr-el ili preslovljeno) | postojeći `admin_netz_namen_speichern` | KartaNazivi |
| 79-05 izvor pitanja | Novi izvor › 5: polazište (tekst polaznog jezika → jezik izvora) i prompt po paketu: **razlike** (T/R/A/N/X, isti ili bliski jezik) ili **prijevod svega** (udaljeni jezik); obrađeno = qa 'ki' (pregledano); N: pv po razini 1–5 = percentil (kao dodaj.py) | `admin_izvor_polaziste`, `admin_izvor_paket`, `admin_izvor_prilagodba_speichern` (`…422000`; probno na en-US u poništenoj transakciji) | `IzvorPrilagodba.tsx`, `lib/izvor.ts` |
| 79-05 sučelje | Novi jezik sučelja › 3: sučelje igre i Erfolgi promptom (isti prompt i provjera kao Batch) | postojeći `admin_ui_offen` / `admin_ui_uebersetzung_speichern` | JezikSucelja |
| 79-06 nova pitanja | Novo izdanje › 2: N novih pitanja jedne podskupine (primjeri = postojeća pitanja podskupine), odgovori s razinom A–F (pv kao Editor KI), neodobreno | `admin_izdanje_pitanja_uvoz` (`…423000`) | `IzdanjePitanja.tsx` |
| 79-07 zavičaj | Nova karta › 9: „Učitaj mjesta iz GeoNamesa“ (isto kao `tools/orte_plz.py`); probno HR 6.699 mjesta / 21 županija, GB 23.747, AT 14.036 (bez upisa) | Edge `heimat.ts`, akcija `heimat_laden` | KartaZavicaj |
| 79-08 tekstovi | svi tekstovi čarobnjaka bez „Claude u chatu“ (`…421100`, `…423100`, `…423200`); metoda prijevoda dopunjena (put kroz admin) | | |

Napomena: **HR i GB nemaju zavičaj u bazi** (samo DE, AT, CH) – Nova karta › HR / GB › korak 9 › „Učitaj mjesta iz GeoNamesa“.
Duel novog jezika: Übersetzung › Pojedinačno (vrsta „Duel“) – već postoji.
Postojeći izvori (sr-RS, bs-BA, de-AT …) imaju qa '00' i nakon Claudeove prilagodbe – u koraku 5 bi se ponovno nudili; njih samo odobriti.

**Deploy:** Edge (`npm run supabase:sync` u web, `npx supabase functions deploy fahrt …`) + admin (`npx wrangler@4 deploy`; build napravljen).

## Ispravci 11. 12. 2026 (Kresimir: igra IG005 na karti AT)
- **Vremenska zona:** karta AT spremljena kao „Europe/Wienna“ → Pokretanje: „time zone not recognized“. Ispravljeno u Europe/Vienna; `admin_karta_speichern`
  odbija nepoznatu zonu (`karta:zona_ungueltig`, pg_timezone_names) (`Done/20261211100000_sprint79_karta_zona.sql`). Admin: zona se bira s popisa
  (`ZonaIzbor.tsx`, IANA zone Europa/Amerike/Azija/Australija/Pacifik s pomakom od UTC) u Nova karta i Igre i karte – bez upisa teksta.
- **Jezik izvora de-AT / de-CH:** izvori su imali jezik `de` (zielgruppen + tekstovi), a igra na karti AT/CH ima jezik `at`/`ch` (pravilo baze
  `duell_quelle_jezik`, paketi traže tekst na jeziku igre) → Pokretanje nije nudilo izvor. Ispravljeno: `zielgruppen.sprache` at / ch, tekstovi Vožnje
  kopirani de → at / ch (165 pitanja, ~12.400 odgovora po izvoru; redci `de` ostaju), brojač duela u spremnosti igre po izvoru
  (`Done/20261211100100_sprint79_varijante_at_ch_jezik.sql`). IG005: izvor de-AT · ed_02 ponuđen, duel 12.059.
- de-AT ed_02 još **nije odobren** (0 / 165) ni „gotov“ → Novi izvor pitanja › de-AT › 7 Odobrenje i 8 Izdanje gotovo, zatim Pokretanje IG005.
- **Izbor i zaglavlje (Kresimir 11. 12.: „veliki popisi → padajući izbornici; izabrano gore u zaglavlje za korake koji dolaze“):** kartice s izborom
  zamijenjene padajućim izbornikom + kratki podaci ispod: Spiel starten (igra), Novi izvor (izvor), Testni podaci (igra), Novi zakup (igra, vozilo).
  Zaglavlje „Izabrano“ skuplja izbor iz prethodnih koraka: Spiel starten (igra · karta · jezik · izvori · razdoblje · +rute · +paketi),
  Novi izvor (izvor · jezik · polazni izvor · izdanje · −geografija). Izvori u Spiel starten › 3 ostaju kvačice (više njih).
- **Novi izvor › 5 (Kresimir: „prijevod radim izvana u drugoj sesiji – kvačica: prijevod je ispravan, idemo dalje“):** kvačica
  `admin_izvor_prijevod_potvrdi` (tekstovi jezika izvora qa '00' → 'mensch' = pregledano; skidanje vraća) (`Done/20261211100300_…`);
  prompt u adminu ostaje pod „Ili prevedi … ovdje (prompt)“. Tekstovi `…100400`.
- **Jezici Lernena iz baze (nalaz druge sesije 11. 12.: sr i bs Lernen u bazi, ali igra ih ne nudi – popis u kodu `LERN_SPRACHEN`):**
  `jezici.lernen` (de, hr, en uključeni; sr, bs uključuje Kresimir), `lern_sprachen()` za igru (anon), `admin_jezik_speichern` sprema `lernen`
  (`Done/20261211110000_sprint79_lernen_jezici.sql`). Admin: Igre i karte › Jezici – stupac „Lernen“ s kvačicom (odmah, bez builda).
  Igra (`lib/lernen.ts`, `lib/lernenDaten.ts`, `components/Lernen.tsx`, `lernen/Uebersicht.tsx`): popis iz baze (zadnji pamti uređaj),
  materinji jezik = jezik sučelja ako ga Lernen ima (sr-RS → sr), inače srodni (bs/sr → hr); naziv jezika bez ključa iz `sprachName`;
  linija **Brojevi** samo za jezike s brojevima riječima (de, hr, en – `lib/zahlen.ts`), za sr/bs skrivena dok se ne doda zapis brojeva.
  **Jedan build igre** (web `npm run build` + Worker `npm run deploy`), nakon toga novi jezici Lernena samo kvačicom.
- **Pravila igre (Kresimir 11. 12.: „nepregledno; padajući izbornik po igrama; nova pravila kopiranjem; udio najrjeđeg po trasi a ne po dionici?“):**
  Rad › Pravila: jedna igra iz padajućeg izbornika (sve igre, i one bez pravila – zadano igra iz zaglavlja) umjesto svih jedna ispod druge;
  „Preuzmi pravila od …“ → `admin_regeln_kopieren(p_von, p_nach)` (novi redak ili zamjena uz potvrdu; `Done/20261211120000_…`). IG005 nije imala
  redak u `spiel_regeln`, a `admin_regeln_speichern` samo mijenja postojeći – zato ni Spiel starten › 4 nije mogao kopirati (sada isti RPC).
  Opisi: „Referentna duljina trase“, udjeli „u cijeloj trasi“, radar „od 110 % trase“ (`…120100`).
  **Bodovanje nije mijenjano:** km = stvarna duljina trase × (1,5 % + 11 % × rijetkost) (`web/lib/fahrt.ts` kmFuer; odluka Sprint 09, 20. 11.);
  „po dionici“ nema u dokumentaciji – čeka odluku Kresimira.
- **Jedan skup pravila (Kresimir 11. 12.: „sva pravila osim udaljenosti za generiranje trasa ista su za sve igre – jedan skup za sve, po karti samo
  udaljenosti“):** nova tablica `regeln` (jedan redak), `spiel_regeln` je sada **pogled** (svaka igra × zajednička pravila) – igra, Edge, Worker
  i baza čitaju kao i dosad, bez deploya; `admin_regeln` vraća `regeln`, `admin_regeln_speichern` sprema zajednički skup, `admin_regeln_kopieren`
  ukinut (`Done/20261211130000_sprint79_regeln_zajednicka.sql`, tekstovi `…130100`). Udaljenosti za generator ruta ostaju po karti (`karte.trasse`).
  Admin: Rad › Pravila – jedan skup bez izbora igre; Spiel starten › 4 samo obavijest. Nova igra pravila ima automatski (IG005 ✅).
