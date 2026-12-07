# de-DE – kandidati za ed_02 (168 pitanja, 7 po grupi)

Radna mapa za prvu ciljnu skupinu **de-DE** (njemački, Njemačka). Osnova: `A_Doku/AA_Strategija/wie-weit-ciljne-skupine-i-ed02.md`.
**U bazi od 7. 12. 2026 (ed_02):** 168 pitanja premješteno ed_01 → ed_02 s ovim odgovorima (SQL `supabase/migrations/Done/20261207100100…100300_ed02_*`).

## Sadržaj
- `01.tsv` … `24.tsv` – pitanja grupe sa svim odgovorima (stanje nakon popravka 7. 12. 2026).
- `_izvoz/` – izvorni izvoz iz baze (ed_01, samo čitanje, 7. 12. 2026), da se uvijek vidi što je bilo.
- `izmjene/<grupa>.txt` – sve izmjene po grupi (čitljivo, može se ispravljati).
- `alati/apply.py <grupe>` – primijeni `izmjene/` na `_izvoz/` → `<grupa>.tsv` (uvijek iz izvoza, može se ponavljati).
- `alati/view.py <grupe>` – kratki prikaz odgovora s posjećenošću.

## Stupci TSV
`frage_code · antwort_code · name · aliase (|) · pv_monat · pv_quelle · aenderung · napomena`
Redak `#` = zaglavlje pitanja (šifra + tekst pitanja).

`aenderung`:
- `bestand` – nepromijenjeno · `inaktiv` – već neaktivno u bazi (šifra ostaje zauzeta)
- `pv` – posjećenost zamijenjena procjenom (Claude) · `alias` – dodani aliasi · `alias+pv` – oboje
- `neu` – novi odgovor, nova šifra (nastavak brojeva po pitanju) · `entfernen` – izbaciti (šifra ostaje zauzeta, ne dodjeljuje se ponovno)
- `napomena`: `alt_pv=… wiki` = stara vrijednost prije zamjene; razlog izbacivanja.

## Pravila (dogovor 7. 12. 2026)
- Šifre se čuvaju kroz izdanja: `06.01.05_080` ostaje zauvijek; novi odgovori dobivaju nove šifre.
- Pogrešni i čudni odgovori van iz baze, šifra ostaje i ne dodjeljuje se novim odgovorima.
- **Opći pojmovi** (alat, odjeća, hrana, tijelo, pojmovi …): posjećenost s Wikipedije zamijenjena procjenom učestalosti
  u svakodnevnom njemačkom (razine A 20000 · B 6000 · C 2000 · D 600 · E 150 · F 40, mjesečna ljestvica kao `pv_monat`).
- **Imena** (gradovi, osobe, djela, klubovi): Wikipedija ostaje; procjena samo za odgovore bez posjećenosti i za očito
  iskrivljene vrijednosti (npr. naziv djela = naziv grada) – razina prema raspodjeli unutar istog pitanja.
- Aliasi koji nedostaju dodani usput (izvorni nazivi, pravopisne varijante, svakodnevni izrazi).

## Stanje 7. 12. 2026
12.910 redaka: nepromijenjeno 3.513 · procjena posjećenosti 8.834 (+163 s aliasom) · samo aliasi 123 · novih 86 ·
izbačeno 21 · već neaktivno 170. Aktivnih odgovora bez posjećenosti: 0.
Izbačeno: pritoke 2. reda kod „Nebenfluss des Rheins“ (Saar, Kyll, Prüm …), duplikati koji su zapravo aliasi
(Andersen, Pixar, Grimm, Zeichentrick, klasična glazba).

**Izvedeno 7. 12. 2026:** B1/B2 pomoćna tablica + D (jedna transakcija): 168 pitanja ed_01 → ed_02 (odgovori iz ovih TSV, hr/en
prepisani iz ed_01 s pv iz de), 23 stara pitanja ed_02 (Sprint 59) → ed_01, sve veze na kat_id prepisane (journey_answers, answer_daily_stats,
answer_reviews, answer_rules, frage_zaehler(_sprache), katalog_stufen, tag_pakete, katalog_objave, daily_offers, daily_offer_content,
spieler_wissen). Provjera: ed_01 1.497 pitanja, ed_02 168 / 12.910 odgovora (aktivnih 12.719), nijedna viseća veza.
Šifra pitanja postoji samo u jednom izdanju (katalog_fragen_code_uidx), kat_id = kat_e<izdanje>_<šifra> računa baza.
*Kasnije 7. 12.:* kat_id = `kat_dede_e<izdanje>_<šifra>` (71-01a), šifra jedinstvena unutar ciljne skupine (71-01b).
`alati/sql_ed02.py` piše samo B (pomoćnu tablicu); D je pisan ručno (u Done/).

**Sljedeće:** ~~novi generator~~ (Sprint 70 ✅) → izbor 5 od 7 po grupi u adminu **Editor › Katalog** (označi 2 → u izdanje ed_01 → Premjesti; 71-04a)
→ Plan igre › Generator › „Zamijeni buduće pakete“. Daljnje izmjene pitanja i odgovora samo u editoru (baza), ne u ovim TSV.
