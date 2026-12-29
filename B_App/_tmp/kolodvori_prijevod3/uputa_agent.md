# Prijevod kolodvora Meksika (igra „Wie weit?“)

Mapa: `C:\B_U_26\wieweit-eu\B_App\_tmp\kolodvori_prijevod3`. Za svaki svoj jezik:
- ulaz `ulaz/<jezik>.tsv`: `ID<TAB>izvorni naziv<TAB>naziv iz Wikidate (može biti prazan)<TAB>opis na meksičkom španjolskom` (57 redaka)
- izlaz `izlaz/<jezik>.tsv`: `ID<TAB>naziv<TAB>opis` – svih 57 ID-jeva, istim redom, ništa drugo (bez zaglavlja). Naziv smije biti prazan, ali oba tabulatora moraju biti u retku.

## Opis
- Prevedi 1-2 kratke rečenice tako da zvuče kao da ih je napisao izvorni govornik: prirodan red riječi, isti sadržaj, ista lagana šala, ništa dodano ni izostavljeno. Ne prevodi doslovno: idiom zamijeni idiomom („El sabor viene de fábrica“, „La pista viene incluida“, „ponerse a contar“).
- Obraćanje igraču je neformalno (ti / du / tu …), kako je uobičajeno u igrama na tom jeziku.
- Brojke, godine, imena i činjenice točno kao u izvorniku.
- Imena ljudi, bendova, jela, muzeja: ustaljeni oblik u ciljnom jeziku ako postoji (Pancho Villa, Premio Nobel de la Paz → Nobelova nagrada za mir, »La noche de la iguana« → službeni naslov filma u toj zemlji ako ga sigurno znaš, inače izvorni naslov), inače izvorno. Nazive jela ne prevodi, nego ih po potrebi kratko približi kako to čini i izvornik.
- Piši SAMO pismom ciljnog jezika: bg, mk, ru, uk ćirilica (samo slova azbuke tog jezika); el grčki; hy armensko; ka gruzijsko; sr latinica ekavica s fonetskim pisanjem stranih imena (Akapulko); bs ijekavica. Na bg/mk/ru/uk/el/hy/ka transliteriraj i sva imena, bez latiničnih riječi.
- lb = luksemburški, ga = irski, mt = malteški: pravi jezik, ne engleski ni njemački.
- Navodnici kakvi su uobičajeni u tom jeziku.

## Naziv
- bg, mk, ru, uk, el, hy, ka: UVIJEK napiši naziv u pismu jezika (naziv iz Wikidate je polazište; ispravi ga ako je pogrešan ili je druga jedinica, npr. savezna država).
- sr (latinica, fonetski), az, lt, lv: naziv u obliku uobičajenom u tom jeziku; prazno ako je jednak izvornom.
- ostali jezici: naziv SAMO ako u tom jeziku postoji ustaljen drukčiji oblik (Mexiko-Stadt, Mexico City, Ciudad de México na hr → Ciudad de México = prazno …). Inače prazno. Kraći uobičajeni naziv grada (Acapulco, Durango, Oaxaca) nije drugi oblik: ostavi prazno.
- Bez zagrada, zareza i objašnjenja u nazivu.

## Rad
- Ulaz pročitaj alatom Read, izlaz napiši alatom **Write**, cijelu datoteku odjednom. Prijevod pišeš sam: bez skripti, sed-a, regexa, weba i drugih agenata.
- Zatim svaku svoju datoteku pročitaj još jednom kao izvorni govornik i alatom Edit popravi sve što zvuči prevedeno, krivi padež, krivu riječ ili opis uz krivi ID.
- Na kraju pokreni samo: `node provjera.mjs <jezici>` (iz te mape) i popravi što javi.
- Javi: jezik – broj redaka – mjesta gdje nisi siguran (najviše 5 po jeziku).
