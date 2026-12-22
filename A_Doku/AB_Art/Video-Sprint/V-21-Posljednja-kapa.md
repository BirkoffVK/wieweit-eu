# Sprint V-21 – Posljednja kapa (EP21)

**Stanje:** v2 20. 12. (po V-00 5.8: bez rezova, kapu drži od početka i sam je ugura, scenarij pogleda, emocije jak, mirna kamera), čeka pregled
**Preduvjet:** `V-00-Pregled.md`, izvedeni V-00a (A178) i V-20 (odvojiva kapa)
**Scena:** SC_05 Dnevni boravak (`SC_05_Living_Room.blend`, modul `dnevni.py`)
**Likovi:** 100
**Pitanje:** Koliko stane?
**Cijena:** srednja
**Val:** kasniji. Radi se nakon V-20.

## Priča

100 u prepun kovčeg gura još jednu kapu. Odmjeri ga, namigne i pritisne poklopac. Poklopac se na tren zatvori, pa odskoči, a kapa poleti i sjedne mu na glavu. 100 se zadovoljno nasmije: sada sve stane.

Kriva procjena: 100 je siguran da stane još jedna. Ne stane, ali ishod mu odgovara.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–1,5 s | 001–036 | Kapa strši iz prepunog kovčega. 100 iznad njega. |
| 1,5–2,75 s | 037–066 | Dva kratka reza dodaju još kapa. Posljednja se izdvaja bojom. |
| 2,75–3,5 s | 067–084 | 100 ispruži ruku prema procjepu, zatvori jedno oko i kratko kimne (A178). |
| 3,5–5 s | 085–120 | Odmah pritisne poklopac podlakticama (A184). |
| 5–5,5 s | 121–132 | Kovčeg miruje zatvoren. |
| 5,5–8 s | 133–192 | Poklopac odskoči. Ista kapa iz procjepa poleti i sleti na otkrivenu glavu lika 100. F06. |
| 8–10 s | 193–240 | 100 pogleda kovčeg (A174) i nasmije se (F03). |

## Postojeće

A01, A174, F12, F06, F03. Odvojiva kapa iz V-20. A31 (vuče kovčeg) samo za dužu verziju.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| A178 gesta odmjeravanja | niska | iz V-00a; cilj je procjep kovčega, prema dolje |
| Otvoriv kovčeg sa sadržajem | srednja | novi model: tijelo, poklopac na šarki, kape koje vire |
| A184 pritišće poklopac podlakticama | srednja | nova funkcija: obje podlaktice na poklopcu, trup se nagne |
| Odskok poklopca i let kape | niska | animacija predmeta |
| Lik 100 bez svoje kape | niska | kao u V-20 |

## Što znamo (nije izmjereno)

- Postojeći kovčeg na kotačićima je jedan komad i ne otvara se.
- Kako se kapa lika sakriva i kako se odvojiva veže na glavu: izvještaj sprinta V-20.
- Lik nema šake s prstima. Pritisak se pokazuje podlakticama i nagibom tijela.

## Koraci

### V-21-01: kovčeg

- Model kovčega s poklopcem kao zasebnim dijelom (os šarke) i s kapama koje vire iz procjepa. `provjeri_zfight.py` = 0.
- Točke kontakta za podlaktice na poklopcu (`kontakti.py`).
- Kovčeg leži na podu ili na stoliću; izaberi visinu na kojoj lik 100 podlakticama doseže poklopac bez sagibanja koje kostur ne može (tijelo je jedan dio). Izmjeri doseg.
- Kamera 9:16: kovčeg u donjoj sredini, lice iznad njega, slobodan prostor iznad glave za let kape.
- Slike: kovčeg otvoren, pritisnut, zatvoren; lik u pozi pritiska.

### V-21-02: radnja

- Tri stanja kovčega za rezove u 037–066: jedna kapa, više kapa, posljednja kapa druge boje u procjepu.
- Gesta prema procjepu, zatim odmah pritisak. Poklopac se spušta zajedno s podlakticama (doseg 0 cm kroz cijeli pokret).
- Pola sekunde mira. Zatim poklopac odskoči, podlaktice odlete s njim, 100 se trgne unatrag.
- Kapa leti iz procjepa u luku i sjeda na glavu. Na sličici slijetanja prelazi s vlastite putanje na kost glave bez skoka.
- Kovčeg ostaje otvoren. 100 ga pogleda i nasmije se.

### V-21-03: animatic

- Film 9:16.
- Posebno: razumije li se da je kapa koja sleti ista ona iz procjepa (boja), i čita li se osmijeh kao „sada stane".

## Na što paziti

- Podlaktice i šake ne smiju kroz poklopac: `AN.popravi_sudare` s kovčegom kao predmetom.
- Kapa u letu ne smije pokriti lice u trenutku slijetanja.
- Proširenje s A31 (100 odlazi vukući kovčeg) nije dio jezgre.

## Isporuka

