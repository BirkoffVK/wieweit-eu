# Uputa: pitanja za Interrail (IR) igre – vrijedi za svaku sljedeću regiju

Dogovor Kresimira 13. 12. 2026 (IR-DACH i IR-EXYU). Za prijevod vrijedi i `wie-weit-metoda-prijevod-sadrzaja.md` (Haiku Batch uz procjenu i „da“).
Uzorak alata: `B_App/_tmp/ir_dach_pitanja/` (nova regija od nule) i `B_App/_tmp/ir_exyu_pitanja/` (regija iz pitanja prethodne IR regije).

## Pravila sadržaja (Kresimir)
1. **Potpuno nova pitanja** – nijedno iz osnovnih paketa (osnovna pitanja su 1:1 ista na svim jezicima). **Iste grupe i podgrupe** kao osnova (24 grupe, 144 podgrupe);
   grupe ne moraju biti ravnomjerno zastupljene.
2. **Otvorene liste bez granice**: broj odgovora se **nikad** ne zadaje ni ne predviđa (ni najmanji ni najveći, ni za otvorene ni za zatvorene liste) –
   „koliko odgovora bude, bude“, može i 3.000. U uputama za model piše „sve odgovore koje ljudi znaju; piši dok ti pada na pamet još jedan“.
3. **Tema je cijela regija**: pitanje vrijedi za sve zemlje regije zajedno, nikad za jednu; odgovori se uglavnom znaju u cijeloj regiji; pitanje dovoljno
   zajedničko da svatko zna barem nešto. Bez malih zatvorenih skupova (otvorene kategorije s mnogo odgovora).
4. **Pitanje ne smije biti vezano uz jedan jezik** kad regija ima više jezika (riječi, slova, izreke, pravopis) – mora biti isto na svim jezicima regije.
5. **Količina**: ≈ 180 pitanja po regiji (6 pitanja dnevno ≈ 30 dana).
6. Model: **Haiku Batch** sastavlja; **provjeru, odabir i dopunu radi Claude** u chatu (pretplata) – bez pitanja Kresimiru.

## Šifre (Kresimir 13. 12. 2026: „spremi kao uputu za sljedeće regio igre“)
Pravilo projekta: **isto pitanje = ista šifra, različito pitanje = različita šifra**. Šifra je `GG.PP.NN` (grupa, podgrupa, broj); `kat_id` slaže baza
(`kat_<izvor>_e<izdanje>_GG_PP_NN`).
- Osnova zauzima brojeve **≤ 29** po podgrupi → **IR pitanja dobivaju brojeve od 70 naviše**.
- **Nova IR pitanja** (prva regija u kojoj se pitanje pojavljuje): `GG.PP.70`, `.71` … (IR-DACH: 70–71).
- **Isto pitanje preuzeto iz ranije IR regije** (samo prijevod + nova lista odgovora): **ista šifra kao u toj regiji** (IR-EXYU: 106 pitanja = šifre DACH-a).
- **Predložak** (pitanje prilagođeno regiji, npr. „Dunav“ → „Sava ili Dunav“) i **nova pitanja regije**: novi brojevi u bloku regije –
  IR-EXYU 85+. Sljedeća regija uzima sljedeći slobodan blok (npr. 100+, pa 115+ …) ili, kad blok ne stane u dvije znamenke, prvi slobodan broj iznad
  svih postojećih brojeva te podgrupe u svim izvorima. Prije upisa provjera: nijedna nova šifra ne postoji ni u jednom drugom izvoru s drugim pitanjem.
- Alat: `ir_dach_pitanja/bauen.py de` (70+), `ir_exyu_pitanja/bauen.py` `sifre()` (preuzeto = šifra izvora, ostalo blok regije).

## Postupak
1. **Izvor u bazi**: `zielgruppen` id `<osnovni jezik>-<REGIJA>` (npr. `de-DACH`, `hr-EXYU`), `gebiet` = šifra IR regije, `dodatni_jezici` = ostali jezici regije
   – **svaki jezik mora postojati u tablici `jezici`** (inače `izvor:dodatni_jezik`; IR-EXYU: sl, mk, sq čekaju). Izdanje `02`.
2. **Ako postoji ranija IR regija**: razvrstati njezina pitanja – A opće (prijevod + nova lista za regiju), B predložak (tekst za regiju piše Claude),
   VAN (vezano uz staru regiju ili uz jezik) → za te podgrupe nova pitanja (C). IR-EXYU: 106 A, 54 B, 18 VAN.
   Ako ne postoji: pilot (jedna grupa), pa sve podgrupe (1–2 pitanja po podgrupi), pa Claudeov odabir ≈ 180.
3. **Haiku Batch** (`effort: high` za sastavljanje, `low` za prijevod), jedan zahtjev po podgrupi ili paketu od 4–6 pitanja. Procjena prije slanja.
4. **Claudeov pregled**: izbaciti pitanja za jednu zemlju ili dio regije, male zatvorene skupove, ponavljanja; ispraviti činjenice u listama;
   točno **2 rakete** po pitanju; **dopuniti kratke regionalne liste** (Haiku slabo poznaje kulturu manjih regija – serije, slatkiši, običaji, praznici).
5. **Prijevod** na jezike regije (Haiku Batch po metodi); provjera da svako pitanje i odgovor ima prijevod (paket zna izostati – ponovo poslati samo njega);
   ujednačiti početni glagol pitanja kao u postojećim izvorima tog jezika (fr „Cite“, it „Cita“, mk „Наведи“, sq „Përmend“).
6. **Upis**: `razina = ir:<REGIJA>`, `typ = offen`, `komplett = false`, `freigabe = false`, `qa = '00'`, procjena `pv_monat` iz poznatosti 1–5
   (5 → 100.000 … 1 → 400, `pv_quelle = schaetzung`), `leichtigkeit` iz 5 najpoznatijih. SQL u `migrations/` → izvesti → provjera brojki → `Done/`.
7. **Admin (Kresimir)**: odobrenje (Editor) → izdanje gotovo → Spiel starten na IR karti (igra ne aktivirati prije 87-09).

## Pouke (DACH, Ex-Yu)
- Haiku bez strogih uputa piše pitanja za jednu zemlju (Elbe, Aare) i male zatvorene skupove, a liste prekida rano → pravila 1–3 izričito u uputama.
- Haiku koji vidi postojeća pitanja na drugom jeziku (njemački) piše o toj zemlji – postojeća pitanja dati na jeziku regije ili izričito zabraniti temu.
- Trošak po regiji ≈ 0,40 $ (sastavljanje ≈ 0,15–0,25 $, prijevod ≈ 0,13–0,25 $).

## Alat za sve regije (14. 12. 2026)
`B_App/_tmp/ir_regije/regija.py <REG> posalji | pregled | final | prevedi | dopuni | spoji | sql` (postavke regija u `REG`; pregled: `<REG>/odabir.py`
po `upute_pregled.md`, Sonnet agent po regiji). Blokovi šifri: BRIT 100+, FR 115+, APEN 130+, IBER 145+, V4 160+, NORD 175+, JIE 190+, BENELUX 205+,
ISTOK 220+; sljedeća regija 235+. Stvarni trošak prijevoda ≈ 2,5–3 × procjene (dugi popisi odgovora).

## Dopuna odgovora prije objave
Dugi rep, linearna poznatost i prijevod odgovora postojećih IR pitanja: `wie-weit-ir-dopuna-uputa.md` (pilot it-APEN, 15. 12. 2026).
