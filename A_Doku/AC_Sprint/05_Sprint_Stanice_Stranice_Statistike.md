# Sprint 05 — Javne stranice stanica i statistike prolaska

## Cilj

Za svaku relevantnu stanicu stvoriti trajnu, korisnu i indeksabilnu stranicu koja spaja stabilan sadržaj o stanici s dnevnim agregatima nastalim iz službenih vožnji. Stranica mora biti vrijedna i kad stanica toga dana nije jedna od tri istaknute.

## Odluke Kresimira (19. 11. 2026)

Imaju prednost pred prijedlozima u ostatku dokumenta.

1. **Stranicu dobiva svih 81 stanica mreže odmah** (katalog; na njih vode stranice dana, Heimatbahnhof, popis). **U Google ide samo stanica koja je barem jednom bila u dnevnom trokutu (zatvoren dan) i ima opis**; ostale `noindex` dok se ne popune.
2. **URL `/de/bahnhof/{slug}/`**, slug = interni ID (`_` → `-`), npr. `/de/bahnhof/frankfurt-oder/`. Riječ „Bahnhof“ za sve, i za mjesta poput Sylta ili Zugspitze (svijet igre).
3. **Opis u prvoj verziji:** postojeći zabavni tekst i pozdrav + činjenice iz naših podataka (savezna zemlja, susjedi u mreži, tip, površina polja); **za 30 stanica bez teksta Claude piše tekstove u istom stilu, Kresimir odobrava** (YAML). **Poveznica na Wikipediju** već u prvoj verziji. Bez vanjskih brojki u prvoj verziji.
   - **Kasnije (05f): zanimljivosti i slike.** Slike samo s Wikimedia Commonsa pod slobodnom licencom, uz autora, licencu i poveznicu (spremaju se kod nas, smanjene; bez ljudi na slikama). Zanimljivosti vlastitim riječima; brojke s izvorom i datumom (Wikidata).
   - **Reklame: ne Google AdSense, nego prodaja partnerskih poveznica** (npr. smještaj, vlak do grada) – „vidjet ćemo“, odlučuje se uz monetizaciju.
4. **Statistika iz igre, odvojeno:** koliko puta u trokutu · polazište · cilj · „durchfahren“ (vlak ušao u polje stanice) · Endstation. **„Prvo osvajanje“ izbačeno** iz prve verzije. Napomena „Zahlen aus dem Spiel – keine Fahrgastzahlen der Bahn“. Isti pragovi kao Reisen (ispod 5 → „<5“).
5. **Lokalna pitanja:** samo ona koja su se već pojavila na zatvorenom danu, s 5 najčešćih odgovora i poveznicom na dan; neiskorištena nikad.
6. **Heimatbahnhof:** na stranici stanice „N Fahrgäste haben hier ihren Heimatbahnhof“ (zbirno, ispod 5 „<5“); na stranici Fahrgast poveznica na vlastiti Heimatbahnhof.
7. **Popis i poveznice:** `/de/bahnhof/` sve stanice po saveznim zemljama; na stranici dana imena stanica su poveznice; na `/de/reisen/` „Bahnhöfe“; na stranici stanice „Heute im Tagesdreieck – jetzt spielen“ bez pitanja.
8. **Tehnika kao 04c/04f:** funkcije u bazi s pragovima, Worker slaže HTML, cache 1 h; brojke uživo iz vožnji (kasnije noćna tablica ako zatreba).

## Plan provedbe (19. 11. 2026)

