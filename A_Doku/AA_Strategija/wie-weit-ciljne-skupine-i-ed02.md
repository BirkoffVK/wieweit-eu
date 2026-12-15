# Ciljne skupine i izdanje ed_02 – osnovne definicije (nacrt, 7. 12. 2026)

Dogovor Kresimir – Claude, 7. 12. 2026. Nacrt za pregled; nakon potvrde vrijedi kao osnova za izbor pitanja, generator i editor.

## Cilj
- **ed_01** ostaje kakav jest: svih ~1.600 pitanja Kataloga u bazi rade i ne diramo ih.
- **ed_02 = paket za lansiranje**: 120 pitanja (15 dana × 8) temeljito pročišćenih i pripremljenih za svaku ciljnu skupinu.
  Kasnije isto za duel (~10 % po kategorijama).
- Uz pitanja razvijamo **metodu**: put jednog pitanja od njemačkog izvornika do objave za svaku ciljnu skupinu, zapisan korak po korak.
  Ta metoda je kasnije postupak za nova pitanja i nove jezike, a time i specifikacija editora.
- Ne očekujemo velik broj korisnika odmah: bolje malo pitanja dobre kvalitete nego mnogo prosječnih.

## Osnovni pojmovi
1. **Ciljna skupina = jezik + područje.** Za koga je igra (izbornik „Pitanja“). Područje je zemlja (DE) ili regija (DACH).
   Svaka ciljna skupina je zasebna igra: vlastiti dani, vlastita ljestvica. Skupine se ne miješaju.
2. **Izvorno pitanje (Master 0, njemački).** Jedno pitanje s jednom šifrom, iz kojeg nastaju sve jezične verzije.
3. **Verzija pitanja za ciljnu skupinu.** Prijevod pitanja i odgovora, popis odgovora za područje (K1/K2), aliasi skupine
   i provjera za taj jezik (K5).
4. **Izdanje (ed_01, ed_02 …).** Skup izvornih pitanja određene kvalitete.
5. **Paket ciljne skupine.** Pitanja izdanja koja su za tu skupinu provjerena i odobrena. Generator slaže dane samo iz paketa.
6. **Dan igre.** 8 pitanja iz paketa ciljne skupine po pravilima sastava (danas: 8 područja, 5 leicht + 2 mittel + 1 schwer).

## Ciljne skupine na lansiranju (12)
| Skupina | Jezik | Područje | Tko |
|---|---|---|---|
| de-DE | njemački | Njemačka | govornici njemačkog u Njemačkoj |
| de-AT | njemački | Austrija | govornici njemačkog u Austriji |
| de-CH | njemački | Švicarska | govornici njemačkog u Švicarskoj |
| hr-HR | hrvatski | Hrvatska | govornici hrvatskog u Hrvatskoj |
| sr-RS | srpski | Srbija | govornici srpskog u Srbiji |
| bs-BA | bosanski | BiH | govornici bosanskog u BiH |
| hr-DACH | hrvatski | DACH | dijaspora u Njemačkoj, Austriji i Švicarskoj |
| sr-DACH | srpski | DACH | dijaspora u Njemačkoj, Austriji i Švicarskoj |
| bs-DACH | bosanski | DACH | dijaspora u Njemačkoj, Austriji i Švicarskoj |
| en-GB | engleski | UK | govornici engleskog u UK |
| en-US | engleski | SAD | govornici engleskog u SAD |
| en-AU | engleski | Australija | govornici engleskog u Australiji |

- Dijaspora je za početak **jedna skupina za cijeli DACH** („vidjet ćemo kako će izgledati“).
- Hrvatski, srpski i bosanski su tri zasebna jezika, **svi na latinici**.

## Kombinacije jezika i stanje sadržaja (7. 12. 2026)
5 jezika, 12 ciljnih skupina, 4 prijevoda (njemački je izvornik).
**Sučelje igre je isto za sve skupine istog jezika** – dijaspora koristi sučelje svog jezika (hr-DACH = sučelje hr-HR itd.).
Skupine istog jezika dijele i prijevod pitanja; razlikuju se popisom odgovora za područje i aliasima skupine.

| Jezik | Ciljna skupina | Područje (popis odgovora) | Sučelje igre | Katalog (pitanja + odgovori) | Duel |
|---|---|---|---|---|---|
| **njemački** | de-DE | Njemačka | ✅ de-DE | ✅ izvornik (Master 0) | ✅ izvornik |
| | de-AT | Austrija | ✅ de-AT | ✅ isti tekst + aliasi AT | ✅ isti tekst (provjeriti u bazi) |
| | de-CH | Švicarska | ✅ de-CH | ✅ isti tekst + aliasi CH | ✅ isti tekst (provjeriti u bazi) |
| **hrvatski** | hr-HR | Hrvatska | ✅ hr-HR | ✅ preveden (6. 12.) | ✅ u bazi (`qa = '00'`) |
| | hr-DACH | DACH (dijaspora) | ✅ hr-HR (isto) | ✅ isti prijevod, popis za DACH | ✅ isti prijevod |
| **srpski** (latinica) | sr-RS | Srbija | ✅ sr-RS | ❌ nije preveden | ❌ nije preveden |
| | sr-DACH | DACH (dijaspora) | ✅ sr-RS (isto) | ❌ nije preveden | ❌ nije preveden |
| **bosanski** (latinica) | bs-BA | BiH | ✅ bs-BA | ❌ nije preveden | ❌ nije preveden |
| | bs-DACH | DACH (dijaspora) | ✅ bs-BA (isto) | ❌ nije preveden | ❌ nije preveden |
| **engleski** | en-GB | UK | ✅ en-GB | ✅ preveden (6. 12.) | ❌ izgubljen – čeka ponovni prijevod |
| | en-US | SAD | ✅ en-US | ✅ isti prijevod + aliasi US | ❌ |
| | en-AU | Australija | ✅ en-AU | ✅ isti prijevod + aliasi AU | ❌ |

