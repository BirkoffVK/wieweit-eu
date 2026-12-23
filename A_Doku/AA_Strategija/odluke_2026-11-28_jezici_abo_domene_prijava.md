# WieWeit? – Quiz · Odluke Kresimira 28. 11. 2026: naziv, domene, više jezika, Abo, prijava, platforme

> Razgovor 28. 11. 2026 (Kresimir + Claude u projektu). Strateške odluke – vrijede za sve sprintove koji slijede.
> Uz ovo: Sprint 47 (Weiche + zajednički početak oba duela) – `A_Doku/AC_Sprint/Done/Sprint-85/47_Sprint_Weiche_Duell.md`.
> **Način rada (odluka 28. 11.):** Claude u projektu piše sprint dokumente i vodi stanje; kod izvodi Claude Code u VS Codeu (Opus 5.5, high).

---

## 1. Naziv

- **„WieWeit? – Quiz“** – spojeno, **svugdje isto**: logo, naslov stranice, Google i Apple ekran za prijavu, PWA.
  (Google verifikacija traži isti naziv na ekranu za prijavu i na početnoj stranici.)
- „Quiz“ se razumije u većini europskih jezika – jedan naziv za sve jezike.

## 2. Domene

- **wieweit.com ostaje glavna domena. Nove domene se ne kupuju.** Postojeće wieweit.at, .ch i .eu i dalje samo preusmjeravaju.
- **Jezici idu na putanje:** `wieweit.com/de/`, `/hr/`, `/en/` … (nastavak odluke od 19. 11. o prefiksu `/de/`).
  Razlog: jedna aplikacija, jedna instalacija (PWA), jedna prijava, jedna Google identifikacija; poddomene bi razdvojile prijavu i instaliranu aplikaciju.
- **Lokalizirane poddomene kao ulazna vrata (preusmjeravanje):** naziv igre na jeziku → putanja jezika.
  Worker hvata sve `*.wieweit.com` i preusmjerava po popisu (novi jezik = jedan redak, bez novih pravila u Cloudflareu).

  | Poddomena | Vodi na |
  |---|---|
  | wieweit.com, **wieweit.wieweit.com** | /de/ |
  | **kakodaleko.wieweit.com** | /hr/ |
  | howfar.wieweit.com | /en/ |
  | (ostali jezici po istom načelu, bez dijakritika – npr. jusquou, quantolontano) | /fr/, /it/ … |

- Poddomene ne donose ništa za Google pretragu (samo preusmjeravanje) – pretraga gleda putanje.

## 3. Više jezika

- **Jedna aplikacija**, jezični paket (tekstovi, pitanja, karta) učitava se za odabrani jezik (temelj: Sprint 37).
- **Svaki igrač: do 3 jezika, besplatno.** Svaki jezik je **svoja igra**: karta domicilne države, svoja pitanja, svoja ljestvica
  (odluka 25. 11.: jedan jezik = jedna karta = jedna igra; de-DE, de-AT, de-CH ostaju odvojeni; Freundesliga po jeziku).
- Jezik sučelja ≠ jezik igre (prijevod sučelja je jeftin; nova igra traži ~1400 pitanja, duel-pitanja, mrežu kolodvora i posjećenost).
- Prebacivanje: zastavice u zaglavlju (do 3) – mijenja se putanja, aplikacija ostaje ista.
- **Bahnpunkte i Stufe: zbroj preko svih jezika.** Ljestvice ostaju po igri.
- **Nema pravila „promjena jezika jednom mjesečno“.**

## 4. Abo

- **Pojedinačni Abo ostaje: 3,99 € / mjesec ili 29,99 € / godina – vrijedi za sve jezike igrača.**
  Rečenica za stranicu s cijenama: *„WieWeit? ist kostenlos – in bis zu drei Sprachen. Das Abo gilt für alle deine Sprachen.“*
- **Obiteljski Abo: do 4 računa za cijenu dva – 7,99 € / mjesec ili 59,99 € / godina.**
  - **23. 12. 2026 (Kresimir): pravilo umjesto iznosa – Family = 2 × Solo, u svakoj zemlji i valuti (cijene se mogu razlikovati po zemljama),
    4 igrača.** Cijena se ne navodi u oglasima.
  - Svaki član ima **sve pogodnosti pojedinačnog Aboa**; članovi mogu biti i **prijatelji** (širimo bazu igrača).
  - **Svatko ima svoje Fahrscheine** – obiteljski Abo je samo popust za 4 igrača, ništa se ne dijeli.
  - **Pozivnice:** jedan član plaća i poziva ostale (kao organizator Freundeslige).
  - Igrač je u **najviše jednom** obiteljskom Abou u isto vrijeme.
  - **Platitelj otkaže** → **obavijest u igri** svim članovima; bilo koji član može **preuzeti plaćanje** i sve ide dalje normalno
    (obitelj postoji neovisno o platitelju; otkaz u Paddleu vrijedi do kraja plaćenog razdoblja, pa nema prekida).
    Ako nitko ne preuzme → svi na besplatni račun; podaci i Fahrscheini ostaju.
