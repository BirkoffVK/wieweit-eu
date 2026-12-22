# V-08 kamera – Mlaz fontane (EP08)

**Uz sprint:** `V-08-Mlaz-fontane.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Skripte epizode još nema; vremena su iz jezgre sprinta, a sličice pulseva su prijedlog za radnju (V-08-02).

## Načelo

Sprint propisuje jedan glavni široki kadar (fontana i 903 u donjoj sredini, luk mlaza prema vrhu, 104 na klupi u drugom planu). U njemu se ne vide ni gesta i zadovoljstvo lika 104 ni uši lika 903. Prijedlog: početi srednjim planom na liku 104 dok odmjerava i sjeda (rub mokrog kruga u kadru), rez na glavni široki kadar za pulseve, a reakcije razdvojiti na dva kraća kadra: mokri 104, pa suhi 903 s mokrim 104 u dubini.

Raspored u prostoru (iz sprinta): mlaz ide od fontane preko lika 903 do klupe, pa 903 stoji uz rub bazena između fontane i klupe i gleda prema fontani. Fontana je u ishodištu (0, 0); položaji klupe i gredice nisu izmjereni (primiču se u skripti) - izmjeriti u koraku 01.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–3,0 s | 001–072 | srednji plan: 104 stoji pred klupom, okrenut fontani; na tlu pred njegovim nogama rub mokrog kruga, mali mlaz pada na rub kruga u gornjem kutu | ukoso sprijeda (oko 40° od smjera pogleda lika 104 prema fontani), 1,2 m visoko, oko 2,2 m od lika, na strani fontane | 35 mm | mirno dok odmjerava (A178 oko 008–030); dok sjeda (oko 036–060) kamera se spusti 0,25 m i nagne za glavom; F03 (oko 062) u mirnom kadru | rez na 073 |
| 2 | 3,0–7,2 s | 073–172 | široki (kadar iz sprinta): fontana i 903 u donjoj sredini, cijeli luk velikog pulsa u kadru, 104 na klupi u drugom planu | s druge strane fontane od klupe, na osi fontana - 903 - klupa (malo u stranu da fontana ne zakloni klupu), 1,4 m visoko, cilj na sredini između 903 i klupe; udaljenost izmjeriti u koraku 01 tako da vrh velikog luka ostane ispod gornjih 15 % | 28 mm | vrlo spori prilaz 0,3 m dok traju mali pulsevi (073–144); od stanke prije velikog pulsa (145) mirno | rez na 173 |
| 3 | 7,2–8,5 s | 173–204 | srednje krupni: 104 sjedi na klupi, kapljice padaju; F06 (oko 176), A13 sjedeći (oko 184–204) | sprijeda, malo s boka prema fontani, 1,0 m visoko (visina glave sjedećeg lika 104 - izmjeriti), oko 1,6 m od lika | 45 mm | mirno | rez na 205 |
| 4 | 8,5–10 s | 205–240 | srednje krupni: 903 od pojasa gore, suh, gleda tulipan; iza njega u dubini mokri 104 na klupi | sa strane bazena (iznad ruba ili vode), 0,7 m visoko (oči lika 903 - izmjeriti), oko 1,1 m ispred lika 903, gleda prema klupi | 40 mm | mirno; uši (A175, oko 216) i F02 (oko 222) | kraj |

Prijedlog vremena pulseva za radnju (V-08-02): mali 1 oko 080–100, mali 2 oko 104–124, stanka 125–144, veliki 145–170 (iznad lika 903 oko 152, pada na klupu oko 160). Ako radnja odredi druga vremena, rez 2→3 ide 10–12 sličica nakon pada mlaza na klupu.

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | KAM_1 (ukoso sprijeda 104, 1,2 m) | 35 mm | glava 104 stojeći, rub mokrog kruga u donjoj trećini |
| 036 | KAM_1 | 35 mm | isto |
| 060 | KAM_1, 0,25 m niže | 35 mm | glava 104 sjedeći |
| 072 | KAM_1, 0,25 m niže | 35 mm | isto |
| 073 | KAM_2 (iza fontane, 1,4 m) | 28 mm | sredina između 903 i klupe |
| 144 | KAM_2, 0,3 m bliže | 28 mm | isto |
| 172 | KAM_2, 0,3 m bliže | 28 mm | isto |
| 173 | KAM_3 (pred klupom, 1,0 m) | 45 mm | glava 104 sjedeći |
| 204 | KAM_3 | 45 mm | isto |
| 205 | KAM_4 (uz bazen, 0,7 m) | 40 mm | glava 903, klupa u dubini |
| 240 | KAM_4 | 40 mm | isto |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 036–060 i 073–144; ostalo konstantno. Rezovi = markeri s kamerom na 001, 073, 173 i 205, kao u EP13.

## Zašto ovako

- Gesta i F03 lika 104 su postavka priče: gledatelj mora vidjeti da je mjerio prema rubu kruga i da je zadovoljan. U širokom kadru to se ne bi vidjelo.
- Glavni kadar iz sprinta ostaje cijeli za pulseve: tek tu se vidi ritam mali, mali, veliki i to da luk prelazi preko lika 903. Spori prilaz daje napetost, ali staje prije velikog pulsa da luk ne izađe iz kadra.
- Kadar 4 pokazuje obrat jednom slikom: suhi 903 sprijeda i mokri 104 iza njega, a uši su dovoljno krupne za mobitel.

## Provjera na slici

- Sličica 020: ruka lika 104 i rub mokrog kruga vide se zajedno; lice izvan gornjih 15 %.
- Sličica 152: veliki luk cijeli u kadru, iznad glave lika 903 vidljiv razmak; vrh luka ispod gornjih 15 %.
- Sličica 216: uši lika 903 čitljive na 540 piksela širine; mokri 104 u dubini prepoznatljiv.
