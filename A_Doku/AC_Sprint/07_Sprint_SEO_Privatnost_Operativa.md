# Sprint 07 — SEO, privatnost, sigurnost i operativa

## Cilj

Pripremiti portal za sigurno javno objavljivanje i svakodnevni rad. Javni sadržaj mora biti pronalaziv i kvalitetan, privatni sadržaj zaštićen, a moderacija i noćna objava operativno održive.

## SEO arhitektura

Indeksabilno:

- `/de/reisen`;
- javne stranice dana `/de/reisen/YYYY-MM-DD`;
- kvalitetne objavljene stranice stanica `/de/bahnhof/{slug}`;
- odabrane uredničke zbirke samo ako imaju stvarnu vrijednost.

Neindeksabilno:

- `/meine-reise` i cijeli privatni Fahrtenbuch;
- prijava, checkout, postavke i moderacija;
- tanki ili nedovršeni predlošci;
- testni dani i parametri poput `?tag=1` u produkciji.

## Tehnički SEO

- kanonski URL za svaki datum i stanicu;
- sitemap podijeljen po vrsti sadržaja i automatski osvježen;
- ispravni statusi 404/410/redirect;
- Open Graph kartice koje ne odaju aktivne odgovore ili osobne podatke;
- strukturirani podaci samo kada odgovaraju vidljivom sadržaju;
- kasniji `hreflang` za DE/AT/CH samo ako stvarno postoje regionalne varijante;
- dobra interna povezanost Reisen ↔ dan ↔ stanica;
- razumni naslovi i opisi, bez masovnog generiranja gotovo jednakih tekstova.

Ne stvarati više tankih domena ili doorway stranica radi umjetnog dosega. Dostupnost se povećava kvalitetnim javnim arhivom na jednom jasnom brendu.

## Zaštita od spoilera

- Današnja javna stranica ne prikazuje odgovore ili distribucije koje pomažu prije završetka relevantnog pitanja.
- Rezultati određenog pitanja mogu se pokazati tek nakon odgovora ili završetka službene igre.
- Previewi, meta-opisi, server HTML i live payload moraju poštovati isto pravilo.
- Jučerašnja stranica može prikazati potpuni odobreni sažetak.

## Privatnost

Napraviti inventar podataka i svrhu svakog polja:

- autentikacijski identitet;
- službene vožnje i odgovori;
- moderacijski podaci;
- glasovi;
- pretplata i prava;
- nužni tehnički logovi;
- agregati.

Za svaku skupinu definirati pravnu osnovu, vrijeme čuvanja, mogućnost izvoza i brisanja. Sirovi odgovori mogu sadržavati osobne podatke koje je igrač sam upisao; zato imaju ograničen pristup, filtriranje i rok čuvanja koji treba potvrditi.

Javno objavljivanje smiješnog odgovora zahtijeva odvojenu odluku o sigurnosti sadržaja. Ne objavljivati račun, e-poštu, IP adresu, interni ID ni kombinaciju koja bi identificirala autora.

## Sigurnost i zloupotreba

- Row Level Security za sve privatne tablice.
- Server-side provjera dnevnog plana i rezultata.
- Rate limiting za predaju, glasanje, prijavu i moderacijske akcije.
- CAPTCHA ili dodatna provjera samo ondje gdje postoji stvarna zloupotreba; anonimnu igru ne opteretiti unaprijed.
- Potpisani webhookovi naplate.
- Tajne samo na serveru.
- Audit za moderatorske odluke i promjene prava.
- Zaštita od XSS-a: korisnički odgovor prikazivati kao tekst, nikad kao HTML.
- Filtriranje URL-ova, kontakata, uvreda i spama prije javne kandidature.

## Operativni ritam

### Nekoliko puta dnevno

- pregled reda novih odgovora;
- praćenje grešaka preračuna;
- provjera starosti najstarijeg `pending` odgovora;
- eskalacija nejasnih kategorija vlasniku sadržaja.

### Nakon ponoći

- zatvaranje glasanja;
- priprema jučerašnje stranice i novih kandidata;
- reconciliation agregata;
- ažuriranje sitemapova;
- provjera dostupnosti javnih i privatnih stranica.

### Tjedno

- pregled odbijenih/čestih nepoznatih odgovora;
- kvaliteta tankih stranica;
- zloupotreba glasanja;
- stanje sigurnosnih kopija i probni restore;
- performanse i trošak baze/live kanala.

## Nadzor i alarmi

Minimalni pokazatelji:

- uspješnost završetka službene vožnje;
- konflikti prva-vožnja po računu/danu;
- kašnjenje moderacije;
- trajanje i greške preračuna;
- odstupanje agregata;
- uspjeh noćne objave;
- greške privatnih prava pristupa;
- dupli/odbijeni glasovi i neuobičajeni uzorci;
- vrijeme odgovora javnih i privatnih stranica;
- neuspjeli webhookovi naplate.

Alarm mora imati vlasnika i kratku uputu što učiniti. Logovi ne smiju sadržavati pune sirove odgovore, tokene ili podatke plaćanja.

## Pristupačnost i izvedba

- Cijeli gameplay, Reisen i glasanje moraju biti upotrebljivi tipkovnicom.
- Stanja, grafikoni i karta trebaju tekstualnu alternativu.
- Boja nije jedini signal službeno/neslužbeno ili zaključano/otključano.
- Javni portal mora dobro raditi na sporijem mobilnom internetu.
- Karte i grafikone učitavati progresivno; osnovni tekst ostaje dostupan bez njih.
- Postaviti mjerljive budžete za JavaScript, slike i ključne web metrike prije lansiranja.

## Pravna i urednička kontrolna lista

- Impressum, Datenschutz i uvjeti korištenja;
- pravila natjecanja/glasanja ako su potrebna;
- uvjeti pretplate, otkazivanje i cijena;
- licence karata, podataka stanica, fotografija i vanjskih činjenica;
- kontakt za prijavu neprikladnog javnog odgovora;
- postupak uklanjanja sadržaja;
- jasno objašnjenje da statistike predstavljaju igru, ne stvarni željeznički promet.

Pravne tekstove ne izmišljati u kodu; prije produkcije trebaju potvrdu kvalificirane osobe za ciljna tržišta.

## Kriteriji prihvaćanja

- Privatne stranice imaju `noindex` i ne ulaze u sitemap.
- Današnji spoiler nije prisutan u HTML-u, meta podacima ni API-ju prije ovlaštenog trenutka.
- Javni sadržaj ima kanonske URL-ove i internu povezanost.
- Postoje politika čuvanja, izvoz i brisanje podataka.
- Moderacija i noćna objava imaju dokumentirane runbookove.
- Alarm za neuspjelu objavu i preračun stvarno je testiran.
- Sigurnosna kopija i povrat podataka probno su izvedeni.
- Osnovna pristupačnost i performanse prolaze dogovorene pragove.
