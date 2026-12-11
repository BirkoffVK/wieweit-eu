# Pregled duel-pitanja za zajedničku švicarsku ljestvicu

Igra „WieWeit?“ – kviz s 4 odgovora. Paket sadrži pitanja skupine de-CH (njemački dio Švicarske).
Ista pitanja (iste šifre) prevest će se na **švicarski francuski** i **švicarski talijanski**, a igrači sva tri
jezika igraju na **jednoj ljestvici** i u duelu jedni protiv drugih. Zato pitanje mora biti pošteno i razumljivo
igraču iz Romandije (Ženeva, Lausanne) i iz Ticina (Lugano) isto kao igraču iz Züricha.

## Ulaz
Svaki redak: `šifra⇥pitanje⇥odgovori` – odgovori odvojeni s ` | `, točan je označen sa `*`.

## Što označiti (samo problematična pitanja)
- `SPR` – pitanje **ovisi o njemačkom jeziku** i ne može se smisleno prevesti: značenje/porijeklo njemačke riječi,
  gramatika, pravopis, rod, množina, složenice, rima, igra riječi, početno slovo, broj slova, njemačke izreke i
  poslovice, „wie heisst auf Deutsch…“, njemački nazivi koji su sami odgovor.
- `DCH` – vezano uz **njemački dio Švicarske**: švicarskonjemački dijalekt (Mundart) i riječi (Znüni, Rüebli…),
  običaji, mediji, mjesta, osobe ili tradicije koje znaju uglavnom Deutschschweizer (npr. Sechseläuten, Basler Fasnacht
  je granični slučaj – označi), a Romand/Ticinese teško.
- `REG` – vezano uz **drugu jezičnu regiju** (samo Romandija ili samo Ticino), pa favorizira tu skupinu.
- `DE` – tema iz **Njemačke ili Austrije** koju švicarski igrač (bilo kojeg jezika) realno ne zna: njemačke/austrijske
  regije, gradovi, rijeke, Bundesliga, njemačka TV, njemačka politika, njemački proizvodi i trgovine, njemački običaji.
  Svjetski poznato (Berlin, Beethoven, Oktoberfest, Mercedes) NIJE `DE`.

Ne označavaj općenita pitanja (znanost, svijet, priroda, sport, svjetska kultura, Švicarska općenito – Alpe, SBB,
kantoni, Matterhorn, Bundesrat). Ne ocjenjuješ točnost ni težinu, samo gornje četiri kategorije.
Ako nisi siguran, označi s kategorijom i u razlogu napiši „?“.

## Izlaz
Datoteka (put piše u zadatku), UTF-8, samo označena pitanja, jedan redak po pitanju, bez zaglavlja i komentara:
`šifra⇥KATEGORIJA⇥kratak razlog (hrvatski, do 10 riječi)`