| Korak | Što |
|---|---|
| **05a – sadržaj** | 30 novih tekstova (Claude piše, Kresimir odobrava), naslovi Wikipedia članaka (`wikipedia:` u `orte.yaml` samo gdje se razlikuje od imena), mjesta za kasnije slike/zanimljivosti |
| **05b – baza** | `bahnhof_seite(id)`: dani u trokutu (zatvoreni, poveznice), polazište/cilj/durchfahren/Endstation, broj Heimatbahnhof fahrgasta, lokalna pitanja koja su se već pojavila s top 5; `bahnhof_liste()` za popis i indeksiranje; pragovi kao 04c |
| **05c – Worker** | `/de/bahnhof/` i `/de/bahnhof/{slug}/` (tekst, pozdrav, karta sa susjedima, Heute im Tagesdreieck, statistika s napomenom, dani, lokalna pitanja, Wikipedia); indeksirano tek nakon prvog trokuta; sitemap; poveznice sa stranica dana i `/de/reisen/` |
| **05d – igra** | Fahrgast: poveznica na vlastiti Heimatbahnhof |
| **05e – dokumentacija** | upute, popis za ručni test |
| **05f – slike i zanimljivosti** (kasnije) | Commons slike s atribucijom, zanimljivosti iz Wikidate s datumom |

## Stanje provedbe

| Korak | Stanje | Datum |
|---|---|---|
| 05a – sadržaj | ✅ 30 novih tekstova (nacrt Claude, čeka odobrenje Kresimira) → svih 81 ima tekst; `wikipedia:` u `orte.yaml` (Lindau, Oldenburg); `pruefen` 0 grešaka | 19. 11. 2026 |
| 05b – baza | ✅ `bahnhof_seite`, `bahnhof_liste`; provjereno na lokalnom Postgresu 16 (sve migracije redom + testni podaci) | 19. 11. 2026 |
| 05c – Worker | ✅ `/de/bahnhof/`, `/de/bahnhof/{slug}/` (kanonski slug, 404 za nepoznat), poveznice sa stranica dana i `/de/reisen/`, sitemap; provjereno u kontejneru (snimke) | 19. 11. 2026 |
| 05d – igra | ✅ Fahrgast: poveznica „Bahnhofsseite“ uz Heimatbahnhof | 19. 11. 2026 |
| 05e – dokumentacija | ✅ `supabase/README.md`, `worker/README.md`, ovaj dokument | 19. 11. 2026 |
| 05f – slike i zanimljivosti | ⏳ kasnije | |

**Ručni test (Kresimir):** migracija 05b u SQL Editoru → `npm run build` u `web/` → `npm run dev` u `worker/` →
`/de/bahnhof/` (81 stanica po zemljama, 🎫 današnje) · stanica u današnjem trokutu („Heute im Spiel“) · stanica koja je bila
u trokutu (dan u popisu, statistika) · stanica bez igre (prazna statistika „<5“, tekst „noch nicht im Tagesdreieck“) ·
`/de/bahnhof/Frankfurt_Oder` → preusmjerenje na `/de/bahnhof/frankfurt-oder/` · poveznice stanica na stranici dana ·
Fahrgast: „Bahnhofsseite“ uz Heimatbahnhof (radi na localhost:8787) · tekstovi novih 30 stanica (i u igri, oblačić).

## URL i identitet stanice

Preporučeni oblik je `/de/bahnhof/{stabilni-slug}`. Slug mora biti stabilan i vezan uz interni ID stanice. Promjena prikaznog imena ne smije stvoriti duplikat; stari slug dobiva trajno preusmjerenje. Stanice istog imena razlikovati službenim identifikatorom/regijom, ne slučajnim sufiksom.

## Dvije vrste podataka

### Stabilan urednički sadržaj

- ime, mjesto, savezna zemlja/kanton/država;
- geografska pozicija i položaj u mreži;
- kratki opis prilagođen tonu igre;
- lokalna pitanja i zanimljivosti;
- susjedne stanice i tipične veze iz vlastitih mrežnih podataka;
- izvori/licence za sve vanjske činjenice.

### Dinamički agregati

- koliko puta je stanica bila istaknuta;
- koliko puta je odabrana kao polazište ili cilj;
- koliko je službenih vožnji prošlo kroz nju;
- koliko je puta bila završna stanica rezultata;
- broj prvih osobnih osvajanja prikazan samo zbirno;
- popularni prethodni i sljedeći segmenti;
- promet po danu i povijest pojavljivanja;
- vozila, polja ili pitanja povezana sa stanicom gdje imaju smisla;
- poveznice na javne dnevne stranice na kojima je bila jedna od tri stanice.

