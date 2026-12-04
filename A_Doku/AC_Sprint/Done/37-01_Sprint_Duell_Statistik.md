# 37-01 — Sprint: Duell – statistika, ljestvica i razine (Gast · Konto · Abo)

> **Stanje:** napisano i izvedeno 25. 11. 2026 (Claude), čeka Kresimirov test – odjeljci 7 i 8.
> **Numeracija (odluka Kresimira 25. 11. 2026):** podsprint dobiva broj glavnog sprinta + „-01“, „-02“ …, da brojevi ostanu pod kontrolom.
> **Izvor:** razgovor 25. 11. 2026 – „duel stranica izgleda siromašno“; prijedlog Claude, Kresimir: „može, kreni“.

## 1. Cilj
Stranica Duell dobiva vlastiti profil igrača (rang, mjesto, krivulja), statistiku i ljestvicu – **na mobitelu, bez naslova odjeljaka i
bez suvišnog teksta**. Što tko vidi ovisi o razini: **Gast**, **prijavljen bez Aboa (Konto)**, **Abo**. Svi tekstovi u `web/texte/de-DE.json`.

## 2. Raspored (mobitel, odozgo)
1. **Kartica profila:** veliki rang lijevo, „Platz n“ desno; traka pobjede/remiji/porazi s brojevima „13 S · 3 U · 13 N“; mala krivulja ranga.
2. **Gumbi:** „Duell starten“ i „Freund herausfordern“ (kao do sada).
3. **Kartice (tabs) umjesto naslova:** `Duelle | Statistik | Rangliste`.
   - **Duelle:** prvo „du bist dran“, zatim aktivni, zatim završeni (prvih 5 + „Alle anzeigen“); istekli/odbijeni sivo.
   - **Statistik:** pločice (broj + mala oznaka): točnost, Ø vrijeme, serija, najdulja serija, najviši rang, savršene runde; teme kao trake;
     protivnici.
   - **Rangliste:** „Alle“ + tvoje Freundesligen (čipovi); top 10, tvoj redak istaknut (i kad nisi u top 10).
4. **Kartica protivnika** u otvorenom duelu: jedan redak ispod zaglavlja – omjer S/U/N, najjača tema, vaš međusobni omjer.

## 3. Razine
| | Gast | Konto (bez Aboa) | Abo |
|---|---|---|---|
| Rang, S/U/N | ✓ | ✓ | ✓ |
| Popis duela | aktivni + 30 dana | aktivni + 30 dana | svi (do 200) |
| Krivulja ranga | – | zadnjih 30 duela | od početka (do 500) |
| Pločice statistike | – | ✓ | ✓ |
| Teme | – | najjača i najslabija | svih 24 |
| Protivnici | – | Lieblings- i Angstgegner | omjer sa svakim |
| Ljestvica | ne pojavljuje se, vidi poziv na prijavu | ✓ | ✓ |

- Gost umjesto statistike i ljestvice vidi jedan redak s gumbom „Anmelden“.
- **Abo se ne reklamira** (odluka 24. 11.: do odluke o Abou nema „mit dem Abo“ natpisa) – Konto ne vidi što bi Abo imao.
- Popis duela za Gosta: odstupanje od prijedloga („samo aktivni“) – gost mora vidjeti i rezultat duela koji je upravo završio.

## 4. Pravila ljestvice
- Mjesto se računa **samo po rangu (Elo)**; jednaki rang = isto mjesto. Broj duela **nikad** ne mijenja mjesto (odluka 25. 11.).
- **Ljestvica svih igrača:** samo prijavljeni igrači s najmanje **10 završenih duela** (konstanta `rangliste_min` u `duell_konst`).
  To nije utjecaj na rang, nego uvjet da se netko s dva sretna duela ne pojavi na vrhu. Gosti nisu na ljestvici (račun gosta se lako
  napravi iznova).
- **Ljestvica Freundeslige:** svi članovi s barem jednim završenim duelom (zatvorena skupina).
- Najmanje 6 odgovora po temi da bi tema ušla u „najjača/najslabija“; najmanje 3 završena duela s protivnikom za Lieblings-/Angstgegner.

