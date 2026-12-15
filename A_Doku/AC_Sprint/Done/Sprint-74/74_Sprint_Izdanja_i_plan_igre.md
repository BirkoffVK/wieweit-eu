# Sprint 74 – Izdanja i plan igre (de · hr · en)

Složeno 8. 12. 2026. prema razgovoru s Kresimirom. Status: **74-01 … 74-04 izvedeni 8. 12., 74-05 (čarobnjak Plan pitanja) 9. 12. – SQL izveden; čeka build/deploy admina (i fahrt + igre, ako još nije); ostalo plan.**

## Zašto

Sve potrebno postoji, ali je razbacano: skupina u Editoru, izdanja u „Postavkama paketa“, paketi i dani u Generatoru (pet odvojenih
koraka), a stanja prijevoda i odobrenja nema nigdje. Primjer: hr-HR ed_02 je preveden i u bazi (165 pitanja), a u adminu se to ne vidi.

Izdavanje i generiranje je **svakodnevni posao** i mora biti pregledno u adminu. Prijevod ostaje izvan admina (chat, kasnije možda agenti).

## Odluke Kresimira (8. 12.)

| Tema | Odluka |
|---|---|
| Gdje | Izdavanje, puštanje i generiranje u **adminu**; prijevod u chatu. |
| Pregled | Sve vidljivo **po jezicima (ciljnim skupinama) i po izdanjima**. |
| Plan | Izabrati izdanje (jedno **ili više**), **početni datum** i **broj dana**; admin pokazuje koliko dana izdanja daju. |
| Zamjena | Jedan gumb: obriše buduće dane od početnog datuma i složi nove. Prošli dani, danas i dani s vožnjama se ne diraju. |
| Ponavljanje | **Dopušteno**: ako je dana više nego pitanja, novi krug istih pitanja, **drugačije izmiješan**. |
| Ritam | Izdanje = 120–168 pitanja; ~1.600 pitanja ≈ 10 izdanja; kasnije kombinacije (npr. dva izdanja u jednom mjesecu). |
| Redoslijed | Najprije **tri jezika** (de, hr, en) jednostavno generirati i održavati, tek onda ostali jezici. |

### Trasa i pitanja su odvojeni (Kresimir, 8. 12.)
- **Trasa** = redoslijed 8 povezanih kolodvora, vezana uz **kartu** (igru); ima svoj generator (Plan igre › Rute) i ovaj sprint je ne mijenja.
- **Pitanja** = paketi po **ciljnoj skupini**.
- Dan = trasa karte za taj datum + paket pitanja skupine igrača. Sada postoji samo njemačka karta, pa svi igraju istu trasu; druge karte
  dolaze kasnije, kad pitanja budu pod kontrolom. Model zato već sada mora razdvajati trasu (po karti) i pitanja (po skupini).

## Otvoreno

1. **Engleski je odgođen** (Kresimir, 8. 12.): još nema engleskog sadržaja. Sprint radi za de-DE i hr-HR; en se dodaje kasnije istim putem.
2. Kako igra zna skupinu igrača: jezik igrača + područje (npr. hr + Hrvatska → hr-HR, hr + DACH → hr-DACH)? Za početak dovoljno: jezik → jedna
   skupina (de → de-DE, hr → hr-HR, en → en-XX).

## Postupak (cilj – ovako će izgledati svakodnevni rad)

1. **Prijevod** (chat) → SQL upis u bazu → izdanje u skupini ima status *u pripremi*.
2. **Admin › Izdanja**: vidi se što nedostaje (prijevod, odobrenje). Klik → Editor s tim pitanjima → izbor (npr. 5 od 7) i odobrenje.
3. Kad je sve prevedeno i odobreno: **„Izdanje gotovo“**.
4. **Admin › Plan igre**: skupina → izdanja (samo gotova) → od datuma → broj dana → **Pregled** → **Potvrdi**.
5. Vremenska crta pokazuje što je u planu i do kada; upozorenje kad dani istječu.

## Podsprintovi

### 74-01 Status izdanja po skupini + pregled (baza)
- Nova tablica (izvedeno kao `katalog_izdanje_status`, status `in_arbeit | fertig | archiv` = u pripremi / gotovo / arhiva).
  `katalog_editionen` ostaje popis izdanja (ed_01, ed_02, kasnije ed_03 …). Postojeće: de-DE ed_02 = gotovo, de-DE ed_01 = arhiva, hr-HR ed_02 = priprema.
