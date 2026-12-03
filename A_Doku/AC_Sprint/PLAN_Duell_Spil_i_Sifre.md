# Plan – duel-pitanja: špil, težina, šifre i izdanja

Stanje: 30. 11. 2026 (razgovor Kresimir – Claude Code). **Samo plan – ništa nije izvedeno.** Odluke su Kresimirove; prijedlozi izvedbe su označeni kao prijedlog.
Povezano: `47_Sprint_Weiche_Duell.md` (da/ne pitanja – ista logika), `46_Sprint_Editor_aplikacija.md` (priprema pitanja), `PLAN_Skaliranje.md` (načelo: brojati usput).

## 1. Polazište

- Njemačka duel-pitanja se još slažu i čiste (Sonnet, 20 agenata; radna mapa `B_App/content/duell-generator`). Danas oko 9.000, cilj oko **80.000**:
  jedno točno i tri netočna rješenja + jedna rečenica objašnjenja. Gotovo pitanje se više ne mijenja.
- Nakon QA: prolaz koji odvaja pitanja specifična za Njemačku od općih. Opća se **prevode** na jezike koji se izdaju, posebna po zemlji se **generiraju odvojeno**.
- Iz gotovih duel-pitanja po jeziku / zemlji nastaju **da/ne tvrdnje** – ulaz za Weiche (Sprint 47).
- Podjela alata: **editor** priprema, procjenjuje i raspoređuje pitanja · **igra** ih samo izvlači i prikazuje · **admin** pokazuje stanje i održava.

## 2. Odluke Kresimira (30. 11. 2026)

1. **Jedan bazen po grupi.** Izdanje duela se ne dijeli na „opća“ i „posebna za zemlju“ – to je stvar pripreme. Gotova pitanja se pomiješaju u svoje grupe; aplikacija o podrijetlu ne zna ništa.
2. **Špil umjesto slučaja.** Svako pitanje ima brojač „izdano“. Dijele se pitanja s najmanjim brojačem (prvo sva s 0; kad su sva na 1, drugi krug …). Kad je pitanje podijeljeno u duel, brojač +1.
3. **Bez pamćenja po igraču.** Igrač vidi 10–15 pitanja po duelu; ponavljanje je prihvatljivo. Uz 100.000 duela dnevno špil se „potroši“ više puta na dan – u redu.
4. **Istodobni dueli smiju dobiti ista pitanja** – bez posebnog zaključavanja.
5. **Novo pitanje dodano kasnije** dobiva brojač jednak trenutnom najmanjem u svojoj grupi (inače bi se dijelila samo nova dok ne sustignu stara).
6. **Težina ostaje, zajamčeno u svakom duelu: 40 % lagana · 40 % srednja · 20 % teška** (duel 15 pitanja = 6 / 6 / 3; grupni izazov 10 = 4 / 4 / 2).
   Raznolikost zadržava igrače – i slabiji igrač mora dobiti lagana pitanja.
7. **Matematika i druga lagana pitanja** (13 × 2, 81 : 9 …, malo težih) nemaju vlastitu grupu: editor ih dodaje u grupe gdje nedostaje laganih, i kad nisu vezana uz temu.
   Izbor grupa je igračeva želja i poštuje se; malo nepredvidivosti je namjerno.
8. **Brojač po odgovoru:** uz svako pitanje koliko je puta izabran koji od četiri odgovora (i koliko je puta isteklo vrijeme) – stvarni podatak je li pitanje prelagano ili preteško.
9. **Pitanja se ne odbacuju.** Pitanje bez oznake težine ili s drugim nedostatkom vraća se na ponovnu procjenu – ne briše se i ne nestaje („puno je rada uloženo“).
   Kad generiranje završi, skripta pokušava realno procijeniti težinu svih pitanja. Ne mora svako ući u igru, ali o tome odlučuje procjena, ne zaboravljena oznaka.
10. **Stanje špila na System u adminu;** u ponoć se sprema snimak: koliko pitanja ima koji brojač.
11. **Ista logika za da/ne pitanja** (Weiche).
12. **Jedinstvena šifra svakog pitanja;** opća, zajednička pitanja po mogućnosti imaju **istu šifru u svim jezicima** (točka 5 ovog plana).
13. **Izdanja:** pitanja se spremaju jednom i objavljuju kao izdanje; objavljeno izdanje jednog jezika se ne mijenja. Poseban besplatni git = arhiva gotovih, završnih kopija –
    ne radni repozitorij. **Editor zasad ostaje lokalan** (radi nad podacima na Kresimirovu računalu); web-editor je pitanje za kasnije.

