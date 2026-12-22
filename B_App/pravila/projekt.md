# Faza projekta i struktura mapa

Preseljeno doslovno iz `B_App/CLAUDE.md` 22. 12. 2026. Noviji datum vrijedi ispred starijeg.

## Trenutna faza

**Prototip njemačke rute (DE).** Cilj: provjeriti s obitelji i prijateljima je li igra zabavna.
- Statična web-stranica. **Dva načina** (prekidač u `web/.env.local`, vidi `supabase/README.md`): Supabase način (anonimna sesija,
  prepoznavanje i službena vožnja na serveru, `spiel.json` bez popisa odgovora) i lokalni prototip (`NEXT_PUBLIC_WIEWEIT_LOKAL=1`
  ili bez Supabase podataka: popisi u pregledniku, ništa se ne šalje). Veza sa serverom: `web/lib/server.ts`.
- **Sprint 02 (u tijeku, 17. 11.):** Supabase (Frankfurt) – anonimna prijava, jedna službena vožnja po danu,
  provjera odgovora na serveru. Baza, pravila i postavljanje: `supabase/README.md`. Klijent nikad ne piše rezultate,
  a tajni ključ (`sb_secret_…`) je samo u `web/.env.local` (nikad `NEXT_PUBLIC_`, nikad u git).
- **Fahrgast (02e, 18. 11.):** javno ime Spitzname ili `Fahrgast-` + 8 znamenki (skriveni UUID nikad se ne prikazuje,
  pravo ime ne pitamo nikad); Heimat „Zuhause“ / Heimatbahnhof / Ort (bez PLZ-a u bazi). Vidi `supabase/README.md`.