`Prolazak` nije isto što i `polazište`, `odredište` ili `završna stanica`. Te događaje čuvati i prikazivati odvojeno.

## Događaji stanice

Iz službene putanje izvesti tipizirane događaje:

- `featured` — stanica je dio dnevnog trokuta;
- `origin` — igrač je od nje krenuo;
- `destination` — igrač ju je izabrao kao cilj;
- `passed_through` — službena ruta ju je prošla bez početka/cilja;
- `result_end` — rezultat igre završio je na toj stanici;
- `first_conquest` — igrač ju je prvi put osvojio, samo zbirno za javnost.

Jedna vožnja ne smije dvaput povećati isti događaj zbog tehničkog ponavljanja ili preračuna. Replay ne stvara događaj.

## Predloženi sadržaj stranice

1. Zaglavlje: ime, regija, mala karta.
2. `Heute im Spiel?` — ako je istaknuta, veza u današnju igru bez spoilera.
3. Sažetak uloge u mreži i kratka zanimljivost.
4. `Wie Weit?-Statistik`: jasno označene zbirne brojke.
5. Povijest dnevnih putovanja s vezama na Reisen datume.
6. Najčešći smjerovi prema/od stanice.
7. Lokalna pitanja i priznati zanimljivi odgovori, bez otkrivanja aktivnog pitanja prije igranja.
8. Susjedne ili sadržajno povezane stanice.
9. Metodologija i vrijeme zadnjeg ažuriranja.

## Pravila privatnosti i kvalitete

- Ne objavljivati pojedinačni odgovor ili putovanje bez zasebnog javnog odobrenja.
- Za rijetke kombinacije primijeniti prag minimalnog uzorka.
- Ne prikazivati preciznu osobnu povijest posjeta.
- Razlikovati igračku statistiku od stvarnog željezničkog prometa; nikada je ne nazvati službenom statistikom putnika.
- Ne generirati tanke stranice samo radi SEO-a. Ako nema dovoljno sadržaja, objaviti osnovni koristan predložak ili privremeno `noindex` dok se ne ispuni prag.
- Vanjske činjenice moraju imati izvor i provjerljiv datum.

## Generiranje i osvježavanje

- Stabilan sadržaj gradi se pri objavi sadržaja.
- Agregati se osvježavaju nakon preračuna i noćnim reconciliationom.
- Javni cache smije kasniti kratko, ali mora imati verziju/vrijeme.
- Sitemap uključuje samo kanonske, objavljene stranice.
- Brisanje/objedinjavanje stanice mora imati plan preusmjerenja i migracije agregata.

## Testovi

- Jedna službena ruta stvara točne origin/destination/pass-through događaje.
- Obrnuti smjer daje ispravne prethodne/sljedeće segmente.
- Preračun zamjenjuje stare događaje bez dvostrukog brojanja.
- Replay ne mijenja stranicu.
- Stanica s istim imenom u drugoj regiji ima drugi stabilni ID i kanonski URL.
- Slug promjena daje 301/308 prema kanonskom URL-u.
- Stranica bez dovoljno podataka ne objavljuje osjetljiv rijedak presjek.
- Linkovi prema dnevnim stranicama i natrag rade.
- Strukturirani podaci odgovaraju vidljivom sadržaju.

## Kriteriji prihvaćanja

- Sve tri dnevne stanice imaju funkcionalne javne stranice.
- Prolazne stanice ulaze u statistike bez potrebe da ih se dnevno opisuje.
- Statistike se računaju samo iz službenih vožnji.
- Stranica jasno objašnjava da su brojke iz igre.
- Ne postoje javni osobni identifikatori.
- Postoji sadržajna i tehnička granica koja sprječava masovno objavljivanje bezvrijednih tankih stranica.

## Izvan opsega

U prvoj verziji ne uvoditi zasebnu trajnu stranicu za svaki par/rutu. Dnevne stranice i stranice stanica daju dovoljnu strukturu. Trajne rute razmotriti tek kad podaci pokažu stvarnu korisnost.
