# Lernen fr / it (opći francuski i talijanski) – 11. 12. 2026

Izvor: Lernen de (baza), engleski opis značenja. Haiku 5.5 Batch bez pilota (Kresimir), 3 dopune; Claude provjera i ispravci.
- `lern.py` (batch), `sastavi.py` (izlaz → final/ + automatski ispravci, `sastavi.py sql`), `rucno_W.tsv` (52 riječi koje je Claude preveo ručno).
- Trošak: glavni 0,584 $ + dopune 0,435 + 0,039 + 0,023 ≈ **1,08 $**.

## U BAZI (11. 12.) – `migrations/Done/20261211700000_lernen_frit_*.sql`
| | de | fr | it |
|---|---|---|---|
| riječi `lern_woerter` | 5.804 | 5.804 | 5.804 |
| rečenice `lern_saetze` | 11.602 | 11.515 | 11.278 |
| opisi `lern_fragen_text` | 5.507 | 5.289 | 5.240 |
- Izostavljeno (igra preskače tu vrstu pitanja): `final/<jezik>_izostavljeno.tsv` – opisi koji sadrže traženu riječ, rečenice bez ispravne praznine ili bez 3 distraktora.
- Krivi zapisi: fr 1.641, it 2.373 riječi imaju manje od 3 (njemački ostaci izbačeni) → igra za njih ne postavlja pitanje pravopisa.
- Oznaka: le/la/pl/se (fr), il/la/pl/si (it); l' bez sigurnog roda = null (igra oznaku ne prikazuje). Švicarski oblici u napomeni „CH: …“.
- Vidljivo u igri tek kad su fr/it uključeni u admin › Jezici (stupac „Lernen“).

## Stanje 11. 12. (kraj) - isti broj kao de, U BAZI
- fr i it: riječi 5.804 (svaka točno 3 kriva zapisa), rečenice 11.602, opisi 5.507 = de.
- Popravak: 2 Haiku kruga (0,05 $) + Claude ručno: `rucno_W.tsv` (52), `rucno_W2.tsv` (123 riječi ostale na njemačkom, usklađene s prazninom rečenica),
  `rucno_F.tsv` (opisi koji su sadržavali traženu riječ), `rucno_S.tsv` (20 rečenica), `rucno_K.tsv` (kratke riječi).
- SQL: `migrations/Done/20261211710000_lernen_frit_*.sql` (12 datoteka, upsert).
- Pravilo: validator ne smije izbacivati stavke - šalje ih na popravak; jezik je gotov tek kad su brojevi jednaki izvoru.