- RPC `admin_izdanja_pregled()` – po (skupina, izdanje): pitanja, aktivna pitanja, **prevedeno** (pitanje i svi aktivni odgovori imaju naziv na
  jeziku skupine), odobreno, dana = pitanja / 8, u planu od–do, status.
- `admin_izdanje_status_setzen(edition, zielgruppe, status)` – „gotovo“ samo ako je sve prevedeno i odobreno (inače greška s razlogom).

**Izvedeno 8. 12.** – `migrations/Done/20261208300000_sprint74_01_izdanja_status.sql`:
- `katalog_izdanje_status` (edition, zielgruppe, status `in_arbeit | fertig | archiv`, geaendert); bez retka = `in_arbeit`.
  Početno: de-DE 02 = fertig, de-DE 01 = archiv, hr-HR 02 = in_arbeit.
- `katalog_izdanja_zahlen()` (interna): po (skupina, izdanje) fragen (aktivna), inaktiv, freigegeben, unvollstaendig (pitanje bez teksta
  ili s aktivnim odgovorom bez naziva na jeziku skupine), antworten_ohne_name, von/bis (iz `katalog_objave`).
- `admin_izdanja_pregled()`, `admin_izdanje_status_setzen(zielgruppe, edition, status)` – greške `izdanje:leer | nicht_uebersetzt |
  nicht_freigegeben | status`; dnevnik `izdanje_status`.
- Stanje nakon izvedbe: de-DE 01 = 1.497 (sve odobreno), de-DE 02 = 168/168, hr-HR 02 = 165 pitanja, prijevod potpun, odobreno 0.

### 74-02 Admin › Izdanja (nova kartica pod Inhalte)
- Po skupini (samo skupine s pitanjima; ostale u jednom retku „Bez pitanja“) tablica izdanja.
- Redak: izdanje · status · pitanja · prijevod ✅ / otvoreno X · odobreno x/y · dovoljno za N dana · u igri od–do · radnje.
- „U Editoru“ → Editor › Katalog s filtrom (skupina, izdanje). „Izdanje gotovo“ / „Vrati u pripremu“ / „U arhivu“.

**Izvedeno 8. 12.** – `admin-app/components/Izdanja.tsx`, `app/inhalte/izdanja/page.tsx`, kartica u `Gruppe.tsx` (prije Plana igre),
`EditorKatalog.tsx` čita `?zg=…&ed=…`, `admin.css` (`.a-tab .a-warn`). Tekstovi `admin.izd_*` + `admin.app_pk_izdanje_status` (35 ključeva,
de/hr/en) u `web/texte-admin/*.json` i bazi (`Done/20261208310000_sprint74_02_izdanja_tekstovi.sql`). **Čeka: build + deploy admina.**

### 74-03 Pitanja dana po ciljnoj skupini (baza)
- Trasa dana ostaje jedna po karti (`daily_offers` kao danas: igra + datum + kolodvori).
- Nova veza **dan × skupina → paket pitanja** (npr. `tag_fragen(offer_id, zielgruppe, paket)`); postojeći dani `de` → de-DE.
- `tag_erstellen` / plan slažu pakete za svaku aktivnu skupinu, trasu ne diraju.
- „Dan s vožnjama se ne mijenja“ vrijedi po skupini: brisanje budućih pitanja skupine nikad ne dira trasu ni pakete koji su već odigrani.
- `journeys` / ljestvica po skupini (provjeriti s 73-04).

**Izvedeno 8. 12.** – `migrations/Done/20261208320000_sprint74_03_pitanja_dana_po_skupini.sql`:
- `daily_offer_gruppe` (dan, skupina, runde/nr paketa, paket kat_id, javna pitanja, plan_version; čitanje anon kao `daily_offers`) i
  `daily_offer_gruppe_content` (puna pitanja s odgovorima, samo server). Spremaju se samo pitanja – igra/Edge spajaju dan + pitanja skupine.
- `journeys.zielgruppe` (null = glavna skupina igre; upisuje Edge od 74-04).
- `tag_fragen_bauen`, `tag_fragen_oeffentlich`, `tag_gruppe_speichern` (uz pitanja i `katalog_objave` samo za tu skupinu),
  `tag_gruppe_erstellen(spiel, datum, skupina, ersetzen)` – sljedeći neiskorišten paket skupine; kad ih nema → novi krug (`pakete_erzeugen`).
