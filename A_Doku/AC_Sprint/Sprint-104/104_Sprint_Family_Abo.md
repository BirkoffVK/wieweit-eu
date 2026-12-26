# Sprint 104 – Family Abo (4 računa, 2 × Solo)

Stanje: **u izvedbi** (23. 12. 2026). Kod se priprema sada; Paddle (proizvod, cijene, autorizacija računa) Kresimir i Claude rade zajedno
kasnije – do tada je kupnja Family isključena (prazni ID-jevi cijena), sve ostalo radi.

## Odluke
- 28. 11. 2026 ([odluke](../../AA_Strategija/odluke_2026-11-28_jezici_abo_domene_prijava.md), točka 4): do 4 računa, svaki ima sve pogodnosti
  Solo Aboa; članovi i prijatelji; **svatko svoje** (Fahrscheini, napredak, lige, karte) – samo popust; jedan plaća i poziva ostale;
  igrač u najviše jednoj obitelji; platitelj otkaže → obavijest svim članovima, bilo koji član može preuzeti plaćanje; nitko ne preuzme →
  nakon plaćenog razdoblja svi na besplatno, podaci i Fahrscheini ostaju.
- 23. 12. 2026: **Family = 2 × Solo** u svakoj zemlji i valuti (cijene se mogu razlikovati po zemljama), 4 igrača; cijena nikad u oglasima;
  **bez probe** (proba ostaje samo za Solo).

## Model u bazi
- `familien` (id, platitelj, pozivni kod, pretplata = `entitlements.id`), `familie_clanovi` (obitelj, igrač – jedan igrač u jednoj obitelji).
- Obiteljska pretplata platitelja je obično pravo `abo` (Paddle webhook, `note = 'Paddle Family'`); `rechte_aktiv` ga daje i članovima –
  postojeće provjere (`recht('abo' | 'premium' | 'fahrtenbuch')`) rade bez izmjene.
- Webhook prepoznaje Family po `custom_data.familie` (checkout) ili po ID-u cijene (`fahrschein_konfig`: `paddle_family_preis_monat/_jahr`);
  `custom_data.familie_id` = preuzimanje plaćanja postojeće obitelji.

## Podsprintovi

| # | Što | Gdje |
|---|---|---|
| 104-01 | tablice, `rechte_aktiv` s članstvom, RPC: `familie_moja`, `familie_einladung_info`, `familie_beitreten`, `familie_verlassen`, `familie_entfernen`, `familie_kod_neu`; `mein_status` dobiva `familie` | SQL |
| 104-02 | `paddle_ereignis`: Family pretplata → obitelj (nova ili preuzimanje); provjera „Family = 2 × Solo“ ide uz cijene u Paddleu | SQL |
| 104-03 | igra: Abo – ponude Solo i Family; „Moja obitelj“ (članovi, poziv, izlazak, uklanjanje, preuzimanje plaćanja); poveznica `?familie=KOD` | `web/lib/abo.ts`, `server.ts`, `components/Abo.tsx`, `Familie.tsx`, `Spiel.tsx` |
| 104-04 | obavijest članovima kad platitelj otkaže (traka na „Danas“) | `web/components` |
| 104-05 | admin: popis obitelji (platitelj, članovi, stanje plaćanja) | `admin-app` |
| 104-06 | tekstovi: de-DE (build), hr-HR i en-GB SQL; ostali jezici po metodi prijevoda | `web/texte`, SQL |
| 104-07 | Paddle (zajedno): proizvod Family, cijene 2 × Solo (i po zemljama), ID-jevi u `web/.env.local` i `fahrschein_konfig` | Paddle |

## Izvedba (23. 12. 2026)

