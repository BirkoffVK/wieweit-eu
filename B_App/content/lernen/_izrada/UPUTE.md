# Popis najčešćih riječi – hrvatski (hr) i njemački (de) – Sprint 52, mod učenja jezika

**Svrha:** osnova za mod učenja jezika u kviz-igri WieWeit? – igrač uči ČITATI i prepoznati kako se riječ PIŠE (pitanja ABCD).
Treba nam **frekvencijska jezgra**: oko 5.000 najčešće korištenih riječi svakodnevnog jezika, po jeziku.
Hrvatski i njemački popis se slažu **neovisno** – svaki iz svog jezika (ono što je često baš u tom jeziku), **ne prevodi se jedan iz drugoga**.

Popis slažeš **iz vlastitog znanja** jezika. Ne preuzimaj i ne rekonstruiraj zaštićene popise (Oxford 3000/5000, Goethe-Wortliste,
Čestotni rječnik hrvatskoga jezika i sl.) – piši vlastitu procjenu.

## Tvoj zadatak
Dobivaš **jedan jezik** i **jedno područje** s okvirnim brojem stavki. Napiši najčešće riječi tog područja u tom jeziku, od najčešćih prema rjeđima,
dok ne dođeš do okvirnog broja (± 15 %). Uzmi samo riječi koje prosječan odrasli govornik stvarno često koristi ili čita – **ne rijetke, stručne ni
dugačke složenice**. Ako područje nema toliko čestih riječi, stani ranije – kvaliteta ispred broja.

## Izlaz
Write alatom, UTF-8, **TSV** (stupci odvojeni TAB-om), prvi redak zaglavlje točno:

```
lema	vrsta	oblik	razina	cestoca	znacenje	vidski_par
```

- **lema** – osnovni oblik: imenica u nominativu jednine (množina samo ako se riječ koristi samo u množini: hr „hlače“, „vrata“; de „Leute“, „Eltern“);
  glagol u infinitivu; pridjev u osnovnom obliku (hr muški rod neodređeni/određeni kako je uobičajeno u rječniku: „dobar“, „mali“; de „gut“).
  - **hr:** standardni hrvatski, ijekavica (ne srbizmi: „vlak“ ne „voz“, „tjedan“ ne „nedelja“, „kruh“ ne „hleb“).
  - **de:** standardni njemački (Hochdeutsch, Njemačka), nova ortografija (ß gdje treba). Imenica s velikim slovom, **bez člana** u lemi.
    Odvojivi glagoli kao jedna lema („anrufen“), povratni s „sich“ („sich freuen“).
- **vrsta** – jedno od: `imenica`, `glagol`, `pridjev`, `prilog`, `zamjenica`, `prijedlog`, `veznik`, `cestica`, `uzvik`.
- **oblik** –
  - imenica: rod – hr `m` / `z` / `s`; de `der` / `die` / `das` (za pluralia tantum: `pl`);
  - glagol: **hr vid** `nesvrs` / `svrs` / `dvovidni`; de prazno (ili `sich` ako je povratni samo po potrebi – lema to već sadrži);
  - ostalo prazno.
- **razina** – procjena CEFR: `A1`, `A2`, `B1`, `B2`.
- **cestoca** – `1` = među ~1.000 najčešćih riječi jezika, `2` = ~1.000–2.500, `3` = ~2.500–5.000.
- **znacenje** – kratko pojašnjenje **na hrvatskom**, OBAVEZNO kad riječ ima više značenja; **svako značenje = zaseban redak** (hr „luk“ →
  `povrće` i `oružje`; de „Bank“ → `klupa` i `banka` – dva retka; de „Schloss“ → `dvorac`, `brava`). Kod jednoznačnih riječi prazno.
  Uvrsti samo značenja koja su sama po sebi česta.
- **vidski_par** – samo hr glagoli: lema vidskog para (pisati ↔ napisati, kupovati ↔ kupiti). **Oba glagola para su zasebne stavke** (dvije različite
  radnje) – ako je par čest, upiši oba retka, svaki s drugim u ovom stupcu. Inače prazno.

## Ne uvrštavati
- **Brojeve** (jedan, dva, prvi, eins, zwei …) i **boje** (crven, plav, rot, blau …) – dolaze u posebnom popisu.
- Vlastita imena (gradovi, države, osobe, marke), kratice, psovke i vulgarizme.
- Umanjenice i uvećanice kao zasebne stavke, osim kad su samostalne česte riječi (hr „djevojčica“ da; de „Mädchen“ da).
- Glagolske imenice i pridjeve izvedene iz glagola samo ako su same po sebi česte riječi.
- Ništa izvan tvog područja (drugi agenti rade ostala područja; male preklapanja su u redu – spajaju se).

Bez komentara u datoteci, bez praznih redaka, bez navodnika oko vrijednosti. Na kraju javi samo: broj redaka i putanju.