- `tag_erstellen`: glavni dan kao dosad + zrcalo glavne skupine u `daily_offer_gruppe` + sve `zielgruppen.aktiv` skupine (greška skupine
  ne zaustavlja dan); `katalog_objave` se više ne briše za sve skupine.
- `pakete_ersetzen`: za ne-glavne skupine zadržava pakete koje je neki dan već uzeo.
- `admin_tage_gruppe_erzeugen(spiel, skupina, od, do, ersetzen)` – pitanja skupine za postojeće dane (UI dolazi u 74-05).
- Postojeći dani: 68 redaka de-DE (svi s prepoznatim paketom). Test s poništenom transakcijom (hr-HR privremeno odobren): 18 paketa,
  dani 20. i 21. 12. složeni („Navedi sjedište neke hrvatske županije.“ – 21 odgovor), objave de-DE netaknute.

### 74-04 Igra i Edge `fahrt`: dan prema skupini igrača
- `web/lib/server.ts` (čita `daily_offers` po `country`), `supabase/functions/fahrt` i `_shared/lib/fahrt.ts`: izbor dana po skupini igrača.
- Igrač bez skupine → skupina igre (de-DE), kao danas.

**Izvedeno 8. 12.** – `migrations/Done/20261208330000_sprint74_04_skupina_igraca.sql` + kod:
- Pravilo: jezik sadržaja igrača → prva skupina tog jezika (`sortierung`) koja za taj dan ima vlastita pitanja i nije glavna skupina igre;
  nema li je → glavna skupina s prijevodom (kao dosad). Baza `tag_gruppe_waehlen(offer, jezik)`; igra `tage_gruppe(spiel, jezik)` (anon).
- `complete_hin` upisuje `journeys.zielgruppe` (samo ako taj dan ima pitanja te skupine).
- Edge `fahrt/index.ts`: `TagDaten.gruppe`, `gruppeWaehlen` / `mitGruppe` / `gruppeSprache` (predmemorija 5 min), `tagLadenVoll(…, gruppe?)` –
  pitanja skupine bez prijevoda, odluke moderacije na jeziku skupine; `tagFuerFahrt` – postojeća vožnja uvijek sa svojom skupinom
  (`aktionFahrt`, `aktionKandidat`, preračun); `aktionHin` šalje `zielgruppe`.
- Igra `web/lib/server.ts` `tageLaden`: dani skupine zamjenjuju pitanja, prijevod (`fragen_texte`) samo za ostale dane.
- Test s poništenom transakcijom: hr → 2 dana hr-HR (jučer, danas), de → 0 (glavna), en → glavna s prijevodom.
- **Čeka: deploy funkcije** (`npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api` iz `B_App`) **+ build/deploy igre.** Bez hr-HR pitanja dana u bazi igra radi kao prije.
- Otvoreno: ljestvica / Tagesstand dana i dalje uspoređuju sve igrače dana (isti km na istoj trasi, različita pitanja) – provjeriti s 73-04;
  javne stranice dana (Worker) pokazuju pitanja glavne skupine.

### 74-05 Plan igre – novi obrazac (baza + admin)
- RPC `admin_plan_vorschau(spiel, zielgruppe, izdanja[], ab, tage)` → koliko dana se briše (od–do), koliko pitanja ima, koliko dana daju
  bez ponavljanja, koliko krugova, upozorenja. Ništa ne mijenja.
- RPC `admin_plan_anwenden(…)` (dnevnik): briše buduća pitanja skupine od `ab` (danas i već odigrano nikad), briše nepotrošene pakete skupine,
  slaže pakete iz izabranih izdanja (svaki krug s drugim seedom = drugačije izmiješano, težina 5/2/1 po paketu) i veže ih na dane.
  Trase se ne diraju; ako za neki dan trasa još ne postoji, pregled to pokaže (upozorenje: „najprije složi rute do …“).
- Admin: skupina (izbornik) → kvačice izdanja (samo *gotova*, uz svako broj pitanja i dana) → od datuma (zadano: sutra) → broj dana (uz polje:
  „bez ponavljanja najviše N“) → **Pregled** → **Potvrdi**.
