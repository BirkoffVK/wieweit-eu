# 73-10 Admin: izgled, Editor, mobitel, brzina

Pregled: [Sprint 73](73_Sprint_Ispravci_nakon_pregleda.md) · izvor: [pregled admina](../Sprint-72/72_Ponovljeni_pregled_admin_2026-12-08.md), poglavlja 3, 5, 8-B/C.
Aplikacija: `B_App/admin-app`. Bez SQL-a (osim ako brzina traži izmjenu upita).

## Nalazi – izgled

| # | Nalaz (provjereno 8. 12.) | Snimke | Što napraviti | Gdje (pretpostavka) |
|---|---|---|---|---|
| 1 | **Kvačice stoje iznad svog natpisa**, centrirane: izdanja ed_01 / ed_02, „Iznova složi postojeće dane bez vožnji“, „odobreno (smije u pakete)“. Na mobitelu izgleda kao da pripadaju retku iznad. | [plan igre](../Sprint-72/snimke/admin-hr-pc-06-plan-igre.jpg) · [mob](../Sprint-72/snimke/admin-hr-mob-04-plan-igre.jpg) · [editor mob](../Sprint-72/snimke/admin-hr-mob-07-editor-pitanje.jpg) | Kvačica lijevo od natpisa u istom retku (`label` s `display:flex`). Vjerojatno jedno pravilo u CSS-u za kvačice unutar stupčastih polja. | `admin-app/app/admin.css`, `Spielplan.tsx`, `EditorKatalog.tsx` |
| 2 | **Kartica igrača: tablica „Zadnje vožnje“ je odrezana** – zadnji redak napola, bez klizača. | [igrač vožnje](../Sprint-72/snimke/admin-hr-pc-18-igrac-voznje.jpg) | Ukloniti fiksnu visinu ili dodati vidljiv klizač / „prikaži sve“. | `Spieler.tsx`, `admin.css` |
| 3 | **Partneri: obje tablice imaju vodoravni klizač već na 1280 px**; zaglavlje „Kontakti/tje“ odrezano; polje „Standardni CPM“ prazno uz „Spremi“. | [partneri](../Sprint-72/snimke/admin-hr-pc-25-partneri.jpg) · [zakupi](../Sprint-72/snimke/admin-hr-pc-26-partneri-zakupi.jpg) | Uži stupci tjedana da 12 tjedana stane; zaglavlje u dva reda; u polje CPM upisati trenutnu vrijednost. | `Partner.tsx`, `admin.css` |
| 4 | **Jezici u igri:** nule bez objašnjenja (de varijante „Uspjesi 0 %“, en „Duel 0 %“); sitne kvačice. | [jezici](../Sprint-72/snimke/admin-hr-pc-24-jezici-u-igri.jpg) | „–“ ili „izvornik“ gdje postotak nema smisla; veća meta za klik. | `SprachenImSpiel.tsx` |
| 5 | **Plan igre:** ciljna skupina „1.665 pitanja“, izdanja 1.497 + 168, označeno samo ed_02, a pločica „1.665 pitanja skupine“ – nejasno iz koliko se pitanja paketi slažu. | [plan igre](../Sprint-72/snimke/admin-hr-pc-06-plan-igre.jpg) | Uz pločicu: „od toga u označenim izdanjima: N“. | `Spielplan.tsx`, `Generator.tsx` |
| 6 | **Zaliha / Danas:** slobodnih paketa 18 dana < raspored 30 dana – bez upozorenja; ta dva roka nisu na „Danas“, gdje ima praznog prostora. | [zaliha](../Sprint-72/snimke/admin-hr-pc-08-zaliha.jpg) · [danas](../Sprint-72/snimke/admin-hr-pc-01-danas.jpg) | Na „Danas“ dvije pločice rokova; boja upozorenja ispod praga (npr. < 14 dana – prag potvrditi s Kresimirom). | `Heute.tsx`, `Bestand.tsx` |
| 7 | Naslov kartice preglednika pri svakom učitavanju **bljesne „WieWeit? – Quiz · Admin“**, pa tek onda hrvatski. | – (vidi se u naslovu kartice) | Zadani naslov bez jezika („WieWeit? · Admin“) u `layout`. | `admin-app/app/layout.tsx` |
| 8 | Brojevi: pločice s naslovom u dva reda više su od susjednih; „Povratak nakon 30 dana: –“. | [brojevi](../Sprint-72/snimke/admin-hr-pc-27-brojevi.jpg) | Ista visina reda; „još nema podataka“. | `Zahlen.tsx`, `admin.css` |

## Nalazi – Editor

