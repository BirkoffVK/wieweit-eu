# Statistika za partnere i sponzori

Preseljeno doslovno iz `B_App/CLAUDE.md` 22. 12. 2026. Noviji datum vrijedi ispred starijeg.

## Statistika i Mediadaten (Sprint 22, odluke Kresimira 23. 11. 2026)
- Za sada **samo admin** (`admin/statistik.js`, kartica „Statistik“); javna stranica tek kad se imamo čime hvaliti.
- **Aktivni igrač** = taj dan vožnja **ili** duel-pitanje; svaki se broji jednom. Samo zbrojevi po danu – nikad pojedinačni
  igrači, bez IP-adresa i kolačića. Regije: Regio lige kao približna slika; mjesto stanovanja se ne pita.
- Baza: snimak `statistik_tag` (noću `statistik_nacht`, 23:35 UTC), `admin_statistik(von, bis, gruppe, spiel)` (danas
  uživo), izvoz CSV i ispis u PDF. Nova mjera = `statistik_tag_werte` + stupac u `statistik.js`.
- Posjete: **Cloudflare Web Analytics** – `NEXT_PUBLIC_CF_ANALYTICS_TOKEN` (igra), `CF_ANALYTICS_TOKEN` (Worker);
  prazno = bez skripte (lokalno); postavlja se kod objave. Detalji: `A_Doku/AC_Sprint/Done/22_Sprint_Statistik_Mediadaten.md`.

## Sponzori na vozilima (Sprint 23, odluke Kresimira 23. 11. 2026)
- Mjesto = vozilo u ligi (8 po ligi); prikaz nakon odgovora, u Tagesbilanzu, legendi i Fahrtenbuchu – logo + ime +
  „Anzeige“, vozilo ostaje neutralno; nikad u tekstu za dijeljenje ni u duelu; razine Bahnpunkte bez sponzora.
- Unos: `content/sponsoren.yaml` + logo u `web/public/sponsoren/` → `npm run supabase:sponsoren` (web/) + deploy.
- **Povijest ostaje:** zakup se nikad ne briše (`storniert` / `archiv_ausblenden`); kod započetog zakupa ne mijenjaju se
  spiel, fahrzeug, von ni logo (baza odbija). Igra bira zakup po datumu vožnje (`lib/sponsoren.ts`, `components/Sponsor.tsx`).
- Prikazi iz vožnji (`statistik_fahrzeug_tag`), klikovi `sponsor_klick` – samo zbrojevi; izvještaj u adminu (Statistik →
  Sponsoren). Detalji: `A_Doku/AC_Sprint/Done/23_Sprint_Sponzori_Vozila.md`.
- **37-09 Partner (odluke 26. 11.):** prodaja **po tjednima (pon–ned) iz admina „Partner“** (`admin/partner.js`, `admin_partner*`);
  logo u **Supabase Storage** (bucket `partner`, upis samo admin, bez prepisivanja; `sponsor_buchungen.logo_url`); prodano vozilo u
  igri = **logo umjesto ikone** (`FahrzeugBild` + `spiel`/`datum`); 8 vozila na početnoj (od 37-11: `Legende gross`, odjeljak `.start-fahrzeuge`, 2 × 4 s nazivom i km).
  Dogovor po zakupu: tjedna cijena, TKP, jamstvo (kombinacija). Brojke: prikaz u vožnji (po odgovoru), prikaz naslovnice
  (`startseite_gesehen`, jednom po igraču/danu/ligi, mobil/desktop, sat → `partner_start`, `statistik_start_tag`), doseg, klikovi;
  bez admina i testnih vožnji; dan −2 i stariji `fest` (ne prepisuje se); zakup kraj + 2 dana → `abschluss` (zaključan izvještaj).
  PDF/CSV: izvještaj za partnera, osnova za račun (račun se izdaje izvan admina), svi zakupi, Mediadaten.
  `content/sponsoren.yaml` samo još za testni zakup.