## 2a. Matična baza i produkcijska izdanja (Kresimir 30. 11. 2026)

- **Današnja njemačka pitanja su matična baza – početak iz kojeg se sve izvodi.** Ona **nisu** produkcijska njemačka baza: produkcijsko njemačko izdanje će se tek generirati iz njih,
  kao i izdanja ostalih jezika i zemalja.
- **Brojevi (šifre) se ne mijenjaju i jedinstveni su** – ni pri izvođenju izdanja, ni pri prijevodu, ni pri preraspodjeli po grupama.
- **Matična baza se mora sačuvati:** u ta je pitanja ugrađeno „milijarde AI tokena“. Sve što se s njom radi je izvođenje i označavanje, nikad prepisivanje izvora.
- **Sve ovo (šifre, klasifikacija opće / zemlja, procjena težine, izvođenje izdanja) rješava se u editoru** – sljedeće na redu nakon admina (Sprint 46).

**Stanje sigurnosne kopije matične baze (provjereno 30. 11.):** u `B_App/content/duell-generator` je 2.832 datoteke koje git još ne prati, 458 izmijenjenih i 6 obrisanih u odnosu na
zadnji commit (28. 11.). Dok se ne spreme, taj dio rada postoji samo na Kresimirovu disku.

## 3. Kako je danas (stanje koda 30. 11. 2026)

- `duell_frei(duel, tema, stupanj)` bira **nasumično** među aktivnim pitanjima teme (`order by random() limit 3`), uz tri isključenja:
  pitanja koja je bilo koji od dvojice igrača vidio u zadnjih N dana (`duell_gesehen` – redak po igraču i pitanju), pitanja iz ranijih duela istog para,
  pitanja koja su po statistici preteška / prelagana (`gespielt`, `richtig_n`, pragovi u `duell_konst`).
- `duell_gesehen` raste s brojem igrača × brojem viđenih pitanja (uz 100.000 duela dnevno oko 3 milijuna redaka na dan) i čita se pri svakoj rundi → ograničenje skaliranja.
- `duell_fragen`: `id` (danas `duell_<jezik>_<grupa>_<paket>_<nr>`), `liga`, `bereich`, `thema`, `schwierigkeit` (neobavezno), `antworten` (4), `aktiv`, `test`, `gespielt`, `richtig_n`.
- Grupni izazov (`gruppe_erstellen`) bira na isti način.
- Uvoz (`npm run supabase:duell`) ide u obrocima – 9.656 pitanja odjednom prekoračilo je vrijeme baze.
- Aktivna pitanja su danas samo u tri područja (Geografie 6.876, Bunt gemischt 2.098, Natur & Tiere 630).

## 4. Izvedba – prijedlog koraka (svaki zaseban, jedna migracija po koraku)

| Korak | Što | Napomene |
|---|---|---|
| **D0** | Mjerenje i priprema: koliko pitanja nema težinu; raspodjela po grupi i težini; popis „za procjenu“ | samo čitanje; odgovara na pitanje ima li svaka grupa dovoljno pitanja svake težine |
| **D1** | Stupac `ausgegeben` (brojač „izdano“) + indeks po grupi, težini i brojaču; novo izvlačenje za duel: najmanji brojač, nasumično među jednakima; +1 pri dodjeli | ukida isključenje po statistici kao filtar (postaje informacija); isti potpisi funkcija → igra bez izmjena |
| **D2** | Omjer težine 40 / 40 / 20 po duelu | **prijedlog:** omjer se prati kroz cijeli duel – svako sljedeće pitanje uzima težinu koja najviše zaostaje za ciljem, među težinama koje izabrana grupa ima; grupa bez neke težine ne ruši duel |
| **D3** | Grupni izazov na isti špil (4 / 4 / 2) | |
| **D4** | Ukidanje pamćenja po igraču: `duell_gesehen` se više ne puni ni ne čita | tablica ostaje dok se ne potvrdi da je nitko ne treba (ništa se ne briše bez odluke) |
| **D5** | Brojač po odgovoru: četiri broja + isteklo vrijeme uz pitanje, +1 pri svakom odgovoru | pokazuje preteška / prelagana pitanja, vjerojatno pogrešan ključ (netočan odgovor biran češće od točnog) i ometače koje nitko ne bira |
| **D6** | Noćni snimak špila (po grupi i težini: koliko pitanja ima koji brojač) + pregled na Betrieb › System | po grupi: broj pitanja, trenutni krug, potrošenost kruga, krugova dnevno; pokazuje gdje editor treba dodati pitanja |
| **D7** | Uvoz: novo pitanje dobiva najmanji brojač svoje grupe; pitanje bez težine ide na popis „za procjenu“ (ostaje u izvoru); uvoz 80.000 u obrocima | prije prvog velikog uvoza provjeriti trajanje |
| kasnije | Ista logika za da/ne pitanja | uz Sprint 47 |

