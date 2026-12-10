# 77-01 – Duel ed_01: izvoz u datoteke i brisanje iz baze

Dio Sprinta 77 (`77_Sprint_Cista_baza_i_sifre.md`). Odluka Kresimira 10. 12.: ed_01 ne mora biti u bazi, ali pitanja se ne smiju izgubiti.

## Stanje (10. 12. 2026)

- `duell_fragen`: ed_01 = **81.622** pitanja (`zielgruppe` prazno, `aktiv`, šifre `D-01-03-04-001`); ed_02 = 7 skupina (de-DE, hr-HR, en-GB aktivni; de-AT, de-CH, sr-RS, bs-BA neaktivni).
- Odgovori: `duell_optionen` (`frage_id`, `nr`, `code`, `richtig`); tekstovi: `duell_texte` (`code`, `sprache`, `text`, `erklaerung`, `version`, `qa`) – svi jezici.
- Matična baza `B_App/content/duell-master/` (24 datoteke) je u gitu, ali zadnja izmjena 3. 12. – baza od tada ima ispravke i prijevode hr/en.

## Koraci

1. **Izvoz** (alat `B_App/tools/duell_ed01_export.mjs`, čita bazu preko `npx supabase db query --remote --read-only` u dijelovima):
   `_arhiva/duell-ed01/ (korijen projekta, ne ide u git)` – jedna JSON datoteka po području (`bereich`), svako pitanje sa svim poljima, odgovorima i
   tekstovima na svim jezicima (`{ id, liga, typ, bereich, schwierigkeit, thema, quelle, katalog_code, optionen: [{ nr, code, richtig, texte: { de: {text, erklaerung}, hr: …, en: … } }], texte: {…} }`).
   Uz to `README.md` (što je, datum izvoza, brojevi po jeziku) i `kontrola.json` (broj pitanja, odgovora i tekstova po jeziku).
2. **Provjera:** brojevi u `kontrola.json` = brojevi u bazi; nasumični uzorak od 20 pitanja usporediti polje po polje.
3. **Brisanje iz baze** (SQL u dijelovima ≤ 1 MB): `duell_optionen` i `duell_fragen` za ed_01; tekstovi i šifre (`duell_texte`, `inhalt_codes`)
   **samo za šifre koje ne koristi ništa drugo** (ed_02 i katalog mogu dijeliti šifre odgovora – provjera prije brisanja).
   Igranje duela (`duelle`, `duell_runden`, `duell_antworten`) briše se ionako u 77-02.
4. Funkcije koje biraju ed_01 (`duell_frei`, `duell_runde_vorbereiten`, `duell_skupina_laden` …) – provjeriti da rade samo s ed_02 (ostaje u 77-06 ako treba promjena).

## Izvedeno 10. 12. 2026 ✅

- Izvoz: `_arhiva/duell-ed01/ (korijen projekta, ne ide u git)` – 24 datoteke (`duell_ed01_01.json` … `_24.json`, ukupno 210 MB), `kontrola.json`, `README.md`;
  alat `B_App/tools/duell_ed01_export.mjs`. Tekstovi postoje samo na **de i hr** (en nije bio preveden).
- Kontrola: 81.622 pitanja, 326.488 odgovora, 408.110 tekstova de + 408.110 hr – baza = datoteke; uzorak 20/20.
- Brisanje: 24 SQL-a `Done/20261210170000_sprint77_01_ed01_brisanje_<tema>.sql` (`duell_gesehen`, `duell_texte`, `duell_optionen`,
  `duell_fragen`, `inhalt_codes` za šifre `D-<tema>-…`). Poslije: ed_01 = 0, šifre `D-…` = 0; ed_02 netaknut (de-DE 12.719, en-GB 13.468,
  hr-HR 11.841, de-AT 12.059, de-CH 12.035, sr-RS 11.608, bs-BA 11.594).
- Funkcije s „ed_01“ (`admin_izdanja_pregled`, `duell_zielgruppe_pruefen`, `katalog_zielgruppe_setzen`) samo broje ili provjeravaju – rade i bez ed_01; prerađuju se u 77-06.
- 10. 12.: izvoz premješten u `_arhiva/` u korijenu projekta (Kresimir: ne ide u git za sada).

## Gotovo kad

- `_arhiva/duell-ed01/` (korijen, izvan gita), kontrola se slaže s bazom.
- U bazi nema ed_01; ed_02 netaknut (isti brojevi kao prije).
