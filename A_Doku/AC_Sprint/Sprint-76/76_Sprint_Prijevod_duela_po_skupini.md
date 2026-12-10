# Sprint 76 – Prijevod duel-pitanja ed_02 po ciljnoj skupini (Batch API)

Složeno 9. 12. 2026. Status: **76-01 izveden 9. 12. – de-AT, de-CH, sr-RS, bs-BA u bazi, NEAKTIVNI. Ostalo otvoreno (76-02 … 76-11).**
Pravilo: **nijedan Anthropic batch bez izričitog dogovora i procjene cijene** (Kresimir 9. 12.: „ne puštaj više ništa automatski … nema više ni novaca“).

## Zašto
Svaka ciljna skupina igra svoj sadržaj (Sprint 75). Duel ed_02 postoji za de-DE (12.719, aktivan), hr-HR (11.841) i en-GB (13.468).
Za ostale skupine treba prilagodba ili prijevod. Generiranje agentima u Claude Codeu troši limit pretplate (~15 mil. tokena po skupini);
Anthropic Batch API (plaćeni API račun, −50 %) je jeftiniji i ne troši pretplatu.

## Odluke Kresimira (9. 12.)
| Tema | Odluka |
|---|---|
| Redoslijed | Prvo **de-AT, de-CH, sr-RS, bs-BA**; engleski (en-US, en-CA, en-AU) kasnije |
| Izvori | de-AT i de-CH iz **de-DE ed_02**; sr-RS i bs-BA iz **hr-HR ed_02** (najbliži jezik) |
| Što se prevodi | Samo **duel** pitanja (4 odgovora). Vožnja (Katalog, otvoreni odgovori) nije dio ovog sprinta |
| Geografija | Pitanja Kataloga vezana uz zemlju izvora se **ne prevode** – čekaju Katalog skupine (nova pitanja, ne prijevod) |
| Srpsko pismo | **Latinica**, ekavica; strana imena fonetski (Minhen, Šekspir, Njujork), marke izvorno (iPhone, Volkswagen). Ćirilični pilot odbačen (Haiku 29 % grešaka) |
| Modeli | Haiku 5.5 prevodi / prilagođava, Sonnet 5.5 pregledava i vraća samo ispravke |
| Ključ | `%USERPROFILE%\.anthropic_wieweit_key` (datoteka, ne globalna varijabla – da je Claude Code ne pokupi umjesto Max pretplate) |
| Upis | U bazu NEAKTIVNO; uključivanje je zasebna odluka (admin Inhalte › Izdanja) |

## 76-01 – izvedeno 9. 12. ✅
Alat: `B_App/_tmp/duell_varijante/`
- `prevedi.py` – `razvrstaj` (bez modela) · `posalji prijevod|pregled|dorada [--pilot] [--ponovo] [--da] [skupine]` · `stanje` · `preuzmi` · `spoji`
- `upute/` – `de-AT.md`, `de-CH.md`, `sr-RS.md`, `bs-BA.md`, `pregled.md` (Sonnet), `dorada.md` (hrvatske riječi → bs/sr)
- `ulaz/<skupina>/` (geo.tsv, rad.tsv, pilot.tsv) · `batch/` (poslani zahtjevi + `stanje.json`) · `izlaz/` · `izlaz_pilot/`
- `final/<skupina>/fragen.tsv` + `izvjestaj.tsv` (X, ispravci) · `upis_bauen.mjs` → SQL
- Strojno (bez modela): de-CH ß → ss; tolerantno čitanje izlaza (Haiku je pisao „⇥“ umjesto TAB-a, `J šifra` + pitanje u novom retku)

Tijek: pilot 4 × 300 → Haiku cijelo → ponovo nedostajuća (≈ 840) → Sonnet pregled svega → 2 kruga dorade hrvatskih riječi (sr, bs) → upis.

| Skupina | Za obradu | Geografija izostavljena | X (izbačeno) | **U bazi** | Sonnet ispravio |
|---|---|---|---|---|---|
| de-AT | 12.212 | 507 | 153 | **12.059** | 2,3 % |
| de-CH | 12.212 | 507 | 177 | **12.035** | 8,9 % |
| sr-RS | 11.654 | 187 | 46 | **11.608** | 11,4 % (s doradom) |
| bs-BA | 11.654 | 187 | 60 | **11.594** | 17,0 % (s doradom) |

Baza: `duell_fragen.zielgruppe` = skupina, `edition = 'ed_02'`, šifre `AT-/CH-/RS-/BA-GG.PP.QQ-NNN`, `sprache` iz skupine (de, de, sr, bs),
odgovori 4×, tekstovi 5× pitanja, `aktiv = false`. Migracije: `supabase/migrations/Done/20261210150000_duel_ed02_<skupina>_upis_01…10.sql` (38 datoteka).

Izostavljena pitanja Kataloga (geografija): AT/CH `01.02.07` Schleswig-Holstein, `01.03.08` Hansestädte, `01.05.11` Nordsee, `01.05.12` Ostsee,
`04.03.09` Watt; RS/BA `01.02.13` Istra/Kvarner, `01.03.18` hrvatske županije, `01.04.13` Slavonija, `01.05.19` hrvatska obala.
Gradovi na Dunavu, Rajni, Innu, Savi/Dravi zadržani.

