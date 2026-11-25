# 30 — Sprint: Duell V2

> **Stanje:** ugrađen 24. 11. 2026 – Kresimir testira s drugim igračem (testna lista u odj. 10). **Nova migracija + ponovni uvoz duel-pitanja.** Nova verzija od 23. 11. 2026; **stari broj: 29, drugi dio (29b)**.
> **Izvori** (sve u `Arhive-Not-Done/Sprint21 - prva kontrola/`): Claudeova procjena `01_Nalazi_cjeloviti_izvjestaj.md`
> (oznake nalaza i brojevi snimaka `21a_snimke/` su iz tog izvještaja), odluke `02_Odluke_Kresimira.md`,
> ChatGPT-ova revizija `ChatGPT/000-UX revizija projekta „Wie weit.md`.
> Nalazi i prijedlozi iz procjene prepisani su doslovno; promijenjeni su samo brojevi sprintova (nova numeracija 25–36).
> Zlatna pravila: `KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md` (odjeljak 1, uključujući 1.7).

## 1. Cilj
Duel počinje jednim gumbom; kad su oba igrača online, igra se po rundama i ne djeluje „mrtvo“; teme duela su 24 grupe Kataloga.

**Opseg:** 6 nalaza (težina 4: 0 · 3: 1 · 2: 3 · 1: 2) · veličina: veći (mijenja pravila duela na poslužitelju: runde, teme).

## 2. Odluke Kresimira koje vrijede za ovaj sprint
- **E1:** jedan gumb „Duell starten“ umjesto „Zufälliger Gegner“ + „Offenes Duell“ (Kresimir 23. 11.).
- **I4:** kad su **oba igrača online, igra se po rundama** (prvi rundu, zatim drugi istu rundu); inače ostaje redom kao sada, s boljim zaslonom čekanja (Kresimir 23. 11., 16:01).
- **I7:** jednom ponuđena tema više se ne pojavljuje u tom duelu; teme duela = **24 grupe Kataloga** umjesto 9 područja (Kresimir 23. 11., 16:01).

### Odluke Kresimira 24. 11. 2026 (prije početka; potvrđuju čitanje iz odj. 3)
- Igrač **ode usred duela po rundama** → duel prelazi u način **„kad stigne“**, rok 24 h po potezu.
- **Premalo tema:** nude se **samo teme s dovoljno pitanja** (barem 3 neodigrana za oba igrača); ako ih je premalo za
  „jednom ponuđeno“, vrijedi „odigrana tema se ne nudi ponovno“.
- **Regio:** **samo 24 teme**, bez „Regional“.
- **I3:** potvrdu „Mitspielen?“ traži samo onaj tko čeka dulje od ~20 s; tko je upravo kliknuo, ulazi odmah.

## 3. Kako je Claude razumio odluke o rundama i temama (prepisano iz `02_Odluke_Kresimira.md` – čeka potvrdu)

### 3.1 Odluka 11 – duel po rundama
- **Oba igrača online** (par nađen traženjem): igra se po rundama – prvi odigra rundu (3 pitanja), zatim drugi istu rundu,
  pa sljedeća runda. Nakon svake runde oba vide stanje.
- **Protivnik nije online** (otvoreni duel, izazov prijatelju, Revanche): ostaje kao sada – jedan odigra svih 5 rundi,
  drugi kad stigne (rok 24 h).
- U oba slučaja zaslon čekanja pokazuje gdje je protivnik („X spielt · Runde 2 von 5“) i osvježava se svakih 3–5 s.
- Otvoreno za izvedbu: što ako jedan igrač usred duela po rundama ode (prijedlog Claudea: duel prelazi u način „kad stigne“, rok 24 h).

### 3.2 Odluka 12 – 24 teme u duelu
**Stanje sada:** duel nudi 9 područja (Geografie, Natur & Tiere, Essen & Trinken, Sport, Kultur & Medien, Wissen & Technik,
Alltag, Bunt gemischt, Regional). Katalog pitanja ima **24 grupe** (144 podgrupe); pri uvozu se svaka grupa svodi na jedno
od tih područja. U `B_App/content/katalog/e01/gruppen.yaml` polje `bereich` je kod sve 24 grupe prazno – vrijedi privremeni
prijedlog editora.

**Odluka kako je Claude čita:** teme duela su 24 grupe Kataloga; u jednom duelu se tema koja je jednom ponuđena više ne
nudi. Račun izlazi: 5 rundi × 3 ponude = 15 različitih tema od 24.

| | | | |
|---|---|---|---|
| 01 Deutsche Städte & Regionen | 07 Berufe & Arbeitswelt | 13 Fernsehen, Serien & Kino | 19 Sportarten & Olympia |
| 02 DACH-Nachbarn & Europa | 08 Haushalt, Küche & Garten | 14 Musik & Festivals | 20 Tierwelt & Haustiere |
| 03 Verkehr, Bahn & Autobahn | 09 Essen, Trinken & Supermarkt | 15 Kindheit, Schule & Spiele | 21 Pflanzen, Bäume & Wald |
| 04 Natur, Berge & Gewässer | 10 Auto, Technik & Garage | 16 Digitales, Internet & Gaming | 22 Wissenschaft, Chemie & Weltall |
| 05 Reisen & Urlaub | 11 Gesundheit, Körper & Apotheke | 17 Traditionen, Feste & Jahreszeiten | 23 Geschichte & Politik |
| 06 Handwerk, Werkzeuge & Baustelle | 12 Kleidung, Mode & Accessoires | 18 Fußball & Bundesliga | 24 Sprache, Redewendungen & Bücher |

