# Prijevodi pravnih stranica – izvještaj (A2)

Stanje 24. 12. 2026. Izvor: `en/` (službeni tekst). Sesija koja je prevodila nije mijenjala `en/`, `de/` ni `hr/`; njih je nakon ovog izvještaja ispravila glavna sesija (točka 6 i točka 8).

## 1. Što je napravljeno

- **36 jezika × 5 stranica** prevedeno s engleskog. Svaki jezik ima svoju mapu s punom oznakom (npr. `fr-FR/`) i istih pet imena datoteka kao `en/`.
- **Struktura:** skripta `B_App/_tmp/recht_prijevod/provjera.mjs` uspoređuje svaki redak s `en/` (vrsta retka, naslovi, liste, tablice, podebljano, poveznice, `[[DATE]]` / `[[PRICE]]`, imena i adrese koji se ne prevode, brojevi). Rezultat za svih 36 jezika: **0 razlika u strukturi, 0 razlika u brojevima**.
- **Neovisna provjera:** svaki jezik pročitao je drugi agent (jači model od prevoditelja, za sve jezike), redak po redak prema engleskom, bez uputa prevoditelja. Nalaze sam pregledao i unio ja.
- Prevodio je Sonnet (jedan agent po jeziku), provjeravao Opus. Sve iz pretplate, bez API Batcha. Baza je samo čitana (pojmovi sučelja), kod i git nisu dirani.
- Prema van: provjeravatelji za sq-AL i mk-MK čitali su zakone na javnim stranicama; provjeravatelj za lb-LU slao je pojedinačne riječi (bez imena i adresa) provjeri pravopisa rječnika lod.lu. Ništa drugo nije slano izvan računala.

Brojke provjere (36 jezika): **738 nalaza**, od toga 39 „krivo“, 325 „dvojbeno“, 188 „pojam“, 186 „stil“. Uneseno 735, preskočeno 3, u 11 nalaza sam prijedlog provjere zamijenio svojim (bliže engleskom).

## 2. Jezici i stanje

Svi jezici: prevedeno, struktura 0, provjereno, nalazi uneseni.

| Jezik | Nalaza | Od toga krivo | Uneseno | Napomena |
|---|---|---|---|---|
| az-AZ | 6 | 1 | 6 | |
| bg-BG | 20 | 2 | 20 | „home place“ bio preveden kao mjesto rođenja |
| ca-ES | 15 | 1 | 15 | |
| cs-CZ | 12 | 0 | 12 | |
| da-DK | 18 | 2 | 18 | |
| el-GR | 16 | 0 | 16 | |
| es-ES | 8 | 0 | 8 | |
| et-EE | 7 | 0 | 7 | |
| fi-FI | 21 | 0 | 21 | |
| fr-FR | 20 | 3 | 20 | vrijedi i za fr-CA (Québec), vidi točku 5 |
| ga-IE | 15 | 3 | 15 | |
| hu-HU | 33 | 5 | 33 | |
| hy-AM | 13 | 1 | 13 | |
| is-IS | 9 | 0 | 9 | |
| it-IT | 16 | 0 | 16 | |
| ka-GE | 21 | 2 | 21 | |
| la-VA | 45 | 4 | 45 | latinski nema pravno nazivlje, vidi točku 4 |
| lb-LU | 62 | 2 | 62 | više od pola nalaza su pravopis i rod riječi „Abo“ |
| lt-LT | 20 | 0 | 20 | |
| lv-LV | 11 | 0 | 11 | |
| mk-MK | 20 | 5 | 19 | 1 preskočen (dodavao tekst kojeg nema u engleskom) |
| mt-MT | 10 | 0 | 10 | |
| nb-NO | 20 | 2 | 20 | |
| nl-NL | 13 | 0 | 13 | |
| pl-PL | 21 | 0 | 21 | |
| pt-BR | 39 | 0 | 39 | većina stil (brazilski način navođenja članaka) |
| pt-PT | 17 | 0 | 16 | 1 preskočen (ostao doslovni „Acordo de utilização“) |
| ro-RO | 36 | 2 | 36 | |
| ru-RU | 20 | 1 | 20 | |
| sk-SK | 26 | 0 | 26 | |
| sl-SI | 24 | 0 | 24 | |
| sq-AL | 32 | 1 | 32 | vrijedi i za sq-XK |
| sr-RS | 24 | 1 | 24 | latinica; vrijedi i za sr-ME |
| sv-SE | 14 | 0 | 14 | |
| tr-TR | 12 | 1 | 11 | 1 preskočen (ostao doslovni „ozbiljan razlog“) |
| uk-UA | 22 | 0 | 22 | |