- Nedostaje: srpski i bosanski prijevod Kataloga i duela, engleski duel.
- Provjeriti: tko je i kako preveo sučelje sr-RS i bs-BA.
- Sučelje en-CA i sr-ME postoji, ali nije među skupinama za lansiranje.

## Jezik i prepoznavanje unosa
- **Skripta = pravopis** po jeziku: njemački (umlaut, ß = ss, razmaci u složenicama), hr/sr/bs (zajednička južnoslavenska jezgra +
  modul po jeziku), engleski. Moduli postoje (`supabase/functions/_shared/lib/erkennen/`).
- **Riječi po zemlji = podaci, ne skripta.** Austrijske i švicarske riječi (Paradeiser, Erdäpfel, Marille, Velo, Natel), srpske i
  bosanske varijante, britanske, američke i australske riječi upisuju se kao **aliasi odgovora za ciljnu skupinu** (alias vrijedi
  samo u svojoj skupini) i uređuju se u adminu.
- **Posjećenost (pv)** se prepisuje iz njemačkog za sve jezike; prevodi se samo naziv.

## Pravila paketa (prijedlog)
- Pitanje ulazi u paket skupine ako njegov K1 pokriva područje skupine, K3 nije `jezično` za drugi jezik i verzija za skupinu je
  provjerena i odobrena.
- Odgovori: `univerzalno` svi; `lokalno` samo oni čiji K1 pokriva područje (+ lokalni dodaci skupine).
- Dijaspora (DACH): `welt`, `kontinent`, `region:DACH`, `region:BALKAN`. **Otvoreno:** pitanja o jednoj zemlji (`land:DE`, `land:HR`)
  za dijasporu – za sada ne ulaze, odluka nakon prvog iskustva.

## Izbor 120 pitanja za ed_02 (prijedlog)
- 24 podgrupe × 5 pitanja = 120 = 15 dana × 8 područja (po 15 po području; unutar toga ≈ 9 leicht, 4 mittel, 2 schwer).
- Izbacujemo: nalaz GREŠKA, duplikate (ostaje bolje pitanje), K3 `jezično`, popise gotovo bez pv (rečenice, kratice).
- Prednost: K2 `univerzalno` (isti popis za sve skupine → po skupini samo prijevod i provjera jezika); lokalnih pitanja samo nekoliko,
  svjesno, kao predložak za uvježbavanje tog postupka.
- Izvori: `B_App/content/klassifikation/first-run/` (`k_v3.tsv`, `k6_pojmovi_rezultat.tsv`, `k6_odluke.tsv`).

## Postupak za jedno pitanje (nacrt → editor)
1. Njemački tekst pitanja: jasan, jednoznačan, bez zamki.
2. Popis odgovora: nema pogrešnih, nema očitih rupa, aliasi potpuni, nadređeni pojmovi dogovoreni.
3. Posjećenost: svaki odgovor ima mjerenu pv ili našu procjenu (nijedan ne ostaje na 1).
4. Oznake K1–K6 potvrđene.
5. Za svaku ciljnu skupinu: prijevod, popis odgovora za područje, aliasi skupine, provjera jezika (K5) → freigabe za skupinu.
6. Objava u ed_02.

## Stanje generatora (provjereno 7. 12.)
~~`pakete_erzeugen` bez izbora izdanja i skupine~~ → **riješeno 7. 12. (Sprint 70):** paketi po (igra, ciljna skupina), izdanja po skupini
(`zielgruppen.izdanja`), „Zamijeni buduće pakete“ (prošli dani ostaju), admin Plan igre › Postavke paketa. Detalji: `AC_Sprint/Done/70_Sprint_Generator_zielgruppe.md`.

## Stanje 7. 12. 2026 navečer
- de-DE: ed_02 = 168 pitanja (7 po grupi) s popravljenim odgovorima; ed_01 = 1.497 (bazen). Svi su retci skupine de-DE.
- Editor u adminu (Sprint 71, `AC_Sprint/ZZ_kasnije/71_Sprint_Editor_u_adminu.md`): uređivanje pitanja i odgovora, KI-pomoć, premještanje u izdanje
  (**izbor 5 od 7 → 120 pitanja**), kopija u drugu skupinu (prilagodba za de-AT, hr-HR …) – sve izvedeno u bazi, admin čeka build + deploy.
- Sljedeće: Kresimir u editoru bira 5 od 7 → „Zamijeni buduće pakete“; zatim druge skupine (kopija → prijevod → prilagodba → odobrenje).
