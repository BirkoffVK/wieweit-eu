# Sprint V-00a – Zajedničke geste (A57, A178, potpisi likova)

**Stanje:** izveden 19. 12. (V-00a-01, 02, 03). Kresimir 19. 12.: namig = varijanta (b); mali lik je 903 (ima uši) umjesto 107; konačne odluke kasnije, kad se vidi u filmovima. Pojačani treptaj 104 je funkcija `spori_treptaj`, proba potpisa sva tri lika `proba_nove.py POTPISI`.
**Preduvjet:** pročitan `V-00-Pregled.md`
**Scena:** SC_05 Dnevni boravak (samo kao pozadina za probu)
**Likovi:** 100, 104, 107
**Cijena:** niska
**Zašto prvo:** gestu odmjeravanja treba 12 priča, kimanje 13. Ovdje se izrade jednom i provjere na sve tri građe.

## Što treba izraditi

### 1. A57 – potvrdno klimanje glavom

- Nova funkcija u `animacije.py`, npr. `kimni(korijen, kadar, trajanje=0.4, puta=1, kut=12.0, brzina=1.0)`. Vraća sličicu kraja.
- Kimanje glave već postoji kao parametar u reakcijama (`R.glava(t, kim=, okret=, nagni=)`); pogledaj kako ga koriste `razmisli`, `veselje` i `razocaranje` i složi na isti način.
- Radi stojeći i sjedeći, s predmetom u ruci i bez njega. Ne mijenja stanje lika.
- Kimanje mora biti vidljivo na veličini mobitela. Ako 12° nije dovoljno, povećaj kut, ne trajanje.

### 2. A178 – gesta odmjeravanja

Lik ispruži ruku prema cilju, zatvori jedno oko i kratko kimne. Cijela gesta traje najviše 1 s (zadano 0,75 s).

- Nova funkcija, npr. `odmjeri(korijen, cilj, kadar, trajanje=0.75, ruka="R", oko=None, drzi=False, brzina=1.0)`.
- **Ruka:** šaka ide prema cilju do najviše 0,95 duljine ruke. Šaka ne smije prekriti lice u kadru: vodi je malo u stranu od linije oči-cilj.
- **Pogled:** glava i oči prema cilju (A174, `gledaj`).
- **Oko:** jedno oko ostaje zatvoreno dok ruka cilja (`lik3_lice.treptaj(rig, 1.0, strana=...)`), zatim se otvori. `oko=None` znači: skripta epizode zadaje ono bliže kameri.
- **Kimanje:** jedno kratko, na kraju (A57).
- `drzi=True`: ruka ostaje ispružena nakon geste (treba priči 23). Inače se vraća uz tijelo.
- Radi i kad je u toj šaci mali predmet (priča 13: kuglica papira).
- Cilj može biti naprijed, gore (polica, sjena na zidu), dolje (lokva, koš) i u stranu.

### 3. Potpisi likova

Potpisi se sastavljaju iz postojećih funkcija, ne trebaju nove šifre. Provjerava se vide li se na ekranu mobitela.

| Lik | Potpis | Poziv |
|---|---|---|
| 100 | namigne prije pogreške | `lik3_lice.namigni(rig, kadar, strana)` |
| 104 | sporo trepne i zadovoljno se osmjehne | `lik3_lice.trepni(rig, kadar, trajanje=14…18)` + `izraz(rig, "zadovoljan")` |
| 107 | mrda ušima | `lik3_lice.mrdni_usima(rig, kadar)` |

## Koraci

### V-00a-01: A57

- Skripta `kompleti/proba_geste.py` na `SC_05_Living_Room.blend`. Tri lika stoje jedan uz drugoga, kamera 9:16.
- Svaki kimne jednom i dvaput.
- Slike: sličica najdubljeg kima za sva tri lika. Brojke: kut glave u stupnjevima.

### V-00a-02: A178

- Svaki lik odmjeri četiri cilja: naprijed u visini očiju, gore (2 m), dolje (pod, 1,5 m ispred), u stranu (60°).
- Brojke: duljina ispružene ruke prema dosegu (udio), kut glave, vidi li se zatvoreno oko iz kamere.
- Slike: jedna sličica po cilju i liku (12 slika, smanjeno).
- Pitanje na koje proba mora odgovoriti: kad 100 nakon geste još i namigne (potpis), čita li se to kao dvije radnje ili kao jedna? Snimi obje varijante: (a) gesta pa zaseban namig, (b) oko se nakon geste otvara uz osmijeh, pa je to ujedno namig. Preporuči jednu.

### V-00a-03: potpisi na veličini mobitela

- Za svaki lik krupni i srednji plan u 9:16.
- Render 1080 × 1920, zatim ista slika smanjena na 360 × 640. Usporedi.
- Posebno: spori treptaj lika 104. U fondu je upisana sumnja da je presitan. Ako se u srednjem planu ne vidi, predloži pojačanje (duže trajanje, obrve, mali nagib glave) i pokaži ga.

## Isporuka

- `kompleti/proba_geste.py`
- `kompleti/PROBA_A57_A178_Geste.blend`
- slike u `kompleti/renderi/proba_geste_*.png`
- funkcije `kimni` i `odmjeri` u `animacije.py`