Pojedinačni nalazi i odluke: `B_App/_tmp/recht_prijevod/nalazi/<jezik>.json` (nalazi) i `<jezik>.odluke.json` (što je uneseno). Prijevod prije ispravaka: `B_App/_tmp/recht_prijevod/v1/<jezik>/`.

## 3. Što je provjera našla (ponavlja se u mnogo jezika)

Ove greške nastaju iz samog engleskog teksta, pa su se pojavile u većini jezika. Sve su ispravljene.

1. **„Our 14-day refund“ / „refund within 14 days of the first payment“** (Uvjeti 53, 80, 85, 110; Povrat 28). Prijevod se čitao kao „novac vraćamo u roku od 14 dana“. Sada svugdje piše da povrat **možeš zatražiti** 14 dana.
2. **„merchant of record“** (Uvjeti 40, Povrat 5). Često prevedeno kao „službeni“ ili „registrirani“ trgovac. Sada je opisno („trgovac koji prodaje u svoje ime“, „ugovorna strana prodaje“ i slično), uz engleski pojam u zagradi.
3. **„home place“** (Privatnost 24, 40). U bg, lt, ga, hu, la čitalo se kao mjesto rođenja ili prebivalište. Sada je „mjesto odabrano u igri“.
4. **„without signing in through the cancellation link“** (Uvjeti 44). Čitalo se kao „bez prijave preko poveznice“. Red riječi je promijenjen: preko poveznice, bez prijave.
5. **„These terms govern your use of the game“** (Uvjeti 40), odmah iza Paddleovih uvjeta: čitalo se kao da igru uređuju Paddleovi uvjeti. Sada piše „ovi uvjeti korištenja“.
6. **„unless an answer is still being checked“** (Privatnost 66). U az, hy, ka i uk iznimka je bila obrnuta („ako se još ne provjerava“).
7. **„act under their own responsibility“** (Privatnost 52). Idiom „na vlastitu odgovornost“ znači „na vlastiti rizik“. Sada: „sami su odgovorni za obradu“.
8. **„You do not have to / do not need to“**. U ca, ro, la čitalo se kao zabrana („ne smiješ“).
9. **„cancel your contract“ u australskom dijelu** (Uvjeti 101–102). Sada je pravi izraz za raskid zbog nedostatka, različit od otkazivanja pretplate.
10. **„consumer arbitration board“** (Impresum 28). „Arbitraža“ znači obvezujuću arbitražu; sada je naziv tijela za izvansudsko rješavanje potrošačkih sporova.
11. **„what you have paid for“** (Uvjeti 56). Čitalo se kao plaćeni iznos, a ne plaćena usluga.
12. **„guardian“ za maloljetnike od 16 godina** (Uvjeti 16). U bg, uk, ru, lt dodan je pravni izraz za skrbnika starijih maloljetnika.

## 4. Što ostaje dvojbeno

