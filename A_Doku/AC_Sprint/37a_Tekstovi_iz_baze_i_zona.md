# 37a — Tekstovi iz baze i vremenska zona (popis iz Sprinta 37)

> Napisano 25. 11. 2026 tijekom Sprinta 37 (točke 7.3 i 7.6 sprint-dokumenta). **Ništa od ovoga nije mijenjano u bazi** –
> popis je za odluku kako dalje. Poruke iz baze igra danas prikazuje kako stignu (njemački tekst).

## 1. Poruke iz SQL funkcija koje vidi igrač (53)

Funkcije javljaju grešku tekstom (`raise exception '…'`). Za drugi jezik trebaju kod umjesto teksta – kao što sada radi server (`fahrt`).

| Poruka | Funkcija (zadnja migracija) |
|---|---|
| Einreichen ist nur bis Mitternacht des Spieltags möglich | `kandidat_waehlen` (20261119100000_sprint04a_kandidat.sql) |
| Für diese Frage ist schon eine Antwort eingereicht | `kandidat_waehlen` (20261119100000_sprint04a_kandidat.sql) |
| Bei dieser Frage gibt es nichts einzureichen | `kandidat_waehlen` (20261119100000_sprint04a_kandidat.sql) |
| Für die Probe brauchst du ein Konto mit E-Mail. | `probe_starten` (20261120230000_sprint06b_heimat_bahnhof.sql) |
| Die Probe hast du schon genutzt. | `probe_starten` (20261120230000_sprint06b_heimat_bahnhof.sql) |
| Du hast schon ein Abo. | `probe_starten` (20261120230000_sprint06b_heimat_bahnhof.sql) |
| Diese Regio-Liga gibt es nicht. | `probe_starten` (20261120230000_sprint06b_heimat_bahnhof.sql) |
| Bitte trage zuerst deine Heimat ein (Fahrgast → Heimat). | `probe_starten` (20261120230000_sprint06b_heimat_bahnhof.sql) |
| Deine Heimat-Liga gibt es mit dem Abo – wähle für die Probe eine andere Regio-Liga. | `probe_starten` (20261120230000_sprint06b_heimat_bahnhof.sql) |
| Freundesligen gründen kannst du mit einem Konto (E-Mail). | `liga_erstellen` (20261120240000_sprint13_ligen.sql) |
| Der Name der Liga braucht 3 bis 40 Zeichen. | `liga_verwalten` (20261120240000_sprint13_ligen.sql) |
| Du bist schon in % Freundesligen – verlasse zuerst eine. | `liga_erstellen` (20261120240000_sprint13_ligen.sql) |
| Das ist keine Einladung in eine Freundesliga. | `liga_beitreten` (20261120240000_sprint13_ligen.sql) |
| Diese Liga ist voll (% Mitglieder). | `liga_beitreten` (20261120240000_sprint13_ligen.sql) |
| Das darf nur der Organisator der Liga. | `liga_verwalten` (20261120240000_sprint13_ligen.sql) |
| Den Organisator kann man nicht entfernen. | `liga_verwalten` (20261120240000_sprint13_ligen.sql) |
| Diese Liga gibt es nicht oder du bist kein Mitglied. | `liga_monat` (20261123160000_sprint20_bahnpunkte_erfolge.sql) |
| Dieser Tag kommt erst noch. | `liga_tabelle` (20261120240000_sprint13_ligen.sql) |
| Ältere Tage der Freundesliga gibt es mit dem Abo. | `liga_tabelle` (20261120240000_sprint13_ligen.sql) |
| Dich selbst kannst du nicht blockieren. | `spieler_blockieren` (20261122200000_sprint18_freundesligen.sql) |
| Diesen Fahrgast gibt es nicht. | `spieler_blockieren` (20261122200000_sprint18_freundesligen.sql) |
| Duelle gibt es mit einem Konto (E-Mail) – melde dich unter Fahrgast an. | `duell_uid` (20261123110000_sprint19c_duell_gaeste.sql) |
| Du hast schon % laufende Duelle – spiele zuerst eines zu Ende. | `duell_grenze_pruefen` (20261123100000_sprint19b_duell.sql) |
| Gerade gibt es zu wenige Duell-Fragen. Bitte versuche es später noch einmal. | `duell_runde_vorbereiten` (20261124150000_sprint30_duell_v2.sql) |
| Diese Frage ist schon beantwortet. | `duell_antwort_intern` (20261124150000_sprint30_duell_v2.sql) |
| Gegen dich selbst kannst du nicht spielen. | `duell_herausfordern` (20261123120000_sprint19c_duell_ganz.sql) |
| Herausfordern kannst du nur Mitspieler aus deinen Freundesligen. | `duell_herausfordern` (20261123120000_sprint19c_duell_ganz.sql) |
| Mit diesem Fahrgast ist kein Duell möglich. | `duell_link_annehmen` (20261124130000_sprint28_duell_link.sql) |
| Dieser Mitspieler hat noch kein Konto – Duelle gibt es nur mit Konto. | `duell_herausfordern` (20261123120000_sprint19c_duell_ganz.sql) |
| Mit diesem Mitspieler läuft schon ein Duell. | `duell_herausfordern` (20261123120000_sprint19c_duell_ganz.sql) |
| Diese Herausforderung gibt es nicht mehr. | `duell_ablehnen` (20261123120000_sprint19c_duell_ganz.sql) |
| Du hast schon ein offenes Duell – warte, bis jemand einsteigt. | `duell_offen_erstellen` (20261123100000_sprint19b_duell.sql) |
| Dieses Duell gibt es nicht. | `duell_detail` (20261124150000_sprint30_duell_v2.sql) |
| Gerade ist kein Gebiet zu wählen. | `duell_runde_waehlen` (20261123100000_sprint19b_duell.sql) |
| Dieses Gebiet steht nicht zur Wahl. | `duell_runde_waehlen` (20261123100000_sprint19b_duell.sql) |
| In diesem Gebiet gibt es gerade zu wenige Fragen – wähle ein anderes. | `duell_runde_waehlen` (20261123100000_sprint19b_duell.sql) |
| Dieses Duell läuft nicht. | `duell_antworten` (20261123100000_sprint19b_duell.sql) |
| Revanche gibt es nach dem Duell. | `duell_revanche` (20261123140000_sprint19c_duell_danach.sql) |
| Diesen Gegner gibt es nicht mehr. | `duell_liga_einladen` (20261123140000_sprint19c_duell_danach.sql) |
| Dieser Gegner hat kein Konto – Duelle gibt es nur mit Konto. | `duell_revanche` (20261123140000_sprint19c_duell_danach.sql) |
| Mit diesem Gegner läuft schon ein Duell. | `duell_revanche` (20261123140000_sprint19c_duell_danach.sql) |
| Einladen kannst du mit einem Konto (E-Mail). | `duell_liga_einladen` (20261123140000_sprint19c_duell_danach.sql) |
| Diesen Fahrgast kannst du nicht einladen. | `duell_liga_einladen` (20261123140000_sprint19c_duell_danach.sql) |
| In diese Freundesliga kannst du nicht einladen. | `duell_liga_einladen` (20261123140000_sprint19c_duell_danach.sql) |
| Dein Gegner ist schon in dieser Freundesliga. | `duell_liga_einladen` (20261123140000_sprint19c_duell_danach.sql) |
| Diese Einladung gibt es nicht mehr. | `liga_einladung_antworten` (20261123140000_sprint19c_duell_danach.sql) |
| Diese Freundesliga nimmt gerade niemanden auf. | `liga_einladung_antworten` (20261123140000_sprint19c_duell_danach.sql) |
| Höchstens 3 Abzeichen. | `abzeichen_setzen` (20261123160000_sprint20_bahnpunkte_erfolge.sql) |
| Du hast schon 3 offene Herausforderungen per Link – warte, bis jemand einsteigt. | `duell_link_erstellen` (20261124130000_sprint28_duell_link.sql) |
| Diese Herausforderung gibt es nicht (mehr). | `duell_link_annehmen` (20261124130000_sprint28_duell_link.sql) |
| Diese Herausforderung hat schon jemand angenommen oder sie ist abgelaufen. | `duell_link_annehmen` (20261124130000_sprint28_duell_link.sql) |
| Dein Gegner spielt noch seine Fragen – versuch es gleich noch einmal. | `duell_link_annehmen` (20261124130000_sprint28_duell_link.sql) |
| Mit diesem Fahrgast läuft schon ein Duell. | `duell_link_annehmen` (20261124130000_sprint28_duell_link.sql) |

