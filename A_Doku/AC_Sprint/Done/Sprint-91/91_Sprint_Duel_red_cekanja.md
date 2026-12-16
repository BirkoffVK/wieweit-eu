# Sprint 91 – Duel bez traženja: red čekanja završenih duela

Razgovor Kresimir – Claude, 15. 12. 2026. Dueli su uvijek asinkroni, pa traženje protivnika (online, potvrda „Igraš?“) nema smisla.

## Odluke (Kresimir, 15. 12. 2026)

| # | Odluka |
|---|---|
| O1 | **Nema traženja.** Pokretanje duela nikad ne traži protivnika, nema potvrde „Igraš?“, odbrojavanja ni čekanja na online igrače. |
| O2 | **Autor odigra cijeli duel do kraja**, zatim duel (bez protivnika) ide u **red čekanja**. Rezultat autora se ne pokazuje dok protivnik ne završi. |
| O3 | **Pokretanje duela:** igra prvo pokaže **3 najstarija duela iz reda** (isti jezik duela, ne vlastiti), **bez filtera po rangu**, s **imenom autora i vrstom** (Skretnica / klasični), **bez tema** (iznenađenje je dio igre). Prihvati → igra ista pitanja; ne prihvati → pokreće se vlastiti novi duel. |
| O4 | **Nikad se ne ulazi u nezavršen duel** – u red ulazi samo duel koji je autor odigrao do kraja (nitko ne ostaje visiti). |
| O5 | **Skretnica na prvom mjestu** pri izboru vrste duela. |
| O6 | **Klasični duel: 3 teme**, bira ih autor **na početku**; kad igra krene, nema više prekidanja ni biranja između rundi. Protivnik igra iste teme i ista pitanja. |
| O7 | **Skretnica: 40 tvrdnji** (prije 80), 90 s, −5 s za netočan odgovor. **Broj tvrdnji je parametar u adminu** (Pravila), tamo se podešava. |
| O8 | Duel čeka u redu **dan pokretanja i sljedeći dan**, zatim se briše bez rezultata: **pokrenut 15. → briše se 16. u 24:00** (ponoć po danu igre, kao zatvaranje dana). Parametar `duel_red_dani` = 2 (dan pokretanja se broji). |
| O9 | **Prijelaz:** svi dosadašnji neiskorišteni dueli (otvoreni / bez protivnika) brišu se **16. 12. 2026 u 24:00** (isto pravilo kao O8). |
| O10 | Ostaju: **izazov prijatelja** i **izazov poveznicom** (kao sada). |

Usput (15. 12.): Skretnica nije imala pitanja za 30 novih jezika (popis se gradi iz duela, nije osvježen nakon upisa) → `weiche_fragen_auffrischen` izveden: **472.351 pitanje na 42 jezika** (≈ 9.650 sq … 12.180 nl). Generator Skretnice uz svako pitanje pokazuje jedan odgovor (pola točnih, inače nasumično jedan od 3 netočna); ponavljanje se računa po pitanju.

## Podsprintovi (izvodi Claude, SQL i deploy nakon svakog)