## Dokumentacija isti dan

- Katalog: A57 i A178 prelaze u „izrađeno", opis u poglavlju 7, redak u poglavlju 8.
- Popis asseta: A57 i A178 u poglavlje 2 (gotovo).
- Fond priča, odjeljak 1.2: rečenica da gesta i A57 nisu izrađene više ne vrijedi.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod | `I_DB_Pod` (kolekcija `SC05_Soba`) | tri lika stoje na njemu |
| Kamere | `CAM_geste_*` (iz `proba_geste.py`) | probni kadrovi |
| Svjetla | `SC05_Svjetlo_*`, `Sunce_SC05_Kamere_Svjetlo` | rasvjeta |
| Kontakti | `KT_*` | pomoćne točke |

Ciljevi geste (naprijed, gore, dolje, u stranu) su točke u skripti, ne predmeti: ništa ne treba ostati za njih.

**Van:** zidovi (`DB_ZidStraga`, `DB_ZidLijevo`, `DB_ZidDesno_Akcent`), strop `DB_Strop`, zavjese `DB_Zavjese`, cijela kolekcija `SC05_Namjestaj` (namještaj, police, biljke, slike, lampa), svjetlo lampe `SC05_Lampa`, cijela kolekcija `SC05_Vrt` (`SC05_Tlo`, `SC05_Brijeg` i ostalo vani).
**Iznimke boje:** nema.
**Za skriptu:** u `proba_geste.py` nakon uklanjanja lika za mjerilo sakriti sve što nije na popisu, podu dati `EP_Bijelo` i ispisati vidljive objekte. Proba je izvedena: slike potpisa (V-00a-03) ponoviti s čistom scenom, jer se čitljivost potpisa sada procjenjuje na bijeloj pozadini.

## Izvještaj

- Napravljeno: `kimni` (A57), `odmjeri` (A178, započet u V-01) doveden na sva tri lika i četiri cilja, varijanta (b) namiga (`namig=True`), proba potpisa na 1080 × 1920 i 360 × 640, prijedlog pojačanog sporog treptaja lika 104.
- Datoteke: `kompleti/proba_geste.py` (slike|spremi), `kompleti/proba_geste_traka.py`, `A_Doku/AB_Art/Video-Out-blender/PROBA_A57_A178_Geste.blend` (16 s; sprint je tražio `kompleti/`, ali Kresimir 19. 12.: svi izlazni `.blend` u Video-Out-blender), slike `kompleti/renderi/proba_geste_*.png` (A57_kim1/2, A178_<cilj>, traka_<kadar> u punoj rezoluciji, namig_a/b, potpis_<lik>_<krupno|srednje>_<1080|360>, potpis_104_pojacano_*).
- Izmjereno: kim 21,7-22,1° (sva tri lika, jedan i dva kima); A178 ruka 0,86-0,92 duljine, glava naprijed 0°, gore 14-24°, dolje 20-29°, u stranu 30°; zatvoreno oko je uvijek ono prema kameri (skalarni produkt 0,69-1,0); doseg 0,4-0,5 cm; sudari ostalo 0; z-fight scene 0.
- Odstupanja od sprinta i zašto: (1) kut kima 22° umjesto 12°: 12° se sprijeda ne vidi ni u punoj rezoluciji (sprint: povećati kut, ne trajanje); u gesti 18°. (2) Ruka u A178 ide usporedno s linijom oči-cilj, ne od ramena prema cilju: inače je šaka u visini prsa i ne izgleda kao odmjeravanje. (3) Cilj gore: šaka ide više u stranu, jer je kod 104 prekrila zatvoreno oko. (4) Četiri slike s po tri lika umjesto 12 zasebnih (isti sadržaj). (5) Mrdanje ušima lika 107 ne vidi se jer lik 107 nema ušiju (vidi pitanja).
- Što proba pokazuje: gesta se čita kad je cilj gore, dolje ili u stranu; cilj ravno prema kameri slabo (ruka se skrati u dubinu), pa u epizodama cilj barem malo u stranu (u EP01 je cilj u stranu). Namig (a) izgleda kao dvije radnje (oko se zatvori dvaput); (b) je jedna radnja i 0,6 s kraća. Preporuka: **(b)**. Namig lika 100 vidi se i u srednjem planu na 360 px. Spori treptaj lika 104 vidi se samo krupno; pojačanje (oko zatvoreno 8 sličica, obrve dolje, glava se nagne 6° i kimne 7°, zadovoljan izraz) čita se i u srednjem planu - preporuka da to postane njegov potpis.
- Pitanja za Kresimira: (1) Namig: (b) umjesto (a)? (2) Pojačani spori treptaj lika 104 kao stalni potpis (tada ga složiti u funkciju)? (3) Lik 107 nema objekte ušiju (`L3_107_uho_*`) - dodati uši u LKU profilu lika 107 ili mu dati drugi potpis? (4) EP01 koristi `odmjeri`; s izmjenama iz V-00a (ruka u visini pogleda, kim 18°) treba ga ponovno pokrenuti - nakon odobrenja animatica ili odmah?