**Što to traži (ovaj sprint):**
1. Baza: pitanje duela nosi grupu (01–24), ponuda u rundi ide po grupi; pamti se što je u duelu već ponuđeno.
2. Uvoz (`npm run supabase:duell`): grupu predati u bazu; svođenje na 9 područja više ne treba (`bereich` u `gruppen.yaml` može ostati prazan).
3. Sadržaj: tema se nudi tek kad ima dovoljno odobrenih pitanja (3 po rundi, bez ponavljanja istom igraču). Dok nema
   15 tema s dovoljno pitanja, pravilo „jednom ponuđeno“ ne može vrijediti doslovno – tada vrijedi „odigrana tema se više ne nudi“.
4. Sučelje: naziv teme na gumbu (najduži ima 33 znaka – stane u gumb pune širine); vlastiti znak po temi umjesto 9 današnjih.
5. Regio lige: ostaje li uz 24 teme i tema „Regional“ – otvoreno (odjeljak 7).

## 4. Nalazi i prijedlozi (redom kojim se rade)
Težina: 4 katastrofa · 3 veći · 2 manji · 1 kozmetika.

| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| E1 | **3** | Početak traži da igrač razumije dva pojma: „Zufälliger Gegner“ (traži online, „lass diese Seite offen“) i „Offenes Duell“, uz dva odlomka objašnjenja (12). (Hick, heuristika 8) | **Jedan gumb „Duell starten“:** igrač odmah igra; protivnika sustav nađe sam (tko je online ili tko dođe kasnije). |
| I3 | 2 | Oba igrača kliknu „Zufälliger Gegner“, pa oba **još jednom** potvrđuju „Mitspielen? (noch 27 s)“. Onome tko je upravo kliknuo to je drugi klik za istu odluku. (heuristika 7, Hick) | Uz E1 (jedan gumb): potvrdu traži samo onaj tko čeka dulje od ~20 s; tko je upravo kliknuo, ulazi odmah. |
| I4 | 2 | „Živi“ duel nije živ: drugi igrač 1–3 min gleda stranicu dok prvi igra svih 15 pitanja; stranica se osvježava svakih 15 s, pa „Los geht’s“ kasni još do 15 s nakon što je prvi gotov (izmjereno: nakon 10 s još staro stanje, nakon 20 s novo). (23) (Doherty: > 400 ms bez povratne informacije) | **Manje:** dok čeka, „X spielt · Runde 2 von 5“ i osvježavanje svakih 3–5 s na toj stranici. **Veće (odluka):** drugi igra rundu čim je prvi završi (po rundama, ne nakon svih 5). |
| I7 | 1 | Prvi igrač bira područje u svakoj rundi i može 5× izabrati isto (odigrao sam 5× Geografie). | Odluka: izabrano područje ne nudi se u sljedećoj rundi (raznolikije, pravednije protivniku). |
| I8 | 1 | Crvena brojka „1“ na Freunde svijetli i igraču dok sam igra svoj duel. | Brojka = samo „netko čeka na tebe“, ne duel koji upravo igram. |
| I9 | 2 | Nakon **svakog** duela, i protiv slučajnog protivnika, najviše mjesta zauzima poziv u vlastitu Freundesligu (odlomak + izbornik lige + gumb) (21). | Jedan red „X in Freundesliga einladen ›“; izbor lige tek nakon dodira. |

I8: nakon Sprinta 29 brojka stoji na „Duell“ u navigaciji, ne na „Freunde“.

## 5. Dopune iz revizije
Iz ChatGPT-ove revizije (23. 11. 2026). ChatGPT je radio iz dokumenata i 37 snimaka, ne iz koda ni iz pokrenute igre – stavke označene „novo“ treba prvo provjeriti u igri. Sve je **prijedlog** dok Kresimir ne odluči.

- **Igraču se ne objašnjava da postoje dva načina** (po rundama / kad protivnik stigne) – sustav bira sam.
- **Tekstovi stanja** (isti kao u strožem prolazu teksta, `03_…`): čekanje „X spielt · Runde 2 von 5“; odigrano „9 von 15 · X ist dran“;
  primljeni izazov „X fordert dich heraus · 15 Fragen“ · Annehmen · Ablehnen · „noch 24 Std.“
- **Dvostruki dodir** na „Duell starten“ ne smije stvoriti dva duela.
- **Promjena runde** vidljiva je bez ručnog osvježavanja; stanje je ispravno i nakon osvježavanja stranice.
- **Premalo tema:** pravilo za slučaj da nema 15 tema s dovoljno pitanja mora biti zapisano prije izvedbe (prijedlog Claudea je u 3.2, točka 3).

