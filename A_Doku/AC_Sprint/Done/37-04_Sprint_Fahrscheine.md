# 37-04 — Sprint: Fahrscheine (izazovi na duel)

> **Stanje:** napisano i izvedeno 25. 11. 2026 (Claude), **testirano 26. 11. 2026 (Kresimir: „radi sve ok“)**, zajedno s 37-04b. Dodjelu, zalihu i Abo mijenja 37-05.
> **Izvor:** odluke Kresimira 24. i 25. 11. 2026 (`IDEJA_Duell_drugi_kviz.md` / projekt `Duell_drugi_kviz_odluke_Kresimira.md`,
> odjeljci 2 i 7.2) i razgovor 25. 11. navečer („400 … možda je i 300 dovoljno, vidjet ćemo“; „2000 za 30 € je fer“).

## 1. Pravila (odluke Kresimira)
| Vrsta | Količina | Rok |
|---|---|---|
| besplatni – početak | **5** pri prvom korištenju (prijavljen) | 7 dana |
| besplatni – dnevno | **+1** kad odveze **sve dostupne vožnje** toga dana (Bundesliga + Regio lige otvorene taj dan, bez obzira na rezultat); **+1** kad **odigra barem jedno pitanje duela** toga dana → najviše **+2** | 7 dana |
| besplatni – najviše na zalihi | **10** | – |
| Abo | **300 mjesečno** (postavka; 300 ili 400 – „vidjet ćemo kad pustimo u rad“) | mjesec dana |
| paket | **2000 za ~30 €**, jednokratna kupnja, ne obnavlja se sama | **bez roka** |

- **Troše:** „Duell starten“ (slučajni protivnik / otvoreni duel), „Freund herausfordern“ (poveznica), izazov iz kartice igrača,
  Revanche. **Igrati primljeni izazov je uvijek besplatno** (i gost; i preko poveznice prijatelja).
- **Slati izazove smije samo prijavljeni** (Konto). Gost vidi „Duelle starten mit Konto“.
- **Povrat:** odbijen, istekao, povučen ili prekinut duel vraća Fahrschein (svima koji su ga za taj duel platili).
- **Redoslijed trošenja:** prvo oni kojima rok najprije istječe, zatim mjesečni iz Aboa, **paket na kraju**.
- **Paket nije redovna ponuda:** kupiti ga može samo pretplatnik; poveznica se pojavljuje tek kad **nema više besplatnih** i ima
  **manje od 10 iz Aboa**. Razlog: ne uzimati ljudima 30 € za nešto što neće koristiti – podrška, ne guranje prodaje.
- **Rang ostaje Elo:** broj odigranih duela (pa ni kupljeni Fahrscheini) nikako ne utječe na rang.
- **Svi brojevi su u tablici postavki u bazi** (`fahrschein_einstellungen`) – mijenjaju se u SQL Editoru, bez deploya.

## 2. Prikaz („uvijek vidjeti koliko imaš i kad ističu“)
- **Duell (stranica):** ispod kartice profila redak „🎫 12 Fahrscheine“ s ⓘ i „Details“: po vrsti broj i rok („3 · bis Di., 2.12.“,
  „287 · Abo · bis 24.12.“, „1.950 · Paket · ohne Ablauf“) i današnje „+1“ (Fahrten ✓ / Duell ○).
- **Početna:** C1 traka Duell „… · 🎫 3“; C2 kartica ispod gumba „🎫 4 Fahrscheine“ i današnji +1.
- **Duell starten / Freund herausfordern:** bez Fahrscheina gumb je isključen uz kratko „Keine Fahrscheine – neue gibt es morgen“;
  pretplatniku uz uvjet iz 1. poveznica na paket.
- Poruke servera (`fs:keine`, `fs:konto`) prikazuju se kao njemačke rečenice iz `de-DE.json`.

## 3. Podaci
- `fahrschein_einstellungen` – postavke (start 5, dnevno 1+1, 7 dana, najviše 10, Abo 300, paket 2000, prag za poveznicu 10,
  Paddle price ID paketa).
- `fahrscheine` – zalihe po stavci (vrsta, razlog, preostalo, rok); `fahrschein_buchungen` – svako trošenje i povrat (uz duel).
- `fahrscheine_auffuellen(user)` – dodjela (početak, dnevno, Abo) pri svakom pogledu i prije trošenja; `fahrschein_abbuchen`;
  `fahrschein_rueck`; okidač na `duelle` (trošenje pri nastanku duela / ulasku u otvoreni duel, povrat pri odbijanju/isteku).
- `fahrscheine_stand()` – za igru (stanje, stavke s rokom, današnji +1, smije li se kupiti paket).
- `paddle_ereignis` – `transaction.completed` s cijenom paketa → paket od 2000 bez roka.
- Migracija: `supabase/migrations/Done/20261125230000_sprint37_04_fahrscheine.sql`.