| # | Nalaz | Snimke | Što napraviti | Gdje (pretpostavka) |
|---|---|---|---|---|
| 9 | **Filtar ostaje iznad otvorenog pitanja** – na PC-u trećina zaslona, na mobitelu cijeli prvi zaslon. | [pc](../Sprint-72/snimke/admin-hr-pc-13-editor-pitanje.jpg) · [mob](../Sprint-72/snimke/admin-hr-mob-06-editor.jpg) | Kad je pitanje otvoreno, filtar sklopiti (ili sakriti do „Natrag na popis“). | `EditorKatalog.tsx` |
| 10 | **Polje naziva preusko:** „Rüsselsheim am Main“, „Hattersheim am Main“ odrezani, a desno je prazan prostor. | [odgovori](../Sprint-72/snimke/admin-hr-pc-15-editor-odgovori2.jpg) | Širi stupac naziva na PC-u (uzeti od praznine između aliasa i razine). | `EditorKatalog.tsx`, `admin.css` |
| 11 | Stupac **„Razina“ pokazuje „–“ u svakom retku**, a učestalost je broj. | [odgovori](../Sprint-72/snimke/admin-hr-pc-14-editor-odgovori.jpg) | Prikazati razinu izvedenu iz broja (A–F) ili izbornik pokazati samo pri izmjeni. | `EditorKatalog.tsx` |
| 12 | **Mobitel: tablica odgovora** pokazuje šifru, naziv i pola aliasa; razina, učestalost, izvor i „Isključi“ su iza vodoravnog pomaka. | [mob odgovori](../Sprint-72/snimke/admin-hr-mob-08-editor-odgovori.jpg) | Redak kao kartica (naziv + učestalost; alias i radnje na dodir) – kao popis pitanja u 72-09. | `EditorKatalog.tsx`, `admin.css` |

## Nalazi – mobitel, ostalo

| # | Nalaz | Snimke | Što napraviti |
|---|---|---|---|
| 13 | Jezici u igri: vide se tri stupca od osam; naziv jezika u četiri reda. | [mob jezici](../Sprint-72/snimke/admin-hr-mob-12-jezici.jpg) | Kartica po jeziku ili zamrznut stupac + kraći naziv (šifra u drugom retku). |
| 14 | Odgovori dana: „Dan“ + datum i „Jezik putnika“ + izbornik zbijeni bez razmaka. | [mob](../Sprint-72/snimke/admin-hr-mob-03-odgovori-dana.jpg) | Natpis iznad polja, kao ostali filtri. |
| 15 | Naslov „AI provjera · Deutsch (Deutschland) ⓘ Sklopi“ lomi se u četiri komada. | [mob odgovori](../Sprint-72/snimke/admin-hr-mob-02-odgovori.jpg) | Jezik u drugi redak; „Sklopi“ desno u prvom. |
| 16 | Brojevi: filtar zauzima cijeli prvi zaslon. | [mob brojevi](../Sprint-72/snimke/admin-hr-mob-09-brojevi.jpg) | Sklopljen filtar; brzi rasponi (7 / 30 / 90) odmah vidljivi. |

## Brzina

| # | Nalaz | Snimka | Što napraviti |
|---|---|---|---|
| 17 | **Pitanja ~6–10 s, Editor (popis 1.665 pitanja) ~9 s, Brojevi ~7 s** uz samo „Učitava se …“. | [editor učitava](../Sprint-72/snimke/admin-hr-pc-12-editor-popis.jpg) (stanje nakon učitavanja) | Izmjeriti u mrežnoj kartici što traje (jedan veliki upit ili mnogo malih). Editor: straničenje ili učitavanje po grupi. Pitanja: zbrojevi iz baze u jednom upitu. Ne nagađati – prvo mjeriti. |

## Ne dirati

Zaglavlje na mobitelu u jednom redu; donja navigacija; stranica nije šira od zaslona (375 / 375 px); AI blok koji se sklapa; „Isključi“ bez „Spremi“ u retku; adresa `?frage=`; stranica „Zaliha“ – potvrđeno da radi.

## Otvoreno (nije provjereno pri pregledu)

- „Spremi izmjene (n)“ i žuto označeni reci u Editoru (tražilo bi izmjenu podataka).
- Popis pitanja u Editoru na mobitelu (kartice iz 72-09).
- Partneri: zamrznut prvi stupac pri vodoravnom pomicanju.
- Prijevod › Sučelje: gdje je gumb za spremanje pojedinog prijevoda.

## Gotovo kad

Kvačice su uz svoj natpis na 375 i 1280 px; tablica vožnji igrača nije odrezana; otvoreno pitanje u Editoru počinje na prvom zaslonu mobitela.

## Izvedeno (8. 12. 2026)

