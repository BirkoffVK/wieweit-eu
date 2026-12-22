# Sprint V-11 – Pješački prijelaz (EP11)

**Stanje:** izveden 20. 12. brzo (bez slika, mjerenja i animatica), čeka pregled
**Preduvjet:** `V-00-Pregled.md`, izveden V-00a (A178)
**Scena:** SC_01 Gradska ulica i stajalište (`SC_01_City_Bus_Stop.blend`, funkcija `sc01` u `scene_ulica.py`)
**Likovi:** 100 i 104
**Pitanje:** Hoće li stići?
**Cijena:** srednja (autobus koji dolazi i staje)

## Priča

100 i 104 stoje uz pješački prijelaz, a s druge strane ceste je stajalište. U daljini dolazi autobus. 100 odmjeri autobus, namigne, zaključi da nema šanse i zadovoljno sjedne na klupu s mobitelom. 104 mirno prijeđe cestu i stigne na stajalište točno kad autobus stane.

Kriva procjena: 100 je siguran da se ne stigne. Ne odustaje razočarano, nego je zadovoljan svojom procjenom.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–3 s | 001–072 | Autobus u daljini. 100 ga odmjeri (A178), namigne (F12) i sjedne na klupu (A05a). |
| 3–7 s | 073–168 | 100 izvadi mobitel (A08a, A06). 104 prelazi cestu (A02). Autobus usporava. |
| 7–10 s | 169–240 | Autobus stane pred 104. On se okrene prema liku 100 (A20), F13, F03. 100 digne pogled (A174, F06). |

Film završava prije ukrcaja, jer se vrata autobusa ne otvaraju.

## Postojeće

A01, A174, A02, A37, A05a, A04, A08a, A06, A20, F12, F13, F03, F06. Stajalište, klupa, prijelaz, autobus (stoji u sceni).

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| A178 gesta odmjeravanja | niska | iz V-00a; cilj je autobus u daljini |
| Autobus koji dolazi i staje | srednja | vožnja po cesti s usporavanjem |
| Preslagivanje scene | niska | prijelaz bliže stajalištu, klupa na suprotnu stranu |
| Hod preko rubnika | niska | proširenje A02; nije probano |

## Što znamo o sceni (iz skripti, nije izmjereno)

- Os ceste je na y = −9. Kolnik je širok oko 4,8 m (±3,5 u jedinicama modela). Rubnik je visok 0,15.
- Pješački prijelaz `UL_Prijelaz` je na x = 24, stajalište `UL_Stanica` na (1,0/−4,65). Međusobno su udaljeni oko 16 m.
- Klupa `KO_Klupa` je na (21,5/−4,3), na istoj strani ceste kao stajalište.
- Autobus je u sceni kao vozilo (`dodaj_vozilo`, mjerilo `VS` = 1,82) i stoji.

## Koraci

### V-11-01: scena

U skripti epizode (ne u `scene_ulica.py`):

- prijelaz primakni stajalištu, tako da izlazi pred nadstrešnicu;
- klupu prebaci na suprotnu stranu ceste, uz prijelaz; tu stoje 100 i 104.

Zatim:

- izmjeri širinu kolnika i trajanje prelaska za lik 104 (očekivano 4 s žurno, 6 s normalno);
- provjeri hod preko rubnika: jedna proba spuštanja i jedna penjanja, slika i klizanje stopala;
- pogledaj ima li autobus zasebne kotače. Ako ima, vrte se; ako nema, autobus samo klizi;
- kamera 9:16 gleda preko ceste: 100 na klupi u prednjem planu, 104 prelazi u dubinu, autobus ulazi sa strane i staje u gornjem dijelu kadra. `provjeri_zfight_scena.py` = 0.

### V-11-02: radnja

- Autobus: ulazi u kadar oko 3. sekunde, usporava ravnomjerno, staje na 7. sekundi s prednjim vratima kod stajališta.
- 104 kreće čim 100 sjedne. Hoda normalno, ne žuri. Ako prelazak traje 6 s, a u jezgri ima 4 s, skrati put (prijelaz bliže) ili počni prelazak ranije; ne ubrzavaj ga.
- 104 stupi na pločnik sekundu prije nego što autobus stane. Okrene se, spori treptaj, zadovoljan.
- 100 tipka po mobitelu; digne pogled tek kad autobus stoji.

