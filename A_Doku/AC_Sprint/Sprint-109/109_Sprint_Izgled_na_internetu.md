# Sprint 109 – kako izgledamo na internetu: tražilice, roboti i zadnje otvoreno prije otvaranja

Stanje (28. 12. 2026): odluke O1–O8 prihvaćene kako su predložene. **109-01 do 109-04 izvedeni i objavljeni 28. 12. na test.wieweit.com.** 109-05: kod i tekstovi gotovi, GOTOVO, zaštita uključena 28. 12. (niže), granice u Supabaseu postavljene 28. 12.. Ostalo nije počelo.
Zamjenjuje sve što je još otvoreno u `ZZ_kasnije/` (dokumenti 41–71). Redoslijed otvaranja i dalje vodi [PLAN_Izdanje.md](../PLAN_Izdanje.md) (cilj: javno 1. 1. 2027.).

## Što se promijenilo od starih dokumenata (Krešimir, 28. 12. 2026)

- **Nema više prva tri jezika.** Sve što se radi, radi se za sve jezike i sve zemlje koje su u igri. Njemački pa hrvatski i engleski ostaje samo redoslijed u **izradi** pitanja.
- ed_03 i ed_04 napravljeni su i standardizirani za sve jezike, IR i KO igre.
- **48 (test s ljudima) je riješen:** nema posebnog kruga testera. Izlazimo, a prije toga ChatGPT i Claude još jednom pregledaju cijelu igru (109-08).
- **Nema druge baze (dokument 51):** postojeća se preimenuje (109-06).

## Nalaz – što tražilica danas dobiva

Čitano 28. 12. na `test.wieweit.com` i u kodu; ništa nije mijenjano. Tražilice su trenutačno namjerno isključene.

| # | Nalaz | Gdje |
|---|---|---|
| N1 | **Sve zemlje imaju isti naslov** „WieWeit? – Quiz“, i `/hr/` i `/fr/`. Opis ispod naslova je na pravom jeziku | `web/app/layout.tsx`, `worker/src/index.ts` (`metaNaJeziku`) |
| N2 | **Stranica igre je bez teksta:** prije pokretanja skripte piše samo „WieWeit? – Quiz Lädt …“, i na hrvatskoj i na francuskoj adresi njemački | ljuska igre |
| N3 | **Mapa stranica (`sitemap.xml`) sadrži samo jednu igru, `/ko-eu/`.** Nijedna od 63 nacionalne igre nije navedena, samo njihove stranice Reisen | `worker/src/seiten.ts` (`sitemap`) |
| N4 | **Oznaka jezika je kriva:** svaka stranica Workera, i hrvatska, javlja da je za de-DE, de-AT i de-CH | `worker/src/seiten.ts` (`HREFLANG`) |
| N5 | Stranice igre nemaju glavnu adresu (`canonical`) ni popis istih stranica za druge zemlje | ljuska igre |
| N6 | Tražilice se uključuju na dva mjesta (Worker i build igre). Uključenje vrijedi za sve domene, pa bi se i `test.wieweit.com` pojavio u Googleu kao dvojnik | `worker/wrangler.jsonc`, `web/app/layout.tsx` |
| N7 | **Svako otvaranje otvara račun gosta u bazi**, i kad posjetitelj samo pogleda izbor zemlje. Isto može svaki robot koji pokreće skripte | `Willkommen.tsx` → `rechtMerken` → `sitzung()` (`web/lib/server.ts:150`) |
| N8 | Supabase zadano dopušta 30 novih gostiju na sat po IP adresi. Više igrača iza iste adrese (škola, firma, mobilna mreža) moglo bi biti odbijeno. Naša vrijednost u nadzornoj ploči nije provjerena | Supabase › Authentication › Rate Limits |
| N9 | Stranica „nije pronađeno“ je tuđa, engleska („This page could not be found.“) | `404.html` igre |
| N10 | Instalirana aplikacija ima njemački opis u svim zemljama | `web/public/manifest.webmanifest` |
| N11 | Igra nema sigurnosna zaglavlja; admin ih ima | `worker/src/index.ts` |
| N12 | Token za brojanje posjeta je prazan; bez njega ne znamo koliko ljudi dolazi | `CF_ANALYTICS_TOKEN`, `NEXT_PUBLIC_CF_ANALYTICS_TOKEN` |
| N13 | `wieweit.com` i `www` još ne vode nikamo | plan izdanja E1 |