## 5. Podaci
- **Nema novih tablica ni stupaca.** Sve se računa iz postojećih: `duell_antworten` (točno, vrijeme), `duell_runden` (tema),
  `duelle` (rang prije/poslije, protivnik, rezultat), `duell_wertung`. Ako postane sporo – zbirna tablica kasnije.
- **`duell_profil(p_user)`** – server odlučuje o razini i vraća samo ono što razina smije (preglednik nikad ne dobiva Abo podatke bez Aboa).
  Za tuđi profil (kartica protivnika) samo: rang, S/U/N, najjača tema, međusobni omjer – i samo ako ste igrali barem jedan duel.
- **`duell_rangliste(p_liga)`** – top 10 + vlastiti redak; `p_liga` = Freundesliga (samo za članove).
- **`meine_duelle`** – Abo dobiva sve završene duele (do 200), ostali kao do sada 30 dana.
- Migracija: `supabase/migrations/Done/20261125100000_sprint37_01_duell_statistik.sql`.

## 6. Izvan sprinta
- **Gost i „Duell starten“:** dogovor 24. 11. (izazove šalju samo prijavljeni) usklađuje se u sprintu Fahrscheina – ovdje se ne dira.
- Stupnjevi ranga s imenima vlakova – nije odlučeno.
- Zbirna tablica po temama (tek ako bude sporo).
- Fahrscheini na kartici profila – dolaze s Fahrschein sprintom.

## 7. Izvedba (25. 11. 2026)
- **Baza:** `supabase/migrations/Done/20261125100000_sprint37_01_duell_statistik.sql` – `duell_konst` (+ `rangliste_min` 10), pomoćne
  `duell_beendete`, `duell_themen_stat` (nisu dostupne igraču), `duell_profil`, `duell_rangliste`, `meine_duelle` (Abo: svi završeni do 200).
  Sintaksa provjerena parserom (pglast); na bazi nije pokrenuto.
- **Igra:** `web/components/DuellProfil.tsx` (kartica profila, krivulja, traka S/U/N, Statistik, Rangliste, kartica protivnika),
  `Duell.tsx` (DuellTeil: kartice, popis – aktivni pa završeni, prvih 5 + „Alle anzeigen“; kartica protivnika u duelu), `lib/server.ts`
  (tipovi i pozivi), `globals.css`. 26 novih tekstova `duell.tab_*`, `duell.st_*`, `duell.rl_*`, `duell.gg_*`; maknuti nekorišteni
  `duell.rang`, `duell.bilanz` (stari redak „Rang … · gewonnen …“ zamijenila je kartica profila).
- **Bez migracije** stranica radi kao prije (kartica profila s rangom i S/U/N iz `meine_duelle`, bez kartica Statistik/Rangliste).
- Usput (isti dan): „Duell starten“ kad otvoreni duel već čeka – više nema crvene greške, traži dalje uz napomenu
  „Gerade niemand online – dein offenes Duell wartet schon.“
- **Dopuna (25. 11., zahtjev Kresimira nakon prvog testa):** Rangliste – lige se listaju vodoravno (prst, kotačić miša, strelice ‹ ›
  kad sve ne stane, tanka traka za pomicanje); polje „Spieler oder Liga suchen“: filtrira čipove liga i traži igrača na cijeloj
  ljestvici (server, do 20 pogodaka s pravim mjestom, od 2 slova). Migracija `20261125120000_sprint37_01_rangliste_suche.sql`
  (`duell_rangliste(p_liga, p_suche)`, stara verzija s jednim argumentom zamijenjena).
- **Dopuna 2 (25. 11., odluke Kresimira):** čip „Alle ab 10 Duellen“ (broj iz baze, `rangliste_min`). **Tipp (ⓘ)** – nova zajednička
  komponenta `web/components/Tipp.tsx` (zlatno pravilo 1.9, `B_App/CLAUDE.md`): oblačić na dodir/klik, jedan otvoren, Esc/dodir izvan
  zatvara, čitač zaslona ga najavi. Postavljeno: Duell (Rang, 6 pločica statistike), početna (Tagesdreieck, Felder – zamijenio stari
  `Info`), Tagesbilanz („vorläufig“, „Felder erobert“), Erfolge (Bahnpunkte). 13 tekstova `tipp.*`; maknut nekorišteni
  `bilanz.endgueltig_mitternacht` (bio je `title` na „vorläufig“).
