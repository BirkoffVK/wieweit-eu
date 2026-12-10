# 73-03 Tekstovi bez padeža i roda; sitni tekstovi

Pregled: [Sprint 73](73_Sprint_Ispravci_nakon_pregleda.md) · izvor: [pregled igre](../Sprint-72/72_Ponovljeni_pregled_test_2026-12-08.md), poglavlje 8.
Aplikacija: `B_App/web`. Tekstovi: **da** – `web/texte/*.json` + SQL (baza je izvor istine).

## Načelo

Ime kolodvora ili razine umetnuto iza prijedloga traži padež, koji igra ne može sklanjati. **Rješenje je preoblikovati rečenicu tako da padež nije potreban** (dvotočka, strelica, „·“) – i to u njemačkom masteru, pa u svim jezicima. Time se problem rješava i za jezike koji tek dolaze (es, tr, it, uk …). Rod: bezlični oblik.

## Nalazi – igra, hrvatski

| # | Sada | Snimka | Prijedlog |
|---|---|---|---|
| 1 | „Polazak iz Magdeburg“ | [danas hr](../Sprint-72/snimke/gost-hr-mob-04-danas-ponovno.jpg) | „Polazak: Magdeburg“ |
| 2 | „Danas od Magdeburg“ | [danas hr](../Sprint-72/snimke/gost-hr-mob-04-danas-ponovno.jpg) | „Danas: Magdeburg → Saarbrücken“ |
| 3 | „355 km do Bamberg“ | [danas prijavljen](../Sprint-72/snimke/prij-hr-mob-01-danas.jpg) | „355 km · cilj Bamberg“ (uskladiti s 73-02) |
| 4 | „još 2 do Drvo / Bakar / Kamen / Zlato“ | [postignuća](../Sprint-72/snimke/prij-hr-mob-15-postignuca.jpg) | „još 2 · razina Bakar“ |
| 5 | „Danas si već vozio“, „Prošao si“ (muški rod) | [bilanca hr](../Sprint-72/snimke/gost-hr-mob-01-bilanca-vrh.jpg) · [dnevnik](../Sprint-72/snimke/gost-hr-mob-03-dnevnik.jpg) | „Današnja je vožnja odvožena“, „Prijeđeno:“ |
| 6 | „Na dan“ | [putovanja](../Sprint-72/snimke/gost-hr-mob-19-putovanja.jpg) | „Tog dana“ ili „Dan“ |
| 7 | „Prikaži na mreži“ | [putnik postavke](../Sprint-72/snimke/prij-hr-mob-13-putnik-postavke.jpg) | „Prikaži me drugim igračima“ |
| 8 | „Izbriši zavičaj“ uz polje „Matični kolodvor“ | [putnik pc](../Sprint-72/snimke/prij-hr-pc-05-putnik-postavke.jpg) | „Izbriši matični kolodvor“ |
| 9 | „Izbriši“ i „Obriši“ pomiješano | [putnik dno](../Sprint-72/snimke/gost-hr-mob-27-putnik-dno.jpg) | svugdje „Izbriši“ |
| 10 | Zamjenski tekst „Mjesto ili poštanski“ odrezan | [putnik](../Sprint-72/snimke/gost-hr-mob-26-putnik-sredina.jpg) | „Mjesto ili pošt. broj“ |
| 11 | „Pseudo-jezik [xx] uključen“ | [putnik test](../Sprint-72/snimke/prij-hr-mob-14-putnik-test.jpg) | prikazivati samo na testu; ne u produkciji |
| 12 | Naslov kartice preglednika „WieWeit? – Quiz“ i logo „– Quiz“ ne prate jezik | [danas hr pc](../Sprint-72/snimke/prij-hr-pc-01-danas.jpg) | „– kviz“ na hr (admin to već radi: „WieWeit? – kviz · Admin“) |

## Nalazi – igra, njemački (master)

