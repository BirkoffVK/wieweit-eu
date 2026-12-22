# tools/izdanje – novo izdanje pitanja (Sprint 97-02)

Jedan alat za tijek „Tijek jednog izdanja“ iz `A_Doku/AC_Sprint/Sprint-97/97_Sprint_ed_04xx_Novo_izdanje.md` (ed_04 i svako sljedeće).
Nastao iz `_tmp/ir_regije/regija.py`, `_tmp/ir_dach_pitanja/ir.py`, `_tmp/dopuna_ir/{poznatost,prijevod_ir,spoji_ir}.py`,
`_tmp/nac_pitanja/predlozak/bauen.mjs` – isti formati, iste pouke (vidi „Zamke“ u dokumentu sprinta).

- Baza se **samo čita** (`npx supabase db query --remote --read-only`, iz `web/`). Upis = SQL datoteke u `supabase/migrations/`
  (≤ 1 MB, izvodi Claude, zatim `Done/`).
- **Batch (Haiku 5.5) šalje se samo uz `--da`.** Bez `--da` alat ispiše procjenu i spremi zahtjeve u `batch/zahtjevi_*.jsonl`.
  Pravilo projekta: nijedan Batch bez procjene i Kresimirova „da“.
- Ključ: `%USERPROFILE%\.anthropic_wieweit_key`. Python 3 + stdlib; `pip install anthropic` samo za slanje / preuzimanje.
- Pokretanje iz `B_App/`: `py -X utf8 tools/izdanje/izdanje.py …`

## Pozivi

```
izdanje.py <ed> <razina> <igra> <korak> [--izvor X] [--da] [opcije]
    ed      04, 05 …
    razina  ko | ir | nac
    igra    KO  |  DACH, EXYU, BRIT, FR, APEN, IBER, BENELUX, V4, NORD, JIE, ISTOK, TR  |  HR, DE, AT … (ISO zemlje)
    --izvor kad zemlja ima više izvora (BE, IE, MT) ili za KO drugi izvor od en-GB

izdanje.py registar [sve | <razina> <igra>]        registar tema iz baze → content/izdanja/registar/<igra>.tsv
izdanje.py oznake [--da]                           97-03: oznake tema (Haiku Batch) za retke registra bez oznake
izdanje.py oznake-stanje | oznake-preuzmi | oznake-spoji
```

Ključ igre (ime registra i radne mape): `ko`, `ir-DACH`, `nac-HR`. Radna mapa: `content/izdanja/ed_NN/<razina>/<igra>/`
(`izvor/ kandidati/ pregled/ dugi_rep/ final/ batch/ izlaz*/ README.md` – README se sam dopunjuje stanjem, brojkama i troškom).

## Koraci (broj = redak u tablici „Tijek jednog izdanja“)