**Vrijedi za sve jezike**
- Nije čitao ni izvorni govornik ni pravnik. Pravni pojmovi (odustanak od ugovora po Direktivi 2011/83/EU, pojmovi GDPR-a) uzeti su iz znanja modela; samo su sq-AL i dijelom mk-MK provjereni prema zakonu na internetu.
- „Merchant of record“ nema ustaljen prijevod; naš opisni izraz po jeziku nije službeni pojam.
- Nazivi tijela (švicarski FDPIC, povjerenik Baden-Württemberga) prevedeni su naši, s izvornim nazivom ili kraticom u zagradi.
- Nazivi Bečke konvencije (CISG) i Akta o digitalnim uslugama u malim jezicima (sq, mt, ga, is, hy, ka, az, lb, mk, la) nisu provjereni prema službenom tekstu.
- Naslov stranice 01 jednak je tekstu podnožja u sučelju. U nekim jezicima taj tekst zvuči neobično za pravnu obavijest: sv „Om oss“, pt-PT „Ficha técnica“, cs „Tiráž“, nl „Colofon“, et „Kontaktandmed“, lt „Rekvizitai“, lv „Rekvizīti“, ru „Выходные данные“, uk „Вихідні дані“, el „Στοιχεία εκδότη“, tr „Künye“, fi „Julkaisutiedot“, la „De editore“. Ako se mijenja, mijenja se u adminu (tekst sučelja), pa onda i naslov stranice.

**Po jeziku**
- **mk-MK:** otkazivanje pretplate je „раскинување“, a gumb u igri „Откажи претплата“. Namjerno, da se ne miješa s odustankom („откажување од договорот“). Zakonski izraz za odustanak nije potvrđen (moguće „повлекување“).
- **lv-LV:** tekst kaže „atcelt abonementu“, gumb „Atteikt abonementu“. Provjera preporučuje promijeniti gumb, jer „atteikums“ znači i zakonski odustanak.
- **fi-FI:** tekst kaže „irtisanoa“, gumb „Peru tilaus“. Prijedlog za gumb: „Irtisano tilaus“.
- **sq-AL:** odustanak je sada „heqje dorë nga kontrata“ (Zakon 9902/2008), pristup „akses“ (uporaba u Albaniji; na Kosovu je češće „qasje“). Isti tekst dobivaju igrači sq-XK.
- **bg-BG:** „Профил“ znači i račun i profil; dva mjesta u Privatnosti su zato preformulirana. „Home place“ = „избрано населено място“ (sučelje nema taj pojam).
- **lt-LT, hu-HU, ga-IE, az-AZ, ka-GE:** izraz za „home place“ je naš; sučelje ima samo „home station“. ka „მშობლიური ადგილი“ može blago zvučati kao rodno mjesto.
- **tr-TR:** „serious reason“ ostao je doslovno „ciddi bir neden“; pravni izraz bio bi „haklı neden“ (opravdan razlog), što je blaži prag.
- **pt-PT:** pravna osnova ostala je „Acordo de utilização“; provjera je predlagala „Contrato“.
- **mt-MT:** „intent“ je sada pravni izraz „dolo“; treba potvrdu pravnika.
- **et-EE:** standardne ugovorne klauzule su „standardsed andmekaitseklauslid“ (izraz iz članka 46. GDPR-a); odluka Komisije kaže „lepingu tüüptingimused“.
- **hy-AM:** članci GDPR-a navedeni kratko („հոդված 6(1)(f)“), ne punim armenskim oblikom; točka-zarez je latinični.
- **ka-GE:** „we arrange a refund“ je „osiguravamo povrat“, malo jače od engleskog.
- **ru-RU:** tekst je pisan bez roda (ne „играл/играла“); nekoliko rečenica je zato u sadašnjem vremenu.
- **lb-LU:** građanskopravni pojmovi su po njemačkom; GDPR nema službenu luksemburšku verziju. Provjera je našla njemačke riječi i pravopis (Behörd, DSGVO, Vereinbarung); ispravljeno prema službenom rječniku lod.lu. Riječ sučelja „Fahrten“ je germanizam (rječnik: „Faarten“), mijenja se u adminu.
- **la-VA:** latinski nema suvremeno pravno nazivlje. Pojmovi su naši i dosljedni: pretplata „subnotatio“, račun „ratio“, odustanak „recessus“, otkazivanje „renuntiatio“, povrat „pecunia reddenda“, profil „profilum“. Tekst je razumljiv, ali je pravno samo prijevod; mjerodavan je engleski.
- **Québec:** u bg, lt, hy, ka naziv je preveden, a izvorni stoji u zagradi („Квебек (Québec)“); u ostalima je ostao „Québec“.

