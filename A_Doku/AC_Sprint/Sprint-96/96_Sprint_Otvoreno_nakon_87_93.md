# Sprint 96 - otvoreno nakon Sprintova 87, 93, 94 i 95

Složeno 17. 12. 2026 (Kresimir: „Sprint 87 u Done, a u sljedeći sprint dodaj što je još otvoreno“). Sprintovi 87, 93, 94 i 95 su u `Done/`.
Stanje: **POPIS** - ažuriran 17. 12. (Kresimir); svaka točka uz dogovor i „da“.

Nije u ovom sprintu (radi se posebno): pokretanje liga kroz čarobnjake KO / IR / nac (Kresimir) i dorada sadržaja - dugi rep IR lista
(JIE, ISTOK / Kavkaz, SIMPLON još bez dopune po `wie-weit-ir-dopuna-uputa.md`).

## Otvoreno

| # | Što | Napomena |
|---|---|---|
| 96-01 | **Stupac `lern_stationen.orte`** nekorišten nakon 94-07 - brisanje stupca i izvoza (Worker / Edge / `lern_struktur`) | Kresimir 17. 12.: može |
| 96-02 | **Obje Amerike i Australija** - kontinentalne karte (Sjeverna Amerika US + CA, Južna Amerika, Australija), IR regije (US, CA, BR, AU), pitanja i igre | Kresimir 17. 12.: trebamo napraviti; plan i redoslijed prije početka |

### 96-02 Kontinentalne karte Amerika i Oceanije - dogovor 17. 12. (Kresimir)

| # | Odluka |
|---|---|
| A1 | Tri nove kontinentalne karte (s Europom četiri) |
| A2 | `KO-NA` Sjeverna Amerika (CA, US, MX); `KO-SA` Srednja i Južna Amerika; `KO-OC` Australija i Novi Zeland |
| A3 | KO-SA samo kopno: BZ, GT, SV, HN, NI, CR, PA, CO, VE, GY, SR, EC, PE, BO, BR, PY, UY, AR, CL - bez Kariba (CU, DO, HT, JM, PR, BS, TT) i bez Francuske Gvajane |
| A4 | KO-OC = AU + NZ |
| A5 | Karte zemalja koje fale slaže Kresimir u adminu (Nova karta): MX za KO-NA; za KO-SA najprije veće zemlje (BR, AR, CL, CO, PE, VE), ostale kasnije s „Dodaj zemlju“ |
| A6 | Obris Kanade bez arktičkih otoka |
| A7 | Zone: KO-NA America/Chicago, KO-SA America/Sao_Paulo, KO-OC Australia/Sydney (bira se u čarobnjaku Nova karta, korak 1) |

**96-02a izvedeno 17. 12. (baza):** `Done/20261217240000_sprint96_02_kontinenti_na_sa_oc.sql` - KO-NA, KO-SA, KO-OC u `ir_regije` (vrsta kontinent;
jezici NA en, us, cae, caf, es, mxs; SA es, ars, cls, cos, pes, ves, pt, brp, en; OC en, au). Sve države kontinenata imaju obris u `obrisi_zemalja`.
Obris Kanade bez 159 otočnih prstenova (Arktičko otočje, Baffin, King William; vrh 84,9° → 72,5° N, 306 → 188 kB), alat i original:
`B_App/_tmp/ko_amerike/` (`ca_otoci.mjs`, `CA_obris_original.json`). Vrijedi i za nove IR karte Kanade; postojeća karta CA zadržava svoj obris.
Obris Novog Zelanda bez subantarktičkih otoka (Auckland, Campbell, Antipodes, Snares; jug 52,6° → 47,3° S, Stewart Island ostaje; Kresimir „da, odreži“):
`Done/20261217241000_sprint96_02_obris_nz_bez_subantarktika.sql`, alat `nz_otoci.mjs`, original `NZ_obris_original.json`.

Stanje karata zemalja (kolodvori su s njih): US 225, CA 36, AU 41 kolodvor; **fale MX, NZ i sve zemlje KO-SA**.

Dalje (Kresimir, admin): karte zemalja koje fale → Čarobnjaci › Nova karta › „Nova kontinentalna karta“ (KO-NA / KO-SA / KO-OC, zona po A7) →
korak 2 „Složi obris iz regije“ → korak 3 kolodvori s karata zemalja.

## Lernen - dorada karte i učenja (Kresimir 17. 12. 2026)

Kresimir: karta uz pitanja zauzima previše mjesta (mobitel) i nije potrebna; za pregled karte pan i zoom; vlak stoji stanicu dalje iako prva nije usvojena;
objasniti sve u uvodu i prevesti na sve jezike sučelja; stupanj stanice (lekcija se ponavlja 5 puta) pokazati u bojama semafora.

