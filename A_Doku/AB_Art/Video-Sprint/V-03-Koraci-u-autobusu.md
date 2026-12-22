# Sprint V-03 – Koraci u autobusu (EP03)

**Stanje:** V-03-01 i 02 izvedeni 20. 12. brzo (bez slika, mjerenja i animatica), čeka pregled
**Preduvjet:** `V-00-Pregled.md`, izveden V-00a (A178)
**Scena:** SC_02 Unutrašnjost autobusa (`SC_02_Bus_Interior.blend`, modul `bus_unutra.py`)
**Likovi:** 100 i 104
**Pitanje:** Koliko koraka bez držanja?
**Cijena:** niska (skupa verzija s A47 se ne radi)

## Priča

100 se drži za stup i gleda jedino slobodno sjedalo. Odmjeri koliko koraka treba bez držanja, namigne i pusti stup u krivom trenutku. Autobus se zanjiše i 100 se mora vratiti na stup. 104 ulovi ritam njihanja, u dva koraka sjedne i mirno izvadi mobitel.

Kriva procjena: 100 računa korake, a ne računa na njihanje.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–3 s | 001–072 | 100 uz stup (A16), gleda slobodno sjedalo, odmjeri ga (A178), namigne (F12). |
| 3–6 s | 073–144 | Pusti stup, autobus se zanjiše, 100 se zaljulja i brzo vrati ruku na stup (A180). |
| 6–10 s | 145–240 | 104 priđe u dva koraka (A02), sjedne (A05a), izvadi mobitel (A08a); F13, F03. 100 gleda (A174, F06). |

## Postojeće

A16 drži se za stup, A174, A02, A05a sjeda, A04, A08a vadi mobitel, A06, F12, F06, F13, F03. Viseće ručke se već njišu.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| A178 gesta odmjeravanja | niska | iz V-00a; slobodnom rukom, druga drži stup |
| A180 pusti rukohvat, zanjiše se i ponovno uhvati | niska | nova funkcija na temelju A16 |
| Jače njihanje vozila | niska | parametar njihanja (A01); sada do oko 3°, to je preslabo |

## Što znamo o sceni (iz skripti, nije izmjereno)

- Redovi sjedala su na 0,8 m i pretijesni za sjedanje iz hodnika.
- Prostor za stajanje je između x = −1 i x = 3. Prvi red sjedala (x = −2,0) gleda u taj prostor. **To je slobodno sjedalo.**
- `sjeda()` je dosad proban samo na klupi u parku. Sjedanje na sjedalo autobusa je prva proba.

## Koraci

### V-03-01: scena

- 100 uz stup u prostoru za stajanje, licem prema prvom redu. Jedno sjedalo prvog reda prazno, ostala mogu biti prazna ili sa sporednim likovima (nije nužno).
- Izmjeri udaljenost stup-sjedalo i broj koraka lika 100 i lika 104.
- Probaj `stani_pred` + `sjeda` za lik 104 na tom sjedalu. Javi doseg i sudare s naslonom ispred.
- Kamera 9:16 po dubini hodnika: 100 uz stup u prednjem planu, slobodno sjedalo u srednjem planu.

### V-03-02: radnja

- Njihanje: jedan jači zamah (6–8° trupa) točno kad 100 pusti stup. Viseće ručke pojačaj u istom ritmu, da se njihanje vidi i na predmetima.
- A180: ruka pusti, tijelo se zaljulja u smjeru njihanja, stopalo iskorači pola koraka, ruka se vrati na stup. Stopalo na tlu ne klizi.
- 104 kreće u mirnoj fazi njihanja. Dva koraka, sjedne, izvadi mobitel. Bez žurbe.

### V-03-03: animatic

- Film 9:16.
- Posebno: vidi li se da je 100 pustio u krivom trenutku, a 104 pričekao pravi.

## Na što paziti

- Gesta slobodnom rukom dok druga drži stup: provjeri da ruka na stupu ostaje na mjestu (doseg 0 cm).
- Glave se ne smiju dotaknuti kad 104 prolazi pokraj lika 100.
- A47 (pravo posrtanje) se ne radi. Ako A180 izgleda preslabo, pojačaj njihanje, ne dodaji pad.

## Isporuka

`kompleti/ep03_koraci_u_autobusu.py`, `kompleti/EP03_Bus_Koraci.blend`, slike `renderi/ep03_*.png`, `renderi/EP03_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

A180 u katalog i popis asseta (gotovo). Jače njihanje kao parametar u poglavlje 7 kataloga. Napomena da `sjeda` radi u autobusu.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod | `I_BU_Pod` | likovi stoje i hodaju |
| Stup | jedan `BU_Stup` uz koji stoji 100 (u prostoru za stajanje, najbliži slobodnom sjedalu, po modulu na x -1,0, y 0,62) | A16, A178 slobodnom rukom, A180 |
| Slobodno sjedalo | instanca `BU_Sjedalo2_BezStupa` u prvom redu, x -2,0, lijeva strana (y > 0) | 104 sjedne |
| Mobitel lika 104 | predmet koji vadi u A08a | rekvizit priče |
| Kamera | nova kamera epizode 9:16 po dubini hodnika | kadar epizode |
| Svjetla | `SC02_Svjetlo_*`, `Sunce_SC02_Kamere_Svjetlo` | rasvjeta |
| Kontakti | `KT_*` | pomoćne točke |

**Van:** stjenke (`BU_Stjenka`, `BU_Stjenka_Vrata`), čela `BU_Celo`, strop s opremom `BU_StropOprema`, viseće ručke `BU_Rucka`, oznake poda `BU_OznakePoda`, rukohvat na zidu `BU_RukohvatZid`, poništavač `BU_Ponistavac`, stražnja klupa `BU_KlupaStraga`, sva ostala sjedala `BU_Sjedalo2_BezStupa`, svi ostali stupovi `BU_Stup`, cijela kolekcija `SC02_Ulica` (`SC02_Ulica_Pomak`, `SC02_Tlo`, ceste, pločnici, kuće, svjetiljke, drveće, žardinjere, klupe, oblaci).
**Iznimke boje:** nema.
**Za skriptu:** skripta `ep03_koraci_u_autobusu.py` još ne postoji: odmah na početku sakriti sve što nije na popisu, preostalim objektima dati `EP_Bijelo` (u epizodi, ne u kitu) i ispisati vidljive objekte. Njihanje autobusa vidi se samo na likovima; pojačanje visećih ručki iz V-03-02 otpada jer ručke idu van.

## Izvještaj

(piše se nakon izvedbe)

## Izvještaj 20. 12.

`kompleti/ep03_koraci_u_autobusu.py`, `Video-Out-blender/EP03_Bus_Koraci.blend`. 100 drži I_BU_Stup.004 desnom, gleda -x prema prvom redu (I_BU_Sjedalo2_BezStupa.003, mjesto uz prolaz); odmjeri lijevom (25), namig (44), pusti stup u 73 (A180, 8°), opet drži 111. 104 (127) kreće u 121 iz (-0,25, -0,1), uz sjedalo 171, sjela 207, mobitel 229, F13 + F03. 100 gleda 104, F06. Njihanje vozila nije posebno pojačano (samo kut pusti_stup 8°). Kamera CAM_EP03_9x16_Hodnik. Bez slika i mjerenja.