U redu je: slika pri dijeljenju poveznice, opisi na svim jezicima, prava greška 404, stranice dana ulaze u tražilice tek s dovoljno vožnji.

## Odluke (Krešimir 28. 12. 2026: sve prihvaćene)

| # | Pitanje | Prijedlog |
|---|---|---|
| **O1** | Što se pojavi u Googleu kad netko u Hrvatskoj, Francuskoj ili Meksiku traži kviz? | Svaka zemlja ima **svoju stranicu** (`/hr/`, `/fr/`, `/mx/`) s naslovom na svom jeziku, npr. „WieWeit? – dnevni kviz vlakom kroz Hrvatsku“, i 3–5 rečenica pravog teksta o igri. Tekst se vidi dok se igra učitava i ostaje dostupan tražilici |
| **O2** | Koje stranice smiju u tražilice? | Stranice zemalja, kolodvori s tekstom i dani s dovoljno vožnji. IR i KO **ne** za početak: igrač ih ne bira izravno, a miješale bi se sa stranicama zemalja |
| **O3** | Smiju li nas čitati roboti umjetne inteligencije? | **Da za pretraživanje** (da ChatGPT i slični mogu preporučiti igru), **ne za učenje modela** (pitanja su naš sadržaj). Uz `robots.txt` provjeriti i postavku u Cloudflareu, koja može dodati svoja pravila |
| **O4** | Kad nastaje račun gosta? | Tek kad posjetitelj **izabere zemlju**, ne pri samom otvaranju. Prikaz uvjeta zapisuje se u istom trenutku |
| **O5** | Zaštita od robota (Turnstile)? | Da, nevidljiva, samo pri nastanku gosta. Granicu od 30 na sat povećati. Zaštita podataka danas ne spominje Turnstile, pa je prije uključivanja treba dopuniti na svim jezicima |
| **O6** | Što je s `test.wieweit.com` nakon otvaranja? | Ostaje samo za nas i uvijek je skriven od tražilica. Ista je baza, pa je sve što se ondje odigra stvarno |
| **O7** | Zatvorene zemlje (UK, Brazil) | Nema ih u popisu zemalja, a `/gb/` pokazuje stranicu „nije dostupno“ svima, ne samo posjetiteljima iz UK-a. KO Europa i IR Britanija ostaju zbog Irske |
| **O8** | Gdje želimo biti osim Googlea? | Bing (od njega uzimaju i drugi) odmah; društvene mreže i oglasi izvan ovog sprinta |

## Podsprintovi

**Prije otvaranja**