`kompleti/ep21_posljednja_kapa.py`, `kompleti/EP21_Dnevni_Kovceg.blend`, slike `renderi/ep21_*.png`, `renderi/EP21_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

A184 u katalog i popis asseta (gotovo). Otvoriv kovčeg u `POPIS_REKVIZITA.md` i popis asseta.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod | instanca `DB_Pod` | na njemu stoji 100 (i kovčeg, ako leži na podu) |
| Stolić | instanca `DB_Stolic` - samo ako u V-21-01 kovčeg ide na stolić | podloga kovčega |
| Otvoriv kovčeg | novi model iz V-21-01: tijelo, poklopac na šarki | glavni predmet priče |
| Kape u kovčegu | kape koje vire iz procjepa (tri stanja) i odvojiva kapa iz V-20 koja leti na glavu | priča |
| Zid iza lica | jedan zid iz `SC05_Soba` u pozadini `KAM_A`, samo ako bez njega iza lica i kape u letu ostaje prazno | čitljivost leta kape |
| Kamera | `KAM_A` iz -kamera.md (u skripti npr. `CAM_EP21_9x16`) i prazni cilj | jedini kadar |
| Svjetla | sunce `Sunce_SC05_Kamere_Svjetlo` i svjetla sobe | rasvjeta |
| Pomoćni | `KT_*` na poklopcu za podlaktice, ciljevi | nisu vidljivi |

**Van:** cijeli `SC05_Vrt`; iz `SC05_Soba` `DB_Strop`, `DB_Zavjese`, `DB_ZidDesno_Akcent` i zidovi izvan kadra; cijeli `SC05_Namjestaj` (osim stolića ako nosi kovčeg): `DB_Tepih`, `DB_Kauc`, `DB_Fotelja`, `DB_TVKomoda`, `DB_PolicaKnjige`, `DB_Lampa`, `DB_Biljka`, `DB_Biljka_Mala`, `DB_Slike`, `DB_Sat`, `UL_Salica`, `EK_Telefon`, `EK_Tablet_Lezi`; lik 106 iz osnovne scene; vlastita kapa lika 100 (sakrivena, kao u V-20).
**Iznimke boje:** nema. Pitanje za Kresimira: sprint kaže da se posljednja kapa „izdvaja bojom" i da se po boji prepoznaje da je ista kapa sletjela na glavu (V-21-03). Po pravilu je bijela kao i ostale; tada je mora izdvojiti oblik ili veličina (npr. jedina s obodom ili kićankom). Treba potvrditi.
**Za skriptu:** epizoda nije izvedena. Skripta `ep21_posljednja_kapa.py` nakon učitavanja `SC_05` sakriva sve objekte koji nisu na popisu, kovčegu, kapama, podu (i stoliću) daje `EP_Bijelo` i ispisuje popis vidljivih objekata.

## Izvještaj

(piše se nakon izvedbe)

## Izvještaj 20. 12.

`kompleti/ep21_posljednja_kapa.py`, `Video-Out-blender/EP21_Dnevni_Kovceg.blend`. Kovčeg kao u probi A184 (postolje, tijelo, poklopac na šarki otvoren 50°), lokalno u skripti. Kape: jedna viri od 001, još dvije od 037, posljednja s obodom (izdvaja je oblik, sve je bijelo) od 052. 100: odmjeri 67, namig 83, pritisnut 111 (kape se stisnu), odskok 133, kapa leti u luku i sleti na glavu 157 (Child Of), F06 160, pogled na kovčeg, F03 212. Kamera CAM_EP21_9x16 s ciljem (35 → 26 → 35 mm po V-21 kamera). Čista bijela scena (5.7) maknuta 20. 12. (Kresimir: najprije sve u boji, čista scena kasnije); osnovni materijali. Bez slika i mjerenja.

## Izvještaj 20. 12. - v2 (pravila V-00 5.8)

- **Bez rezova (5.8.6):** kape više ne nastaju na 037 i 052. Kovčeg je pun od prve sličice (tri kape vire), a posljednju (žutu, s obodom) 100 drži u rukama od početka (A146 s novim parametrom `gore`: pred prsima, iznad kapa koje vire), spusti je nad procjep (A148), pusti na 51 i ona upadne.
- **Tijek:** gleda kapu u rukama (zadovoljan) → procjep, ugura (fokus) → odmjeri (A178, 67) → **namig u kameru** (82, veseo) → pritisne poklopac (A184, ljut, 120; kapa se potisne prije nego je poklopac zahvati) → zatvoreno (zadovoljan, gleda u kameru) → odskok (133, iznenadjen), prati kapu u letu → kapa sleti na glavu (157), gleda u kameru (razmislja) → pogleda kovčeg (195) i oduševljeno se smije, pa u kameru.
- **Kamera:** mirna, izračunata iz cijelog filma (lik, kovčeg, poklopac, let kape), 35 mm sprijeda-desno 25°. Bijeli zid `EP21_Zid` iza lika. Čista scena čuva kameru.
- Lice 9-52° od kamere cijeli film. Glava bez trzaja (`zagladi_kost`, 6°/sl.), disanje ne vodi glavu.
- Ostaje: dok upada (52-58), kapa ulazi u kovčeg koji je jedno tijelo (puni kovčeg, kape se stisnu) - kao u v1.
- Uz to: `A146_nosi_predmet(..., gore=0)` i `A148_spusti_predmet(..., nagib=None)` dobili su parametre (zadano bez promjene za druge filmove).