- **Razlog za jednostavnost:** model s cijenom po jeziku odbačen – malo dodatne zarade ne vrijedi loših recenzija.

## 5. Prijava

- **E-pošta s kodom + Google + Apple.**
- **Jedan Google projekt, jedan naziv („WieWeit? – Quiz“) za sve jezike.**
- **Google verifikacija brenda – Sprint 50:** uvjet je prava početna stranica na wieweit.com koja opisuje igru + Datenschutz (poveznica na
  početnoj stranici, isti na Google ekranu); verificirana domena (Search Console, TXT u Cloudflareu). Do tada zatvoreni test sa „…supabase.co“.
- **Supabase Pro – aktivan od 28. 11. 2026 (19:30) na dev projektu** (odluka Kresimira 19:25 – pomaknuto naprijed; novi projekt umjesto dev i dalje Sprint 51): 25 $/mj (uključuje 10 $ za jednu Micro instancu) – 8 GB baze, 250 GB prometa,
  dnevne sigurnosne kopije; besplatni plan premalen (500 MB) i bez kopija.
- **Vlastita domena za prijavu `auth.wieweit.com`** (dodatak 10 $/mj, ukupno ≈ 35 $/mj) – **aktivna od 28. 11. 2026 (19:56)**, test 19:57: Google pokazuje „Sign in to wieweit.com“:
  naša domena na ekranu prijave, lakša verifikacija, pri prelasku dev → novi projekt Google/Apple i dalje gledaju istu adresu.
- **Apple Developer: Kresimir upisuje čim riješi prijavu i uplatu**; upis kao **pojedinac** (Einzelunternehmen – Apple: obrt / jednočlana firma
  = pojedinac; D-U-N-S nije potreban; u App Storeu bi kao prodavač stajalo osobno ime – za web prijavu nevažno).
  Izvedba odmah nakon upisa – **Sprint 43 (Apple) na test.wieweit.com**, povratna adresa odmah `https://auth.wieweit.com/auth/v1/callback`. **Plaćeno 28. 11. 2026** (račun `nova.rjesenja@gmail.com`).
  - Appleov tajni ključ obnavlja se **svakih 6 mjeseci** – podsjetnik prije isteka.
  - **„Hide My Email“** → povezivanje računa (kao kod Googlea, „Allow manual linking“), da ne nastanu dvostruki računi.

## 6. Platforme i obavijesti

- **Bez iOS i Android aplikacija – samo PWA.** (Trgovine: provizija na pretplate, pregled svake verzije, dodatni kod; mi: izmjena odmah,
  automatsko osvježavanje – Sprint 40.)
- **Bez ikakvih obavijesti na uređajima** (bez push obavijesti; e-pošta i dalje samo za kod za prijavu – odluka 22. 11.).
  Načelo: **igra kad hoćeš i svojim tempom** – igrač kad uđe vidi što ima. Izazov prijatelju igrači sami šalju poveznicom (`?duell=KOD`).
- **Duel bez obavijesti – riješeno:** duel je uvijek asinkron (Sprint 47, W11); otvoren je samo potez protivnika; neprihvaćen / istekao duel
  **nestane i izazivaču se vrati Fahrschein** (odluka 24. 11.). Rok (24 h) je postavka – mijenja se u adminu ako test pokaže da previše izazova istekne.

## 7. Kamo ide (nova numeracija 28. 11.: 43 Apple · 44 višejezičnost · 45 admin · 46 editor · 47 Weiche · 48 test s ljudima · 49 završna UX · 50 SEO/privatnost · 51 lansiranje)

| Što | Gdje |
|---|---|
| Weiche, zajednički početak oba duela, 9 područja, uvijek asinkrono | Sprint 47 |
| Apple prijava + povezivanje računa | Sprint 43 – odmah nakon Appleova upisa |
| Google verifikacija, početna stranica s nazivom, Datenschutz | Sprint 50 (`auth.wieweit.com` ✅ 28. 11.) |
| Supabase Pro ✅ 28. 11. (dev projekt); novi projekt + premještanje domene | Sprint 51 |
| Više jezika: putanje, zastavice, jezični paketi, Worker preusmjeravanje poddomena | Sprint 44 |
| Admin aplikacija (4 grupe, uputa) | Sprint 45 (45-01 … 45-03) |
| Editor aplikacija (sve vrste pitanja, jezici, git za sadržaj) | Sprint 46 |
| Obiteljski Abo | faza pretplate (zajedno s Paddleom) |