| # | Što | Tko | Ovisi |
|---|---|---|---|
| **109-01** | **Greška: UK se još može izabrati.** Popis zatvorenih zemalja (`laender_gesperrt`) danas čita samo Worker i njime blokira posjetitelja po IP adresi. Izbor zemlje (`Willkommen.tsx`) i izbornik svih zemalja (`Teile.tsx`) ga ne čitaju, a `/gb/` se izvan UK-a normalno otvara. Popravak: Worker označi zatvorenu nacionalnu igru u popisu igara, oba izbornika je preskoče, `/gb/` prema O7. Predmemorija popisa mora se obnoviti i kad se promijeni postavka. Kad se zemlja u adminu otvori, sama se vraća | C | O7 |
| **109-02** | **Stranica svake zemlje:** naslov, opis i kratak tekst na jeziku te zemlje (N1, N2, N5). Tekst nastaje na njemačkom, zatim hr i en, pa svi jezici; upis u bazu, uređivanje u adminu. Naslov u ljusci ne smije se mijenjati običnom zamjenom: React tada pada (pouka iz Sprinta 101), pa ga treba riješiti u kodu igre | C, K čita de / hr / en | O1 |
| **109-03** | **Mapa stranica i oznake jezika** (N3, N4): sve otvorene zemlje u `sitemap.xml`; stranice zemalja međusobno povezane po jeziku i zemlji, `/` kao zadana; na stranicama koje postoje samo jednom krive oznake se brišu. Kosovo dobiva samo jezik `sq`, jer XK nije službena oznaka | C | O2 |
| **109-04** | **Jedan prekidač za tražilice** (N6): samo `wieweit.com`, nikad `test.`; `www` preusmjerava na `wieweit.com`; `robots.txt` prema O3 | C, K domena | O3, O6 |
| **109-05** | **Zaštita od robota i gosti** (N7, N8): račun gosta tek kod izbora zemlje, Turnstile, veće granice za goste i e-poštu | C, K nadzorna ploča | O4, O5 |
| **109-06** | **Baza: preimenovanje umjesto kupnje.** Projekt `wieweit-dev` (8,8 GB, gotovo sve je sadržaj) dobiva naziv `wieweit`. Mijenja se samo naziv; adresa `auth.wieweit.com`, ključevi i kod ostaju. Čišćenje testnih igrača vodi plan izdanja (G1). Prije čišćenja probno vratiti sigurnosnu kopiju (E3) | K naziv, C provjera | – |
| **109-07** | **Gašenje Testmodusa:** secret mora biti `WIEWEIT_TESTMODUS=0`. `supabase/README.md:91` kaže da se obriše, ali kod ga bez vrijednosti smatra uključenim (`functions/fahrt/index.ts:186`). Ispraviti README | K, C | dan otvaranja |
| **109-08** | **Završni pregled cijele igre:** ChatGPT i Claude, odvojeno, svi jezici i zemlje. Pregled 27. 12. prošao je lige i duele na osam jezika; ostali su samo otvoreni. Uključuje brzinu i pristupačnost (Lighthouse, axe) i popis „ne ide ako“ iz dokumenta 49 | C, K (ChatGPT) | sve iznad |

**Odmah nakon otvaranja**

| # | Što | Tko |
|---|---|---|
| **109-09** | ~~Google Search Console i Bing: prijava domene i mape stranica~~ **gotovo 29. 12.**; Google potvrda naziva i logotipa za prijavu računom: logotip `A_Doku/AB_Art/logo-google/wieweit-google-120.png`, na naslovnici dodana poveznica na pravila o privatnosti (Google je traži); **potvrđeno i objavljeno 29. 12.; aplikacija prebačena iz „Testing“ u „In production“** | K uz C |
| **109-10** | Brojanje dolazaka po izvoru: broji Worker, samo dnevni zbroj, bez kolačića i bez Cloudflareove skripte (umjesto N12). **GOTOVO 29. 12.: objavljeno i provjereno uživo (dolazak se broji, osvježavanje i robot ne). Tajna `WIEWEIT_ZONE_GEHEIM` upisana isti dan; prije je nije bilo, pa nisu radile ni vremenske zone igrača (37-05). Pravila o privatnosti: verzija 2 s odlomkom o brojanju posjeta, 39 jezika, objavljeno i provjereno uživo** | K, C |
| **109-11** | Sitnice: stranica 404 na jeziku igrača (N9), opis aplikacije po jeziku (N10), sigurnosna zaglavlja (N11; oprezno zbog Paddlea, Googlea i Applea). **29. 12.: 404 već radi na jeziku igrača; opis aplikacije (`/manifest/<jezik>.webmanifest`) i zaglavlja (`mitSchutz` u `worker/src/index.ts`) objavljeni i provjereni uživo** | C |
| **109-12** | Pravila o pristupačnosti (BFSG): provjeriti vrijedi li izuzeće za najmanje tvrtke | K uz C |

## Izvedeno 28. 12. (109-01, 109-02, 109-03)

- **109-01:** Worker u `/daten/igre.json` označi nacionalnu igru zatvorene zemlje (`zu`). Izbor zemlje, izbornik i prijedlog zemlje je preskaču; naziv ostaje za stare vožnje. `/gb/` i `/gb/reisen/` svima vraćaju 451 s novom porukom i gumbom na izbor zemlje. Kolodvori UK-a i dalje rade zbog KO Europe i IR Britanije, ali ne idu u tražilice.
- **109-02:** naslov, glavna adresa i tekst ispod igre za svaku zemlju; „/“ ima opći tekst i popis svih zemalja. Kod: `worker/src/landseite.ts`, prazni `#landseite` u `web/app/layout.tsx`, vidljivost u `Spiel.tsx` (samo na „Danas“, prije i nakon vožnje).
  Zemlja i kolodvor stoje u prvom padežu („dnevni kviz vlakom: Hrvatska“), jer isti oblik mora raditi na svim jezicima. Današnji polazak i jučerašnja vožnja dolaze iz baze.