| # | Korak alata | Što radi | Tko |
|---|---|---|---|
| 1 | `izvoz` | sva aktivna pitanja igre (izvor + razina, sva izdanja) s 30 najpoznatijih odgovora → `izvor/pitanja.json`, grupe izdanja, `izvor/matrica.json`, registar igre | skripta |
| 2 | `teme` | 26 tema po području iz `content/izdanja/banka/banka_<razina>.tsv` (krug po podgrupama, težina 16 L / 6 M / 4 S koliko ima, `{REGION}` / `{COUNTRY}` zamijenjeni) → `izvor/teme.json`; zapis `banka/iskoristeno.tsv` (teme drugih izdanja se preskaču). Bez koraka 2 pisanje bira teme samo | skripta |
| 3 | `pisanje [--podgrupe 01.02,…] [--da]` | Haiku Batch, jedan zahtjev po podgrupi, 26 kandidata po području (s korakom 2: točno jedno pitanje po temi); u upitu postojeća pitanja i oznake tema te igre (mreža 1) | Haiku Batch |
| 3 | `stanje`, `preuzmi`, `kandidati` | stanje / preuzimanje batcha (stvarni trošak u README) → `kandidati/kandidati.json` | skripta |
| 4 | `provjera` | dupli odgovori, točno 2 rakete, pismo / jezik, isti tekst, **preklapanje odgovora** (top 30, ≥ 0,5 isto → van, 0,3–0,5 sumnjivo) prema igri i među kandidatima → `provjereno.json`, `pregled/sumnjivo.tsv` | skripta |
| 5 | `pregled-paketi` → agenti → `pregled-spoji` | paketi po 20 pitanja za Sonnet agente (`upute/pregled.md`); agent piše `pregled/izlaz_NN.json` → `pregledano.json` | Sonnet (agenti) |
| 6 | `dugi-rep-paketi` → agenti → `dugi-rep-spoji` | agent piše `dugi_rep/izlaz/<id>.txt` (`naziv|alias|stupanj`); aliasi postojećima se ne dodaju → `dopunjeno.json` | Sonnet (agenti) |
| 7 | `poznatost [--da]`, `preuzmi`, `poznatost-spoji` | KO / IR: 3 prolaza, `thinking: disabled`, medijan, `pv = 400 + 1000 × %` → `poznatost.json`; nac preskače (pv iz stupnja 1–5) | Haiku Batch |
| 8 | `odabir` | **matrica**: lakoća iz 5 najpoznatijih, po području 21 pitanje razvučeno po podgrupama (najviše 3 kratke liste po području, 20 ukupno), rang lakoće → 13 L / 5 M / 3 S (`meta.schwierigkeit`), nove šifre; ostatak → `final/rezerva.json`; manjak po području (O4) i simulacija dana u README | skripta |
| 8 | `odabir --duge-prvo` | (nac, 22. 12.) duge liste prve, kratke samo gdje fali, sam bira broj po području za najviše dana | skripta |
| 8 | `simulacija` | Python preslika `pakete_erzeugen_jezik` (medijan 15 izvlačenja) – provjerena na ed_03: hr-HR 12, mk-MK 6, de-DE 10 dana (= 97-00) | skripta |
| 9 | `prijevod [--jez a,b] [--izvori zg,…] [--da]`, `preuzmi`, `prijevod-spoji` | Haiku Batch, `effort: low` (razmišljanje uključeno), 6 pitanja po zahtjevu, početni glagol iz postojećih pitanja; spoji: fali, „prijevod = izvor“, pismo → `final/<jez>.json` (pv isti kao izvor) | Haiku Batch + skripta |
| 10 | (u `prijevod-spoji`) + Claude | pregled susjednih jezika (nb/da, cs/sk, sr/bs/hr …) | Claude |
| 11 | `sql [--izvori zg,…]` | `supabase/migrations/<vrijeme>_edNN_<igra>_NNN_<izvor>_<tablica>.sql` (NNN – abecedni redoslijed = redoslijed izvođenja) (≤ 0,9 MB), razina eksplicitno, `freigabe = false`, `qa = '00'`, `meta.schwierigkeit`; zadnja datoteka `katalog_stufen_aktualisieren(izvor, ed)` | Claude izvodi |
| 11 | `provjera-baze` | isti broj pitanja / odgovora po jeziku, broj različitih pv, raspodjela težine | skripta |
| 12 | `registar <razina> <igra>` | registar nakon upisa; razlikovne riječi: `_tmp/razlikovna/generiraj.ts` ili čarobnjak | Claude |
| 13 | – | odobrenje, status izdanja `aktiv` (`admin_izdanje_status`), paketi, raspored | **Kresimir, admin** |

KO: piše se na en-GB (`izdanje.py 04 ko KO …`), prijevod u izvore `--izvori de-DE,fr-FR,…` (svaki svojim jezikom), SQL isto s `--izvori`.

## Šifre (provjerava baza pri odabiru)

| Razina | Pravilo |
|---|---|
| KO | `GG.PP.30` … `.69`, prvi broj slobodan u **svim** izvorima (KO je 1:1 u 48 izvora) |
| IR | iza najvećeg broja tog izvora u podgrupi; ako je zauzet u drugom izvoru → iza najvećeg u podgrupi |
| nac | `GG.PP.<ISO><NN>` iza najvećeg za tu podgrupu i zemlju |

## Izdanje i igre (97-01)

Novo izdanje ima status `u_pripremi` u `katalog_editionen`: čarobnjaci KO / IR / nac (`admin_liga_izvori`, `admin_kontinent_izvori`),
KO plan (`zajednicki_plan_erzeugen`) i `admin_razine_pregled` vide samo izdanja sa statusom `aktiv`, pa upis ed_04 ne mijenja ništa u igrama
ed_03. Uključenje: `admin_izdanje_status('04', 'aktiv')` (Kresimir, korak 13).