Redoslijed: D1–D4 prije uvoza 80.000 pitanja (uvoz dira iste tablice). D5 i D6 mogu odmah iza.

**Što editor mora osigurati** (uvjeti da pravilo radi – nije kod igre): svako pitanje ima težinu; svaka grupa ima dovoljno pitanja svake težine, otprilike 40 / 40 / 20
(inače špil jedne težine kruži puno brže i ista se pitanja ponavljaju – vidi se na System).

## 5. Šifre pitanja

**Odluka:** svako pitanje ima jedinstvenu šifru; opća pitanja po mogućnosti istu u svim jezicima.

**Kresimir 30. 11.:** šifre se **nikad ne pokazuju igraču**; format `DE-GG-PG-PP-PITANJE` – već postoji u Excelima (bez prefiksa zemlje).

**Što već postoji (provjereno 30. 11.):** Excel generatora `duell_de_GG_PG_PP.xlsx`; pitanje u paketu `duell_de_01_01_01_001`, uz polja `katalog_code: 01.01.01` i
`begriff_code: 01.01.01_001`. Dakle `GG.PG.PP` = šifra pitanja Kataloga (grupa · podgrupa · pitanje), zadnji broj = pojam (odgovor) iz kojeg je duel-pitanje nastalo;
jedan paket = jedno pitanje Kataloga (npr. 80 pojmova → 80 duel-pitanja). 117 paketa danas.

**Zaključak:** taj format je dobra šifra, jer kaže **odakle je pitanje nastalo** – a to se nikad ne mijenja. Tri pojašnjenja da ostane stalna (prijedlog, čeka potvrdu):
1. **Šifra = podrijetlo, grupa u igri = posebno polje.** Baza već ima `thema` (grupa iz koje se izvlači) odvojeno od `id`. Kad editor matematičko ili drugo lagano pitanje
   stavi u grupu Geografie, mijenja se `thema`, šifra ostaje. (Moja ranija primjedba „šifra ne smije sadržavati grupu“ time otpada – sadrži grupu podrijetla, ne grupu igranja.)
2. **Prefiks = bazen u kojem je pitanje nastalo, ne jezik prikaza.** Sve iz njemačkog bazena nosi `DE-…`, i opća pitanja. Prijevod općeg pitanja na hrvatski zadržava **cijelu**
   šifru `DE-01-01-01-001`; jezik je posebno polje. Tako ista pitanja imaju istu šifru u svim jezicima, a šifra se ne mijenja kad prolaz „opće ili zemlja“ nešto preklasificira.
   Pitanja generirana posebno za drugu zemlju dobivaju njezin prefiks (`AT-…`, `HR-…`) – bez sudara brojeva.
3. **Pitanja bez pojma iz Kataloga** (matematika i slično) trebaju vlastite brojeve podrijetla – npr. zasebna grupa `GG` samo za šifru (ne za igranje).

- Da/ne tvrdnja nosi šifru pitanja iz kojeg je nastala (+ redni broj tvrdnje) – veza Weiche ↔ duel bez ručnog uparivanja.
- U bazi je ključ šifra + jezik (ili igra), pa statistika i brojač špila ostaju po jeziku.
- Šifra se nikad ne koristi ponovno, ni kad pitanje ispadne.

**Otvoreno:** postojeći `id` u bazi je `duell_de_01_01_01_001` – ista informacija, drugi zapis; prijelaz je preimenovanje, ne nova numeracija (baza je još testna).
Pitanja za vožnju (Katalog) imaju vlastite šifre `GG.PP.QQ` – ovaj plan ih ne dira.