| # | Što |
|---|---|
| 96-03 | **Traka tijekom pitanja** umjesto karte: 10 točkica u redu, 20 u dva reda spojena kao položeno U; točno = puna, krivo = šuplja točkica; prijeđeni dio deblji, boja linije; na kraju cijela traka puna |
| 96-04 | **Vlak na stanici koja se uči** (prva neusvojena) – na karti, u popisu stanica i na dolasku; brojač uspješnih vožnji samo za statistiku |
| 96-05 | **Pan i zoom** na karti (izbornik – cijela mreža, otvorena linija): povlačenje / dva prsta, miš / kotačić, gumbi + / − / 🚆 moja stanica; početni kadar oko stanice na redu. Na dolasku i tijekom pitanja bez karte |
| 96-06 | **Uvod u Lernen proširen**: karta (zone, „?“, pan i zoom), odgovaranje (klik, 1 2 3 4 / A B C D, Enter, na dva jezika), traka (puno / šuplje), stupnjevi stanice 1/5 → 5/5 |
| 96-07 | **Prijevod novih tekstova** na sve jezike sučelja – Haiku Batch po metodi, uz procjenu i posebno „da“ |
| 96-08 | **Stupanj stanice N/5** u pregledu uz ime stanice: najniži stupanj riječi stanice; siva 0, crvena 1 → žuta 4, zelena 5 (= usvojena) |

**Izvedeno 17. 12. 2026 (96-03 … 96-08), igra deployana.** Kod: `LernTraka.tsx` (nova), `LernFahrt.tsx`, `LernKartaFeld.tsx` (pan i zoom), `LernKartaSvg.tsx`
(`ausfuellen`), `Uebersicht.tsx`, `LernAnkunft.tsx`, `LernenUvod.tsx` (5 koraka), `Lernen.tsx`, `globals.css`. Tekstovi de / en / hr
`Done/20261217130000_sprint96_lernen_texte.sql`; prijevod 36 osnovnih jezika (Haiku izravno ≈ 0,024 $, uk-UA Claude) `Done/20261217093353_sprint96_07_lernen_prijevod.sql`
– alat `B_App/_tmp/ui_lernen_1712/prevedi.py`; nakon upisa 0 rupa u sučelju.

## Karte i statistika (Kresimir 17. 12. 2026)

| # | Što | Stanje |
|---|---|---|
| 96-09 | **Pan i zoom na svim kartama** kad su gotove (Tagesbilanz, Statistika › Karta, Karte, Freundesliga): povlačenje / dva prsta (jednim prstom okomito ostaje listanje), kotačić, gumbi + / − / ⟲. Karta ostaje gdje ju je igrač ostavio; Replay na kraju dana staje na dodir i vraća se nakon 1 minute mirovanja | ✅ deployano (`Karte.tsx` `hand` / `auto` / `onHand`) |
| 96-10 | **Statistika › Karta – „po područjima“ na IR kartama po službenim regijama** (NUTS-1/2/3, nacionalne statističke regije), KO-EU ostaje po državama | ✅ deployano |
| 96-11 | Izbor igre u Statistici mijenja i aktivnu igru (zaglavlje, karta) – Statistika ostaje otvorena | ✅ deployano |

**96-10 izvedba:** tablice `statistik_regije` (QID, nazivi s Wikidate na jezicima sučelja) i `statistik_regije_orte` (IR karta + kolodvor → regija), `statistik_regija_naziv`,
`meine_statistik` (popis po regiji, `name`). Alat `B_App/_tmp/regije_ir/` (`dohvati.py`, `regije.py --sql`); SQL `Done/20261217170000…_shema.sql`, `…170100…_podaci.sql`.
Razina po državi: FR NUTS-1 (13; departmani na Wikidati sa šiframa 2010 → današnje regije), IT / ES / BG / CH / RS / SE / FI / CZ / HU / SK / HR / RO / PT / AL / IE NUTS-2,
TR / GB NUTS-1, SI / MK NUTS-3, LV statističke regije, NO landsdeler, XK okruzi, BA entiteti + Brčko (po kolodvoru), MD regije razvoja, AZ ekonomske regije,
ME cijela (statističke regije nemaju stavku na Wikidati), ostale države prva razina; Simplon: dijaspora po državi. Ispravke po kolodvoru: Metković → HR, Hani i Elezit → XK.
Broj područja: APEN 23, BENELUX 26, BRIT 15, DACH 32, EXYU 39, FR 15, IBER 21, ISTOK 36, JIE 36, NORD 45, TR 17, V4 60 (UA 25 oblasti, PL 16 vojvodstava – bez službene više razine).
**96-12 (17. 12.) ✅ deployano:** admin › Karte › **Regije statistike** (`StatistikRegije.tsx`, `/inhalte/regije/`) – regija po kolodvoru, nova regija po
Wikidata QID-u, „Dopuni automatski“ (`statistik_regije_dopuni`: regija većine kolodvora iste jedinice; pokrenuto 17. 12. – 0 dopunjeno, 0 bez regije).
SQL `Done/20261217180000_sprint96_12_regije_admin.sql`. Prijevod `karte.pogled_reset` na 36 jezika (Haiku) – `Done/20261217112324_sprint96_09_karte_prijevod.sql`.
Napomena: nakon dodavanja kolodvora na IR kartu (objava mreže) pokrenuti „Dopuni automatski“.

