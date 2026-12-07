# Sprint 67 – Odgovori otvoreni odmah, 3 najčešća, „Odgovori dana“ u adminu

Odluke Kresimira 6. 12. 2026:
- „Ne možemo tražiti od igrača da prijavljuju točne odgovore ako im ne ponudimo pregled onoga što već znamo.“
- Popis odgovora s km po odgovoru (Raketa na dnu) otvoren **odmah nakon vožnje** – motivira klikanje i zadržavanje (iskustvo iz Doklea).
  Ozbiljniji kviz su duel-pitanja.
- **04b se ukida** (puni popis tek od 00:15) – svjesno prihvaćeno da igrač može prenijeti odgovore onome tko još nije igrao.

## 67-01 – popis otvoren odmah (igra)
- Edge `fahrt` (`fahrtAntwort`): uvijek puni popis priznatih odgovora; `nurEigene` uklonjen. `endgueltig` ostaje (oznaka zatvorenog dana).
- `AntwortListe` (web/components/spiel/Antworten.tsx): okvir ~10 redaka (`.alle-antworten` max-height 400px), pomiče se; ispod krivi upisi s prijavom (kao dosad).
- Vrijedi i u Fahrtenbuchu (isti prikaz).

## 67-02 – 3 najčešća (igra) i „Odgovori dana“ (admin)
- Igra: iznad popisa „Am häufigsten: A · B · C“ s ⓘ (`antwort.top3_spieler` / `antwort.top3_schaetzung`, `tipp.top3`).
  Iz odgovora igrača kad pitanje ima ≥ 20 vožnji, inače naša procjena (najmanja `s`, bez Rakete).
- Admin Inhalte › **Odgovori dana** (`/inhalte/tagesantworten/`, components/TagesAntworten.tsx): dan → 8 pitanja; svaki odgovor s popisa s brojem,
  udjelom i rijetkošću; priznato izvan popisa; nepriznati konačni upisi s brojem (do 100); prazna polja.
- Baza: `admin_antworten_tag(p_datum, p_spiel)` – migracija `20261207100000_sprint67_02_antworten_tag.sql` (samo čitanje, samo admin).

## 67-03 – % uz odgovore i za igrače
- Edge šalje `p` (udio) za svaki odgovor odmah, od 20 vožnji pitanja (`anteilLaden`, stanje sada; nakon zatvaranja dana konačno).
- Legenda `antwort.legende_stand` (stara `antwort.legende` „endgültig“ više se ne koristi).

## Stanje 6. 12. 2026
- Kod 67-01 … 67-03 napisan; tipovi igre i admina čisti; `texte:pruefen` bez novih nalaza (stari 52 + 188 ostaju).
- SQL 67-02 **izveo Claude** 6. 12. i premjestio u `Done/`; tijelo funkcije provjereno na današnjem danu (2 vožnje, 8 pitanja, brojevi ispravni).
- Popravak `Done/20261207090000_service_role_spiel_regeln.sql` (Edge nije smio čitati `spiel_regeln` → igra „Offline“) izveden 6. 12., igra radi.
- Čeka Kresimira: deploy Edge `fahrt`, build igre + Worker, build + deploy admina (koraci 2–4).

## Objava (Kresimir)
1. ~~SQL `20261207100000_sprint67_02_antworten_tag.sql` → `Done/`~~ (izvedeno)
2. `npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api` (iz `B_App`)
3. igra: `npm run build` (web) → `npm run deploy` (worker)
4. admin: `npm run build` + `npx wrangler@4 deploy` (admin-app)

## Otvoreno
- Tagesbilanz: grana `bilanz.tippe_halt_mitternacht` i `bestes` (nur_eigene) ostaju u kodu, ali se više ne aktiviraju – očistiti usput.
- Admin: km po odgovoru (ovisi o trasi dana) nije prikazan – zasad rijetkost.
