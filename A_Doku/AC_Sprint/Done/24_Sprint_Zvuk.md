# Sprint 24 — Zvuk

> Claude, 23. 11. 2026. Odluke Kresimira 23. 11. 2026: odjeljak 2. Zlatna pravila UI/UX: `21_Sprint_VAZNO_UI_UX_procjena.md`, odj. 1.
> Plan: `PLAN_sljedeci_sprintovi.md` (22 → 23 → **24** → 21 → 07 → 08).

## 1. Cilj
Igra je do sada bila potpuno tiha. Kratki zvukovi daju osjećaj nagrade (veće vozilo = „veći“ zvuk) i čine trenutak
dolaska na cilj posebnim – bez smetanja onima koji igraju u vlaku ili autobusu.

## 2. Odluke Kresimira 23. 11. 2026 (prijedlozi Claudea prihvaćeni, izvor zvukova: varijanta A)
1. **Uključen od početka, tih i kratak**; gumb 🔊/🔇 u zaglavlju, izbor se pamti. Preglednik ionako ne pušta zvuk prije
   prvog dodira stranice.
2. **Gdje:** točan odgovor = zvuk vozila (zu Fuß … Rakete); nema pogotka = tih ton („Signalstörung“); cilj = kolodvorski
   gong; radar = škljocaj kamere; novi Erfolg = kratka fanfara; duel = otkucaji zadnjih 5 s, točno / netočno, pobjeda /
   poraz. Bez zvuka na običnim gumbima i izbornicima.
3. **Izvor: A – Claude generira sve zvukove programom** (bez troškova i licenci). Svaki zvuk je datoteka s fiksnim imenom
   u `web/public/klang/` – bolji zvuk pod istim imenom zamjenjuje stari bez promjene koda.
4. Bez pozadinske glazbe. 5. Bez vibracije (za sada). 6. Samo uključeno / isključeno, bez klizača.
7. Bez zvuka: Reisen, Bahnhöfe, admin, tekst za dijeljenje.

## 3. Izvedeno (Claude, 23. 11. 2026)
- **Zvukovi:** 17 mp3 datoteka (mono, 0,1–1,8 s, ukupno ~200 kB) u `web/public/klang/` + `LIESMICH.md` (popis i kada
  se koji pušta). Generator: `B_App/tools/klang_erzeugen.py` (numpy, scipy, ffmpeg) – sinteza tonova i šuma, vlastiti
  gong (nije kopija poznatih najava).
- **`web/lib/klang.ts`:** Web Audio (otključava se prvim dodirom / tipkom – zato zvuk radi i nakon odgovora servera, i na
  iPhoneu), glasnoća 0,6, pamćenje izbora (`wieweit:klang`), predučitavanje, `klang(ime)`, `fahrzeugKlang(vozilo)`.
- **`components/KlangSchalter.tsx`:** 🔊/🔇 u zaglavlju igre (`spiel/Teile.tsx`), u zaglavlju ostalih prikaza
  (`Teile.tsx`) i u Mehr → Darstellung („Ton an / aus“, `Ansichten.tsx`); kod uključivanja kratka potvrda.
- **Igra (`spiel/Partie.tsx`):** zvuk vozila ili „Signalstörung“ odmah nakon odgovora (i kad istekne vrijeme); na kraju
  vožnje gong ako je cilj dosegnut, škljocaj ako je radar; predučitavanje na početku vožnje. Ponovno otvaranje spremljene
  vožnje ne pušta zvukove.
- **Erfolg (`Erfolge.tsx`, `FahrtPunkte`):** fanfara za novi Erfolg, jednom po ligi i danu, 1,8 s nakon gonga.
- **Duel (`Duell.tsx`):** otkucaj svake sekunde u zadnjih 5 s, točno / netočno nakon odgovora, pobjeda / poraz jednom po
  duelu (i kad izazivač tek kasnije otvori gotov duel); remis bez zvuka.
- `tsc --noEmit` prolazi. Kopije prije promjena: `B_App/web/_tmp/sprint24-vorher-2026-11-23/`.
- Napomena za Sprint 21: zaglavlje na mobitelu sada ima još jedan gumb – provjeriti mjesto.

## 4. Testna lista (Kresimir)
Nema migracije ni deploya. `npm run mobil` (server ponovno pokrenuti); zvuk na računalu/mobitelu uključen.

1. U zaglavlju je **🔊** pokraj 🌙. Klik → **🔇**; klik opet → 🔊 i kratki „pling“ (potvrda).
2. Vožnja: odgovori točno → zvuk vozila (bicikl = zvonce, bus = sirena, auto = truba, Zug = zviždaljka, Schnellzug = šum,
   Flugzeug = mlaznjak, Rakete = uzlazni „vuuum“). Krivo / bez odgovora / isteklo vrijeme → tih dvoton.
3. Kraj vožnje: dosegnut cilj → gong u tri tona; radar (Geblitzt) → škljocaj; ni jedno ni drugo → tišina.
4. Novi Erfolg u Tagesbilanzu → fanfara (nakon gonga). Ponovno otvaranje Tagesbilanza istog dana → bez fanfare.
5. Osvježi stranicu usred vožnje ili na Tagesbilanzu → nema zvukova „unatrag“.
6. **🔇 isključeno** → cijela vožnja i duel bez ijednog zvuka; nakon osvježavanja i dalje 🔇 (izbor zapamćen).
7. Mehr → Darstellung: „Ton an / aus“ s istim gumbom (isto stanje kao u zaglavlju).
8. Duel: zadnjih 5 s otkucaji (5, 4, 3, 2, 1); nakon odgovora točno / netočno; isteklo vrijeme → netočno.
9. Gotov duel: pobjeda → fanfara, poraz → silazna melodija – jednom; ponovno otvaranje istog duela → tišina. Remis bez zvuka.
10. Reisen i Bahnhof stranice, admin: bez zvuka i bez gumba 🔊.
11. Mobitel (iPhone i Android): nakon prvog dodira zvukovi rade; utišan mobitel / tihi način prema postavkama uređaja.
12. Zamjena zvuka: spremi bilo koji kratki mp3 kao `web/public/klang/fahrrad.mp3` → nakon osvježavanja čuje se novi zvuk
    (staru datoteku prije toga premjesti u `_tmp`).
