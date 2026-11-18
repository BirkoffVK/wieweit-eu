# Sprint 04 — Reisen, jučerašnji dan i glasanje

## Cilj

Zamijeniti privremeni Stammtisch glavnim odjeljkom `Reisen` te automatski objaviti javnu stranicu svakog dana, privatnu osobnu stranicu i glasanje za najsmješnije odgovore jučerašnjeg dana („Perle des Tages“; u pravilu krivi odgovori).

## Informacijska arhitektura

### `/de/reisen`

Početna stranica Reisen sadrži:

- današnji trokut i ulaz u igru;
- istaknutu karticu `Gestern unterwegs`;
- osobni današnji/jučerašnji rezultat ako postoji;
- posljednja putovanja;
- ulaz u arhivu po datumu;
- ulaz u katalog stanica;
- zanimljive odgovore i aktualno glasanje.

### `/de/reisen/YYYY-MM-DD`

Javna, indeksabilna i trajna stranica cijele aplikacije za određeni dan. Ne prikazuje pojedinačni identitet.

### `/de/reisen/YYYY-MM-DD/meine-reise`

Privatna stranica određena sesijom. Nema korisničkog ID-a u URL-u. Mora imati `noindex`, privatno cacheiranje i provjeru prava na serveru.

## Javna dnevna stranica

Stranica za jučer treba sadržavati samo podatke koji su dovoljno stabilni i sigurni:

1. datum, tri istaknute stanice i karta trokuta;
2. tri para ruta i šest mogućih smjerova;
3. broj službenih vožnji i raspodjela izbora;
4. Hinfahrt/Rückfahrt pokazatelje;
5. najčešće odgovore;
6. najrjeđe priznate odgovore uz prag anonimnosti;
7. moderirane najsmješnije odgovore (kandidate i pobjednika „Perle des Tages“);
8. najčešće završne stanice, polja ili vozila ako ne otkrivaju pojedinca;
9. poveznice na tri stanice;
10. vrijeme posljednjeg preračuna i napomenu da se podaci mogu naknadno korigirati.

**Javno se nikad ne pokazuje tko je gdje putovao – svatko vidi isključivo svoje dionice; javno samo zbirni podaci** (odluka Kresimira 18. 11. 2026).

Za vrlo male uzorke ne prikazivati rijedak odgovor ili precizan presjek koji se može povezati s osobom. Definirati prag, npr. najmanje 5 službenih pojavljivanja za detaljni presjek; konkretan prag potvrditi pravno i produktno.

## Privatna osobna stranica

Za službenu vožnju prikazati:

- polazište, odredište i putanju;
- odgovore i status priznanja;
- rezultat prije/poslije eventualnog preračuna;
- osvojena polja, prijeđene stanice, vozilo i završnu stanicu;
- Hinfahrt i Rückfahrt kao jednu cjelinu;
- usporedbu s agregatom bez otkrivanja drugih igrača;
- osobne smiješne odgovore, primljene glasove i pobjede;
- jasnu oznaku `offizielle Fahrt`.

Ako nije igrao, ne izmišljati praznu vožnju; ponuditi javni pregled dana. Replay se ne prikazuje.

## Glasanje za najsmješnije odgovore

**Naziv u igri: „Perle des Tages“** – pobjednik glasanja (odluka Kresimira 18. 11. 2026). Kandidati su uglavnom krivi odgovori odobreni kao sigurni; smije se glasati za vlastiti odgovor, jedan glas po danu (odluke 17. 11. 2026).

### Izvor kandidata

Kandidat mora:

- potjecati iz prve službene dnevne igre;
- biti odgovor jučerašnjeg dana **koji nije bio na našem popisu**; od tih je smiješan svaki koji moderator tako procijeni (odluka Kresimira 18. 11. 2026). Neki mogu biti i naknadno priznati – doraditi kad igra zaživi. U pravilu je to krivi odgovor, npr. „Papa“ za lik iz Gospodara prstenova ili „Makarska“ za hrvatski grad na S koji nije na moru. Ne mora biti prihvaćen kao točan;
- proći zasebno moderatorsko odobrenje za javnu objavu (*odluka Kresimira 17. 11. 2026*);
- biti siguran, bez osobnih podataka, reklame, mržnje i identifikacijskih elemenata;
- pripadati jučerašnjem datumu prije zaključavanja liste kandidata.

### Glas

- **Jedan glas po identitetu i danu** (odluka Kresimira 17. 11. 2026).
- Baza nameće jedinstvenost glasa, ne samo preglednik.
- Korisnik ne smije moći glasati nakon zatvaranja.
- **Smije se glasati i za vlastiti odgovor** (odluka Kresimira 17. 11. 2026).
- Brojač može biti približno live, ali autoritativan je zapis baze.

### Zatvaranje

Glasanje traje tijekom dana +1 i zatvara se u ponoć prema službenoj vremenskoj zoni igre. Pobjednik i konačni broj glasova postaju trajni dio javne stranice. Neriješen rezultat mora imati unaprijed definirano pravilo, npr. zajednički pobjednici ili ranije odobren kandidat; preporuka su zajednički pobjednici radi transparentnosti.

### Osobne statistike

Voditi odvojeno:

- broj korisnikovih odgovora koji su proglašeni smiješnima/uvršteni;
- ukupan broj primljenih glasova;
- broj dnevnih pobjeda.

Ne spajati ova tri značenja u jedan nejasan brojač.

## Dnevni posao objave

Nakon ponoći:

1. zatvoriti prethodno glasanje;
2. zamrznuti pobjednike;
3. izgraditi ili osvježiti jučerašnju javnu stranicu;
4. pripremiti kandidate za novo glasanje;
5. provjeriti agregate i minimalne pragove;
6. ažurirati sitemap i Reisen arhivu;
7. zabilježiti uspjeh ili alarmirati operatera.

Objava mora biti ponovljiva bez duplikata.

## UI i ton

Reisen ne smije izgledati kao suhi admin izvještaj. Tri stanice čine priču dana. Koristiti kartu, kratke činjenice, zanimljive odgovore i jasan prijelaz između `Heute`, `Gestern` i arhive. Igra ostaje najistaknutija akcija.

## Testovi i prihvaćanje

- Javni URL radi bez prijave i ne sadrži privatni ID ili sirovi neodobren odgovor.
- Privatni URL za dvije različite sesije vraća različite osobne podatke bez promjene URL-a.
- Neovlašteni pristup tuđoj vožnji nije moguć.
- Danas i jučer osobno su besplatni.
- Kandidat iz replaya ili odgovor bez odobrenja „Lustig – darf öffentlich“ ne može u glasanje (status točnosti nije važan).
- Dupli glas odbija baza.
- Ponoćni posao je idempotentan i ispravno rješava ljetno/zimsko vrijeme.
- Naknadni preračun osvježava statistike, ali ne mijenja zatvoren popis/pobjednika glasanja.
- `Stammtisch` je uklonjen iz glavne navigacije ili preusmjeren na Reisen.
- Prazna, mala i vrlo velika dnevna populacija imaju smislen prikaz.

## Izvan opsega

Kompletna naplata i sve trajne stranice stanica. Reisen može najprije koristiti ograničeni skup kartica, ali URL i podatkovni ugovor moraju biti konačno oblikovani.
