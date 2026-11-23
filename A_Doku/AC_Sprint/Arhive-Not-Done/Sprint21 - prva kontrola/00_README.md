# Sprint 21 — prva kontrola UI/UX (procjena po zlatnim pravilima)

> Mapa skuplja sve što se tiče prve cjelovite procjene UI/UX igre „Wie weit?“: nalaze, ocjenu prema zlatnim pravilima,
> odluke Kresimira, pravilo za tekst i prijedloge sprintova 25–31. Složeno 23. 11. 2026 na zahtjev Kresimira
> („sve dokumente koji su bitni i nalaze spremiti u folder … sve što se tiče ove analize“).
> **Stanje:** procjena gotova (tri kruga, 23. 11. 2026). **Sprint 25 nije započet** – čeka Kresimirov znak.

## 1. Što je u mapi
| Datoteka | Što je |
|---|---|
| `00_README.md` | ovaj pregled |
| `01_Nalazi_cjeloviti_izvjestaj.md` | **cijeli izvještaj** (prije: `21a_UX_nalazi_i_sprintovi_25plus.md`): što je pregledano, 87 nalaza A–O s težinom i prijedlogom, prolaz po tekstu (odj. 7, 8.5), **ocjena prema zlatnim pravilima (odj. 10)**, tragovi u dev-bazi |
| `02_Odluke_Kresimira.md` | sve odluke 23. 11. 2026 na jednom mjestu + što je još otvoreno |
| `03_Tekst_pravilo_1-7_i_strozi_prolaz.md` | zlatno pravilo 1.7 (tekst u igri) i drugi, stroži prolaz po tekstovima |
| `25_Sprint_Greske_i_tekstovi.md` | 27 nalaza – prvo pad igre (O1), greške nakon vožnje, krivi tekstovi, kraćenje teksta |
| `26_Sprint_Tok_na_mobitelu.md` | 13 nalaza – gumb za dalje uvijek vidljiv, manje zaklanjanja karte |
| `27_Sprint_Prvi_dolazak.md` | 4 nalaza – uvod, pravilo iznad izbora, koliko je odgovor rijedak |
| `28_Sprint_Tagesbilanz_sto_sad.md` | 8 nalaza – novi redoslijed, „Teilen“ gore, sljedeći korak, Fahrtenbuch na mobitelu |
| `29_Sprint_Navigacija_i_Duell.md` | 15 nalaza – Duell u navigaciji, tipka „natrag“, „Mein Spiel“ / „Konto“, duel po rundama, 24 teme |
| `30_Sprint_Pristupacnost_i_izgled.md` | 8 nalaza – kontrast, 44 px, veličine slova, naslovi |
| `31_Sprint_Reisen_Bahnhoefe_ostatak.md` | 8 nalaza – Reisen, Bahnhöfe, Abo, podaci + što još nije pregledano |
| `21a_snimke/` | 37 snimaka zaslona (01–20 prvi krug, 21–30 drugi, 31–37 treći); brojevi u zagradama u izvještaju upućuju na njih |

**Zlatna pravila** ostaju na svom mjestu jer vrijede za svaki sprint: `../21_Sprint_VAZNO_UI_UX_procjena.md`
(odjeljak 1; od 23. 11. 2026 i **1.7 – tekst u igri**).

## 2. Rezultat u brojkama
- **87 nalaza:** težina 4 (katastrofa) **1** · težina 3 (veći) **17** · težina 2 (manji) **36** · težina 1 (kozmetika) **31** · bez težine 2.
- **Prema zlatnim pravilima** (26 pravila, odjeljak 10 izvještaja): 🟢 dobro **4** · 🟡 djelomično **15** · 🔴 slabo **6** · ⚪ nije mjereno **1** (brzina).
- **Jedina težina 4:** O1 – igra se ruši kad prijavljeni igrač prijeđe iz Regio lige natrag u Bundesligu (prva stavka Sprinta 25).
- **Šest slabih pravila:** prvi dolazak · kontrola i izlaz · prepoznavanje umjesto pamćenja · jednostavnost · Fitts (gumb ispod ruba zaslona) · kontrast.
- **Dobro:** poruke o greškama · ne oslanja se samo na boju · dnevna navika bez pritiska · bez manipulativnih obrazaca.

## 3. Sprintovi iz procjene
Svaki od 87 nalaza dodijeljen je točno jednom (provjereno skriptom pri izradi sprint-dokumenata).

| Sprint | Naziv | Nalaza | Veličina |
|---|---|---|---|
| 25 | Greške, netočni i suvišni tekstovi | 27 | srednji do veći |
| 26 | Tok vožnje i duela na mobitelu | 13 | srednji |
| 27 | Prvi dolazak | 4 | srednji |
| 28 | Tagesbilanz i „što sad?“ | 8 | srednji |
| 29 | Navigacija i Duell | 15 | veći (prije izvedbe razdvojiti na 29a i 29b) |
| 30 | Pristupačnost i dosljedan izgled | 8 | srednji |
| 31 | Reisen i Bahnhöfe + ostatak pregleda | 8 | manji |
| 21b | Test s 5 ljudi + čitanje njemačkih tekstova | – | nakon 25–30 |

Izvan sprintova (4): F3 (što pretplata nudi – tema odgođena), E5 (nestaje s testnim pitanjima), H2 (brzina – mjeriti na
buildu za objavu, 07 / 08), M4 (primjeri u Regio pitanjima – za autore pitanja). Redoslijed nakon toga: 07 → 08.

Kad sprint počne, njegov dokument se dopunjuje („Što je ugrađeno“, testna lista) i po dogovoru kopira u projekt.

## 4. Što još nedostaje do potpune procjene
1. Lighthouse / axe na buildu za objavu (brzina, automatska pristupačnost) – 07 / 08.
2. Pravi mobitel: tipkovnica uz pitanje (B3), zvuk, brzina – Kresimirov test.
3. Test s 5 ljudi i izvorni govornik za njemačke tekstove – 21b.
4. Preuzimanje podataka, Paddle-stranice, admin u pregledniku – Sprint 31.

## 5. Kopije u projektu „wieweit.eu“ (claude.ai)
- `claude/Sprint21/00_README.md`, `claude/Sprint21/02_Odluke_Kresimira.md`, `claude/Sprint21/03_Tekst_pravilo_1-7_i_strozi_prolaz.md` – iste kao ovdje.
- Izvještaj je u projektu u dva dijela (cijela datoteka je prevelika za jedan upis):
  `claude/21a_UX_nalazi_i_sprintovi_25plus.md` (odjeljci 1–8) i `claude/21a_dio2_treci_krug_i_zlatna_pravila.md` (odjeljci 9–11).
  Mjerodavna je datoteka na disku.
- Sprint-dokumenti 25–31 zasad su samo na disku; u projekt idu kad sprint počne.

## 6. Promjene u kodu i podacima tijekom procjene
- Kod: samo `B_App/web/next.config.mjs` – u `allowedDevOrigins` dodan `"127.0.0.1"` (drugi prozor = zaseban gost; vrijedi
  samo za `next dev`). Kopija prije: `B_App/web/_tmp/sprint21a-vorher-2026-11-23/next.config.mjs.txt`.
- Dev-baza: tragovi pregleda popisani su u izvještaju (odjeljci 1, 8.7, 9.6, 11.4) – u Kresimirovom računu ostaju liga
  „UX-Test“, vožnja Regio West 23. 11. i tri duela; Rang 985.