- Vremenska crta skupine: razdoblja s izdanjima, npr. „9. 12.–23. 12. · ed_02“, „24. 12.–7. 1. · ed_02 (2. krug)“; crveno ako ostaje < 14 dana.

**Izvedeno 9. 12.** (Kresimir: „sve mora biti pripremljeno u adminu i ja to moram moći klikati“ + „wizard sistem, korak 1, korak 2 …“):
- SQL `Done/20261209100000_sprint74_05_plan_pitanja.sql`, `…110000_sprint74_05b_plan_u_dijelovima.sql`, tekstovi `…120000_sprint74_05_plan_tekstovi.sql`.
- `admin_plan_stand(spiel)` – skupine s gotovim izdanjem (+ glavna): gotova izdanja s brojem pitanja, dani do, razdoblja od danas (uzastopni dani s istim izdanjima).
- `plan_rechnen` / `admin_plan_vorschau(spiel, skupina, izdanja[], od, dana)` – od (+1 ako prvi dan već ima vožnji skupine), do = najmanje zadnji
  postojeći dan igre (ništa staro ne ostaje iza plana), zamjena / novi / bez trase, pitanja i dani bez ponavljanja. Greške `plan:*`.
- `admin_plan_anwenden` – izdanja u skupinu + `aktiv = true`; glavna: paketi od prvog dana plana iznova; ostale: buduća pitanja skupine van,
  neiskorišteni paketi iznova. `admin_plan_tage(spiel, skupina, od, do)` (najviše 14 dana) – glavna `tage_erzeugen(…, true)`, ostale dan po dan.
  Razlog dijeljenja: admin poziv ima 8 s; izmjereno priprema 4,4 s (de) / 2,4 s (hr), dio od 7 dana ≤ 3 s (novi krug unutar dijela).
- `tag_erstellen`: ostale skupine samo dopunjava (`ersetzen = false`) – zamjena glavnog dana ne miješa pitanja drugih skupina.
- Admin `components/PlanPitanja.tsx` na vrhu Plana igre (`Spielplan.tsx`): koraci 1 Ciljna skupina · 2 Izdanja · 3 Razdoblje · 4 Pregled · 5 Gotovo;
  potvrda zove pripremu pa dane po 7 s napretkom. CSS `.a-schritte`, `.a-pl-wahl`. Tekstovi `admin.pl_*` (40 ključeva, de/hr/en).
- Test s poništenom transakcijom (od danas, 45 dana): de-DE 31 zamijenjen + 14 novih iz ed_02; hr-HR 45 novih.
- **Čeka: build + deploy admina.**
- 9. 12. (Kresimir: „ovaj dijalog i ostali trebaju biti naš dijalog“): `components/Dialog.tsx` – `frage()` / `eingabe()` + `DialogWurzel`
  u `Shell.tsx`, CSS `.a-dialog`; svih 9 `window.confirm` i 1 `window.prompt` u adminu zamijenjeno (EditorKatalog, Izdanja, PlanPitanja,
  Namen, Partner, Spieler). Gumbi: `allgemein.abbrechen` / `allgemein.ok` ili tekst radnje.
- 9. 12. greška iz admina „DELETE requires a WHERE clause“ (pg-safeupdate na ulozi authenticated): `katalog_stufen_aktualisieren` brisao
  bez uvjeta → `Done/20261209130000_sprint74_05c_stufen_where.sql` (`where true`); rušilo i stari „Zamijeni buduće pakete“. Pregled svih
  funkcija: nema drugih. Korak 1: razdoblja jedno ispod drugog (najviše 4, ostalo „+ n …“); datum „od“ nikad u prošlosti.
- 9. 12. (Kresimir: „zašto ne mogu unijeti današnji dan?“ – u polju je ostao 08. 12. iz kartice otvorene od jučer): ulaz u korak 3 iznova
  učitava stanje (dan igre), datum se diže na danas, uz polje „Danas: …“, prošli datum = poruka umjesto sivog gumba. Trag izbora
  („Odabrano: skupina · izdanja · od · dana“) iznad koraka. Tekstovi `admin.pl_izabrano`, `admin.pl_heute` (`Done/…140000_sprint74_05d_plan_tekstovi.sql`).
