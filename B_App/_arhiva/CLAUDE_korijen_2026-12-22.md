# Wie weit? – repozitorij

- `A_Doku/` – strategija, art, sprint. Glavni dokument: `A_Doku/AA_Strategija/wie-weit-projekt-sazetak.md`
- **Izvor istine za svaki podatak:** `A_Doku/AA_Strategija/wie-weit-izvor-istine.md` (Supabase je jedini izvor istine).
- **Prijevod / prilagodba sadržaja za novu ciljnu skupinu:** uvijek po `A_Doku/AA_Strategija/wie-weit-metoda-prijevod-sadrzaja.md`
  (samo Haiku Batch uz procjenu i „da“; Sonnet samo nakon razgovora; pregled i dopunu radi Claude sam).
- **Pitanja za Interrail (IR) regije:** uvijek po `A_Doku/AA_Strategija/wie-weit-ir-pitanja-uputa.md` (nova pitanja, otvorene liste bez granice, cijela regija, šifre IR 70+).
- **Nacionalna pitanja (ed_03, po zemlji):** uvijek po `A_Doku/AA_Strategija/wie-weit-nac-pitanja-uputa.md` (samo ta zemlja, šifre `GG.PP.<ISO><NN>`).
- **Dopuna odgovora IR lista prije objave (dugi rep, poznatost, prijevod):** uvijek po `A_Doku/AA_Strategija/wie-weit-ir-dopuna-uputa.md`.
- **Animacije likova (Blender, kasnije Unity): šifra iz `A_Doku/AB_Art/blender/oglas/KATALOG_ANIMACIJA.md` je u imenu funkcije** –
  `@sifra("A185")` + `def A185_penji_se_na(...)` u `kompleti/animacije.py`; jedna šifra = jedna funkcija, isti ključ u Unityju (`A185_PenjiSeNa`).
  Pomoćno bez pokreta u `kompleti/alati.py`. Nova animacija = nova šifra u katalogu + funkcija isti dan; nakon svake izmjene
  `blender -b --factory-startup --python kompleti/provjeri_katalog.py` mora javiti „U REDU“.
- **Finalni modeli za videe (likovi, predmeti, karte):** šifre `FL…/FP…/FK…` u `A_Doku/AB_Art/blender/oglas/KATALOG_FINALNIH.md`,
  datoteke u `blender/oglas/finalni/`; **jedan model = jedna skripta** `<ŠIFRA>_<Naziv>.py` pored modela, samo ona ga
  gradi (`finalni.py -- gradi <ŠIFRA>`), svi ostali ga povezuju; zamjenjuju modele u kitovima i filmovima (`kompleti/finalni.py`,
  nakon izmjene `finalni.py -- provjeri` mora javiti „U REDU“).
- **Video (epizode EPNN i oglasi):** skill `/video-produkcija EPNN` (`.claude/skills/`), koji učita `video-modeli-animacije`, `video-scena-reklama` i
  `video-kvaliteta`. Opća pravila su u skillovima, kontekst pojedinog videa u `A_Doku/AB_Art/Video-Sprint/V-NN-*.md`.
- `B_App/` – igra, sadržaj i alati. **Pravila projekta: `B_App/CLAUDE.md`** – pročitaj ga prije rada na kodu ili sadržaju.

Komunikacija na hrvatskom. Ništa ne pushati bez izričitog zahtjeva.