## 2. Interne poruke (admin, cron, provjere) – ostaju kako jesu (26)

„journey_events se ne mijenjaju“, „Tag % (%) hat schon offizielle Fahrten – Inhalt wird nicht geändert“, „request_id gehört zu einem anderen Nutzer“, „Tag nicht veröffentlicht“, „Tag ist schon vorbei“, „Von/Nach gehören nicht zum Tagesdreieck“, „keine offizielle Hinfahrt für diesen Tag“, „Rückfahrt vor dem Ende der Hinfahrt“, „% se ne mijenja“, „nur für Admin“, „Eintrag % nicht gefunden“, „unbekannte Aktion %“, „Alias braucht die bestehende Antwort“, „Job % fehlt“, „Unbekannte Richtung“, „Fahrt nicht gefunden“, „Nur für die offizielle Fahrt“, „Frage nicht gefunden“, „Antwort nicht gefunden“, „%“, „Unbekannte Aktion“, „Pitanje % nema točno jedan točan odgovor.“, „Nicht angemeldet“, „gruppe: tag | woche | monat“, „Zeitraum zu lang (max. 800 Tage)“, „max. 400 Tage auf einmal“

## 3. Prijedlog (za odluku)

- **A – kod u bazi:** nova migracija prepisuje funkcije tako da javljaju kod (npr. `raise exception 'liga_voll' using detail = '…'`),
  igra prevodi kod (`server.<kod>` u texte/). Čisto, ali veća migracija (oko 40 funkcija) – prije drugog jezika.