- **Tekstovi:** 6 ključeva (`landseite.*`, `gesperrt.land`) na 42 jezika i varijante, upisani u bazu. Napisao Claude, pregledao Sonnet; lb, ga, ka, hy, la i mt nije pregledao izvorni govornik.
- **Nađeno usput:** 12 latinoameričkih zemalja (BO, CR, CU, EC, GT, HN, NI, PA, PY, SV, UY, VE) nije imalo naziv, pa se vidjela šifra. Upisano na 39 jezika.
- **109-03:** mapa stranica ima „/“ i 62 zemlje; KO i IR igre i njihove stranice Reisen nisu u njoj. Svaka zemlja nosi popis svih ostalih po jeziku i zemlji. S ostalih stranica krive oznake de-DE/AT/CH su maknute. Zemlja s više jezika (CH, BE, CA, LU, MT) prijavljena je samo na glavnom jeziku.
- **Pouka o naslovu:** React 19 `<title>` pri pokretanju preuzima, ne uspoređuje, pa ga Worker smije mijenjati; „Lädt …“ i dalje ne.
- **Proba:** lokalna kopija s lažnom bazom igrača, bez Reactovih pogrešaka.
- Tražilice su i dalje isključene (`INDEXIEREN` = 0).

## Izvedeno 28. 12. (109-04)

- **Jedan prekidač:** `INDEXIEREN` u `B_App/worker/wrangler.jsonc`. Vrijedi samo za `wieweit.com`; `test.wieweit.com` ostaje skriven i kad je uključen. Build igre se više ne dira.
- **robots.txt kad je uključeno:** tražilice i pretraga umjetne inteligencije smiju sve; robotima za učenje modela zabranjeno je sve (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, meta-externalagent, Amazonbot, CCBot, Bytespider). To je molba, ne brana: neki je roboti ne poštuju.
- **Google-Extended** ne utječe na Google pretragu, ali osim učenja isključuje i navođenje naših stranica u aplikaciji Gemini. Ako to želimo, briše se jedan naziv u `robots()` (`worker/src/seiten.ts`).
- **www:** Worker trajno preusmjerava na `wieweit.com`, put i upit ostaju.
- **Proba:** lokalno, prekidač 0 i 1, na sve tri domene.

**Provjera nakon objave 28. 12.:** naslovi, jezik, tekst, oznake jezika i UK (451) ispravni; tražilice isključene. Tekst nestaje kad vožnja krene (potvrdio Krešimir 28. 12.).

**Mapa stranica bez kolodvora – popravljeno i objavljeno 28. 12.; uživo provjereno 1200 adresa.** Uživo je imala 187 adresa umjesto 1200: Worker je slao dva upita po igri (oko 186), a Cloudflare na besplatnom planu dopušta 50 po zahtjevu. Nova funkcija `reisen_alle_igre` (samo čita, u bazi) vraća kolodvore i dane svih igara odjednom. Proba: mapa 3 upita i 1200 adresa, popis kolodvora 1, stranica dana 2; podaci jednaki starima za sve 92 igre. Ista greška bila je i na popisu kolodvora i na stranici dana („isti dan u ostalim ligama“).

**Na dan otvaranja (K):**

1. Cloudflare › Worker „wieweit“ › Domains: dodati `wieweit.com` i `www.wieweit.com`.
2. ~~Always Use HTTPS~~ Krešimir uključio 28. 12. za wieweit.com i dabrory.games (oboje provjereno). Kad se doda `wieweit.com`, provjeriti vodi li i `http://wieweit.com` na https.
3. Cloudflare › postavke robota: provjeriti dodaje li Cloudflare svoja pravila ispred našeg robots.txt i blokira li AI robote. Pretraga (Search) mora biti dopuštena.
4. `INDEXIEREN` na `"1"`, pa `npm run deploy` u `B_App/worker`.
5. Otvoriti `https://wieweit.com/robots.txt` i `https://test.wieweit.com/robots.txt`: prvi dopušta, drugi ne.
6. U adminu `Recht.tsx` adresa stranica još vodi na `test.wieweit.com`; promijeniti na `wieweit.com` (C).

