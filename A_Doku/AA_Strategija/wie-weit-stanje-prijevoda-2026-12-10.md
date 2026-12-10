# Stanje prijevoda – snimka 10. 12. 2026

Izvor: baza (Supabase, samo čitanje, 10. 12. 2026 navečer, nakon 77-05). Brojke = retci u tablicama.

## 1. Sučelje (`ui_texte`, `ui_sprachen`)

Referenca de-DE: **3.048 ključeva** = 1.543 `spiel` (igra) + 1.510 `admin`.
Admin je po pravilu samo de/en/hr (45-03j) – ostali jezici admin ne trebaju.

### Engleske varijante

| varijanta | basis | vlastitih ključeva (spiel) | ostatak | u izborniku | admin |
|---|---|---|---|---|---|
| **en-GB** | – (puni jezik) | 1.543 / 1.543 ✅ | – | da | 1.495 / 1.510 (15 = prompt ključevi) |
| en-US | en-GB | 51 (vlastite inačice, npr. pravopis) | iz en-GB | da | da (iz en-GB) |
| en-CA | en-GB | 18 | iz en-GB | da | da (iz en-GB) |
| en-AU | en-GB | 0 (nema datoteke u bazi) | sve iz en-GB | da | da (iz en-GB) |

Sadržaj (pitanja, duel, kolodvori) postoji samo za **en-GB** (skupina en-GB, igra IG003 GB/en; IG001 DE i IG002 HR imaju en prijevod).
en-US / en-CA / en-AU nemaju ni ciljnu skupinu ni redak u `jezici` – igrač s tim sučeljem dobiva en-GB sadržaj.

### Ostali jezici sučelja (49 ukupno)

| skupina | jezici | spiel stanje |
|---|---|---|
| puni, ručno pregledani | de-DE, hr-HR (`mensch`), en-GB | potpuno |
| puni KI prijevod (30) | bg, cs, da, el, es-ES, et, fi, fr-FR, ga, hu, is, it, la, lt, lv, mk, mt, nb, nl, pl, pt-BR, pt-PT, ro, sk, sl, sq-AL, sr-RS, sv, tr, uk | **nedostaje 26 ključeva** (is-IS 36, mt-MT 50) |
| varijante preko `basis` | de-AT, de-CH → de-DE · en-US/CA/AU → en-GB · es-MX → es-ES; es-AR/CL/CO/PE/VE → es-MX · fr-BE/CA → fr-FR · bs-BA → hr-HR · sr-ME → sr-RS · sq-XK → sq-AL | nasljeđuju; nedostaje koliko i baza |

U izborniku (`im_menue`) su zasad samo: de-DE, de-AT, de-CH, hr-HR, en-GB, en-US, en-CA, en-AU.

**26 ključeva koji fale u svih 30 KI jezika** (nastali u Sprintima 67–76, nakon prijevoda):
- Odgovori dana: `antwort.legende_stand`, `antwort.top3_schaetzung`, `antwort.top3_spieler`, `tipp.top3`, `tipp.top3_label`
- Nove karte: `land.GB`, `land.HR`, `region.GB_*` (6), `region.HR_*` (5)
- Zabavna vožnja: `spiel.spass_abbrechen`, `spiel.spass_zurueck`
- Skupine / jezik pitanja: `db.duell_andere_gruppe`, `server.keine_fragen_gruppe`, `spiel.keine_fragen_gruppe`,
  `fahrgast.fragen_wie_ui`, `tipp.fragen_sprache_ui`, `tipp.fragen_sprache_wahl`
  → ⚠️ dio njih (skupine igrača) možda otpada sa Sprintom 77 (06e briše skupine igrača) – prevoditi tek nakon 77.

**15 admin ključeva bez en/hr** (`admin.p_*`, `admin.llm_prompt*`, `admin.ed_ki_p_*`, `admin.auch`): prompt za KI – po pravilu na jeziku igre (`tIn`), vjerojatno namjerno samo de. Za razgovor.

## 2. Sadržaj po dijelu aplikacije – baza i disk (dopunjeno 10. 12. kasno)

Baza: samo čitanje, nakon 77-05. Disk: `B_App/_tmp/…`, čeka upis nakon rekonstrukcije baze. Ciljne skupine u bazi: de-DE, de-AT, de-CH, hr-HR, sr-RS, bs-BA,
en-GB, en-US, en-AU (+ dijaspora DACH hr/sr/bs). **en-CA nema retka u `zielgruppen`.** Aktivne su de-DE, hr-HR i en-GB.