| # | Sada | Snimka | Prijedlog |
|---|---|---|---|
| 13 | „1 Tage in Folge“ | [lernen](../Sprint-72/snimke/gost-de-mob-30-lernen-popis.jpg) | oblik za jedninu: „1 Tag in Folge“ (isto u svim jezicima – oblici po broju) |
| 14 | „Kein Passwort.“ | [dijalog](../Sprint-72/snimke/gost-de-mob-44-konto-dijalog.jpg) | „Du brauchst kein Passwort – wir schicken dir einen Link.“ |
| 15 | „Wie das Spiel (Deutsch (Deutschlar“ – dvostruke zagrade, odrezano | [fahrgast](../Sprint-72/snimke/gost-de-mob-46-fahrgast-sredina.jpg) | „Wie das Spiel · Deutsch (Deutschland)“; polje dovoljno široko |

## Već provjereno – ne provjeravati ponovno

Hrvatsko sučelje je cjelovito: na svim pregledanim ekranima nema zaostalog njemačkog teksta. Parovi pojmova de ↔ hr koji su u redu popisani su u tablici 8.1 pregleda igre – **ne dirati ih**.

## Otvoreno

- Iste rečenice u **en-GB** i ostalim jezicima nisu pregledane; pri izmjeni ključa uskladiti sve jezike.
- Odgovori u pitanjima („Aletschgletscher“, „Saale most“, veliko / malo slovo) su **sadržaj**, ne tekst sučelja → [73-11](73-11_Sadrzaj_pitanja.md).

## Gotovo kad

Nijedan tekst sučelja ne stavlja ime kolodvora ili razine iza prijedloga; nema muškog / ženskog roda u obraćanju igraču.

## Izvedeno (8. 12. 2026)

SQL `supabase/migrations/Done/20261208190000_sprint73_03_tekstovi_bez_padeza.sql` – **izveo Claude na produkciji**; zrcala `web/texte/*.json` usklađena. Pretraga cijelog `de-DE.json` / `hr-HR.json` po „prijedlog + {ime}“ – uz nalaze iz pregleda ispravljeno sve što stavlja ime kolodvora, razine, lige ili igrača iza prijedloga.

**1. Jezično neutralni oblik – isti u svim jezicima (bez prijevoda)**
| Ključ | Novo |
|---|---|
| `bilanz.km_bis` (#3) | `📍 {ort} · {km}` (kolodvor = zadnji dosegnuti, 73-02) |
| `teilen.km_bis` | `{km} · 📍 {ort} {emojis}` |
| `klient.hin_bis` (Worker) | `{proz} · 📍 {ort}` |
| `frage.in_ort` | `📍 {ort}` |
| `ligen.strecke_bis` | `{von} → {nach} · 📍 {bis}` |
| `spieler.heute` | u svakom jeziku „· bis/do {bis}“ → „· 📍 {bis}“ (ostatak rečenice ostaje) |

**2. Novi njemački izvor + prijevod u 34 jezika** (de / hr / en ovdje; ostalo u SQL-u)
| Ključ | de | hr |
|---|---|---|
| `start.ab` (#2) | Heute · Start: {ort} | Danas · polazak: {ort} |
| `start.abfahrt_in` (#1) | Abfahrt: {ort} | Polazak: {ort} |
| `erfolge.fast_noch` (#4) | noch {n} · Stufe {stufe} | još {n} · razina {stufe} |
| `lernen.angekommen_in` | Angekommen: {ort}! | Dolazak: {ort}! |
| `frage.frage_zu` | Frage · {ort} | Pitanje · {ort} |
| `einladung.laedt_dich` | {von} lädt dich ein: {liga} | {von} te poziva: {liga} |
| `ligen.von` | · Leitung: {name} | · vodi: {name} |
| `gruppe.von` | Von: {name} | Od: {name} |
| `pfad.zurueck_zu` | Zurück: {ziel} | Natrag: {ziel} |
| `frage.meinst_du` | Meinst du: {name}? | Misliš li: {name}? |
| `konto.kein_passwort` (#14) | Du brauchst kein Passwort – wir schicken dir einen Code. | Lozinka nije potrebna – šaljemo ti kod. |
| `lernen.serie` (#13) | Serie (Tage) | Niz (dana) |

#14: prijava ide kodom (ne poveznicom), zato „Code“. #13: „1 Tage in Folge“ riješeno natpisom bez broja u rečenici („1 · Serie (Tage)“) – bez novih oblika po broju. Varijante s vlastitim retkom (bs-BA, es-AR, fr-CA) dobile su isti oblik.

**3. Samo hrvatski – bez roda, „Izbriši“, nazivi** (#5–#10)
- Rod: `konto.angemeldet_*` / `abgemeldet` („Prijava je uspjela ✓ …“, „Prijava: {email}“), `speicher.anderes`, `start.schon_gefahren` („Današnja je vožnja već odvožena …“), `bilanz.durchfahren` / `fahrtenbuch.weit_gekommen` („Prijeđeno:“), `ligen.max_erstellt`, `duell.du_abgelehnt` („Odbijeno.“), `duell.teilen_sieg` / `teilen_niederlage` („… duel protiv igrača {name}: pobjeda {stand}!“), `duell.eingeladen` („Poziv poslan ✓“), `server.nicht_angemeldet`, `db.probe_genutzt`, `klient.gefahren`, `tipp.duell_perfekt`, `tipp.heimat`, `tipp.stat_halt`, `db.liga_antworten_erst_fahren`, `mitspieler.blockiert_marke`.
- `worker.zum_tag` „Na dan“ → „Otvori dan“ (#6); `fahrgast.online_zeigen` → „Prikaži me drugim igračima“ (#7); `fahrgast.heimat_loeschen` → „Izbriši matični kolodvor“, `mitspieler.heimat` → „Matični kolodvor: {ort}“ (#8); „Obriši“ → „Izbriši“ u `daten.*` i `test.*` (#9); `fahrgast.ort_oder_plz` → „Mjesto ili pošt. broj“ (#10).

**4. Kod**
- #12: `web/lib/texte.ts` `spracheBereit` postavlja `document.title = t("meta.titel")` (hr „WieWeit? – kviz“); `components/Teile.tsx` – dodatak uz logo iz `meta.titel` („– kviz“ na hr) umjesto upisanog „– Quiz“.
- #15: `components/Fahrgast.tsx` – „Wie das Spiel · Deutsch (Deutschland)“ (bez dvostrukih zagrada).
- #11: pseudo-jezik se već prikazuje **samo u Testmodusu** (`Ansichten.tsx`, blok `TESTMODUS`) – Kresimir-Test je testni račun, u produkciji ga igrači ne vide. Bez izmjene.
- `npx tsc --noEmit` bez grešaka.

**Za Kresimira:** build igre (`npm run build`) + worker (`npm run deploy`).

**5. Rod u ostalim slavenskim jezicima (dopuna, isti dan)** – SQL `Done/20261208191000_sprint73_03b_rod_slavenski.sql` + `Done/20261208191500_sprint73_03c_sl_two.sql`, izveo Claude; zrcala usklađena.
- Metoda: skeniranje svih ključeva po obrascima muškog roda (l-particip uz „si / jsi / си“, -łeś, pridjevi „prijavljen / přihlášen / zalogowany …“, „sam / сам“) + unija ključeva koji su bili muški u bilo kojem jeziku → ručni pregled vrijednosti u svih 10 jezika.
- 169 tekstova u 11 jezika: sr-RS 26, sl-SI 22, cs-CZ 21, sk-SK 23, pl-PL 16, uk-UA 18, bg-BG 15, mk-MK 13, bs-BA 4, sr-ME 2, hr-HR 4 (promakli u prvom prolazu: `db.duell_selbst`, `db.spieler_selbst` „samoga sebe“, `konto.nicht_offiziell` „si vozio ranije“, `lernen.savladano_tipp` „si je pogodio“).
- Isti obrasci kao u hrvatskom: „Prijava je uspjela ✓“ / „Přihlášení: {email}“, „Odbijeno.“, „Današnja vožnja je već odvožena“, „… jer je istog dana već postojala ranija vožnja“, „Runde u kojima su sva tri odgovora točna“, „stanice do kojih te je već dovela neka vožnja“, „· blokirano“, dijeljenje duela bez „Pobijedio sam“. Poljski / ukrajinski duel: „Pojedynek „WieWeit?” · {name}: wygrana …“ (bez padeža iza „z“).
- Oblici množine (one / few / many / two / other) spojeni s postojećima – provjereno u bazi (sl-SI zadržao „two“, ispravljen posebno).
- bg / mk: aorist („Загубих“, „возеше“) je bez roda i ostaje; mijenjani samo l-oblici („си пътувал“, „си бил“).
- Ostaje namjerno: slaganje s imenicom („račun je blokiran“, „Putnik (prijavljen)“), opće „tko je vozio“ u javnom tekstu (`worker.oeffentlich_hinweis` sr/bs/hr).

**Otvoreno:** širina polja jezika u Fahrgastu (#15, drugi dio) nije mijenjana – tekst je sada kraći. Ostali jezici s rodom u 2. licu (npr. es, it, pt, fr pridjevi; he/ar nisu u igri) nisu pregledani.