## 5. Varijante jezika (fr-CA i ostale)

Pročitano: `B_App/worker/src/recht.ts`, `worker/src/index.ts`, `worker/src/texte.ts` i funkcija baze `recht_seite` (migracija `20261224200000_sprint105_01_recht_texte.sql`). Kod nije mijenjan.

- Worker bira jezik ovim redom: `?sprache=` → kolačić `wieweit_ui` → jezik preglednika → `en-GB`.
- Funkcija `recht_seite` traži tekst na tom jeziku; ako ga nema, ide na osnovni jezik iz `ui_sprachen.basis` (do četiri koraka), a na kraju na `en-GB` uz obavijest da je tekst na engleskom.
- Osnovni jezici u bazi: fr-CA, fr-BE, fr-CH → **fr-FR**; de-AT, de-CH → de-DE; en-US, en-CA, en-AU → en-GB; es-MX → es-ES; es-AR i ostale latinoameričke → es-MX → es-ES; bs-BA → hr-HR; sr-ME → sr-RS; sq-XK → sq-AL; it-CH → it-IT.
- **Igrač iz Québeca s jezikom fr-CA dobiva francuski tekst (fr-FR)** čim je fr-FR objavljen u `recht_texte`. Dok nije, dobiva engleski s obavijesti. Isto vrijedi za sve varijante: tekst osnovnog jezika.
- **Na što paziti:** odabir ide samo po jeziku, ne po zemlji. Posjetitelj iz Québeca s engleskim preglednikom dobiva engleski tekst. Uvjeti (§ 15, Québec) kažu da igrač prvo dobiva francusku verziju; to je ispunjeno samo ako mu je jezik francuski. Odluka je Kresimirova (načelo „u dvojbi u korist igrača“).
- Izbornik jezika na pravnim stranicama nabraja sve jezike koji imaju tekst u bazi; s 39 jezika bit će dugačak.

## 6. Primjedbe na en / de / hr

**Napomena 24. 12.:** primjedbe iz ove točke glavna je sesija unijela u izvorne tekstove `en/`, `de/` i `hr/` (uz Kresimirovo odobrenje). U 36 prijevoda ih nije trebalo ponavljati, jer su ta mjesta ondje već bila jasno napisana (točka 3). Popis ispod ostaje kao zapis onoga što je provjera našla.

Datoteke `de` i `hr` pročitao je isti neovisni provjeravatelj; ni u jednoj nema ničeg „krivog“. Popis: `B_App/_tmp/recht_prijevod/nalazi/de.json` (9) i `hr.json` (7).

**en**
- „The refund within 14 days of the first payment“ (Uvjeti 53, 110) i „Our 14-day refund“ (Uvjeti 80, 85; Povrat 28) mogu se čitati kao rok isplate. Jasnije: „the refund you can ask for within 14 days of the first payment“.
- Uvjeti 40: „These terms govern your use of the game“ stoji odmah iza Paddleovih uvjeta; jasnije „These terms of use“.
- Uvjeti 44: „without signing in through the cancellation link“; jasnije „through the cancellation link at the bottom of every page, without signing in“.

