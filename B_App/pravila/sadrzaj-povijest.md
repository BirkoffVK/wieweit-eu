# Sadržaj: stari formati i izdanja

Preseljeno doslovno iz `B_App/CLAUDE.md` 22. 12. 2026. Noviji datum vrijedi ispred starijeg.

## Format kategorije

```yaml
id: kantone_ch
frage: "Nenne einen Schweizer Kanton"
grenzen: "Što vrijedi, što ne. Igrač ovo vidi."
bereich: geografie        # jedno od 8 područja (vidi niže)
schwierigkeit: mittel     # leicht | mittel | schwer (raspodjela po danu: Sprint 61)
basis: kantone            # izvor podataka; više kategorija (varijanti) može dijeliti isti
typ: geschlossen          # geschlossen = konačan popis | offen = otvorena kategorija
komplett: true            # popis je potpun (zatvoren skup, npr. 16 Landeshauptstädte) – npm run pruefen ne traži minimum
kurzliste: true           # samo kratki zatvoreni popisi (planeti, horoskop …): jedan dnevno ako ga ima – tu igrači upisuju smiješne krive odgovore
modus: hinfahrt           # hinfahrt | rueckfahrt (u kojem setu se pojavljuje; bodovanje je isto); bez polja = hinfahrt
routen: [ch]              # na kojim rutama se može pojaviti
quelle: "wikidata:Q23058" # ili "llm", "manuell"
stand: "2026-11-16"
antworten:
  - id: zuerich           # slug: mala slova, ä→ae, razmaci → -
    name: "Zürich"        # prikazni oblik
    aliase: ["Kanton Zürich", "ZH", "Zurich"]
    wikidata: Q11943
    artikel: "Kanton Zürich"
    pageviews_365: 900000   # medijan mjeseca (36 mj.) × 12
    pv_score: 0.45          # rijetkost samo iz pregleda
    schaetzung: 0.05        # procjena: koliko se ljudi toga sjeti (null = nema)
    seltenheit_start: 0.17  # 0 = svi to kažu, 1 = nitko; računa skripta
    jackpot: true           # samo kod 2 ručno odabrana odgovora po kategoriji (🚀 Rakete)
```

**Jackpot (🚀 Rakete):** svaka kategorija ima točno 2 odgovora s `jackpot: true`. Točni, poznati,
ali neočekivani ili duhoviti (Quietscheente u kupaonici), ne opskurni. Vrijede više od Flugzeuga
(km i radar u pravilima igre – baza `spiel_regeln`). Dugi rep popisa ne treba procjenu: bez `schaetzung` dobiva visoku rijetkost.

## Kategorije bez Wikidate (`quelle: "llm"`)

Kurirani i otvoreni popisi (vrste B i C iz `_arhiva/content/ideen.md`) nemaju preglede.
Format je isti, ali bez `wikidata`, `artikel`, `pageviews_365` i `pv_score`;
`seltenheit_start = schaetzung`. Procjena je složena po redoslijedu učestalosti
(najčešći odgovor prvi) i može se ručno ispraviti po odgovoru.
Otvorene kategorije imaju `typ: offen`: popis je samo početak, igrači ga dopunjuju.

## Naredbe

```bash
python tools/wikidata_kategorie.py --liste            # baze i njihove varijante
python tools/wikidata_kategorie.py elemente_gas       # jedna kategorija
python tools/wikidata_kategorie.py --basis laender    # sve varijante jedne baze
python tools/wikidata_kategorie.py --alle             # sve
```

Skripta radi po modelu **baza → varijante**: `BASEN` = jedan Wikidata upit
(npr. članice UN-a s kontinentom), `KATEGORIEN` = varijante kao Python filtri nad tom bazom.
Nova varijanta postojeće baze = samo novi zapis u `KATEGORIEN` s `filter` i `erwartet`.
`erwartet` je raspon za provjeru; izvan njega skripta upozori.
Pregledi se pamte u `tools/.cache/` (nije u gitu).
Na Windowsu umjesto `python` po potrebi `py`.

## Izdanja i objava (Sprint 11, odluke Kresimira 20. 11. 2026)

- Svaki očišćeni set pitanja = izdanje (`content/katalog/e01/`, Regio `content/katalog-regio/<ime>/e01/`), id `kat_e01_GG_PP_QQ`.
- Nova lista se prije ulaska u bazu čisti ovdje u chatu i prolazi Wikipediju; tek tada `npm run import`.
- Paketi uzimaju samo `status: bereit` + `freigabe: true` (+ `aktiv`) iz baze; kada je pitanje bilo u igri bilježi `katalog_objave` (61-03).
  Objavljeno pitanje uvoz ne dira. Detalji: `A_Doku/AC_Sprint/Done/11_Izdanja_i_objava.md`.
- **Supabase je jedini izvor istine (Kresimir 5. 12. 2026, 63-08):** igra, admin i Edge ne čitaju sadržaj iz datoteka; build igre slaže samo mrežu,
  kartu, polja i pravila (prijelaz – Sprint 64 ih seli u bazu). Što zastari ide u `_arhiva/` (ništa se ne briše). Arhivirani: `kategorien/`, `routenfragen/`.
- **QA sadržaja (27. 11. 2026):** Excel u `source-liste/DE-DE` je Gemini-pregledana verzija (1440 „Spremno“, odgovori
  `Aktivno`/`Neaktivno`). `Neaktivno` = spojen u alias drugog odgovora ili uljez → **ne ulazi u igru** (filtar u
  `web/scripts/katalog.mjs`), ostaje u YAML-u. `npm run import -- --freigabe` postavlja „Spremno“ + `entwurf` → `bereit`
  + `freigabe` i označava kratke popise (≤12 aktivnih: `kurzliste`+`komplett`, ≤20: `komplett`). Alias koji je ime/alias
  drugog aktivnog odgovora ostaje samo kod češćeg. Ispravke sadržaja idu u Excel (list `Audit_Protokoll`), ne u YAML.
  Nalaz: `A_Doku/AC_Sprint/Done/39_Inhalt_QA_Katalog.md`.