## 6. Izdanja i poseban git

- Arhiva sadrži **gotova izdanja** (završne kopije mapa), po jeziku i izdanju; radni podaci (Excel liste, generator, nacrti) ostaju lokalno. Ne radi se dok prvo izdanje nije gotovo
  (nakon QA i prolaza „opće ili zemlja“).
- Pravila igre, popis igara, mreža kolodvora, Erfolge i plan dana (oko 1,5 MB) ostaju u glavnom repozitoriju – kod ih treba pri svakom buildu (prijedlog, čeka potvrdu).
- **Sigurnosna kopija rada u tijeku (otvoreno):** dok čišćenje traje, `duell-generator` (139 MB; 1.499 od 4.313 datoteka je u glavnom gitu, dio s nespremljenim izmjenama) je jedino
  mjesto gdje taj rad postoji → kopija izvan računala dok QA traje.
- Objavljeno izdanje se ne mijenja; ispravci nakon objave – kao označen dodatak ili u sljedećem izdanju (otvoreno).
- Danas skripta pri objavi dana upisuje u YAML pitanja za vožnju da je objavljeno – radna kopija izdanja se zato mijenja i nakon objave; arhiva čuva stanje na dan izdanja.

## 7. Otvorena pitanja

1. Oblik šifre (točka 5) i prijelaz postojećih pitanja.
2. Kada se špil izvodi – Kresimir 30. 11.: sve oko pitanja rješava se kad dođe editor (nakon admina); špil u igri (D1–D7) najkasnije prije uvoza produkcijskog izdanja.
3. Oznaka u igri uz pitanje koje nije iz izabrane teme (npr. račun u Geografie) – ili bez oznake, kao iznenađenje. Odluka nakon prvih testova s ljudima.
4. Pragovi za „pitanje odskače“ u adminu (udio točnih, netočan odgovor češći od točnog) – nakon prvih stvarnih podataka.
5. Gdje je sigurnosna kopija rada u tijeku.

## Matična baza u jednom zapisu (30. 11. 2026, izvedeno)

Odluka Kresimira: svako pitanje mora u jednoj datoteci imati sve – šifru, pitanje, točan odgovor, tri netočna i objašnjenja – jer isti skup služi i za generiranje da/ne pitanja za skretnice (dvije igre dijele jedan skup). Wikipedia za duel nije bitna. Podatak o starom paketu nije potreban.

- **Nalaz:** u `duell-generator/odgovori_hydrogen` 7. polje pitanja je Wikipedia slug, ne točan odgovor; točan odgovor je `begriff` u `ulazni_paketi/NN/paket_*.json` (za područje 06 dijelom u `ulazni_paketi/06/done/`), spoj preko šifre.
- **Novo:** `B_App/content/duell-master/duell_de_NN.json` – 24 datoteke (jedna po području), 81.839 pitanja, jedno pitanje po retku, poredano po šifri. Polja: `sifra` (`DE-04-03-09-011`, iz `04.03.09_011`), `edition` (`ed_01`), `typ`, `schwierigkeit`, `frage`, `richtig`, `erklaerung`, `falsch` (3 × `antwort` + `erklaerung`), `wiki` (samo gdje postoji, 67.280).
- **Skripta:** `duell-generator/4_sastavi_master.py` – samo čita izvor, ponovljiva (svako pokretanje iznova piše cijelu mapu `duell-master`).
- **Provjereno:** svako pitanje ima točan odgovor; šifre jedinstvene; točan odgovor nikad među netočnima; netočni uvijek tri različita.
- **Otvoreno:** 328 točnih odgovora sa zagradom ili kosom crtom (`Halle (Saale)`, `Mühlhausen/Thüringen`) – odlučiti što igrač vidi; od sada ispravke samo u `duell-master` (inače dvije istine) – dok se to ne potvrdi, skripta se ne pokreće ponovno nakon ručnih ispravaka.

### QA matične baze (30. 11. 2026)