- **B – prijevod u igri:** baza ostaje, igra prepoznaje poznate njemačke poruke i zamjenjuje ih tekstom iz texte/. Brzo, bez
  migracije, ali krhko (svaka promjena teksta u bazi kvari prepoznavanje).
- Preporuka Claudea: **A**, kad se odluči prvi jezik izvan njemačkog (de-AT/de-CH mogu i bez toga – isti njemački).

## 4. Vremenska zona – gdje je još upisan Europe/Berlin

- **Igra (web/):** `lib/fahrt.ts` (zadana zona u `zonenDatum`, `wandzeitMs`, `rueckFenster` – dijeli se sa serverom).
  Sprint 37: igra sada čita zonu iz igre (`spiele.yaml → zeitzone`) u Abo, Fahrtenbuch, Fahrgast i formatima datuma.
- **Server (`fahrt`):** koristi zadanu zonu iz `lib/fahrt.ts` (kopija `_shared/lib`).
- **Worker:** `seiten.ts` i `klient.ts` sada čitaju zonu (zadano Europe/Berlin; po ligi kad dođe drugi jezik).
- **Baza (migracije):**
  - `20261117170000_sprint02_basis.sql` – 5×
  - `20261118210000_sprint03e_seltenheit.sql` – 1×
  - `20261118210100_sprint03e_zeitplan.sql` – 1×
  - `20261119100000_sprint04a_kandidat.sql` – 1×
  - `20261119120000_sprint04c_reisen.sql` – 1×
  - `20261120200000_sprint06a_fahrtenbuch.sql` – 1×
  - `20261120240000_sprint13_ligen.sql` – 1×
  - `20261123100000_sprint19b_duell.sql` – 3×
  - `20261123160000_sprint20_bahnpunkte_erfolge.sql` – 9×
  - `20261123160100_sprint20_zeitplan.sql` – 1×
  - `20261124100000_sprint22_statistik.sql` – 3×
  - `20261124100100_sprint22_zeitplan.sql` – 1×
  - `20261124170000_test_heute_loeschen.sql` – 2×
  - `20261124180000_regio_dreieck.sql` – 1×

Promjena dana u ponoć po zoni igre u bazi = posebna migracija, najkasnije s prvim jezikom izvan srednjoeuropske zone (odluka 25. 11.).
