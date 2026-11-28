# 50 — Sprint: SEO, privatnost, sigurnost i operativa

> **Prenumerirano 28. 11. 2026 (odluka Kresimira – svi nedovršeni sprintovi po novom redoslijedu):** 33 → 48 · 34 → 49 · 35 → 50 · 36 → 51; prije njih 43 Apple · 44 višejezičnost · 45 admin · 46 editor · 47 Weiche. Izvodi Claude Code u VS Codeu. U tekstu niže brojevi mogu biti stari.

> **Stanje:** nije započet. Nova verzija od 23. 11. 2026; **stari broj: 07**.
> **28. 11. 2026 (navečer): `auth.wieweit.com` već aktivna** (Supabase Custom Domain na dev projektu, Google OAuth s obje povratne adrese;
> Google pokazuje „Sign in to wieweit.com“). U ovom sprintu ostaje Google **verifikacija brenda** (početna stranica + Datenschutz na wieweit.com, Search Console).
> Izvorni tekst (ChatGPT, 17. 11. 2026) prepisan je doslovno u odjeljku 4; izvornik: `Arhive-Not-Done/07_Sprint_SEO_Privatnost_Operativa.md`.
> Od 17. 11. igra se dosta promijenila – odjeljak 2 nabraja što znam da više ne vrijedi. **Prije početka proći cijeli dokument s Kresimirom.**

## 1. Cilj
Pripremiti igru za sigurno javno objavljivanje i svakodnevni rad: javni sadržaj pronalaziv, privatni zaštićen, moderacija i noćna objava održive.
Ovo je, zajedno sa Sprintom 36, prvi izlazak na internet („ne žurimo online“ – odluka Kresimira 23. 11.).

## 2. Što se promijenilo od 17. 11. (izvorni tekst to ne zna)
- **Glasanje je uklonjeno** (19. 11.) – sve stavke o glasanju otpadaju.
- **`/meine-reise` ne postoji** – vlastita vožnja je okvir „Deine Fahrt“ na stranici dana (19. 11.).
- **Javne stranice već slaže Cloudflare Worker** (`/de/reisen/*`, `/de/bahnhof/*`, `/de/regio/…`, sitemap, robots) – Sprintovi 04, 16 i 17.
- **Google tek nakon prvog Tagesdreiecka** (`INDEXIEREN="1"`).
- **Bez AdSensea**; prihod su sponzori na vozilima s oznakom „Anzeige“ (Sprint 23) i partnerske poveznice.
- **Javno po pitanju samo najčešći odgovori** – to je i zaštita od odavanja odgovora.
- **E-pošta samo kad mora** (kod za prijavu).
- **Novo od tada:** Regio lige, Freundesligen, Duell, Bahnpunkte i Erfolge, statistika, zvuk – popis podataka za privatnost mora ih obuhvatiti.
- **Pretplata:** 3,99 € mjesečno ili 29,99 € godišnje, proba 14 dana, otkaz jednim klikom; Regio lige besplatne uz prijavu. Što Abo još nudi (F3) nije odlučeno.

## 3. Dodano iz procjene UI/UX i revizije (23. 11.)
- **D5:** Impressum nedostaje.
- **K5:** testni dan „16. November · Tag 909“ očistiti prije objave.
- **H2 – brzina,** mjeriti na buildu za objavu. Pragovi (prijedlog iz revizije, umjesto općeg „ispod 200 ms“):
  glavni sadržaj (LCP) ≤ 2,5 s · odziv na dodir (INP) ≤ 200 ms · pomicanje sadržaja (CLS) ≤ 0,1 – na 75. percentilu stvarnih posjeta,
  mobitel i računalo odvojeno. Prije objave postoje samo laboratorijska mjerenja (Lighthouse); INP se bez stvarnih dodira ne može izmjeriti.
- **Lighthouse i axe** na buildu za objavu (brzina, automatska pristupačnost) – iz procjene, „što još nedostaje“.
- **BFSG** (zakon o pristupačnosti, vrijedi od 28. 6. 2025.): provjeriti vrijedi li izuzeće za najmanje tvrtke (prema reviziji: manje od 10 zaposlenih
  i do 2 mil. € prometa ili bilance) za stvarni pravni oblik i vrstu usluge. Pravna provjera – Claude nije pravnik.
- **Pravni tekstovi na kraju**, kad je sve ostalo gotovo (odluka Kresimira).
- **Token Cloudflare Web Analytics** (Sprint 22 ga je pripremio praznog).

## 4. Izvorni tekst (ChatGPT, 17. 11. 2026) – doslovno
Naslov izvornika: „Sprint 07 — SEO, privatnost, sigurnost i operativa“.

### Cilj

Pripremiti portal za sigurno javno objavljivanje i svakodnevni rad. Javni sadržaj mora biti pronalaziv i kvalitetan, privatni sadržaj zaštićen, a moderacija i noćna objava operativno održive.

### SEO arhitektura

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