## 4. Što treba Kresimir (kad bude prodaja)
- U Paddleu proizvod „Fahrscheine-Paket 2000“ (jednokratna cijena ~30 €) → price ID u `fahrschein_einstellungen`
  (`paddle_paket_preis`) i u `web/.env.local` kao `NEXT_PUBLIC_PADDLE_PREIS_PAKET`. Dok toga nema, poveznica na paket se ne vidi.

## 5. ⓘ (zlatno pravilo 1.9)
Uz „Fahrscheine“ (što su, kako se dobivaju i troše) i uz „Paket“.

## 6. Izvan sprinta
- Točan mjesečni broj u Abou (300/400) – nakon puštanja u rad, promjena u postavkama.
- Prikaz Fahrscheina u adminu/statistici.
- **Izazov više igrača odjednom (ideja Kresimira 25. 11., 20:42 – otvoreno, za kasnije):** jedan igrač izazove više igrača (npr. pola
  ili cijelu ligu) s **istim pitanjima za sve**, ali **svaki par je zaseban duel** i košta po jedan Fahrschein (netko može danas
  potrošiti svojih 10 na 10 prijatelja, ili netko kupi paket pa se cijela ekipa igra). Uz malu statistiku. Otvoreno:
  - Elo – računati kao običan duel ili ne (Kresimir nije siguran; napomena Claude: na Lichessu simultanke ne utječu na rejting);
  - kako uskladiti „ista pitanja za sve“ s izborom teme po rundi (sada tko je na potezu bira temu);
  - izgled (odabir igrača, popis parova, statistika „izazova“).

## 7. Izvedba
**Baza** – `supabase/migrations/Done/20261125230000_sprint37_04_fahrscheine.sql`:
- `fahrschein_einstellungen` (postavke), `fahrscheine` (stavke: frei/abo/paket, preostalo, rok), `fahrschein_buchungen` (-1 / +1 po duelu).
- `fahrscheine_auffuellen(user)` – početnih 5 (jednom), +1 vožnje / +1 duel (jednom na dan; kad je zaliha puna upisuje se 0 –
  „zarađeno“), Abo mjesečno kad nema važećeg mjesečnog (samo pravi Abo, **ne proba**). Poziva se pri pogledu, prije trošenja,
  nakon svake vožnje (okidač na `journeys`) i nakon svakog odgovora u duelu (okidač na `duell_antworten`).
- „Sve dostupne vožnje“ = službena vožnja za svaku današnju ponudu Bundeslige i Regio lige otvorene danas (`regio_offen`).
- Trošenje bez izmjene funkcija duela – okidači na `duelle`:
  - nastanak izazova (liga/kartica igrača, Revanche, „Freund herausfordern“, otvoreni duel) → izazivač, **strogo**
    (bez Konta: `fs:konto`, bez Fahrscheina: `fs:keine` – igra pokazuje rečenicu iz `de-DE.json`);
  - **„Duell starten“ – rezervacija** (odluka Kresimira 25. 11., 20:30): pri ulasku u traženje Fahrschein se odmah skida i
    sprema uz traženje (`duell_suche.fahrschein_buchung`; bez Konta / slobodnog Fahrscheina igrač ne ulazi). Nastane li slučajni
    par ili uđe u nečiji otvoreni duel, rezervacija postaje naplata tog duela. Izađe li bez duela (Abbrechen, odbijena ponuda,
    istek traženja nakon 2 min bez javljanja), vraća se. Odbije li drugi igrač ponudu, a ti tražiš dalje, Fahrschein ostaje
    rezerviran za sljedeći par. Tako ni dva uređaja s istim Kontom ne mogu potrošiti isti Fahrschein dvaput;
  - poveznica prijatelja i primljeni izazov: **besplatno**.
- Povrat: status odbijen / istekao / povučen / prekinut, a **nisu oba igrača odgovorila** ni na jedno pitanje → svaki plaćeni
  Fahrschein natrag (na istu stavku; ako je ona istekla, novi besplatni sa 7 dana).
- `fahrscheine_stand()` – stanje za igru; `paddle_ereignis` – grana `transaction.completed` s cijenom paketa (jednom po transakciji).

**Igra:**
- `components/Fahrscheine.tsx` (novo): `useFahrscheine`, `FahrscheinZeile` (Duell: broj, ⓘ, Fahrten +1 / Duell +1, Details s rokovima,
  paket), `FahrscheinHinweis` (redak ispod gumba), `FahrscheinKurz` (C1 traka), `fsGesperrt`.