## Izvedeno 28. 12. (109-05) – objavljeno 28. 12., zaštita u Supabaseu UKLJUČENA

- **Račun gosta tek kad je zemlja izabrana:** `sitzung()` (`web/lib/server.ts`) novog posjetitelja čeka dok `Spiel.tsx` ne otvori igru (`gastErlauben`). Izbor zemlje sada i na `/hr/` dolazi prije igre, ta je zemlja prva na popisu. Prikaz uvjeta zapisuje se čim gost nastane, na jeziku na kojem su prikazani.
- **Provjera robota:** `web/lib/turnstile.ts`. O5 je predviđao samo goste, ali Supabase uključenu zaštitu traži za svaku prijavu. Zato je ugrađena i u kod e-poštom (dva mjesta) i u prijavu u admin. Google, Apple, potvrda koda i osvježavanje sesije je ne trebaju.
- **Ključ stranice (javan):** `NEXT_PUBLIC_TURNSTILE_SITEKEY` u `web/.env.local` i `TURNSTILE_SITEKEY` u `admin-app/lib/config.ts`. Bez njega se ništa ne učitava i prijava radi kao prije.
- **Zaštita podataka:** novi redak i odlomak o Turnstileu na 39 jezika, u bazi i datotekama (verzija 1). Pregledao Sonnet, 30 ispravaka; manje sigurni az, et, ga, hy, is, ka, la, lb, lt, lv, mt, sq.
- **Proba:** lokalno s lažnim serverom i probnim ključem; prije izbora 0 zahtjeva, nakon izbora jedan račun s provjerom. Kod e-poštom i prijava u admin nisu isprobani.

**Nalaz iz probe 28. 12.:** kod je došao na njemačkom iako je izabrana Hrvatska. Glavni uzrok: u Supabaseu je još bio predložak od 18. 11., samo njemački; višejezični se nije dao spremiti jer je predmet bio duži od dopuštenih 255 znakova. Predmet je sada `WieWeit? - kod`, isti za sve jezike. Uz to je poruka uzimala jezik zapisan u računu. Sada jezik ide uz zahtjev za kod (`codeZiel` u `web/lib/server.ts`), a predložak ga čita prije jezika računa. Dodano i 6 jezika koji su dobivali engleski (az, ca, hy, ka, lb, ru; bez pregleda izvornog govornika). Čeka: **Isprobano 28. 12.: kod stiže na hrvatskom.** Gmail je hrvatsku poruku prikazao kao englesku (sam pogađa jezik), pa je u oba predloška dodana oznaka `lang`; K ih još jednom zalijepi. Ime pošiljatelja u SMTP postavkama još je „Wie weit?“, treba „WieWeit?“.

**Uključeno 28. 12.** (Supabase › Authentication › Attack Protection). K isprobao prijave, sve radi; izvana provjereno: zahtjev za kod bez provjere Supabase odbija (`captcha_failed`).

**Koraci, točno ovim redom (K); svi gotovi 28. 12.:**

1. ~~Cloudflare › Turnstile~~ napravljeno 28. 12.: widget `wieweit`, domena `wieweit.com` (vrijedi i za poddomene), način **Managed**. Ključ stranice (Site Key) dati Claudeu; tajni ključ (Secret Key) nikad u chat ni u kod.
2. Ključ stranice upisan 28. 12. (C); u adminu je i zaštitno zaglavlje (`_headers`) dopustilo `challenges.cloudflare.com`. K objavi igru, Worker i admin: `.\deploy.ps1 -Samo web,worker,admin`. **Objavljeno 28. 12.** (verzija 20261228151243); uživo provjereno: prije izbora zemlje nema računa ni zahtjeva za prijavu, Cloudflare prihvaća ključ na našoj domeni.
3. Provjera: novi gost, kod e-poštom, prijava u admin.
4. Tek tada Supabase › Authentication › Attack Protection (Enable Captcha protection): Turnstile, upisati tajni ključ, uključiti. Uključeno prije objave prekida sve prijave. Ako nešto zapne: isti prekidač isključiti.
5. Supabase › Authentication › Rate Limits: gosti po IP adresi s 30 na 300 na sat; prijave i izmjene korisnika po IP adresi s 30 na 100 u 5 minuta; e-pošta 200 na sat. Scaleway nema satnu granicu, zadana mjesečna je 10.000 poruka (veću daje njihova podrška).