- 9. 12. (Kresimir: „ne uzima u obzir broj dana … uvijek 31 dan“): plan slaže točno N dana (do = od + N − 1); postojeći dani iza plana
  ostaju nepromijenjeni (pregled „Nakon … do …“), ne brišu se (dan glavne igre nosi trasu i pitanja drugih skupina). Ostale skupine brišu
  samo pitanja u razdoblju plana. `Done/20261209150000_sprint74_05e_plan_tocno_n_dana.sql`, tekst `admin.pl_v_danach`.
- „Od danas“: radi kad danas nema vožnji; ako ih ima, pregled javlja „09. 12. ostaje (već ima vožnji)“ i plan kreće sutra.

### 74-06 Pospremanje Generatora

**Izvedeno 9. 12.** (Kresimir: „totalno nepregledno … kada imamo gore wizard puno toga dolje nam ne treba“; „rute izdvojiti kao posebnu karticu gore“):
- Plan igre = čarobnjak Plan pitanja + **Stanje igre** (`Generator.tsx` prepisan): pločice Dani složeni do (noću 30 dana unaprijed) · Rute do ·
  Provjera plana (Dan 1); upozorenja s gumbom (rupe u trasama, stari dani, rupe u danima – samo dopuna, plan < 14 dana, rute < 60 dana);
  sklopljeno **Za testove i ispravke**: brisanje dana (kao prije, potvrda upisom datuma).
- Uklonjeno iz Plana igre: Postavke paketa (izdanja), pločica Slobodni paketi, Zamijeni buduće pakete, Novi krug paketa, Složi dane (od–do,
  „iznova“) – sve radi čarobnjak / noćno slaganje.
- Nova kartica **Sadržaj › Rute** (`components/Rute.tsx`, `app/inhalte/rute/`): rute do, mreža, upozorenja, „Dopuni rute“ (Edge `trassen`).
- Tekstovi `admin.app_gen_stand_*`, `admin.app_gen_tage_bis`, `admin.app_gen_nacht`, `admin.app_gen_test_titel`, `admin.rt_*`
  (`Done/20261209160000_sprint74_06_tekstovi.sql`). Stari ključevi `admin.app_gen_pk_*` / `app_gen_tage_*` ostaju u bazi (nekorišteni).
- 9. 12. (Kresimir: „gdje vidim koje rute su složene za koji dan?“, „rute moraju imati kartu tj. zemlju“): na kartici Rute redak
  „Karta: Njemačka · igra de“ i tablica **Rute po danima** (30 dana od datuma, ← / →): Dan, datum, polazište → cilj, svi kolodvori, km,
  vožnje (ili „još nema dana igre“). Novo `spiele.land` (ISO, de → DE; `laender` ostaje za savezne zemlje regionalnih igara),
  `admin_trassen_liste(spiel, od, dana)` → { karta, tage }. SQL `Done/…170000_sprint74_06b_*`, `Done/…180000_sprint74_06c_karta_rute.sql`,
  tekstovi `admin.rt_*`. Zemlja karte zasad se postavlja migracijom – uređivanje u adminu uz Mrežu (kasnije).
- 9. 12. **74-06d – promjena rute jednog dana (razina B, Kresimir)**: u tablici Rute po danima „Promijeni“ (danas i budući dani bez vožnji)
  → polazište i cilj (ili „bilo koji“) → Prijedlog / Drugi prijedlog → Spremi rutu. `web/lib/trassen.ts`: `wunschVon`, `wunschZiel`, `seed`
  (izbor admina ne podliježe pravilu 7 dana / susjednog cilja; km, zračna linija, kut, bez ponavljanja vrijede; greška „luft“) – kopija u
  `supabase/functions/_shared/lib/trassen.ts`. Edge `fahrt` radnja `trasse_aendern` (prijedlog / spremanje: tag_trassen + `tag_erstellen(…, true)`
  – ista pitanja, nova trasa; dnevnik `strecke_geaendert`; greške `vergangen | gesperrt | keine_strecke | luft_kurz`). Admin `lib/orte.ts`
  `useOrtListe`. Stupac km u jednom retku (do 9999). Tekstovi `admin.rt_*` (`Done/…190000_sprint74_06d_tekstovi.sql`).
  **Čeka: deploy funkcije fahrt + admina.**