## 6. Kriteriji prihvaćanja i test udvoje (prijedlog; testira Kresimir s drugim igračem)
- Jedan gumb pokreće duel; nema druge potvrde odmah nakon dodira.
- Dva online igrača izmjenjuju runde; svaki uvijek vidi tko je na redu i koja je runda.
- Jedan igrač ode usred druge runde.
- Protivnik nije online (duel „kad stigne“ radi i nakon zatvaranja preglednika).
- Odbijen izazov · Revanche · istek 24 h.
- Osvježavanje stranice tijekom čekanja · spora mreža · dvostruki dodir na „Duell starten“.
- Tema ponuđena u duelu ne nudi se ponovno (po dogovorenom pravilu).

## 7. Otvoreno za Kresimira
1. Potvrda kako je Claude razumio odluke o rundama i temama (odjeljak 3).
2. Jedan igrač ode usred duela po rundama → prijedlog: duel prelazi u način „kad stigne“, rok 24 h.
3. Tema „Regional“ u Regio duelima uz 24 teme – da ili ne.
4. I3: potvrdu „Mitspielen?“ traži samo onaj tko čeka dulje od ~20 s – prijedlog.

## 8. Pravila izvedbe
Kao svaki sprint: prije početka proći otvorena pitanja s Kresimirom (prijedlog nije odluka); kopije prije izmjena u `_tmp`, ništa se ne briše, git i deploy samo Kresimir, bez testiranja bez izričite dozvole; na kraju „Što je ugrađeno“ i testna lista za Kresimira. Ovaj sprint ima migracije baze i deploy – izvršava ih Kresimir.

## 9. Što je ugrađeno (Claude, 24. 11. 2026)
Kopije prije izmjena: `B_App/web/_tmp/sprint30-vorher-2026-11-24/` (`.txt`). `tsc` prolazi; migracija izvedena lokalno
(Postgres 16) i tok po rundama provjeren s dva igrača (pronalazak bez potvrde, A runda 1 → B runda 1 → A runda 2 s novim temama,
odlazak igrača → način „kad stigne“).

**Migracija `20261124150000_sprint30_duell_v2.sql`:** `duell_fragen.thema`; `duelle.modus` ('ganz' | 'runden'), `da_a`, `da_b`;
izmijenjene kopije `duell_fragen_laden` (prima `thema`), `duell_frei` (tema), `duell_runde_vorbereiten` (24 teme, jednom ponuđena
se ne nudi, blaže pravilo kad nema dovoljno), `duell_antwort_intern` (izmjena po rundama), `duell_detail` (prisutnost; > 60 s
odsutnosti → „ganz“, A može odmah nastaviti; izlaz `modus`, `runde`), `duell_bestaetigen` (modus 'runden'), `duell_suchen`
(I3: bez potvrde za onoga tko je upravo kliknuo; partner potvrđuje samo nakon > 20 s čekanja), `duell_dran` (I8).
**Uvoz:** `web/scripts/supabase-duell.mjs` šalje `thema` = grupa Kataloga (iz `katalog_code` ili naziva grupe, i za Regio).

**Igra (`Duell.tsx`, `lib/server.ts`):**
- **E1**: jedan gumb „⚔️ Duell starten“; ako se u ~6 s nitko ne nađe, igrač odmah igra (otvoreni duel) – bez gumba „Ohne Warten“.
  „🔗 Freund herausfordern“ ostaje kao druga mogućnost.
- **I4**: duel po rundama – čekanje „X spielt · Runde N von 5“, osvježavanje svakih 4 s.
- **I7 / teme**: 24 teme s vlastitim znakom i nazivom na gumbu pune širine (stara područja ostaju za stara/testna pitanja).
- **I8**: brojka na „Duell“ samo kad netko čeka na tebe.
- **I9**: nakon duela jedan red „X in Freundesliga einladen ›“, izbor lige tek nakon dodira.

## 10. Testna lista za Kresimira (s drugim igračem)
1. **SQL** `20261124150000_sprint30_duell_v2.sql`; zatim `cd web && npm run supabase:duell` (pitanja dobivaju temu).
2. Dva uređaja, oba „⚔️ Duell starten“ unutar ~5 s → duel kreće bez „Mitspielen?“; prvi bira temu (3 teme s nazivom grupe),
   igra 3 pitanja; drugi vidi „X spielt · Runde 1 von 5“ i odmah nakon toga igra istu rundu; zatim runda 2 – teme iz runde 1 se
   više ne nude.
3. Jedan zatvori preglednik usred duela → nakon ~1 min drugi (ako je izazivač) nastavlja svoje runde; drugi igra kad se vrati.
4. Samo jedan igrač: „Duell starten“ → nakon ~6–10 s igra odmah (otvoreni duel).
5. Brojka na „Duell“: ne svijetli dok sam igraš svoj izazov; svijetli kad te netko čeka.
6. Nakon duela: jedan red „… in Freundesliga einladen ›“; dodir otvara izbor lige.
7. Odbijen izazov · Revanche · istek 24 h · dvostruki dodir na „Duell starten“ (ne smije nastati dva duela).