- `Duell.tsx`: redak ispod kartice profila; „Duell starten“ i „Freund herausfordern“ isključeni bez Fahrscheina / za gosta.
- `spiel/HeuteDuell.tsx`: C1 traka „🎫 n“; C2 kartica redak ispod gumba; Tagesbilanz gumb isključen + redak kad nema.
- `lib/server.ts`: `fahrscheineStand`, tip `FahrscheineStand`; `rpc()` prevodi `fs:…` u tekst. `lib/abo.ts`: `kaufen("paket", …)`,
  `NEXT_PUBLIC_PADDLE_PREIS_PAKET`, `PAKET_BEREIT`.
- Tekstovi: `fahrscheine.*`, `tipp.fahrscheine`, `tipp.fahrscheine_paket`; `scripts/texte-pruefen.mjs` zna dinamičke `fahrscheine.fehler_*`.
- CSS: `.fs-*` na kraju `globals.css`.

**Odluke:** proba (Probe) ne dobiva mjesečne Fahrscheine (prijedlog Claude, otvoreno – i pitanje treba li proba uopće).
Rezervacija, „plaća samo pokretač“ i povrat nekrivom platiši – Kresimir 25. 11., vidi 7b.

## 7b. Dopuna 37-04b (25. 11., 20:30–20:42, odluke Kresimira)
Migracija `20261125235500_sprint37_04b_einmal_zahlen.sql` (37-04 je već pokrenut, pa nova datoteka; radi nakon bilo koje verzije):
- **Rezervacija pri „Duell starten“** (provjera slobodnih pri svakom izazovu, i na dva uređaja s istim Kontom).
- **Duel se plaća samo jednom – plaća onaj tko ga pokreće:** izazov / poveznica / Revanche → izazivač; otvoreni duel → onaj tko ga je
  otvorio (Ana), tko uđe ne plaća (Ben); slučajni par → **onaj koji je prvi počeo tražiti**. Onome tko ne plaća rezervacija se vraća
  kad izađe iz traženja.
- **Povrat:** duel bez rezultata u kojem nisu oba odgovorila ni na jedno pitanje → povrat; oba su počela pa je istekao → povrat samo
  ako platiša nije kriv (kriv = na potezu kad je istekao; kod odbijanja/povlačenja onaj tko je to napravio).
- Igra (`web/`) se ne mijenja.

## 8. Što testirati (Kresimir)
Prije: SQL Editor → `20261125230000_sprint37_04_fahrscheine.sql` → Run (nakon svih migracija 37-01 … 37-03).
1. Prijavljen igrač otvori Duell → redak „🎫 5 Fahrscheine“, ⓘ objašnjava, „Details“ pokazuje „5 · bis …“ (za 7 dana).
2. (nakon 37-04b) „Duell starten“ → odmah pri traženju 4 (rezervacija); „Abbrechen“ bez protivnika → opet 5. Slučajni par: onaj tko
   je prvi počeo tražiti ostaje na 4, drugi se vraća na 5. Otvoreni duel: tko ga je otvorio −1, tko uđe ništa. Dva uređaja s istim
   Kontom: s 1 Fahrscheinom drugi uređaj ne može tražiti ni izazivati („Keine Fahrscheine“).
3. „Freund herausfordern“ → −1; prijatelj otvori poveznicu i igra → njemu ništa ne skida (i kao gost).
4. Izazov iz kartice igrača / Revanche → −1; protivnik **odbije** → Fahrschein se vrati.
5. Otvoreni duel bez protivnika istekne (ili u SQL-u `select public.duell_ablauf();` nakon roka) → povrat.
6. Odvezi sve današnje vožnje (Bundesliga + otvorene Regio) → „Fahrten +1 ✓“ i broj +1; odgovori na jedno pitanje duela → „Duell +1 ✓“.
7. Zaliha 10 besplatnih: nova +1 se ne dodaje („Vorrat voll“), ali kvačica dana stoji.
8. Bez Fahrscheina (u SQL-u `update fahrscheine set rest = 0 where user_id = '…';`): gumbi isključeni, redak
   „Keine Fahrscheine · …“; početna C2 i Tagesbilanz isto.
9. Gost (bez Konta): „Duelle starten mit Konto …“ + Anmelden; primljeni izazov / poveznicu i dalje može igrati.
10. Abo (pravi, ne proba): pri prvom pogledu +300 „Abo · bis …“; trošenje najprije besplatni, zatim Abo.
11. Paket (tek kad bude Paddle proizvod): price ID u `fahrschein_einstellungen` i `.env.local` → pretplatnik bez besplatnih i
    s manje od 10 iz Aboa vidi poveznicu; nakon kupnje +2000 „Paket · ohne Ablauf“.
12. Promjena broja: `update fahrschein_einstellungen set wert = '400' where schluessel = 'abo_monat';` (vrijedi od sljedećeg mjesečnog).
13. (37-04b) Oba počela, protivnik prestao i duel istekao → platiša dobiva Fahrschein natrag; ako je platiša prestao → bez povrata.