- **Alat:** `B_App/content/duell-master/_qa/master_tool.py` – `popis` (radni popisi `_qa/popis_NN.tsv`), `show NN`, `zeige SIFRA`, `fix datoteka.json`. Upis provjerava ista stroga pravila kao pri pisanju pitanja; zaključano: `sifra`, `edition`, `richtig`. Kopija prije prve izmjene u `_qa/backup/`, dnevnik `_qa/dnevnik.tsv`.
- **Stanje popisa:** 2.390 pitanja s nalazom (šablona 1.144, kratko objašnjenje 1.030, netočna opcija u pitanju 154, dio točnog odgovora u pitanju 132, duljina pitanja 24, točan odgovor u pitanju 19). Najviše u područjima 10, 02, 07, 03; devet područja bez nalaza.
- **Ispravljeno skriptom (11):** 8 × oznaka `typ` (dazu / nicht_dazu), 3 × ravni navodnici → „…“. Dvostruki upitnik (3) NIJE greška – naslov emisije završava upitnikom („Verstehen Sie Spaß?“).
- **Odluka Kresimira:** ista pitanja pod dvije šifre (170 skupina, 0,2 %) ostaju.
- **Zaštita:** `4_sastavi_master.py` odbija novo slaganje kad postoji dnevnik (samo s `--neu`).
- **Ranije (stari alat, stare datoteke):** agenti su prošli 1.024 od 1.036 paketa, 46.342 ispravljena pitanja; bez zapisa: `01_03_06`, `03_04_05`, `03_04_06`, `03_05_02`, `03_05_03`, `17_02_04…06`, `17_04_01…04`. Provjera činjenica samo na uzorku (~900).
- **Dopuna 30. 11. (koraci 1 i 2):** skriptom skinuti prazni prefiksi „Das ist es nicht: / Passt hier nicht: / Nicht gesucht: “ (1.194 objašnjenja u 398 pitanja, sve područje 10; kopija u `B_App/_tmp/duell_master_vorher_praefix/`); prag kratkog objašnjenja spušten s 50 na 30 znakova. **Popis sada: 1.070 pitanja** (šablona 746, netočna opcija u pitanju 154, dio točnog odgovora u pitanju 132, kratko objašnjenje 25, duljina pitanja 24, točan odgovor u pitanju 19); područje 07 nosi 401. Novi nalaz (nije na popisu): 5.530 objašnjenja u obliku natuknice „Pojam: opis“ umjesto rečenice. Provjera činjenica na uzorku: nasumično 2 / 44 s greškom, pitanja s brojem ili godinom 20 / 231. Sljedeće (razgovor): posao A (popis) i posao B (činjenice) za agente.
- **Dopuna 30. 11. (odluke Kresimira):** objašnjenja u obliku natuknice „Pojam: opis“ (5.530) ostaju – različit ispis je „ljudski dodir“; duljina pitanja 40–140 znakova (donja granica spuštena s 50; polje pitanja u duelu nema ograničenje, tekst se prelama – `Duell.tsx` `.duell-frage-text`); 17 pitanja duljih od 140 ostaje na popisu. **Popis: 1.067 pitanja.**
- **Posao A izveden (30. 11., 8 agenata u ovoj sesiji, upute `_qa/upute_agent.md`):** izmijenjeno 957 pitanja – objašnjenja netočnih opcija u 799, zamijenjena netočna opcija u 128, objašnjenje točnog odgovora u 107, pitanje preformulirano u 77. Zaključana polja (šifra, edition, točan odgovor) te `typ`, `schwierigkeit`, `wiki` nigdje nisu promijenjena (usporedba s `_qa/backup/`); baza i dalje 81.839 pitanja, šifre jedinstvene. **Popis nakon posla: 115** – 110 × „dio točnog odgovora u pitanju“ (lažna uzbuna: riječ vrste poput Naturpark, slučajno poklapanje slova), 5 ostalih koje su agenti svjesno ostavili. Alat dorađen: zaključavanje po području, blokira samo NOVI nalaz, naredba `export`. Nova objašnjenja pisana iz znanja modela, BEZ provjere na webu. **Sporna pitanja: `_qa/sporno.tsv`** (26 redaka). Nalazi izvan popisa (prebrojano skriptom, nije ispravljano): objašnjenje počinje zamjenicom Sie / Er / Es u oko 6.800 pitanja (stil; krivi rod skripta ne vidi), „Typisch …“ 135, serija 06-06-10 (80) „X bedeutet: …“, netočna opcija sadržana u točnom odgovoru ili obrnuto 47 (kandidati za dvosmislenost).
- **Drugi krug izveden (30. 11., 3 agenta, popis `_qa/krug2_NN.tsv`, 280 pitanja; alat čita ručni popis s `DUELL_POPIS=krug2`):** ispravljeno 243, svjesno ostavljeno 37 (različite stvari, npr. dva grada). Serija 06-06-10 (80) dobila prirodna pitanja; „Typisch …“ i „X bedeutet: …“ više ne postoje u bazi; 8 pitanja o riži / grahu / leći dobilo istovrsne netočne opcije; dio spornih riješen uz provjeru na webu (Bruno Schumann, Petershagen / A2, Werder / A10). **Ukupno nakon oba kruga: 1.099 izmijenjenih pitanja** (objašnjenja netočnih u 929, zamijenjena opcija u 149, objašnjenje točnog u 218, pitanje u 161); zaključana polja, `typ`, `schwierigkeit`, `wiki` nepromijenjeni; 81.839 pitanja. `_qa/sporno.tsv` ažuriran (22 retka: 2 × upitan točan odgovor, ostalo činjenice / stil). Sljedeće: razgovor o poslu B (provjera činjenica).
- **Treći, mali krug (30. 11., 1 agent s webom, popis `_qa/krug3_NN.tsv`, 21 sporno pitanje):** 14 ispravljeno uz izvor, 6 potvrđeno bez izmjene, 1 samo provjera. Pravilo (odluka Kresimira): pogrešan opis uz valjan odgovor → pitanje se prilagodi odgovoru (Harrislee: A7 / Ellund je u Handewittu, pitanje sada pita za prijelaze Padborg i Kruså; E3 ulazi iz Luksemburga, ne iz Belgije; Hanau kreisfrei od 1. 1. 2026.); pogrešan sam pojam → pitanje ostaje, čeka urednika. Prelagana pitanja (opcije druge vrste) ne diraju se – stvar procjene težine. `_qa/sporno.tsv` sada 9 redaka: 3 pojma za urednika („Total Tools“ / TOTAL, Innungsmeister = Obermeister, „Das Singende Känguru“ pravopis), 2 sitne napomene, 4 bilješke (prelagana, sinonimi). Baza: 81.839 pitanja, zaključana polja nepromijenjena.