- **Dopuna 3 (25. 11., „što s ostalim tooltipima?“):** ⓘ vidljiviji (boja poveznice, veći); oblačić se pri pomicanju više ne zatvara
  nego ide za ⓘ. Još 12 mjesta: Duell – Platz, S/U/N, Rangliste (uz traženje), Lieblings-/Angstgegner; početna – „Eine Fahrt pro Tag“,
  legenda vozila (häufig → selten); Tagesbilanz – veliki postotak, km u Fahrtenbuchu, „Fahrgast Nr. … heute“; Freundesligen (naslov);
  Erfolge – Abzeichen; Fahrgast – Heimatbahnhof. Ukupno 34 teksta `tipp.*`.
- `tsc` prolazi, `npm run texte:pruefen` „Sve u redu“. Kopije prije izmjena: `B_App/_tmp/variante-c-vorher-2026-11-25/` (`*-vor-37-01.*`).

## 8. Što testirati (Kresimir)
1. **SQL Editor:** pokrenuti `20261125100000_sprint37_01_duell_statistik.sql`. Funkcije `fahrt` ne treba ponovno objavljivati.
2. **Konto (bez Aboa)** – stranica Duell: kartica profila (rang, „n. Platz“ ako imaš 10+ duela, krivulja, traka i „13 S · 3 U · 13 N“);
   kartice Duelle | Statistik | Rangliste; Statistik: 6 pločica, najjača i najslabija tema, Lieblings-/Angstgegner (ako ih ima);
   Rangliste: „Alle“ i tvoje Freundesligen, tvoj redak istaknut; s manje od 10 duela „Noch n Duelle bis zur Rangliste“.
3. **Duelle:** prvo „du bist dran“ i aktivni, zatim završeni (5) i „Alle anzeigen (n)“; istekli/odbijeni blijedo.
4. **Otvoren duel:** ispod zaglavlja redak protivnika („… S · … U · … N · stark in … · gegeneinander 2 : 1“); za vrijeme pitanja ga nema.
5. **Gast** (drugi preglednik / privatni prozor): rang i traka; Statistik i Rangliste samo „Statistik und Rangliste gibt es mit Konto. Anmelden“.
6. **Abo** (testni pretplatnik): sve teme, svi protivnici s omjerom, dulja krivulja, svi stari dueli na popisu.
7. **Mobitel:** ništa ne izlazi iz širine, kartice se dodiruju lako (44 px), tamna tema čitljiva.
8. **„Duell starten“ s otvorenim duelom koji čeka:** bez crvene greške, napomena nakon ~6 s.
9. **Dopuna – SQL Editor:** pokrenuti `20261125120000_sprint37_01_rangliste_suche.sql`. Rangliste: lige vodoravno (miš: kotačić i ‹ ›),
   traženje imena igrača (i onih izvan top 10, s pravim mjestom) i liga; „Kein Treffer.“ kad nema ničega.
10. **Čip „Alle ab 10 Duellen“** i **ⓘ oblačići:** Duell – Rang i svih 6 pločica; početna – Tagesdreieck i Felder; Tagesbilanz –
    „vorläufig“ i „Felder erobert“; Fahrgast › Erfolge – Bahnpunkte. Provjeriti: oblačić ne izlazi iz ekrana (i ⓘ uz desni rub),
    otvoren je samo jedan, zatvara se dodirom izvan / Esc (pri pomicanju ide za ⓘ); na mobitelu lako pogoditi ⓘ; tamna tema.
11. **Ostali ⓘ (dopuna 3):** Duell – Platz, „S · U · N“, uz polje traženja, Lieblings-/Angstgegner (Statistik); početna – „Eine Fahrt
    pro Tag“, legenda vozila; Tagesbilanz – veliki %, redak iznad Fahrtenbucha, „Fahrgast Nr. … heute“; Freunde – uz naslov
    „Freundesligen“; Fahrgast › Erfolge – Abzeichen; Fahrgast – Heimatbahnhof. Provjeriti i da su tekstovi točni.
