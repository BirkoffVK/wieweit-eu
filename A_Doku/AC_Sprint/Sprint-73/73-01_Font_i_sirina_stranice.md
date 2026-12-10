# 73-01 Font „ć / đ“ i širina stranice na PC-u

Pregled: [Sprint 73](73_Sprint_Ispravci_nakon_pregleda.md) · izvor: [pregled igre](../Sprint-72/72_Ponovljeni_pregled_test_2026-12-08.md), nalazi A1 i A2.
Aplikacija: `B_App/web` (font i u `B_App/admin-app`). Bez SQL-a.

## Nalazi

| # | Nalaz (provjereno 8. 12.) | Snimke | Što napraviti | Gdje (pretpostavka) |
|---|---|---|---|---|
| 1 | Slova **„ć“ i „đ“** ispisuju se drugim, tanjim fontom – font naslova / teksta nema te znakove pa preglednik uzima zamjenski. Vidi se u „Sljedeće“, „stići“, „prijeđeno“, „Postignuća“, „Veće“. „č“, „š“, „ž“ su u redu. | [bilanca hr](../Sprint-72/snimke/gost-hr-mob-01-bilanca-vrh.jpg) · [postignuća](../Sprint-72/snimke/prij-hr-mob-15-postignuca.jpg) · [admin „AI pomoć“](../Sprint-72/snimke/admin-hr-mob-07-editor-pitanje.jpg) | Učitati font s podskupom **latin-ext** (ili cijeli skup znakova). Isto vrijedi za sve jezike s dijakritikom (cs, pl, tr, hu …) – provjeriti da podskup pokriva sve jezike iz izbornika. | `web/app/globals.css`, `web/app/layout.tsx` (definicija fonta); `admin-app/app/admin.css`, `admin-app/app/layout.tsx` |
| 2 | **PC: stranica je ~15 px šira od prozora.** Izmjereno na 1280 px: `scrollWidth` 1281–1285, `clientWidth` 1266. Zaglavlje koristi punu širinu zaslona (`100vw`) ne oduzimajući okomiti klizač → vodoravni klizač na svim ekranima, gumb jezika uz rub. Oba jezika. | [danas hr](../Sprint-72/snimke/prij-hr-pc-01-danas.jpg) · [heute de](../Sprint-72/snimke/prij-de-pc-01-heute.jpg) | Zaglavlje na `width: 100 %` umjesto `100vw` (ili `scrollbar-gutter: stable` na `html`). Pri pregledu su kao uzrok primijećeni elementi `kopf-info` i `sprach-knopf`. | `web/app/globals.css`; `web/components/Navi.tsx`, `SprachKnopf.tsx` |

## Otvoreno

- Admin na PC-u: `read_page` je javio širinu 1281 px na 1280 – moguće isti problem od 1 px; nije mjereno zasebno.

## Gotovo kad

- „ć“ i „đ“ izgledaju isto kao „č“ u naslovu i u tekstu, u igri i u adminu.
- Na 1280 px `document.documentElement.scrollWidth === clientWidth` na Danas, Duel, Statistika, Putnik.

## Izvedeno (8. 12. 2026)

**1 – font.** Uzrok: učitavao se samo podskup `latin` fonta Poppins (U+0000–00FF), pa su znakovi izvan njega (ć, đ, ł, ő, ğ …) išli zamjenskim fontom.
- Dodane datoteke `poppins-latin-ext-{400,500,600,700}-normal.woff2` (@fontsource/poppins 5.1.0, ista licenca OFL) u `web/public/fonts/` i `admin-app/public/fonts/`.
- `web/app/globals.css`: osam `@font-face` (latin + latin-ext) s `unicode-range` – preglednik preuzima latin-ext (~5 KB po debljini) samo kad stranica ima takve znakove. Admin uvozi isti `globals.css`.
- `worker/src/stil.ts` (stranice Reisen / Bahnhof): dodan latin-ext za 400 / 600 / 700.
- Pokriveni su svi latinični jezici iz izbornika (cs, pl, tr, hu, ro, hr, sl, lv, lt …). Poppins nema grčki ni ćirilicu – el, bg, uk, sr, mk idu cijelim tekstom sistemskim fontom (bez miješanja unutar riječi); to je ograničenje fonta, ne greška.

**2 – širina na PC-u.** Uzrok nije `100vw`: od 56-02 stupac je na računalu uvijek `--stupac` (980 px, s rubom 948 px), a sažeto zaglavlje vrijedilo je samo za prozor 900–1150 px. Na 1280 px zaglavlje je bilo pune veličine („– Quiz“, natpis „Anmelden“, veći gumbi navigacije), nije stalo u stupac i izlazilo je desno iz prozora.
- `web/app/kopf.css`: sažeto zaglavlje (manja marka, gumbi navigacije, razmaci), skriven „– Quiz“ i natpis uz ikonu računa – sada na **svim širinama ≥ 900 px**. Ista datoteka vrijedi za Worker i admin.
- `B_App/CLAUDE.md` (UX: račun i Fahrgast) usklađen.
- Bez SQL-a i bez novih tekstova.

**Za provjeru nakon builda (Kresimir):** na 1280 px nema vodoravnog klizača (Danas, Duel, Statistika, Putnik), gumb jezika nije uz rub; „Sljedeće“, „prijeđeno“ jednakim fontom. Ako na nekom jeziku navigacija ipak ne stane (najdulji natpisi), javiti – onda se natpisi navigacije skraćuju ili prelaze u ikone.

**Otvoreno:** admin (1281 na 1280 px) nije zasebno mjeren; dijeli `kopf.css`, pa bi ispravak trebao vrijediti i ondje – potvrditi nakon deploya.
