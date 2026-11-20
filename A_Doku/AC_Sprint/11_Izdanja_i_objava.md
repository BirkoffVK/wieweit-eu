# Sprint 11 – Izdanja pitanja, objava i „uvoz uvijek sve“

Status: ✅ ugrađeno 20. 11. 2026 – čeka Kresimirov test (testna lista na kraju).

## Odluke Kresimira (20. 11. 2026)

- **Izdanje (edition):** svaki očišćeni set pitanja je jedno izdanje (01, 02 …). Izdanja se ne miješaju ni u bazi ni u igri.
  Sadašnjih 1440 pitanja glavne igre i Regio Nord = **izdanje 01**.
- **Tijek:** novo izdanje nastaje u ChatGPT-u → ovdje u chatu se čisti i provjerava (greške, duplikati, problematični odgovori,
  Rakete, lakoća) i prolazi kroz Wikipediju → tek očišćeno ide u bazu. Posao otprilike jednom u tri mjeseca (rezerva ~150 dana).
- **Uvoz uvijek sve:** šifre i pitanja dolaze iz Excela zajedno (moguće je da su promijenjeni jedno, drugo ili oboje).
- **Objava – dva polja:** `veroeffentlicht` (je li i kada objavljeno – ostaje zauvijek, može više puta) i `freigabe`
  (smije li se objaviti). Pri objavi sustav sam upiše datum i skine `freigabe`, pa se pitanje ne vraća automatski.
  - objavljeno = kad dan ode u Supabase (`npm run supabase:tage`)
  - kad pitanje postane „bereit“ i još nije objavljeno, editor sam postavi `freigabe: true`
  - ID-jevi: `kat_e01_GG_PP_QQ` (Regio `kat_nord_e01_GG_PP_QQ`) – igra još nije javna, stari ID-jevi se ne čuvaju
- **Testni sadržaj:** sva pitanja koja nisu izdanje 01 imaju `status: test` – 365 starih kategorija (`content/kategorien/`)
  i 405 lokalnih pitanja (`content/routenfragen/`). Ostaju i rade kao dosad; brišu se prije puštanja
  (lokalna pitanja možda kasnije ponovno upotrijebimo). Ne idu u masovnu obradu.
- **Wikipedija ostaje** u sustavu. Do pravog povlačenja vrijedi privremena procjena iz ranga (`pv_quelle: rang`).
- Ponavljanje Regio pitanja s pitanjima glavne igre zasad nije problem – češljat će se kasnije (Google NotebookLM).

## Što je ugrađeno

### Baza po izdanju
- `content/katalog/e01/GG/GG.PP.QQ.yaml` (+ `e01/gruppen.yaml`, izvješća), Regio `content/katalog-regio/<ime>/e01/…`
- svako pitanje: `edition: "01"`, `freigabe`, po potrebi `veroeffentlicht`
- izvor: `content/source-liste/DE-DE/E<NN>/` (ako mapa postoji, inače izravno `DE-DE/`); Regio `DE-<liga>/E<NN>/`
- editor i alati: `--edition 02` (ili `WIEWEIT_EDITION`), zadano 01; naslov editora pokazuje izdanje
- build/plan/provjera (`web/scripts/katalog.mjs`) čitaju sva izdanja; `katId(code, regio, edition)`, `katIdTeile`, `katPfad`
- moderacija (`editor/lib/moderation.mjs`) nalazi datoteku iz `kat_[regija_]eNN_…`

### Objava
- plan (`npm run plan`, `plan:regio`) uzima samo `status: bereit` + `freigabe: true`; pitanja iz postojećih dana ne uzima ponovno
- `npm run supabase:tage` (status published, bez `--test`): za svaki uspješno poslan dan pitanja Kataloga dobivaju
  `veroeffentlicht: [{ datum, spiel, tag }]` i `freigabe: false` (`web/scripts/objava.mjs`, pisanje preko editor/lib – isti format);
  `--trocken` ispiše koliko bi se upisalo. Promjene u `content/katalog…` treba commitati.
