# Uputa: nacionalna pitanja (ed_03) – vrijedi za svaku zemlju

Dogovor Kresimira 14. 12. 2026 (Sprint 87-11). Tri razine imaju tri seta pitanja: kontinent / zajednička (152, 1:1), Interrail (po regiji,
`wie-weit-ir-pitanja-uputa.md`), **nacionalno – ovaj set, posebno za svaku zemlju**. Pilot: **HR**. Alat: `B_App/_tmp/nac_pitanja/<zemlja>/`.

## Pravila sadržaja (Kresimir)
1. **Potpuno nova pitanja** – ni iz zajedničkih 152 ni iz IR seta. **Iste grupe i podgrupe** kao osnova (24 grupe, 144 podgrupe); naziv podgrupe vezan
   uz DACH (Bundesliga, Austrija …) → hrvatska (domaća) inačica teme.
2. **Tema samo ta zemlja** – usko je poželjno (rijeke, jela, marke, serije, glazbenici, klubovi, običaji, izreke). Kod zemlje s jednim jezikom pitanje
   smije biti vezano uz jezik (riječi, izreke, dijalekti); kod zemlje s više jezika (CH, CA) isto na svim jezicima zemlje.
3. **Otvorene liste bez granice** – broj odgovora se nikad ne zadaje ni ne predviđa („piši dok ti pada na pamet još jedan“). Bez malih zatvorenih skupova.
4. **Količina** ≈ 180 pitanja po zemlji (6 pitanja dnevno ≈ 30 dana).
5. Postojeća `nac:` pitanja zemlje koja su stvarno o toj zemlji ulaze u set (HR: 6 od 12 – ostalih 6 su ostaci DACH-a: Austrija, Švicarska, Watt …).

## Izdanje i šifre
- **Izdanje `03`** u izvoru zemlje (npr. `hr-HR` ed_03) – novo izdanje jer su pravila pitanja drugačija; `razina = nac:<ISO>`.
- Šifra **`GG.PP.<ISO><NN>`** (npr. `01.04.HR01`) – različita pitanja različitih zemalja nikad nemaju istu šifru. `kat_id` = `kat_<izvor>_e03_GG_PP_<ISO><NN>`.
- Šifra je jedinstvena **po izvoru** (`katalog_fragen_code_uidx`), pa se postojeća `nac:` pitanja iz ed_02 **ne kopiraju** u ed_03 – ostaju u ed_02,
  a nacionalna igra uzima izvore **<izvor> 02 + 03** (87-13 iz ed_02 pušta samo `nac:`).
- **Test pri pisanju i pregledu:** bi li Nijemac, Francuz ili Amerikanac dao iste odgovore? Ako bi – pitanje pripada zajedničkoj razini, ne nacionalnoj
  (pilot HR: u prvom krugu bez testa 45 % pitanja otpalo). Najbolje: Claude napiše teme, Haiku ispiše liste.

## Postupak
1. `izvor/`: nazivi grupa i podgrupa na jeziku zemlje + sva postojeća pitanja izvora i IR regije (da se ne ponavljaju) → `grupa_GG.txt`.
2. **Agenti u okviru pretplate** (Kresimir 14. 12.: „pusti agente u okviru mjesečnog budžeta tokena“) – Haiku, upute `upute.md`; najprije pilot
   (jedna grupa), pa ostale grupe. Plaćeni Batch samo uz dogovor.
3. **Claudeov pregled**: izbaciti pitanja izvan zemlje, ponavljanja i slabe teme; ispraviti činjenice; točno 2 rakete; odabir ≈ 180.
   **Kratke liste ostaju kratke** ako su pitanje i tema dobri (Kresimir 14. 12.: „liste ćemo produžavati drugačije“) – ni agent ni Claude ih ne produžuju.
   Bitno je imati pitanja. **Modeli (Kresimir 14. 12.): pitanja generira Haiku; kad je set pitanja kompletan, produljenje odgovora radi Sonnet**
   (agenti u okviru pretplate). **Nacionalne liste nakon toga dopunjuju igrači** (novi odgovori u moderaciji) – bez prolaza u Gemini i ChatGPT;
   taj prolaz je za IR i kontinentalne liste prije objave (tamo je lista nakon objave zaključana).
4. **Upis**: `typ = offen`, `freigabe = false`, `qa = '00'`, pv procjena iz poznatosti 1–5 (5 → 100.000 … 1 → 400), `leichtigkeit` iz 5 najpoznatijih.
5. **Admin (Kresimir)**: odobrenje (Editor) → izdanje gotovo → igra zemlje: izvor ed_03, isključiti „I zajednička pitanja (privremeno)“ (87-13) →
   Pokretanje › 7 (stari miješani paketi van) → novi paketi samo `nac:`.

## Novi odgovori igrača (Kresimir 14. 12. 2026)
Samo **nacionalna** pitanja dobivaju nove trajne odgovore igrača (moderacija „dauerhaft“, KI „neu“). IR i kontinentalna (zajednička) pitanja ne –
velike jezične skupine nadjačale bi male; ondje samo „samo danas“ ili alias. Baza to provodi (`review_entscheiden`).

## Ostale zemlje iz HR predloška (Kresimir 14. 12. 2026)
HR set je **predložak**: pitanje se prilagodi zemlji, lista odgovora piše se nova. Claude razvrsta pitanja (A prilagodi / B preoblikuj / VAN samo HR) i dopiše
teme zemlje; Haiku piše pitanja i liste na jeziku zemlje, Sonnet produljuje, Claude čisti (izvješća agenata o slabim unosima, duplikati, primjeri iz pitanja).
Alat `B_App/_tmp/nac_pitanja/predlozak/` (`zemlje.mjs`, `bauen.mjs`). Gotovo: HR, RS, BA. Pouka: nove teme ne smiju ponoviti A pitanja; Sonnet izlaz bez pregleda ne upisivati.
