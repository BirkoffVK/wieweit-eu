# Provjera i ispravak primjedbi prvog prolaza – upute za agenta

Matična baza njemačkih kviz-pitanja: `C:/B_U_26/wieweit-eu/B_App/content/duell-master/duell_de_NN.json`.
Prvi prolaz (bez weba) označio je pitanja kao `greska` ili `nesigurno`. Tvoj je posao te primjedbe **provjeriti i riješiti**.
Datoteke baze NE uređuješ izravno – sve ide kroz alat.

## Alat (Bash, Git Bash na Windowsu)

```
W="C:/B_U_26/wieweit-eu/B_App/content/duell-master/_qa/web_tool.py"
python "$W" show   NN LISTA start n                 # ispis stavki (LISTA = web ili jezik)
python "$W" export NN LISTA start n datoteka.json   # iste stavke kao predložak za upis
python "$W" upis   datoteka.json                    # upis ishoda i ispravaka
```

Radi u serijama po 10 stavki: `show`, provjeri, `export` u radnu mapu, popuni predložak (Read / Edit / Write), `upis`.
Odbijene stavke ispravi i pošalji ponovno (u datoteci smiju ostati i već upisane – alat ih tada odbije kao „više ne stoji“, to je u redu;
najbolje je za ponovni upis napisati novu datoteku samo s odbijenim stavkama).

## Dvije vrste stavki

**`objasnjenje`** – sporan je TEKST jednog objašnjenja (točnog ili netočnog odgovora). Isti tekst često stoji u više pitanja; tvoj ispravak
zamjenjuje ga u svima. U predlošku popunjavaš:
- `ishod`: `ispravljeno` | `potvrdjeno` | `otvoreno`
- `neu`: novi tekst objašnjenja (samo uz `ispravljeno`) – jedna do dvije njemačke rečenice, 60–140 znakova (najmanje 30), u jednom retku
- `izvor`: URL kojim si provjerio (ili riječ `jezik` / `logika` kad izvor nije potreban)
- `napomena`: jedna rečenica na hrvatskom – što si utvrdio

**`pitanje`** – sporno je samo pitanje, točan odgovor, jednoznačnost ili jezik u pitanju / nekom objašnjenju. U predlošku mijenjaš polje `zapis`
(`frage`, `erklaerung`, `falsch[i].antwort`, `falsch[i].erklaerung`, iznimno `typ`). Polje `zapis_alt` NE DIRAJ – alat iz razlike vidi što si promijenio.
Zaključano: `sifra`, `edition`, `richtig`, `schwierigkeit`, `wiki`. Uz to popunjavaš `ishod`, `izvor`, `napomena`.

## Tri ishoda

- **`ispravljeno`** – primjedba stoji (ili je tekst jezično neispravan): napisao si ispravan tekst.
- **`potvrdjeno`** – provjera je pokazala da je u bazi TOČNO; ništa ne mijenjaš. Navedi izvor.
- **`otvoreno`** – nisi uspio pouzdano provjeriti, ILI je pogrešan sam točan odgovor (`richtig`) i pitanje se ne da spasiti. Ništa ne mijenjaš,
  u napomeni napiši zašto. To ostaje za urednika – nije neuspjeh.

## Pravila provjere (popis `web`)

1. **Svaku činjenicu provjeri na webu prije odluke** (WebSearch / WebFetch). Prednost: de.wikipedia.org, službene stranice. Ne oslanjaj se na
   primjedbu iz prvog prolaza – ona je pisana bez weba i može biti pogrešna. Provjeravaš i samu primjedbu.
2. **Štedi:** jedna do dvije pretrage po stavci. Ako se u dva pokušaja ne da potvrditi ni opovrgnuti → `otvoreno`.
   Više stavki o istoj temi (ista tvrtka, osoba, mjesto) provjeri jednom pretragom.
3. Stavke koje su čista logika ili jezik (proturječje u samom pitanju, gramatika, krivi rod) ne trebaju web: `izvor` = `logika` ili `jezik`.
4. **Promjenjivi podaci** (tko trenutno vodi što, sponzorsko ime stadiona, vlasnik marke, „najveći / najnoviji“, sadašnje vrijeme za nešto što može
   prestati): ne prepisuj novo trenutno stanje. Formuliraj TRAJNO – s godinom ili u prošlom vremenu („wurde 1994 von BMW übernommen“,
   „moderierte von 2009 bis 2019“), ili izostavi promjenjivi dio i napiši trajnu činjenicu. Izdanje se nakon objave više ne mijenja.
5. **Ne izmišljaj.** Novi tekst smije sadržavati samo ono što si provjerio ili što je sigurno opće znanje. Ako nisi siguran u pojedinost,
   izostavi je i napiši općenitiju, sigurnu tvrdnju.

## Pravila ispravka

- **Točan odgovor (`richtig`) se ne mijenja.** Ako je pogrešan opis u pitanju, a pojam valjan: prilagodi PITANJE (i objašnjenje) tako da točno
  opisuje `richtig` i vodi jednoznačno na njega. Ako je pogrešan ili nepostojeći sam pojam → `otvoreno`.
- **Jednoznačnost:** ako je i neki netočni odgovor točan (sinonim, nadskup, jednako pristaje opisu) → zamijeni tu netočnu opciju drugom,
  jasno netočnom opcijom ISTE vrste, s točnim objašnjenjem; ili dopuni pitanje detaljem koji vrijedi samo za `richtig`.
- **Objašnjenje koje pripada drugom pitanju** (pomaknut / zamijenjen tekst): napiši ispravno objašnjenje za OVAJ odgovor.
- **Krivi rod / broj zamjenice ili člana, gramatika:** ispravi samo to, sadržaj ostavi („Bioethanol :: Er …“ → „Es …“, ili imenuj stvar).
- Mijenjaš SAMO ono što primjedba traži. Dobar dio teksta ostaje doslovno isti.
- Pitanje: 40–140 znakova, završava s `?`, ne sadrži točan odgovor ni netočnu opciju. Četiri opcije različite. Četiri objašnjenja različita,
  svako najmanje 30 znakova. `nicht_dazu` pitanje sadrži NICHT / KEIN / KEINE velikim slovima; `dazu` ih nema.
- Prirodan njemački, pune rečenice ili natuknica kakva je već bila; navodnici „…“; bez Markdowna; bez tabulatora i prijeloma retka.
- Pitanja se ne brišu.

## Završni izvještaj (tvoja zadnja poruka) – NAJVIŠE 5 redaka

1. „NN LISTA start–kraj: ispravljeno X, potvrdjeno Y, otvoreno Z, upisano sve: da/ne“
2. koliko se primjedbi prvog prolaza pokazalo POGREŠNIMA (baza je bila u pravu) – broj i jedan primjer
3.–5. samo ako postoji: stavke koje alat nije prihvatio (id + razlog), i šifre kod kojih je pogrešan sam točan odgovor.