| # | Što | Gdje |
|---|---|---|
| 91-01 | **Parametri u adminu:** `fahrschein_einstellungen` dobiva `weiche_niz` (40), `duel_red_dani` (2), `duel_teme` (3); `weiche_konst()` / `duell_konst()` čitaju iz tablice (zadano kao dosad gdje nema retka). Admin › Pravila pokazuje ih u skupini Duel. | baza, admin |
| 91-02 | **Red čekanja u bazi:** stanje duela „u redu“ (autor završio, nema protivnika); `duel_red(p_jezik)` → 3 najstarija (ime autora, vrsta), bez tema i rezultata; `duel_iz_reda_prihvatiti(id)` (zaključavanje: jedan duel = jedan protivnik); istek nakon `duel_red_dani` u noćnom poslu. | baza |
| 91-03 | **Klasični duel s 3 teme na početku:** autor bira 3 teme pri pokretanju, sva pitanja duela odrede se odmah; runde bez biranja između njih; protivnik iz reda igra isti niz. | baza, igra |
| 91-04 | **Igra – pokretanje duela:** ekran „Pokreni duel“: (1) do 3 duela iz reda (ime, vrsta) s „Prihvati“, (2) „Novi duel“ → vrsta (Skretnica prva) → teme → igra bez prekida → na kraju „Tvoj duel čeka protivnika“. Uklanja se `DuellSucheBox` (traženje, potvrda, odbrojavanje). Rezultat tek kad oba završe. | igra (Duell.tsx) |
| 91-05 | **Čišćenje:** brisanje `duell_suche`, `duell_suchen`, `duell_bestaetigen`, `duell_suche_beenden` i nekorištenih tekstova (`duell.suche*`, `duell.gefunden`, `duell.mitspielen_frage` …) – nakon deploya 91-04. Jednokratno brisanje neiskorištenih duela **16. 12. 2026 u ponoć** (O9). | baza, igra |
| 91-06 | **Tekstovi i čarobnjak duela:** novi ključevi (red čekanja, „čeka protivnika“) u `de-DE.json` → prijevod svih jezika sučelja (Haiku, kao `_tmp/ui_rupe_1512`); čarobnjak „duel“ prilagođen novom tijeku. | igra, baza |

Otvoreno za provjeru pri izvedbi: kako se Skretnica i klasični duel danas spremaju (`duelle.art`, `duell_runden`, `weiche_niz`, `weiche_spiel`) – 91-02/03 grade na tome, bez novih tablica gdje nije nužno.

## Izvedba (15. 12. 2026)

| # | Stanje | Napomena |
|---|---|---|
| 91-01 | ✅ baza, admin kod (čeka deploy admina) | `fahrschein_einstellungen` skupina `duell`: `weiche_niz` 40, `duel_teme` 3, `duel_red_dani` 2, `duel_fragen_tema` 5; `weiche_konst()` čita `weiche_niz`. Admin › Pravila › Duel. |
| 91-02 | ✅ baza | `duell_red()` (3 najstarija, **jedan po autoru**, isti jezik, bez ranga), `duell_red_prihvatiti()` (zaključavanje), `duell_red_frist()` (kraj sljedećeg dana, `standard_zone`); `duell_ablauf`: istekli otvoreni duel → status abgelaufen (Fahrschein se vraća) → brisanje; `offen_max` 1 → 5; O9: postojeći otvoreni dueli rok 16. 12. 24:00. |
| 91-03 | ✅ baza, igra | `duelle.runden_n`, `duelle.themen_vorab` (novi dueli true, stari po rundama); `duell_themen()`, `duell_themen_waehlen()`; klasični duel = **3 teme × 5 pitanja (15, kao prije)**; `duell_schritt` / `duell_antwort_intern` / `duell_detail` bez fiksnih 5 × 3. |
| 91-04 | ✅ igra (čeka deploy web + worker) | `DuellStartBox` umjesto traženja (prazan red → odmah novi duel), `ThemenWahl`, Skretnica lijevo u izboru vrste, tablica rundi po duelu; `duellSuchen` / `duellBestaetigen` / `duellSucheBeenden` uklonjeni iz klijenta. |
| 91-05 | ✅ baza (nakon deploya 15. 12.) | obrisani `duell_suchen`, `duell_bestaetigen`, `duell_suche_beenden`, `fs_reservierung_nutzen`, `fs_suche_neu`, tablica `duell_suche`; `fahrschein_rueck`, `fs_duell_neu`, `duell_ablauf`, `duell_offen_erstellen`, `duell_link_erstellen`, `duell_merge`, `admin_igra_loeschen`, `meine_duelle` bez njih; 1 rezervirani Fahrschein vraćen. |
| 91-06 | ✅ tekstovi | 6 novih + 7 promijenjenih ključeva („Runde {r}“ bez „von 5“, čarobnjak duela) na 39 jezika (Haiku, naziv „Duel“ i „Skretnica“ po jeziku); 7 nekorištenih ključeva traženja uklonjeno iz `de-DE.json`. |