Kod: `admin-app/app/admin.css`, `app/layout.tsx`, `components/Generator.tsx`, `Heute.tsx`, `Partner.tsx`, `SprachenImSpiel.tsx`, `Zahlen.tsx`, `EditorKatalog.tsx`, `TagesAntworten.tsx`, `KiPruefung.tsx`. SQL `20261208260000_sprint73_10_admin_tekstovi.sql` izveden → `migrations/Done/` (2 ključa, de/hr/en; zrcalo `web/texte-admin`). `tsc` čist (admin i igra).

| # | Što je napravljeno |
|---|---|
| 1 | Uzrok: `.a-filter label` (stupac) bio je jači od `.a-zeile` – kvačica iznad natpisa, na mobitelu još i 100 % široka. Novo pravilo: label s kvačicom u filtru = redak, kvačica 18 px lijevo od natpisa (izdanja, „Iznova složi …“, „odobreno …“ i sve ostale). |
| 2 | **Uzrok nije pronađen u kodu:** tablica „Zadnje vožnje“ nema fiksnu visinu ni `overflow: hidden` (samo `overflow-x: auto`), a na snimci nedostaju i sekcije ispod (Radnje, Brisanje, zapisnik) – vjerojatno je snimljeno dok se stranica još iscrtavala. Provjeriti nakon deploya; ako se ponovi – javiti. |
| 3 | Partneri: uže ćelije tjedana (naziv zakupa skraćen „…“, puni naziv u `title`), zaglavlja se lome u dva reda („Kontakti/tjedan“ cijelo); tablica zakupa lomi retke – bez vodoravnog klizača na 1280 px. Polje CPM je prazno jer **u bazi nije postavljeno** (`sponsor_konfig.tkp_standard = null`) – sada s oznakom „–“; upiši vrijednost i „Spremi“. |
| 4 | Varijanta bez vlastitih redaka (de-AT „Uspjesi“ …) pokazuje „↳ de-DE“ (nasljeđuje) umjesto „0 %“. „0 %“ ostaje gdje je stvarno neprevedeno (npr. en Duel). Kvačica 22 px. |
| 5 | Pločica paketa: „… · 1.665 pitanja skupine · od toga u označenim izdanjima: N“ (zbroj označenih izdanja). |
| 6 | „Danas“: novi odjeljak „Zaliha“ – dvije pločice po aktivnoj igri (raspored igre dostaje još · slobodni paketi), poveznica na Sadržaj › Zaliha; **ispod 14 dana** upozorenje (odluka 8. 12.). Isti prag već je na stranici Zaliha. |
| 7 | Zadani naslov kartice „WieWeit? · Admin“ (bez jezika) – pravi naslov postavljaju Gruppe / Shell. |
| 8 | Brojevi: natpis pločice uvijek dvoredne visine (≥ 700 px) – brojevi u redu poravnati; povratak bez podataka: „–“ + „još nema podataka“ umjesto „od 0 novih“. |
| 9 | Editor: dok je pitanje otvoreno, filtar se ne prikazuje (pitanje na prvom zaslonu); „Natrag na popis“ vraća popis i filtar. |
| 10 | Naziv 38 %, aliasi 34 % širine tablice (polja 100 % stupca) – prije fiksno 12em / 16em. |
| 11 | Razina izvedena iz broja (granica = geometrijska sredina susjednih razina: A ≥ 10.954, B ≥ 3.464, C ≥ 1.095, D ≥ 300, E ≥ 77, inače F). Izbornik mijenja broj samo kad ga se promijeni. |
| 12 | Mobitel (< 700 px): odgovor kao kartica – šifra + naziv, aliasi, razina · učestalost · izvor s natpisom, „Isključi“ desno; bez vodoravnog pomaka. |
| 13 | Jezici u igri na mobitelu: kartica po jeziku (naziv preko cijele širine, vrijednosti s natpisom u 3 stupca). |
| 14 | Odgovori dana: „Dan“ i „Jezik putnika“ u kartici filtra, natpis iznad polja. |
| 15 | AI provjera (mobitel): „AI provjera ⓘ … Sklopi“ u prvom redu, jezik u drugom. |
| 16 | Brojevi (mobitel): polja filtra iza gumba „Filtar ▾“; brzi rasponi i izvoz odmah vidljivi. |
| 17 | **Nije izmjereno.** Pokušaj mjerenja funkcija (`admin_ed_fragen`, `admin_fragen_uebersicht`, `admin_statistik`) u bazi tražio bi izvođenje kao administrator (2FA identitet) – to nisam radio. Prijedlog: Kresimir u pregledniku (F12 › Network) otvori Pitanja / Editor / Brojeve i javi trajanje i veličinu `rpc/…` poziva; onda ciljano (straničenje, zbrojevi u jednom upitu). |

Za Kresimira: admin `npm run build` + `npx wrangler@4 deploy`.