- 9. 12. **74-06e – karta** (Kresimir: „promijeni otvori prozor sa kartom gdje se može kliknuti na start i cilj“; uži stupac kolodvora,
  gumb u ćeliji): `components/RutenKarte.tsx` – prozor (`<dialog>`) s kartom igre: obris `web/data/karte_de.json` (Natural Earth, stalna
  geometrija; učitava se tek u prozoru), kolodvori i veze iz baze (`admin_netz`, `lib/orte.ts` `useNetz`), projekcija kao `build-data.mjs`.
  Prvi klik polazište (zeleno), drugi cilj (crveno), treći iznova; ispod isti izbor iz popisa; stara ruta isprekidano, prijedlog puno;
  Prijedlog / Drugi prijedlog / Spremi rutu. Red za uređivanje u tablici uklonjen. CSS `.a-rk*`, `.a-rt-*`. Tekstovi `admin.rt_karte_*`.
- 9. 12. **74-08 – Izdanja: Vožnja i Duel** (Kresimir: „Katalog je Vožnja / Fahren / Drive, Duell je duell, Lernen je jasno“; „duel pitanja
  će isto imati izdanja po kombinaciji zemlja-jezik“; „skupi te liste da vidim sve bez skrolanja“): `admin_izdanja_pregled` vraća i `duell`
  (izdanje × jezik: pitanja, aktivna, s tekstom; master) – `Done/20261209210000_sprint74_08_izdanja_duel.sql`. Izdanja: dio **Vožnja – pitanja
  i odgovori** (po skupini) i **Duel – pitanja** (izdanje × jezik; izdanja po skupini slijede); zbijeno (odobreno/ukupno, status kao izbornik,
  kratki datumi, „U Editoru“ poveznica). Postojeći tekstovi „Katalog“ → Fahren / Vožnja / Drive (Editor, Pitanja, Zaliha, Prijevod) u bazi
  (`Done/…210100_sprint74_08_tekstovi.sql`; zrcalo prepisuje build). Duel s ciljnom skupinom: kad Kresimir pripremi izdanja (`duell_fragen` bez skupine).
- 9. 12. **74-09 – nazivi grupa po ciljnoj skupini** (Kresimir: „svaka grupa i podgrupa mora imati prijevod za ciljani jezik; nikada se ne
  uzima master … šifre zadržati, prijevodi i pitanja su lokalizirani; sve je uvijek razdvojeno po hr-HR, de-DE …“; grupe iste za Vožnju i Duel):
  `inhalt_gruppen` (jedan popis 24 + 144 šifri za sve) + `gruppen_namen` (skupina × šifra; bez zamjene). de-DE = dosadašnji nazivi, hr-HR =
  168 lokaliziranih (Claude; 01 = „Hrvatski gradovi i regije“). `admin_gruppen_namen`, `admin_gruppe_name_setzen` (dnevnik), `admin_ed_optionen`
  vraća `namen` po skupini (Editor: bez naziva „– nedostaje –“). Nova kartica **Editor › Grupe** (`components/Gruppen.tsx`). SQL
  `Done/20261209220000_sprint74_09_gruppen_namen.sql`, tekstovi `…220100`. `katalog_gruppen` ostaje (izdanje, područje) za stare funkcije.
  Još ne prebačeno: teme duela u igri (`duell.thema_01…24` u `ui_texte` – po jeziku sučelja), `admin_fragen_uebersicht` (Pitanja) – uz preradu Pitanja.
- Otvoreno (Kresimir): Mreža → Prijevod; Zaliha (pregled stanja) – preurediti kasnije.

Prije (plan):
- Stari koraci (Zamijeni buduće pakete, Novi krug, Složi dane, kvačice izdanja) → sklopljeni odjeljak „Napredno“ ili uklonjeni ako ih 74-05 pokriva.
- Rute i brisanje ostaju gdje jesu. Opis postupka (5 koraka gore) kratko na vrhu Plana igre.

### 74-07 Pokretanje hr-HR
- hr-HR: izbor i odobrenje u Editoru (Kresimir) → gotovo → plan od datuma.
- Provjera u igri: igrač hr vidi hrvatska pitanja, de igrač njemačka, ljestvice odvojene.
- (en kasnije: prijevod ed_02 u chatu → upis → isti put.)

## Redoslijed

74-01 → 74-02 (odmah vidljivo stanje, uključujući hr ed_02) → odluke → 74-03 → 74-04 → 74-05 → 74-06 → 74-07.
SQL nakon svakog podsprinta izvodi Claude (`npx supabase db query --remote`) → `migrations/Done/`; build i deploy admina/igre radi Kresimir.