| # | Što je napravljeno | Provjera |
|---|---|---|
| 104-01/02 | `Done/20261223250100_sprint104_01_family_abo.sql`: `familien`, `familie_clanovi` (RLS, bez politika), `familie_pretplata` (webhook), `familie_info`, `familie_moja`, `familie_einladung_info`, `familie_beitreten` (samo prijavljeni), `familie_verlassen` (platitelj tek nakon otkaza), `familie_entfernen`, `familie_kod_neu`, `admin_familien`; `rechte_aktiv` + članstvo; `fahrscheine_auffuellen` – član dobiva svoje mjesečne Fahrscheine (oznaka s id-jem člana, postojeći pretplatnici bez promjene); `paddle_ereignis` – Family po `custom_data.familie` ili cijeni; `mein_status.familie`; postavke `paddle_family_preis_monat/_jahr` (admin › postavke › abo) | u transakciji s poništavanjem: webhook Family → obitelj s kodom, Solo ostaje Solo; član dobiva `abo` i `premium`; Fahrscheini 300 + 60 i platitelju i članu, drugi put ništa; gost ne može pristupiti (`familie:konto`); član izlazi → bez Aboa; platitelj ne može izaći dok plaća (`familie:zahler`) |
| 104-03 | `web/lib/abo.ts` (Family cijene iz `NEXT_PUBLIC_PADDLE_PREIS_FAMILIE_MONAT/_JAHR`, `FAMILIE_BEREIT`, `kaufen(… familieId)`), `web/lib/server.ts` (`Familie`, RPC, `familieLink`, greške `familie:*`), `web/components/Familie.tsx` (`FamilieTeil`, `FamilieHinweis`), `Abo.tsx` (ponuda Family, Abo preko obitelji, cijena platitelja), `Spiel.tsx` (`?familie=KOD` → Fahrgast › Abo) | typecheck |
| 104-04 | `FamilieHinweis` na „Danas“ (Partie) – član, platitelj otkazao | typecheck |
| 104-05 | `admin-app/components/Familien.tsx` u Betrieb › System | typecheck |
| 104-06 | 42 ključa igre: de-DE u `texte/de-DE.json` (u bazu buildom), hr-HR i en-GB ručno, ostalih 37 jezika Haiku (nazivi „pretplata“ / „vozne karte“ iz postojećih tekstova svakog jezika) – `Done/20261223250200…`, `…250500…`; 10 ključeva admina (de, hr, en) | 39 jezika × 42 = 1.638 u bazi; provjera zamjenskih dijelova i pisma: 0 grešaka |
| 104-07 | **24. 12. Sandbox:** proizvod „WieWeit? Family“ (7,98 / 59,98 EUR i CHF), ID-jevi u `web/.env.local` i bazi (`Done/20261224100000…`). Cijene po zemljama (niže) upisuje `B_App/tools/paddle/cijene.mjs`. Skripta izvedena u Sandboxu; gumbi čitaju cijenu iz Paddlea (`lib/abo.ts` `preiseLaden`, `components/usePreise.ts`), „+ tax“ za SAD i Kanadu (`abo.plus_steuer`, 40 jezika, `Done/20261224110000…`). **Objavljeno 24. 12. (plaćanje još Sandbox).** Ostaje: probna kupnja Family, pa isto u Live (novi ID-jevi u skriptu, `.env.local` i bazu) i nova objava | Paddle vraća točne iznose za DE i CH |

Do 104-07: gumbi Family su vidljivi, ali isključeni („Kauf wird eingerichtet …“); poziv, članstvo i prava rade.
Napomena: cijene nisu u kodu – igra ih čita iz Paddlea za zemlju igrača; bez odgovora Paddlea gumbi su isključeni uz poruku.

## Cijene po zemljama (24. 12. 2026, Kresimir)
Izvor iznosa: `B_App/tools/paddle/cijene.mjs` (Family = 2 × Solo, računa skripta). Porez u Paddleu: `location` za sve četiri cijene –
SAD i Kanada cijena + porez, drugdje porez uključen.

| Zemlja | Solo mjesečno | Solo godišnje |
|---|---|---|
| Europa i sve ostale zemlje | 3,99 EUR | 29,99 EUR |
| Švicarska | 3,99 CHF | 29,99 CHF |
| Velika Britanija | 3,49 GBP | 25,99 GBP |
| SAD (i Portoriko) | 3,99 USD | 29,99 USD |
| Kanada | 5,99 CAD | 44,99 CAD |
| Australija | 5,99 AUD | 44,99 AUD |
| Novi Zeland | 6,99 NZD | 54,99 NZD |
| Meksiko | 59 MXN | 449 MXN |
| Brazil | 14,90 BRL | 109,90 BRL |
| Čile | 2.990 CLP | 22.990 CLP |
| Kolumbija | 9.900 COP | 74.900 COP |
| Peru | 9,90 PEN | 74,90 PEN |
| AR, UY, PY, BO, EC, GT, HN, SV, NI, CR, PA, DO | 2,99 USD | 22,99 USD |
