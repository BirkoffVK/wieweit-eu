# Wie weit? – sljedeći sprintovi (popis, 21./22. 11. 2026)

> Nastalo u razgovoru s mobitela 21./22. 11. 2026 (projekt na claude.ai), prebačeno na disk 22. 11. 2026.
> Povezano: `IDEJA_besplatno_sponzori.md`.
> **Zlatna pravila UI/UX** (vrijede za svaki sprint): `21_Sprint_VAZNO_UI_UX_procjena.md`, odjeljak 1.

## Redoslijed
| # | Sprint | Dokument | Stanje |
|---|---|---|---|
| 16 | Bahnhöfe (stranice kolodvora) | `16_Sprint_Bahnhoefe.md` | ✅ gotov, testiran 22. 11. (deploy: Kresimir) |
| 17 | Reisen (dnevne stranice) | `17_Sprint_Reisen.md` | ✅ gotov, testiran 22. 11. (deploy: Kresimir) |
| 18 | Freundesligen dovršiti (prijatelji = privatne lige) | `18_Sprint_Freundesligen.md` | ✅ gotov, testiran 22. 11. (deploy igre: Kresimir) |
| 19 | Duell | `19_Sprint_Duell.md` | sve odluke 22. 11.; 19a pitanja: prompt v3 + dopuna 3.1, uvoz `npm run duell` (editor), 50 testnih; ChatGPT pravi pakete (Kresimir s mobitela); sljedeće 19b baza |
| 20 | Bodovi i postignuća | `20_Sprint_Bodovi_Postignuca.md` | nacrt, pitanja B1–B4, E1–E5 |
| 21 | **VAŽNO: cjelovita procjena UI/UX (zlatna pravila)** | `21_Sprint_VAZNO_UI_UX_procjena.md` | spreman; nakon 16–20; otvoreno: prioriteti |
| – | Pretplata, opseg besplatnog/plaćenog | `IDEJA_besplatno_sponzori.md` | odgođeno do kraja gornjih |
| 07 | SEO, privatnost, operativa | `07_Sprint_SEO_Privatnost_Operativa.md` | kasnije |
| 08 | Migracija, QA, lansiranje | `08_Sprint_Migracija_QA_Lansiranje.md` | kasnije |

- Odluke Kresimira: 21. 11. (Reisen, Bahnhöfe, Duell, pa lige, pa pretplata); 22. 11. (Bahnhöfe prije Reisena;
  **prijatelji su privatne lige** – nema zasebne liste prijatelja; netko može biti u više privatnih liga; broj članova i
  liga možda ograničiti pretplatom, ali tako da **prosječni igrač ne treba pretplatu**; treba sprint za bodove i
  postignuća; **nakon ovih sprintova nova procjena cijelog UI/UX** po poznatim pravilima – Sprint 21, „VAŽNO“, pravila su
  zlatno pravilo projekta). Freundesligen su preduvjet duela (Sprint 18); mjesto Sprinta 20 je prijedlog Claude.
- Pitanja i odgovori teku paralelno (bez sadržaja nema objave); duel-pitanja radi ChatGPT po formatu iz Sprinta 19.
- Do faze pretplate pravila iz Sprinta 06b ostaju; gdje je pitanje „besplatno ili s Aboom“, ostaviti lako promjenjivo.
- E-pošta samo kad mora (kod za prijavu) – odluka Kresimira 22. 11. 2026.

## Kresimirovi testovi koji čekaju (gotovi sprintovi)
SQL Editor: **sve migracije do `20261122200000_sprint18_freundesligen.sql` izvršene** (Kresimir 22. 11. 2026); deploy `fahrt` – potvrditi; testne liste 09, 10b, 11, 12, 13 (Sprint 15 testiran 22. 11. – sve radi);
30 tekstova kolodvora odobreno 22. 11. 2026 ✅.

## Pitanja i odgovori (sadržaj, paralelno)
- Postoji: izdanja (e01), Katalog 24 grupe / 1440 pitanja (grupe 01–06 uvezene), editor, posjećenost, Regio pitanja po
  regiji, rezerva ≈ 150 dana.
- Posao: ChatGPT grupe 07–24 i Regio pitanja → čišćenje ovdje prije uvoza; Wikipedia-provjera (~7500 pitanja);
  češljanje ponavljanja Regio ↔ Bundesliga; duel-pitanja (Sprint 19).
