# Sprint 01 — Tagesdreieck: tri stanice dnevno

## Cilj

Promijeniti temelj dnevne ponude sa šest stanica i tri cilja na točno tri stanice i dva cilja po polazištu, bez uvođenja baze i pretplate u istom sprintu. Nakon sprinta cijeli postojeći prototip mora raditi lokalno s novom matematikom.

## Polazno stanje

`plan.mjs`, tipovi i dio tekstova još pretpostavljaju šest stanica. Generator trenutačno traži stanice koje imaju tri pogodna cilja. `Spiel.tsx` odabire ponuđeno polazište i cilj iz generiranog dana. Postoji deset testnih dana, ali README još mjestimice govori o sedam.

## Poslovna pravila

Za dnevne stanice A, B i C moraju postojati kvalitetne veze A–B, A–C i B–C. Svako polazište nudi preostale dvije stanice:

```text
A → B ili C
B → A ili C
C → A ili B
```

To su 6 smjerova, ali samo 3 jedinstvena para. Dnevni validator mora provjeriti sva tri para, ne samo veze iz jedne središnje stanice. Hinfahrt i Rückfahrt i dalje koriste postojeća pravila igre; povratak treba nuditi drugačiji put gdje to mreža dopušta.

## Opseg

### Generator i podaci

- Uvesti jednoznačan format dana s tri stanice.
- Zamijeniti `nach_je_von` modelom koji za svaki ID polazišta sadrži točno dva druga ID-a.
- Generirati putanje za svih šest usmjerenih kombinacija ili jasno dokumentirati kako se obrnuti smjer izvodi iz jednog para.
- Validator mora odbiti dan ako nedostaje bilo koji par, ako se stanica ponavlja ili ako cilj nije jedna od preostale dvije stanice.
- Očuvati determinističnost generiranja: isti sadržaj, seed i datum daju isti plan.
- Ažurirati generator dnevnih YAML datoteka i ponovno generirati kontrolirani skup testnih dana tek nakon sigurnosne kopije/diff pregleda.
- Dodati sažetak generatora koji ispisuje tri stanice, tri para, procijenjene udaljenosti i upozorenja o kvaliteti.

### Tipovi i ugovori

- U `typen.ts` ukloniti komentare i pretpostavke 6/3.
- Po mogućnosti uvesti precizan tip trojke, ali ne komplicirati runtime kod samo radi TypeScripta.
- Dodati runtime validaciju učitanog dana; ne vjerovati samo tipu.
- Verziju formata dana povećati tako da stari šest-stanični YAML ne bude tiho protumačen kao novi.

### Sučelje

- Početni ekran prikazuje vizualni trokut s tri ravnopravne stanice.
- Prvi korak: izbor polazišta. Drugi korak: izbor jednog od dva odredišta.
- Onemogućiti izbor iste stanice kao polazišta i odredišta.
- Nakon izbora jasno prikazati smjer, npr. `Köln → Koblenz`.
- Na uskim zaslonima stanice ne smiju izgledati kao rang-lista; sve tri su ravnopravne.
- Tipkovnica, čitač zaslona i dodir moraju moći završiti oba koraka.
- Rezultat dobiva poziv `Entdecke deine heutige Strecke`, ali veza može privremeno voditi na jednostavan pregled dok Sprint 04 ne uvede Reisen.

### Dokumentacija

- Uskladiti `B_App/CLAUDE.md`, README, komentare generatora i testne upute.
- Dokumentirati da se opisuju samo tri krajnje/početne stanice, dok prolazne stanice ostaju statistički događaji.
- Ukloniti zastarjele tvrdnje o 6 stanica, 3 cilja i 7 dana.

## Izvan opsega

- Supabase i korisnički računi;
- prva službena vožnja;
- javne SEO stranice;
- glasanje i pretplata;
- konačni redizajn cijelog portala.

## Testovi

1. Jedinični test: za A/B/C mapa ciljeva uvijek je A→[B,C], B→[A,C], C→[A,B].
2. Jedinični test: nedostajući par B–C ruši validaciju.
3. Jedinični test: duplicirana stanica ruši validaciju.
4. Snapshot/schema test svih generiranih dana.
5. Pokretanje generatora dvaput daje identičan rezultat.
6. Ručni tok za svih šest smjerova.
7. Hinfahrt i Rückfahrt završavaju bez greške za svaki smjer.
8. Mobilni prikaz na malom telefonu, tabletu i desktopu.
9. Build i postojeća provjera sadržaja moraju proći.

## Kriteriji prihvaćanja

- Nigdje u aktivnom gameplayu ne postoji četvrta, peta ili šesta dnevna stanica.
- Svaka od tri stanice može biti polazište i ima točno dva cilja.
- Svih šest smjerova može završiti igru.
- Generator ne objavljuje djelomično valjan trokut.
- Stari format ne prolazi neopaženo.
- Dokumentacija, tipovi i sučelje koriste istu matematiku.
- Nisu promijenjena pravila odgovora niti postojeći sadržaj osim nužne regeneracije dnevnih planova.

## Rizici i povratak

Najveći rizik je da postojeći algoritam pronalazi dobre veze za središnju stanicu, ali treći par nije kvalitetan. Zato izbor trojke mora biti zasnovan na tri para. Drugi rizik je nekontrolirana izmjena svih generiranih dana; prije regeneracije pregledati diff i zadržati mogućnost vraćanja samo dnevnih YAML datoteka. Ne dirati kategorije i lokalna pitanja.

## Predaja Claudeu

Prije rada ponovno prebrojiti dane i provjeriti aktualne izmjene u `plan.mjs`, `typen.ts`, `Spiel.tsx` i dokumentaciji. Najprije napisati validator i testove, zatim promijeniti generator, potom tipove i UI. Ne uvoditi backend u ovaj sprint.

## Stanje provedbe (Claude, 17. 11. 2026)

✅ **Gotovo i testirano (Kresimir, 17. 11.).**
- Plan `format: 2`: `stationen` (3) i `trassen` (6 usmjerenih ključeva `von>nach`; obrnuti smjer para = ista trasa unatrag); `nach_je_von` ukinut.
- Zajednički validator `web/scripts/dreieck.mjs` (plan.mjs i build-data.mjs), runtime provjera u klijentu `web/lib/dreieck.ts`; stari format ruši build.
- `plan.mjs`: trokut iz rjeđe korištenih stanica, svi parovi ≥ 450 km zračno, trase 700–1000 km; ispis sažetka trokuta.
- UI (`Spiel.tsx`): „Woher fährst du?“ → „Wohin?“ (2 cilja s km), karta s tri para, „Entdecke deine heutige Strecke“; ključ stanja `wieweit:de:v3:tag:N`.
- Odstupanje od plana: testovi iz odjeljka „Testovi“ nisu pisani ni pokretani (odluka Kresimira: testira sam); umjesto toga popis za ručni test.