### Tehnički SEO

- kanonski URL za svaki datum i stanicu;
- sitemap podijeljen po vrsti sadržaja i automatski osvježen;
- ispravni statusi 404/410/redirect;
- Open Graph kartice koje ne odaju aktivne odgovore ili osobne podatke;
- strukturirani podaci samo kada odgovaraju vidljivom sadržaju;
- kasniji `hreflang` za DE/AT/CH samo ako stvarno postoje regionalne varijante;
- dobra interna povezanost Reisen ↔ dan ↔ stanica;
- razumni naslovi i opisi, bez masovnog generiranja gotovo jednakih tekstova.

Ne stvarati više tankih domena ili doorway stranica radi umjetnog dosega. Dostupnost se povećava kvalitetnim javnim arhivom na jednom jasnom brendu.

### Zaštita od spoilera

- Današnja javna stranica ne prikazuje odgovore ili distribucije koje pomažu prije završetka relevantnog pitanja.
- Rezultati određenog pitanja mogu se pokazati tek nakon odgovora ili završetka službene igre.
- Previewi, meta-opisi, server HTML i live payload moraju poštovati isto pravilo.
- Jučerašnja stranica može prikazati potpuni odobreni sažetak.

### Privatnost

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

### Sigurnost i zloupotreba

- Row Level Security za sve privatne tablice.
- Server-side provjera dnevnog plana i rezultata.
- Rate limiting za predaju, glasanje, prijavu i moderacijske akcije.
- CAPTCHA ili dodatna provjera samo ondje gdje postoji stvarna zloupotreba; anonimnu igru ne opteretiti unaprijed.
- Potpisani webhookovi naplate.
- Tajne samo na serveru.
- Audit za moderatorske odluke i promjene prava.
- Zaštita od XSS-a: korisnički odgovor prikazivati kao tekst, nikad kao HTML.
- Filtriranje URL-ova, kontakata, uvreda i spama prije javne kandidature.

### Operativni ritam

#### Nekoliko puta dnevno

- pregled reda novih odgovora;
- praćenje grešaka preračuna;
- provjera starosti najstarijeg `pending` odgovora;
- eskalacija nejasnih kategorija vlasniku sadržaja.

#### Nakon ponoći

- zatvaranje glasanja;
- priprema jučerašnje stranice i novih kandidata;
- reconciliation agregata;
- ažuriranje sitemapova;
- provjera dostupnosti javnih i privatnih stranica.

#### Tjedno

- pregled odbijenih/čestih nepoznatih odgovora;
- kvaliteta tankih stranica;
- zloupotreba glasanja;
- stanje sigurnosnih kopija i probni restore;
- performanse i trošak baze/live kanala.

### Nadzor i alarmi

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

### Pristupačnost i izvedba

- Cijeli gameplay, Reisen i glasanje moraju biti upotrebljivi tipkovnicom.
- Stanja, grafikoni i karta trebaju tekstualnu alternativu.
- Boja nije jedini signal službeno/neslužbeno ili zaključano/otključano.
- Javni portal mora dobro raditi na sporijem mobilnom internetu.
- Karte i grafikone učitavati progresivno; osnovni tekst ostaje dostupan bez njih.
- Postaviti mjerljive budžete za JavaScript, slike i ključne web metrike prije lansiranja.

### Pravna i urednička kontrolna lista

- Impressum, Datenschutz i uvjeti korištenja;
- pravila natjecanja/glasanja ako su potrebna;
- uvjeti pretplate, otkazivanje i cijena;
- licence karata, podataka stanica, fotografija i vanjskih činjenica;
- kontakt za prijavu neprikladnog javnog odgovora;
- postupak uklanjanja sadržaja;
- jasno objašnjenje da statistike predstavljaju igru, ne stvarni željeznički promet.

Pravne tekstove ne izmišljati u kodu; prije produkcije trebaju potvrdu kvalificirane osobe za ciljna tržišta.

### Kriteriji prihvaćanja

- Privatne stranice imaju `noindex` i ne ulaze u sitemap.
- Današnji spoiler nije prisutan u HTML-u, meta podacima ni API-ju prije ovlaštenog trenutka.
- Javni sadržaj ima kanonske URL-ove i internu povezanost.
- Postoje politika čuvanja, izvoz i brisanje podataka.
- Moderacija i noćna objava imaju dokumentirane runbookove.
- Alarm za neuspjelu objavu i preračun stvarno je testiran.
- Sigurnosna kopija i povrat podataka probno su izvedeni.
- Osnovna pristupačnost i performanse prolaze dogovorene pragove.

## 5. Pravila izvedbe
Kao svaki sprint: prije početka proći otvorena pitanja s Kresimirom (prijedlog nije odluka); kopije prije izmjena u `_tmp`, ništa se ne briše, git i deploy samo Kresimir, bez testiranja bez izričite dozvole; na kraju „Što je ugrađeno“ i testna lista za Kresimira.
