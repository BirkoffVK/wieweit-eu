# Sprint 05 — Javne stranice stanica i statistike prolaska

## Cilj

Za svaku relevantnu stanicu stvoriti trajnu, korisnu i indeksabilnu stranicu koja spaja stabilan sadržaj o stanici s dnevnim agregatima nastalim iz službenih vožnji. Stranica mora biti vrijedna i kad stanica toga dana nije jedna od tri istaknute.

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