### Provjera točnosti po modelima (30. 11. 2026, odluka Kresimira)

- **Polje u svakom pitanju:** `"pruefung": {"claude_1": null, "gemini_1": null, "chatgpt_1": null}` – vrijednosti `ok` / `greska` / `nesigurno` (prolaz 1 po modelu). Claude puni samo `claude_1`; Gemini i ChatGPT su Kresimirova strana. Dodano u svih 81.839 pitanja (kopija prije: `B_App/_tmp/duell_master_vorher_pruefung/`).
- **Primjedbe:** `duell-master/claude_prvi_prolaz/duell_de_NN.tsv` – jedna datoteka po ulaznoj, samo `greska` i `nesigurno` (`ok` nema redak); stupci `sifra`, `oznaka`, `sporno`, `napomena`. Definicija oznaka: `claude_prvi_prolaz/DEFINICIJA.md` (`ok` = pet točaka po znanju modela, BEZ weba).
- **Alat:** `master_tool.py pregled NN start n`, `ocjene claude_1 NN start n datoteka.tsv` (sve u rasponu `ok` osim navedenih; odbija šifru izvan raspona i primjedbu bez napomene), `stanje`. `fix` poništava sve tri oznake kad se promijeni sadržaj pitanja. Upute agentima: `_qa/upute_prolaz.md`.
- **Proba, područje 22 (2.790 pitanja, 6 agenata po 465, bez weba, bez ispravljanja):** ok 2.687 (96,3 %), greska 36 (1,3 %), nesigurno 67 (2,4 %). Trajanje oko 5 minuta, oko 200.000–215.000 tokena po agentu (≈ 455 po pitanju). Greške gotovo sve u objašnjenjima (prejake tvrdnje „nur / nicht / kein“, godine, jezik); 2 × upitan točan odgovor kao pojam („Halbestunde“, „Museum für Wissenschaft und Technik Mannheim“). Procjena za cijelu bazu: oko 176 agenata, oko 37 milijuna tokena. Ostala 23 područja – čeka odluku.
- **Claudeov prvi prolaz ZAVRŠEN (30. 11. → 1. 12. 2026, oko 190 agenata u valovima do 20 odjednom, bez weba, bez ispravljanja):** svih 81.839 pitanja ima `claude_1`; **ok 76.110 (93,0 %), greska 2.776 (3,4 %), nesigurno 2.953 (3,6 %)**; 5.729 redaka primjedbi u `claude_prvi_prolaz/claude1_duell_de_NN.tsv` (24 datoteke, prefiks modela na Kresimirov zahtjev – svi modeli mogu u istu mapu). Sadržaj pitanja tijekom prolaza nije promijenjen (usporedba s kopijom). Po vrsti: objašnjenje točnog 1.683, pitanje 1.157, jezik 836, objašnjenja netočnih 1.607, točan odgovor 376 (75 greska), jednoznačnost 70. Po području: najviše 04 (11,8 %), 14 (11,4 %), 10 (11,3 %), 18 (10,5 %), 01 (9,6 %); najmanje 05 (3,2 %), 11 (3,5 %), 22 (3,7 %).
- **Nalazi prolaza:** (1) ista pogrešna rečenica ponavlja se uz istu netočnu opciju u više pitanja – ispravljati po TEKSTU objašnjenja, ne po pitanju; (2) POMAKNUTI nizovi (objašnjenje / odgovor pripada susjednom pitanju): 01-06-10-046/047, 12-02-03-052, 15-01-05-048…053, 16-03-04-038…070 (33), 16-03-10-049…058 – mehanička greška spajanja; (3) sadržaj koji zastarijeva: TV (tko vodi što, serije u prezentu), politika (nositelji funkcija, ministarstva, izborni sustav), digitalne usluge (preimenovanja), sponzorska imena stadiona, vlasništvo marki, klubovi sportaša – za izdanje koje se ne mijenja formulirati s godinom ili izostaviti; (4) najslabiji blokovi: 14-01 njemačka pop glazba (~30 % primjedbi), 10-02 modeli automobila, 13-03 TV emisije, 23-01 aktualna politika (77 nesigurnih od 409); (5) krivi rod zamjenice / člana = većina jezičnih grešaka.
- **Ograde:** `ok` = „ovaj agent nije našao ništa“, bez weba. Dva raspona nenamjerno ocijenjena dvaput: slaganje oznaka 89 % i 95 %, a od pitanja s primjedbom oba agenta prigovaraju u 46–68 % → jedan prolaz ne hvata sve. Jezične oznake neujednačene po područjima (01–09 ovisno o agentu; 10–14 dosljedno na početku objašnjenja; od 15 u cijelom objašnjenju). Znanje modela ne seže do ljeta 2026. (ishod SP-a 2026. i izbora 2026. nepoznat). Prekid tjednim ograničenjem u valu 6 – nastavljeno od praznih raspona.
- **Otvoreno (odluke Kresimira):** ~~provjera primjedbi uz web~~ (izvedeno, vidi niže); ujednačavanje jezičnih oznaka (uži prolaz za rod / broj na 01–14); Gemini i ChatGPT prolaz (Kresimirova strana).