### V-11-03: animatic

- Film 9:16.
- Posebno: vidi li se autobus u daljini u prvom kadru na ekranu mobitela. Ako je presitan, primakni početni položaj ili promijeni žarišnu duljinu.

## Na što paziti

- Autobus prolazi preko prijelaza prije nego što stane ili stane ispred njega: 104 mora biti s kolnika prije toga. Provjeri na slikama sličica 150–170.
- Glave se ne smiju dotaknuti dok oba lika stoje uz klupu.
- 100 ne skače s klupe. Njegov kraj je pogled.

## Isporuka

`kompleti/ep11_pjesacki_prijelaz.py`, `kompleti/EP11_Ulica_Prijelaz.blend`, slike `renderi/ep11_*.png`, `renderi/EP11_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

Katalog, poglavlje 7: hod preko rubnika. Popis asseta: autobus koji vozi i staje (vozila, poglavlje 6).

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Cesta s rubnicima i pločnicima | `UL_Cesta` (odsječci `I_UL_Cesta*` koji se vide u kadrovima) | kolnik koji 104 prelazi, pločnici s obje strane, rubnik |
| Pješački prijelaz | `I_UL_Prijelaz` (primaknut stajalištu) | put lika 104 |
| Stajalište | `I_UL_Stanica` | cilj lika 104, autobus staje pred njim |
| Klupa | `I_KO_Klupa` (prebačena na suprotnu stranu, uz prijelaz) | 100 sjedi |
| Autobus | vozilo `Autobus` iz `SC01_Vozila` | dolazi i staje |
| Mobitel | mobitel u ruci lika 100 (ime iz skripte epizode) | 100 tipka i ne gleda |
| Nužno | kamere epizode (KAM_1…4), sunce `Sunce_SC01_Kamere_Svjetlo`, `KT_*` | kamere, svjetlo, kontaktne točke |

**Van:** trava `SC01_Trava`, pločnici iza kuća `UL_Plocnik`, sve kuće `UL_Kuca_*`, svjetiljke `KO_Svjetiljka` (5), stalak `I_UL_StalakBicikl` i bicikl (vozilo `Bicikl`), žardinjere `KO_Zardinjera` (3), okviri stabala `UL_OkvirStabla` i stabla `PR_Drvo_*` uz cestu, park lijevo (drveće, trava, `PR_Cvjetici_Bijeli`, `PR_Tulipani_Crveni`), pozadina (`Brijeg_A_SC01_Scena`, `Brijeg_B_SC01_Scena`, oblaci `PR_Oblak_*`), lik za mjerilo 104 (`Lik3_*`).
**Iznimke boje:** pruge prijelaza `I_UL_Prijelaz` svjetlo sive, jer se bijele na bijelom kolniku ne vide; ostalo nema.
**Za skriptu:** skripta epizode (još je nema) nakon uvoza scene sakrije sve s popisa „Van" (prije `AN.tlo`, da se likovi ne postave na sakriveno), ukloni lik za mjerilo, autobusu, stajalištu, klupi, cesti i mobitelu dodijeli `EP_Bijelo`, prijelazu svjetlo sivi materijal, i ispiše popis vidljivih objekata.

## Izvještaj

(piše se nakon izvedbe)

## Izvještaj 20. 12.

`kompleti/ep11_pjesacki_prijelaz.py`, `Video-Out-blender/EP11_Ulica_Prijelaz.blend`. Prijelaz pomaknut na x 2,6 (pred nadstrešnicu), klupa na južnu stranu ceste (y -9,55, okrenuta prema cesti). Autobus vozi od x -32 i jednoliko usporava do x -1 na 169, kotači se vrte. 100: odmjeri 8, namig 27, sjeo 95, mobitel 118, digne pogled + F06 218. 104 (127) kreće već na 25 (brzina hoda 2,3 - inače ne stigne), na pločniku 157, okrene se 186, spori treptaj 189, F03. Kamere po V-11 kamera: CAM_EP11_1_Rame, 2_Lice (spušta se dok sjeda), 3_Klupa (zum 28 → 55 na 104), 4_Rubnik; rezovi 1, 41, 73, 205. Čista bijela scena (5.7) NIJE primijenjena. Bez slika i mjerenja.