### Trošak (Batch API, stvarno)
| Korak | $ |
|---|---|
| Pilot (Haiku 0,06 + Sonnet 0,61) | 0,67 |
| Haiku prijevod (sve 4 + ponovo) | 2,43 |
| Sonnet pregled svega (≈ 47.500 pitanja, 19 M ulaznih tokena) | **22,44** |
| Dorada hrvatskih riječi (2 kruga) | 1,77 |
| **Ukupno** | **≈ 27,3** |

**Pouka:** Sonnet pregled cijelog seta je 80 % troška. Ulaz pregleda = izvor + prijevod + upute za svako pitanje.

## Otvoreno

| # | Što | Kako / napomena | Trošak |
|---|---|---|---|
| 76-02 | **Preostale hrvatske riječi**: bs-BA ≈ 230 pojavljivanja (~2 % pitanja: tko, Europa, stroj, glazba, kruh), sr-RS ≈ 30 (Europa, stroj) + ≈ 40 ostataka ijekavice (cijena, kliješta, snijeg) | skripta s popisom zamjena nad bazom (`duell_texte`) ili ručno u adminu; pažljivo s padežima i lažnima (Europol, vlakno, Osijek, Rijeka) | bez API-ja |
| 76-03 | **„Odgovor u pitanju“** (heuristika): de-AT 4, de-CH 4, sr-RS 15, bs-BA 3 | ručni pregled; vjerojatno većinom lažne uzbune (kao kod de-DE) | bez API-ja |
| 76-04 | **Izbačena pitanja (X)** – popis s razlogom u `final/<skupina>/izvjestaj.tsv` (153 / 177 / 46 / 60) | ostaju izvan skupine; po želji kasnije zamjena novim pitanjima | – |
| 76-05 | **Geografija skupine**: 507 (AT, CH) i 187 (RS, BA) duel-pitanja nedostaje | preduvjet: **Katalog ed_02 za skupinu** (vlastiti gradovi/regije) → generiranje duela za te pojmove (kao de-DE / hr-HR) | po dogovoru |
| 76-06 | **Katalog (Vožnja) za de-AT, de-CH, sr-RS, bs-BA** – nije preveden | odvojen posao; uz to i karta skupine (Sprint 57, „skupina = jedna karta“) | po dogovoru |
| 76-07 | **Uključivanje** u adminu (Inhalte › Izdanja → duel ed_02 skupine „gotovo“) | za ove 4 skupine još nema retka u `duell_izdanje_status` – provjeriti pojavljuje li ih admin (funkcija `admin_duell_izdanje_status_setzen` radi i bez retka); prije uključivanja 76-08 | bez API-ja |
| 76-08 | **Ljudski uzorak** prije uključivanja | de-AT / de-CH: djeca ili Kresimir (100 nasumičnih, posebno status J/P); sr-RS / bs-BA: Kresimir (100 nasumičnih); nalazi → ispravak u adminu | – |
| 76-09 | **Srpska ćirilica** (ako zatreba) | skripta latinica → ćirilica + popis iznimki (nadživeti, podžupan, injekcija, konjugacija …), kao zaseban jezik `sr-Cyrl`; srpski modul prepoznavanja odgovora mora primati unos ćirilicom (igrači tipkaju ćirilicom) | bez API-ja |
| 76-10 | **Engleske varijante en-US, en-CA, en-AU** iz en-GB ed_02 | jeftiniji tijek (vidi dolje); procjena ≈ 3–5 $ po skupini | po dogovoru |
| 76-11 | **Dijaspora skupine** (hr-DACH, sr-DACH, bs-DACH) – iz čega? | razgovor: hr-DACH ≈ hr-HR + DACH teme? sr/bs-DACH ≈ sr-RS / bs-BA? | – |
| (veza) | **de-DE: gašenje ed_01** – de-DE duel sada miješa ed_01 (81.622) i ed_02 (12.719) | admin Izdanja: ed_01 → arhiva; čeka odluku (vidi memoriju „Duel ed_02 po skupini“) | – |

### Jeftiniji tijek za sljedeće skupine (prijedlog za 76-10 i dalje)
1. **Skripta prvo**: strojne izmjene (en-US pravopis colour → color, ß → ss …) i označavanje pitanja s riječima/temama zemlje.
2. **Haiku samo za označena** pitanja (ostala ostaju „=“) – za varijante istog jezika to je ~10–20 % seta.
3. **Sonnet pregled samo promijenjenih** (J/P/T) + nasumični uzorak 3–5 % nepromijenjenih, ne cijeli set. Procjena: pregled 22 $ → ~3–5 $.
4. Za drugi jezik (sr, bs …) pregled svega ostaje potreban, ali s kraćim uputama (bez pravila prijevoda u svakom zahtjevu) i Haiku-dorada
   po popisu riječi prije Sonneta.
5. Uvijek pilot 300 pitanja, pa dogovor, pa cijelo.

## Naredbe (za ponavljanje)
```powershell
cd C:\B_U_26\wieweit-eu\B_App\_tmp\duell_varijante
py prevedi.py razvrstaj
py prevedi.py posalji prijevod --pilot        # pita „da/ne“, ispiše procjenu
py prevedi.py stanje
py prevedi.py preuzmi
py prevedi.py spoji --pilot
node upis_bauen.mjs de-AT                    # SQL u supabase/migrations → izvede Claude → Done/
```
