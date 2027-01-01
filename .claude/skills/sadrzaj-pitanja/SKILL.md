---
name: sadrzaj-pitanja
description: Kako nastaju nova pitanja za Vožnju u igri Wie weit? - KO (cijeli kontinent), Interrail (IR) i nacionalna pitanja - teme iz banke, pravila po razini, šifre, sprječavanje ponavljanja, odabir za najmanje 20 dana i simulacija. Koristi pri pisanju, dopuni, odabiru ili provjeri pitanja za ligu, zemlju ili IR regiju, i kad liga ima premalo dana. Ne za duel (sadrzaj-duel).
---

# Pitanja za Vožnju

Pitanje traži jedan odgovor s otvorene liste („Navedi …“); rjeđi točan odgovor vozi dalje.

## Prije rada pročitaj uputu za razinu

| Razina | Tema | Uputa (izvor istine) |
|---|---|---|
| KO | cijela Europa i obje Amerike, 1:1 na svim jezicima | dokument sprinta izdanja |
| IR | **cijela regija**, nikad jedna zemlja, ne vezano uz jezik | `A_Doku/AA_Strategija/wie-weit-ir-pitanja-uputa.md` |
| nacionalna | **samo ta zemlja**, usko je poželjno, smije biti vezano uz jezik | `A_Doku/AA_Strategija/wie-weit-nac-pitanja-uputa.md` |

Test za nacionalno: bi li Nijemac, Francuz ili Amerikanac dao iste odgovore? Ako bi, pitanje pripada višoj razini.

## Dobro pitanje

- Svatko zna barem 3-5 odgovora, a točnih ima mnogo. Kratko, svakodnevno, jasne granice.
- **Odgovori su kratki nazivi.** Teme čiji su odgovori rečenice („što roditelji govore“, „izgovori za kašnjenje“) ne valjaju: unos se ne može prepoznati.
- Broj odgovora se modelu nikad ne zadaje: „piši dok ti pada na pamet još jedan“.
- Točno 2 rakete (poznat, točan, ali neočekivan odgovor).
- Svako pitanje istog jezika počinje istim glagolom u jednini („Nomme“, „Cita“). Haiku zna pomiješati jedninu i množinu.

## Teme i ponavljanje

- Teme dolaze iz `B_App/content/izdanja/banka/banka_<razina>.tsv`; iskorištene su u `iskoristeno.tsv`. Kad banka presuši u nekom području, **prvo dopiši nove teme u banku**, pa piši.
- Vlastite teme za slaba područja: `tools/izdanje/teme/nac_izvan_europe.txt` + `teme_dopuna.py <ISO>`, zatim `pisanje --pod dopuna`. Ime mape mora početi s „dopuna“, inače alat piše sva područja. Prepoznatljive teme (igrači, premijeri, parkovi, jela) prolaze puno bolje od općih.
- Registar `B_App/content/izdanja/registar/<igra>.tsv` drži sve što igra već ima. Mora biti svjež prije pisanja.
- Tri mreže: postojeća pitanja u upitu, skripta `provjera` (preklapanje odgovora), Sonnet pregled.

## Odabir

`izdanje.py <ed> <razina> <igra> odabir --duge-prvo`, zatim `simulacija`.

- Generator dnevno uzima 8 područja, 1 teško + 2 srednja + 5 lakih, najviše jednu kratku listu (≤ 12 odgovora). Zato **dane određuje najslabije područje**, a ne ukupan broj pitanja.
- `--duge-prvo` uzima duge liste, a kratke samo gdje fali. To je u ed_04 samo riješilo velik dio liga ispod 20 dana; tek ako nije dosta, piši nova pitanja, i to samo za slaba područja.
- Pitanja s manje od 5 odgovora idu u rezervu.
- Šifre dodjeljuje alat i provjerava ih u bazi: isto pitanje = ista šifra, novo pitanje = nova.

## Nakon pisanja

Pregled, dugi rep, čišćenje i prijevod: skill `sadrzaj-odgovori`. Batch i upis: `sadrzaj-baza`.

- **Naziv lige ne ide u tekst pitanja** („Simplon-Länder“, „Simplon bölgesi“): igrač ga ne razumije. Napiši zemlje; ako mjesto nije bitno, izostavi ga. Provjera: traži naziv lige u `frage` i `grenzen` (29. 12. nađeno u 40 pitanja).
- **Škola** u pitanju znači od 1. razreda osnovne do kraja gimnazije (12 godina). Lektira = sva djela iz nastave materinjeg jezika, domaći **i** strani autori, i dječje knjige, bajke, balade i pjesme. Tekst pitanja ne smije suziti na domaće ako igrač to ne očekuje.
- **Pjesme:** traži poznatu pjesmu ili pjesmicu koju znaju djeca i odrasli, nikad „koja se uči napamet“. Naslov i prvi stih su isti odgovor (alias).
- **Srpski i crnogorski** pisati od početka na srpskom, ne prepravljati hrvatski: Srbija i Balkan ekavica, Crna Gora ijekavica, uz srpske riječi (stanica, fudbal, ostrvo, hleb/hljeb, muzika, opština, rasa, pantalone). Provjera i ispravak: `content/izdanja/ed_03/nac/srpski_30_12/ispravi.mjs` (30. 12. ispravljeno 181 od 1.434), za odgovore `odgovori.mjs` u istoj mapi (hrvatski naziv ostaje alias).