**de**
- Uvjeti 113–114: „5 Werktage“ (Kolumbija, Meksiko) obično uključuje subotu; engleski „working days“ = „Arbeitstage“.
- Uvjeti 40 i Povrat 5: „eingetragener Händler (Merchant of Record)“ zvuči kao upis u registar.
- Uvjeti 16: „Zustimmung ihrer Eltern oder Erziehungsberechtigten“ može se čitati kao oba roditelja; engleski kaže „a parent or guardian“.
- Uvjeti 38: „Probezeit“, sučelje kaže „Probe“. Uvjeti 59: „Ziffer 7“, drugdje „Abschnitt“. Privatnost 29: „rechtliche Pflichten“, GDPR kaže „rechtliche Verpflichtungen“.
- „Unsere Erstattung innerhalb von 14 Tagen“ ima istu dvosmislenost kao engleski.

**hr**
- Uvjeti 101–102 (Australija): „veći nedostatak“ (prijedlog „znatan“); „možeš“ gdje engleski kaže „imaš pravo“; jednom „raskinuti“, jednom „otkazati“ za isto.
- Privatnost 61, 78: „pristanak“, službeni prijevod GDPR-a kaže „privola“.
- Uvjeti 82: „u mjestu u kojem živiš“ (tijelo je nadležno za zemlju, ne za mjesto).
- Uvjeti 6: nedostaje „koji“ ispred „posluje pod nazivom“.
- Uvjeti 86: stoji EDÖB, engleski ima FDPIC.
- Cijene 19: tekst poveznice „Zaštita podataka“, naslov stranice je „Pravila o zaštiti podataka“.

## 7. Za drugu sesiju (A3, `tools/recht/nacrti.mjs`)

- `nacrti.mjs` sada čita samo `en`, `de`, `hr` (`JEZICI = { en: "en-GB", de: "de-DE", hr: "hr-HR" }`). Treba dodati 36 novih mapa; ime mape jednako je oznaci jezika (npr. `"fr-FR": "fr-FR"`). Ova sesija skriptu nije dirala.
- Datoteke su u istom obliku kao `en/` (isti broj redaka, isti `[[DATE]]` i `[[PRICE]]`), pa ih skripta može čitati bez izmjene logike.
- Radne skripte, nalazi i prve verzije prijevoda: `B_App/_tmp/recht_prijevod/` (provjera: iz `B_App` pokrenuti `node _tmp/recht_prijevod/provjera.mjs --brojevi --napomene`).
- Ako se `en/` kasnije mijenja (točka 6), istu izmjenu treba unijeti u svih 36 jezika; provjera strukture pokazat će gdje se broj redaka razišao.

## 8. Dopuna 24. 12.

Jedina promjena sadržaja nakon prijevoda: redak tablice o obrascu za otkazivanje ili odustanak u `03_Privacy-policy.md` (redak 31). Kresimir ju je odobrio 24. 12.

- **Što je dodano** u prvu ćeliju tog retka, u svih 36 jezika: „razlog ako ga navedeš“ (iza pretplate, ispred datuma) i „jezik i vremenska zona“ (na kraju popisa). Ostatak retka i svi drugi retci nisu dirani.
- **Riječi** za „jezik“ i „vremenska zona“ uzete su iz retka 22 iste datoteke (profil gosta), pa su u svakom jeziku iste na oba mjesta.
- **Struktura** nakon dopune: 0 razlika prema `en/` u svih 36 jezika.
- **Neovisna provjera** 13 malih jezika (ga, mt, lb, la, is, hy, ka, az, sq, mk, et, lv, lt): 12 bez primjedbi; u az-AZ je uvjet stajao ispred imenice i mogao se vezati uz pretplatu, pa je promijenjen u „göstərdiyin halda səbəb“. Ostala 23 jezika nisu posebno provjeravana.
- Skripta i zapis starog i novog retka: `B_App/_tmp/recht_prijevod/dopuna31.mjs` i `dopuna31.dnevnik.json` (az-AZ je nakon toga ispravljen ručno; skripta ima ispravljeni izraz).
