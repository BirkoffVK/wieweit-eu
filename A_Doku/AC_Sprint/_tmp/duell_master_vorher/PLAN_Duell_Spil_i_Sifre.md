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