## 96-13 Nacionalne lige MT, IS, LU na karti IR lige (Kresimir 17. 12. 2026)

Kresimir: „malta, island i luxemburg … ne možemo pronaći dovoljno trasa. pitanja i pakete imamo ali nemamo trase … predlažem da igraju na
pripadnim IR ligama ali svoja nacionalna pitanja“.

| Što | Izvedba |
|---|---|
| Karta vožnje zemlje | `karte.nac_karta` (MT → IR-APEN, IS → IR-NORD, LU → IR-BENELUX); bira se u čarobnjaku nacionalnih liga, korak Karta („Vožnja na karti“) – `admin_karta_nac_karta` premješta i postojeće igre |
| Igra | `igre.karta` = karta IR lige (rute, kolodvori, karta, raspored, statistika – sve kao IR igra), `igre.zemlja` = zemlja lige (kod `IG032-K-MT-L-en`, putanja `/mt/`, naziv, KO / IR po zemlji); provjera koda i jedinstvenost po `coalesce(zemlja, karta)` |
| Rute (96-13b) | Kresimir: „treba složiti odvojene rute za iste dane da ne bude da voze isto“ – **posebne rute** na mreži IR karte: plan ruta (`rute_plan.karta`) = zemlja (MT / IS / LU), rute `rute.karta` = IR karta; `plan_mapa(plan)`; funkcije plana i rasporeda biraju igre po `coalesce(zemlja, karta)`; „Obriši rute“ zemlje briše samo njezine rute, nijedna ruta iz tuđeg plana se ne briše; Edge `fahrt` (rute) mreža iz `plan_mapa`; admin `RutenDerKarte` (`plan`), `Raspored.tsx` – SQL `Done/20261217252000_sprint96_13b_rute_zemlje_na_ir_karti.sql` |
| Baza | `igre_liste` (`land`, `pfad` po zemlji), `igra_fuer_geraet`, `admin_igra_neu` (nova igra LU odmah na IR-BENELUX) |
| Kod | admin `Liga.tsx`; igra `liga.ts` (`zemljaIgre`), `LigaWahl.tsx`, `Willkommen.tsx`, `Tagesbilanz.tsx`; Worker `bahnhof.ts` |

SQL `Done/20261217250000_sprint96_13_nac_na_ir_karti.sql`, tekstovi `Done/20261217251000_sprint96_13_nac_karta_texte.sql` (de / en / hr) – izvedeno 17. 12.
Stanje: MT (`IG032`) i IS (`IG036`) premješteni (bez rasporeda, ništa nije trebalo brisati); LU igru složi čarobnjak. Čeka build / deploy igre, Workera i admina.
**96-13c (hitno, 17. 12.):** strani ključ `igre.zemlja → karte` uklonjen (`Done/20261217253000_sprint96_13c_igre_zemlja_bez_fk.sql`) – druga veza igre → karte
učinila je upit Edgea `igre … karte(zeitzone)` dvosmislenim (PGRST201), igra je javljala „Izvan mreže. Nešto nije uspjelo.“

**96-13d (17. 12., Kresimir): rute male zemlje kreću iz nje.** Prve rute LU bile su po cijelom Beneluxu (1 od 30 kroz Luksemburg). Generator
(`web/lib/trassen.ts`, opcija `domaci`) za plan zemlje na tuđoj karti (Edge `aktionRuten`: `plan_mapa(plan) ≠ plan`, kolodvori `netz_orte.land like '<ZEMLJA>-%'`)
najprije traži rutu s domaćim kolodvorom među prva tri (polazište u zemlji, bez razmaka Von, bez ponavljanja para), inače obična ruta – slaganje ne staje.
Bez novog polja u bazi i bez popisa zemalja u kodu. Dnevnik `rute_erzeugt` bilježi `domaci` (broj takvih ruta). Proba na mreži: LU 30/30, MT 26/30,
IS 0/30 – jedini izlaz s Islanda (trajekt Akureyri – Ålesund 1.222 km) je dulji od max_km 1.000; Kresimir: Island vozi bez svojih kolodvora, MT i IS
smiju imati i obične rute. Edge `fahrt` objavljen 17. 12.; zatim za LU „Obriši rute“ + „Složi rute“ u čarobnjaku (30 starih ruta, igra LU još ne postoji).

## Zatvoreno 17. 12. (Kresimir)

- Znakovi IR liga - riješeno.
- Objava mreže MK, TR, IR-EXYU - riješeno.
- Karte koje fale - riješeno za cijelu Europu.
- lb bez izvora zajedničkih pitanja (igrač dobiva en) - ostaje tako.
- Varijante duela (es-AR/CL/CO/MX/PE/VE, pt-BR, fr-BE) na osnovnom jeziku - ostaje tako za sada.
- `admin_code_info` (Sadržaj › Pitanja › Šifra) - već prepoznaje `GG.PP.<ISO><NN>`, bilješka iz 14. 12. bila je zastarjela.
