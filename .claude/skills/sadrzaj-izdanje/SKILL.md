---
name: sadrzaj-izdanje
description: Vodi cijelo novo izdanje pitanja igre Wie weit? (ed_04, ed_05 …) od tema do baze - redoslijed koraka, tko što radi (Haiku, Sonnet, Claude, Kresimir), gdje piše stanje i koji skill treba za koji korak. Koristi kad Kresimir kaže npr. „kreni s ed_05“, „dokle smo stigli s izdanjem“, „nastavi sadržaj“, „što još fali“ ili /sadrzaj-izdanje ed_05.
argument-hint: "ed_05 | stanje | nac HR"
---

# Novo izdanje pitanja

Zadatak: **$ARGUMENTS** (ako je prazno, uzmi iz Kresimirove poruke).

## 1. Pronađi stanje

Čitaj ovim redom i stani čim je jasno dokle se došlo:

1. Dokument sprinta `A_Doku/AC_Sprint/Sprint-97/97_Sprint_ed_04xx_Novo_izdanje.md` (ili noviji sprint izdanja), **zadnji zapisi na dnu**; vrh zna biti star.
2. `B_App/content/izdanja/ed_NN/<razina>/<igra>/README.md` (alat ga sam dopunjuje) i mape: koje datoteke postoje u `kandidati/`, `final/`.
3. Baza: `izdanje.py <ed> <razina> <igra> provjera-baze`. Ako se zapis i baza razlikuju, vrijedi baza.

Na pitanje „dokle smo stigli“ odgovori tablicom po razini (KO, IR, nacionalne): gotovo, u tijeku, fali.

## 2. Tijek

Alat: `B_App/tools/izdanje/izdanje.py` (upute u `README.md` pored njega). Redoslijed po igri:

| Korak | Tko | Skill |
|---|---|---|
| izvoz, teme iz banke | skripta | `sadrzaj-pitanja` |
| pisanje pitanja i lista | Haiku Batch | `sadrzaj-pitanja` + `sadrzaj-baza` (procjena) |
| pregled, dugi rep | Sonnet agenti iz pretplate | `sadrzaj-odgovori` |
| čišćenje lista | Haiku Batch | `sadrzaj-odgovori` |
| poznatost (samo KO i IR) | Haiku Batch | `sadrzaj-odgovori` |
| odabir i simulacija dana | skripta | `sadrzaj-pitanja` |
| prijevod | Haiku Batch | `sadrzaj-odgovori` |
| SQL, upis, provjera, registar | Claude / Kresimir | `sadrzaj-baza` |
| novi paket duel pitanja | Haiku Batch | `sadrzaj-duel` |
| odobrenje, izdanje aktivno, objava | **Kresimir, admin** | – |

Redoslijed razina: KO, IR, nacionalne, zatim duel. Duel dolazi nakon odabira jer se piše iz odgovora gotovih lista.
Skill učitaj tek kad dođe na red, ne sve odjednom.

## 3. Što izdanje mora ispuniti

- **≥ 20 dana bez ponavljanja** po igri (simulacija, gleda se i najgore izvlačenje).
- Nijedno pitanje se ne ponavlja unutar igre, ni iz ranijih izdanja (registar tema).
- KO i IR liste moraju biti potpune **prije objave**, jer se objavom zaključavaju. Nacionalne kasnije dopunjuju igrači.
- Upis uvijek `freigabe = false`; izdanje je `u_pripremi`, pa žive igre ništa ne vide.

## Kako radi s Kresimirom

- Hrvatski, kratko, obični izrazi. Kad kaže „idemo redom“ ili „do kraja“, radi do kraja i javi rezultat, bez pitanja po koraku.
- Pregled sadržaja radi Claude sam; dobro primi, krivo izbaci ili popravi.
- Usporedno radi što se može: lige ne čekaju jedna drugu.
- Ništa ne commitati ni pushati. Git samo za čitanje.
- Na kraju svakog dijela zapiši stanje u dokument sprinta i memoriju. Novu pouku upiši u skill kojeg se tiče.