- editor: kvačica „smije se objaviti“, ispod polja popis objava (samo za čitanje); `veroeffentlicht` editor ne mijenja
- `--entwurf` i `--test` ne bilježe objavu

### Uvoz uvijek sve (`npm run import`)
- tekst pitanja i popis odgovora (šifre, imena, aliasi) iz Excela; naše izmjene ostaju, vezane uz **ime** odgovora:
  - `frage_quelle` = tekst iz Excela pri zadnjem uvozu; ako je `frage` drukčiji → naša izmjena, ostaje
  - `umbenannt: { ime iz Excela: naše ime }` – editor bilježi preimenovanja sam
  - `entfernt: [{ code, name }]` – obrisani odgovori se ne vraćaju (editor bilježi sam)
  - `eigen: true` – odgovor dodan u editoru ostaje i kad ga nema u Excelu
  - postojeći odgovor zadržava sva svoja polja (Raketa, članak, Wikipedija …); aliasi se spajaju; spojeni odgovori
    (ime je alias drugog) se ne vraćaju
  - pitanje zadržava status, freigabe, objave, područje, tip, komplett, granice, težinu, lakoću
- **objavljeno pitanje uvoz ne dira** (izvješće: „zaključana“) – promjena ide u novo izdanje
- izvješće dodatno: odgovori kojih više nema u Excelu (izbačeni), pitanja kojima Raketa više nije 2
- `--abgleich`: jednokratno usklađivanje postojećih datoteka s Excelom (napravljeno za e01 20. 11.; nakon toga
  ponovni uvoz glavne igre = 0 promjena). Kopija prije: `content/_tmp/katalog-e01-prije-abgleich-2026-11-20/`
- dijagnostika: `UVOZ_DIFF=1 npm run import -- --trocken` ispiše što bi se promijenilo po pitanju

### Procjena iz ranga
- `pv_monat = 30 000 · 0,82^(broj iz šifre − 1)`, najmanje 10, `pv_quelle: rang`; brisanje odgovora ne pomiče ostale
- pitanja s Wikipedijom (01–06) se ne diraju; `npm run pageviews` kasnije zamjenjuje `rang` mjerenjem

## Testna lista (Kresimir)

Editor (iz `B_App/editor`):
1. `npm run editor` → naslov „Editor · izdanje 01“; pitanje se otvara, ispod polja „Izdanje 01 · još nije objavljeno“.
2. Pitanje prebaci na **bereit** i spremi → kvačica „smije se objaviti“ je uključena (datoteka: `freigabe: true`).
3. Kvačicu isključi i spremi → `freigabe: false`; ponovno uključi.
4. Preimenuj jedan odgovor, obriši jedan, dodaj novi, spremi → u datoteci `umbenannt`, `entfernt`, novi odgovor s `eigen: true`.
5. `npm run import -- --trocken` → „dopunjenih 0“ (tvoje izmjene iz koraka 4 ostaju); `UVOZ_DIFF=1 npm run import -- --trocken` ne ispisuje ništa.
6. Vrati izmjene iz koraka 2–4 (ili ostavi – po želji).
7. `npm run editor -- --regio nord` → „Editor · Regio nord · izdanje 01“, 300 pitanja.

Plan i objava (iz `B_App/web`):
8. `npm run data` i `npm run plan` → radi kao prije (pitanja Kataloga ulaze samo s bereit + freigabe).
9. `npm run supabase:tage -- --trocken` → kad dan sadrži pitanja Kataloga, ispis „objava bi se upisala za N pitanja“.
10. (kad prva pitanja Kataloga budu u planu) `npm run supabase:tage` → pitanja dobiju `veroeffentlicht` i `freigabe: false`;
    u editoru „objavljeno: datum (de, dan N)“; `npm run plan` ih više ne uzima.
11. `npm run import -- --trocken` nakon objave → objavljena pitanja u izvješću kao zaključana.