- **Sprint 04 (19. 11. 2026, `A_Doku/AC_Sprint/Done/04_…`):** po pitanju jedan kandidat za popis (igrač bira nakon vožnje);
  ~~puni popis odgovora tek kad je dan zatvoren (00:15)~~ – **ukinuto u Sprintu 67 (6. 12. 2026): puni popis s km, udjelom igrača (od 20 vožnji)
  i „3 najčešća“ (igrači ili naša procjena) odmah nakon vožnje; admin Inhalte › Odgovori dana (`admin_antworten_tag`); Sprint 68: sva statistika
  odgovora po jeziku sadržaja igrača (`journeys.sprache` → `answer_daily_stats.sprache`, `frage_zaehler_sprache`), prag 20 po jeziku**; „Im Vergleich“ nakon vožnje (od 20 vožnji); navigacija
  Heute · Reisen · Karte · Mehr (Statistik na Fahrgast, upute „So funktioniert's“ pod ❓); javne stranice dana i `/de/reisen/`
  slaže Cloudflare Worker (`worker/`) iz funkcija `reisen_*` (pragovi u bazi); „Perle des Tages“ i glasanje otpadaju.
- **Provjera SQL-a (Claude):** migracije se mogu izvesti na lokalnom Postgresu 16 u kontejneru (`/usr/lib/postgresql/16/bin`,
  zamjena za Supabase auth: uloge anon/authenticated/service_role, shema auth s users, uid(), jwt()) – sve migracije redom.
- Lige i plaćanje (Paddle) kasnije.
- **Logika igre bez DOM-a je zajednička s serverom:** `web/lib/erkennen.ts`, `felder.ts`, `netz.ts`, `fahrt.ts`, `typen.ts`
  kopiraju se u `supabase/functions/_shared/lib/` (`npm run supabase:sync`). Nakon promjene u tim datotekama ili u
  karta.ts: `npm run supabase:sync` → deploy funkcije (78-00: pravila i mreža su u bazi – bez builda).
  U `lib/` samo relativni importi (bez `@/`). Tijek vožnje (trasa dana, pitanja, Endstation) je u `lib/fahrt.ts`.
- Logiku bodovanja i provjere odgovora drži u jednom modulu bez ovisnosti o DOM-u,
  jer kasnije prelazi na server (Edge Functions).

## Struktura

```
B_App/
  CLAUDE.md
  content/
    plan/de/      raspored: tag-XX.yaml – **Sprint 60: jedna trasa dana Von → cilj (format 3: von, ziel, trasse, fragen – 8 pitanja iz Kataloga)**;
                  do Sprinta 61 (novi generator: paketi pitanja odvojeno od trasa, raspored od 1. 11. 2026) postoje stari dani format 2 (Tagesdreieck),
                  koje `build-data.mjs` čita kao prvi par trokuta (premosnica)
    spiele.yaml   ⚠️ NIJE izvor istine (64-02c): igre su u bazi `public.spiele` (admin Inhalte › Netz); datoteku čita još samo editor i skripte prvog punjenja
    katalog/      baza pitanja iz Kataloga (Sprint 09, izdanja Sprint 11): e<NN>/gruppen.yaml + e<NN>/GG/GG.PP.QQ.yaml (pitanje + odgovori s pv_monat); puni je `npm run import` u editor/ iz source-liste/ (Excel od ChatGPT-a = ulaz, ne baza); uređuje se u editoru; u plan idu samo `status: bereit`
    source-liste/ ulazne Excel liste (ChatGPT) – samo čitanje; DE-DE/ = glavna igra
    duell-master/ izvor duel-pitanja (duell_de_GG.json) – u bazu `npm run supabase:duell` (prvo punjenje, 63-01)
    lernen/       Lernen: pojmovi, riječi, rečenice, opisi (de/hr/en) – u bazu `npm run supabase:lernen`
    (arhivirano 5. 12. 2026 u `B_App/_arhiva/content/`: duell-generator/, duell/ (stari YAML tijek + `npm run duell`), routenfragen/, _tmp/,
     source-liste/DE-R1…R5, routen/_tmp/, PRUEFEN.md, ideen.md, 63-08: kategorien/ – ništa se ne koristi; Excel strukture Kataloga u `A_Doku/AA_Strategija/`)
    routen/       prazno (64-04a): mreža, tekstovi, nazivi po jeziku, slike i činjenice kolodvora žive u bazi / Storageu (admin Inhalte › Netz).
                  64-02c: mreža (kolodvori, veze) i igre žive u bazi (`netz_orte`, `netz_kanten`, `spiele`) – admin Inhalte › Netz;
                  `orte.yaml` / `netz_de.yaml` u `_arhiva/`; nova karta: `routen/orte_<igra>.yaml` + `netz_<igra>.yaml` (tools/netz.py) → `npm run supabase:netz`
  supabase/       baza: migrations/ (SQL – samo nove, još neizvedene; izvedene se premještaju u migrations/Done/), functions/ (Edge Functions) – vidi supabase/README.md
  worker/         Cloudflare Worker (Sprint 04f): statična igra (web/out) + stranice Reisen iz baze (/de/reisen/…, sitemap) – vidi worker/README.md
  editor/         urednik sadržaja (Sprint 09; zasad lokalno – odluka Kresimira 29. 11. 2026: u Sprintu 46 na web, pitanja u posebnom gitu): uvoz Excel → content/katalog – vidi editor/README.md
  (admin/)        STARI admin (Sprint 03c, statičan) – 1. 12. 2026 premješten u `_tmp/admin_stari_45-04`, ne koristi se (zamijenio ga admin-app)
  admin-app/      NOVA admin aplikacija (Sprint 45, makete odobrene 29. 11. 2026): Next.js kao igra, statični export za admin.wieweit.com;
                  izgled i tekstovi iz web/ (kopf.css, globals.css, texte.ts – ključevi admin.app_*), nikad u paketu igre. **Od 1. 12. 2026 na
                  admin.wieweit.com iza Cloudflare Accessa (45-04)**; deploy `npm run build` + `npx wrangler@4 deploy` (`wrangler.jsonc`: workers.dev
                  isključen – ne mijenjati). `npm run dev` → localhost:3001; uputa admin-app/ANLEITUNG.md
  tools/          skripte za prikupljanje i provjeru sadržaja (Python, samo stdlib)
                  orte_plz.py: popis mjesta s PLZ-om (GeoNames DE/AT/CH, `tools/.cache/geonames/`) za Fahrgast → Ort
                  bahnhof_medien.py: slike (Commons) i činjenice (Wikidata) za stranice kolodvora → content/routen/
                  bahnhof_medien.yaml (freigabe: false) + web/public/bahnhof/<id>.jpg; pokreće Kresimir (Sprint 16)
  web/            igra: Next.js, statični export; YAML → data/spiel.json pri dev/build (vidi web/README.md)
```