### Vožnja (Katalog pitanja)
| Skupina | Gdje | Pitanja | Odgovori (redak jezika skupine) | Napomena |
|---|---|---|---|---|
| de-DE | baza | 168 (ed_02) + 1.497 ed_01 | 126.262 de | ed_01 ide u arhivu (Kresimir 10. 12.) |
| hr-HR | baza | 165 | 12.165 hr | |
| en-GB | baza | 168 | 14.366 en | |
| de-AT, de-CH | baza, neaktivno | 168 / 168 | 12.672 / 12.702 de | |
| sr-RS, bs-BA | baza, neaktivno | 165 / 165 | 12.120 sr / 12.108 bs | |
| en-US, en-CA, en-AU | **disk** `_tmp/en_varijante/voznja/final/` | po 164 | 14.114 / 14.047 / 13.974 | pregledano + dopuna; čeka SQL |

⚠️ Zadatak nakon rekonstrukcije: njemačka geografija van iz en-GB, de-AT, de-CH, hr-HR, sr-RS, bs-BA (11 pitanja, `AC_Sprint/NASTAVAK_2026-12-11.md`).

### Duel (ed_02)
| Skupina | Gdje | Pitanja | Napomena |
|---|---|---|---|
| de-DE | baza, aktivno | 12.719 | |
| en-GB | baza, aktivno | 13.468 | |
| hr-HR | baza, aktivno | 11.841 | |
| de-AT, de-CH | baza, neaktivno | 12.059 / 12.035 | iz de-DE |
| sr-RS, bs-BA | baza, neaktivno | 11.608 / 11.594 | iz hr-HR, sr latinica |
| en-US, en-CA, en-AU | **disk** `_tmp/en_varijante/duell/final/` | po 13.160 (aktivnih 12.944 / 12.954 / 13.000) | pregledano; čeka SQL |

Tekstovi u `duell_texte`: de 184.065 · en 67.340 · hr 59.205 · sr 58.040 · bs 57.970; svi `qa = neu`. ed_01 je izvezen iz baze (77-01, `B_App/content/duell-ed01/`).

### Kolodvori (`netz_texte`)
Karte DE (81), GB (91), HR (83) imaju de, en i hr tekstove. **Nema sr ni bs.** en-US/CA/AU koriste en tekstove karte koju igraju.

### Erfolgi
`erfolg_familien` 45; `erfolg_texte` samo en-GB i hr-HR (po 45); tablica `erfolge` prazna nakon reseta 77-02 (ponovno slaganje u 77-10). sr, bs i ostali ❌.

### Lernen (mod učenja jezika) – sljedeći na redu
| Dio | Tablica | de | en | hr | ostali |
|---|---|---|---|---|---|
| Pojmovi (šifre, značenje hr + meaning en) | `lern_begriffe` | 5.814 (zajedničko) | | | |
| Riječi (prikaz + krivi zapisi) | `lern_woerter` | 5.804 | 5.804 | 5.804 | ❌ |
| Rečenice s prazninom (2 po pojmu) | `lern_saetze` | 11.602 | 11.602 | 11.602 | ❌ |
| Opisi pojma (pitanje) | `lern_fragen` / `lern_fragen_text` | 5.507 | 5.507 | 5.507 | ❌ |
| Linije i stanice | `lern_stationen` | 10 linija, 308 stanica (bez teksta po jeziku) | | | |

Disk: izvor `B_App/content/lernen/` (`*_de/en/hr.tsv`, `METODA_novi_jezik.md`, `PROMPT_prijevod_jezika.md`); **pilot es-ES** 2 × 100 pojmova
u `B_App/_tmp/lernen_es/` (pregledano, nije u bazi). Za sr i bs (skupine već postoje) Lernen nema ništa.

**Za razgovor prije Lernena:** `METODA_novi_jezik.md` je pisana po pravilu „Master 0“ (de + hr + en kao izvor), koje je ukinuto 10. 12.
Treba dogovoriti: koji jezici prvi (sr i bs zbog postojećih skupina, ili es, tr, it, uk po planu jezika), iz kojeg izvora, i može li se Lernen
raditi po metodi Haiku Batch (`wie-weit-metoda-prijevod-sadrzaja.md`) umjesto paketa iz chata. Opseg po jeziku: oko 5.800 riječi, 11.600 rečenica i 5.500 opisa.

## 3. Što nedostaje – sažetak
1. **Sučelje, 30 KI jezika:** 26 novih ključeva (+10 is-IS, +24 mt-MT) – mali Haiku batch, tek nakon Sprinta 77.
2. **en-US/CA/AU:** Vožnja i duel gotovi na disku → SQL po novoj shemi; en-CA treba redak u `zielgruppen`.
3. **Njemačka geografija** van iz 6 varijanti u bazi (11 pitanja) nakon rekonstrukcije.
4. **Lernen:** samo de/en/hr; svi ostali jezici, uključujući sr i bs, nemaju ništa. Pilot es-ES na disku.
5. **sr / bs:** kolodvori (3 karte), Lernen, Erfolgi.
6. **Erfolgi:** `erfolge` prazna nakon reseta; tekstovi samo en/hr.
7. **Duel:** sve `qa = neu`.
8. **Admin prompt ključevi (15)** – potvrditi da ostaju samo de.