### Ispravak primjedbi uz web (1. 12. 2026, izvedeno)

- **Postupak:** `_qa/web_stavke.py` je primjedbe prvog prolaza složio u 5.146 stavki (`_qa/web/stavke_NN.json`): vrsta `objasnjenje` (isti tekst objašnjenja – ispravak vrijedi u svim pitanjima područja s tim tekstom) i `pitanje`. Agenti (oko 185, do 20 odjednom; od područja 14 na Opusu) radili su po `_qa/upute_web.md` alatom `_qa/web_tool.py` (`show` / `export` / `upis`), u serijama po 10, svaku tvrdnju provjeravajući na webu (najčešće de.wikipedia). Zaključano: `sifra`, `edition`, `richtig`, `schwierigkeit`, `wiki`. Kopija baze prije: `B_App/_tmp/duell_master_vorher_web/`.
- **Ishod (svih 5.146 stavki upisano):** ispravljeno 4.573, potvrđeno 389 (primjedba prvog prolaza bila je pogrešna, baza u pravu), otvoreno 184. Po pitanjima: 5.165 pitanja sadržajno izmijenjeno; `pruefung.web_1` = ispravljeno 5.136, potvrđeno 403, otvoreno 217. Najviše potvrđenih (prvi prolaz bio preoprezan): 13 TV (63), 03 promet / oznake (52), 18 sport (36). Najviše otvorenih: 06 alati (35), 24 jezik / narječja (23), 09 hrana (20), 14 glazba (19).
- **Provjera nakon rada:** 81.839 pitanja, šifre jedinstvene, zaključana polja nepromijenjena prema kopiji, LF, bez lock-datoteka.
- **Datoteke:** ishodi po stavci `_qa/web/ishod_NN.tsv` (id, ishod, pitanja, prva šifra, izvor, napomena, stari i novi tekst); popis otvorenih `_qa/web/otvoreno_za_urednika.tsv` (184); bilješke iz izvještaja agenata `_qa/web/za_urednika.md` (sporni točni odgovori, pitanja koja stavka vrste `objasnjenje` nije smjela dirati, ispravci sa slabijim izvorom, svježi događaji 2025.–2026. koje treba provjeriti).
- **Ograde:** (1) dio agenata (područja 01–05) pisao je sitne pojedinosti iz općeg znanja – od 03 web 224 nadalje izričito zabranjeno; (2) usred rada potrošen je zajednički limit web-pretraga (~200 po krugu) – agenti su nastavili izravnim čitanjem de.wikipedije; 22 stavke otvorene zbog limita provjerene su ponovno (16 riješeno); (3) dio izvora je sažetak rezultata pretrage, ne otvorena stranica; (4) stavka vrste `objasnjenje` mijenja samo tekst objašnjenja – kad je greška i u samom pitanju, ostala je i zapisana je u `za_urednika.md`.
- **Posljedica za oznake:** izmijenjenim pitanjima (5.165) alat je obrisao `claude_1` / `gemini_1` / `chatgpt_1`. Gemini / ChatGPT oznake vrijede za tekst kakav su vidjeli – bolje ih puštati na ispravljenu bazu.
- **Odluka Kresimira 1. 12. 2026 – pregledano uz web = `claude_1: ok`:** skripta `_qa/claude_ok_web.py` (bez argumenta broji, `--upis` piše; kopija prije: `B_App/_tmp/duell_master_vorher_claude_ok/`, dnevnik `_qa/dnevnik.tsv`) upisala je `claude_1 = ok` u 5.539 pitanja s `web_1` = ispravljeno (5.136) ili potvrđeno (403; prije nesigurno 394, greska 9). Pitanja s `web_1 = otvoreno` (217) nisu dirana. Stanje `claude_1` sada: **ok 81.622, greska 31, nesigurno 157, prazno 29** (zbroj zadnja tri = 217 otvorenih). Napomena: za ta pitanja `ok` znači „pregledano i ispravljeno uz web“, ne drugi prolaz bez weba.