## Pripremljeno 28. 12. (109-07)

- README i pravila ispravljeni: secret se stavlja na 0, ne briše se. Danas je na serveru 1.
- Obični igrači Testmodus nemaju ni sada, vrijedi samo za račune s popisa testera. Popis treba isprazniti uz secret, jer igra alate prikazuje prema popisu.
- Gašenje je korak na dan otvaranja (PLAN_Izdanje, G3b).

## Izvedeno 28. 12. (109-13) – zapinjanje Workera, objavljeno i provjereno uživo

- **Nalaz:** uživo, na `test.` i na `wieweit.com`, od 11 istodobnih zahtjeva četiri nisu dobila odgovor ni nakon 14 s. Zapisi Workera: „This promise was created by a request that has since ended, so it can never settle“. Zahtjevi su dijelili isto obećanje (Promise) učitavanja; kad onaj koji učitava završi, ostali čekaju bez kraja.
- **Popravak:** `worker/src/jednom.ts`: ostali samo gledaju je li podatak stigao, a nakon 2,5 s učitaju ga sami. **Pravilo: u Workeru nikad Promise u varijabli modula.** Dok ima starijeg sadržaja, stranica ide odmah, novi se učitava u pozadini. Upiti prema bazi imaju granicu 8 s.
- **Manje podataka:** Worker je pri svakom hladnom pokretanju čitao 22,6 MB. Sada osnovni dio 2,6 MB, a nazive kolodvora (po jeziku) i obrise (po karti) samo kad treba: tablica `worker_daten_dijelovi`, funkcija `worker_daten_dio`, puni ih `worker_daten_osvjezi` (SQL `20261228360000_109_13_worker_daten_dijelovi`, u bazi). `worker_daten()` ostaje dok je objavljen stari Worker.
- **Proba (lokalno, pravi podaci):** prvi zahtjev prekinut, 11 stranica za najviše 1 s; 33 odjednom najduže 0,2 s; sadržaj jednak objavljenom.

## O bazi (109-06)

**Odluka Krešimira 28. 12.: naziv ostaje `wieweit-dev`, ne preimenuje se.** Vidi se samo u Supabaseu; igra, ključevi i prijava ga ne koriste. Pazi: unatoč „dev“ to je jedina i prava baza. 109-08 (Claudeov dio) proveden 28. 12., popravci A1–A8 objavljeni isti dan, B1–B8 popravljeni (čeka objavu igre i Workera), kratke nacionalne liste (C3) dopunjene u bazi, Novi Zeland, Kuba i Island imaju sve tri igre (C1, C2): [109-08_Nalazi_zavrsnog_pregleda.md](109-08_Nalazi_zavrsnog_pregleda.md).

- Veličina 28. 12.: 8.788 MB. Najveće: odgovori i njihovi tekstovi 3,5 GB, duel 3,2 GB, registar šifri 1,1 GB. Podaci igrača nisu među 12 najvećih tablica.
- Druga baza značila bi isti sadržaj dvaput, još jedan projekt za plaćanje i prijenos svega. Bez pravih igrača nema razloga za to.
- **Cijena te odluke:** nakon otvaranja nema odvojene baze za probe. Zato svaka izmjena baze nakon 1. 1. ide najprije u poništenoj transakciji, kao što radimo i sada.
- Oznaka projekta (`fjbgvvpywfjjprdkdnxv`) ostaje u naredbama i nigdje je ne vidi igrač.

## Što je bilo u `ZZ_kasnije/`

| Dokument | Sudbina |
|---|---|
| 41, 42, 49 | zastarjeli; popis „ne ide ako“ iz 49 prelazi u 109-08 |
| 43, 56, 61, 63, 71 | izvedeni; ostaci više nemaju svrhu |
| 48 | riješen odlukom 28. 12. |
| 50, 51 | prelaze u ovaj sprint i u plan izdanja |
| 65-08 | prelazi u 109-08, ali za **sve** jezike, ne samo hr i en |

Datoteke još nisu premještene.