### Upis oznaka Geminija i ChatGPT-a (1. 12. 2026, pripremljeno)

- **Alat:** `master_tool.py upis <kljuc> [--proba] [NN …]` – za cijelo područje čita gotovu datoteku modela iz njegove mape (`chatgpt_prvi_prolaz/chatgpt1_duell_de_NN.tsv`, `gemini_prvi_prolaz/gemini1_duell_de_NN.tsv`; stupci `sifra, oznaka, sporno, napomena`, samo greska / nesigurno), pitanja bez retka dobivaju `ok`. Datoteku modela ne mijenja; ako ijedna datoteka ima nepoznatu šifru, krivu oznaku ili dvostruki redak – ništa se ne upisuje. `--proba` samo provjerava i broji. Kopija alata prije: `B_App/_tmp/master_tool_vorher_upis/`.
- **`master_tool.py izdanje`** – po području broji pitanja s `ok` od sva tri modela (ed_01), s problemom kod bilo kojeg modela, i nepotpuna (neki model još nije ocijenio).
- **Proba (ništa upisano):** Gemini 01 → ok 1.866, greska 69, nesigurno 44; Gemini 22 → ok 2.706, greska 60, nesigurno 24 – oblik datoteka valjan. Obje su na tekstu PRIJE ispravaka uz web.
- **Stanje:** ChatGPT rezultati još nisu stigli (nema mape `chatgpt_prvi_prolaz/`). Ako batch vrati drugi oblik (JSON / JSONL), treba pretvorba u gornji TSV.
- **Polje `edition` (Kresimir 1. 12. 2026):** NIJE zaključano. Kad stignu odgovori ChatGPT-a i Geminija, `ed_01` dobivaju samo pitanja s `ok` od sva tri modela; sve ostalo čisti se kasnije.
