# Neovisna završna UI/UX revizija projekta „Wie weit?“

## Opseg, dokazi i što se može pouzdano zaključiti

Za ovu završnu reviziju dostupni su svi tekstualni materijali iz Claudeove prve kontrole: `00_README`, cjeloviti izvještaj s 87 nalaza, odluke Kresimira, stroži prolaz pravila 1.7 te sprintovi 25–31. Dostupno je i svih 37 snimaka zaslona koje si poslao, uključujući početak vožnje, pitanja, stanje nakon odgovora, Tagesbilanz, Freunde, Duell, Fahrgast, Mehr, Regio, Reisen, Bahnhöfe, Freundesliga, brisanje podataka, desktop i tamnu temu. Claudeov README navodi 87 nalaza, od kojih je jedan težine 4, 17 težine 3, 36 težine 2 i 31 težine 1; svi su raspoređeni u sprintove 25–31.

Ključna stvar za tumačenje cijelog ovog izvještaja jest da su fotografije **baseline prije popravaka**. U dokumentaciji izričito stoji da Sprint 25 još nije započeo, pa nijedan budući zahtjev iz sprintova 25–31 neću tretirati kao implementiran samo zato što postoji u dokumentu. Zato razlikujem tri stanja: **potvrđeno na baselineu**, **dokumentirano kao budući popravak** i **još neprovjereno**.

Moja ukupna ocjena Claudeove prve kontrole je: **vrlo dobra kao heuristička inventura problema, dobra u raspoređivanju problema po sprintovima, ali nedovoljno precizna u nekoliko normativnih tvrdnji i još joj nedostaju završna mobile-first verifikacija, pravi test s korisnicima te konačni acceptance gate nakon implementacije**. Nema smisla dodavati pet novih razvojnih sprintova 32–36 koje sam ranije predlagao prije nego što sam vidio Claudeove dokumente; to bi u velikoj mjeri dupliciralo već dobro razrađene sprintove 25–31.

Najveći prioriteti ostaju isti kao u Claudeovom izvještaju: rušenje igre pri Regio → Bundesliga, netočno stanje neposredno nakon završetka vožnje, mobilni CTA koji pada ispod pregiba, predug i pretrpan rezultat vožnje, skriveni i tekstualno prekomplicirani Duell, nedosljedan Regio/Abo tekst te nedovoljna pristupačnost. Ti problemi su izravno dokumentirani u cjelovitom izvještaju i sprintovima.

## Provjera zlatnih pravila Sprinta 21 prema stvarnom baselineu

Sprint 21 koristi dobru osnovu: Nielsenove heuristike, Fitts/Hick/Jakob/Miller/Doherty/Gestalt, WCAG 2.2 AA, Apple/Material smjernice, Core Web Vitals, onboarding, povratnu informaciju, dnevnu naviku i minimalni tekst. Međutim, nekoliko formulacija treba ispraviti prije nego što postanu trajni projektni standard.

| Pravilo                  | Moja provjera baselinea                                                     | Status | Napomena                 |
| ------------------------ | --------------------------------------------------------------------------- | ------ | ------------------------ |
| Vidljivost stanja        | C1/C2/M2 pokazuju pogrešno stanje odmah nakon vožnje; I4 loše čekanje duela | 🔴     | Već pokriveno 25/29      |
| Jezik korisnika          | „Tagesdreieck“, tehnički tekstovi, H1 oznake, server/stand formulacije      | 🟡     | 25/27                    |
| Kontrola i izlaz         | browser Back izlazi iz igre; animacija nije preskočiva                      | 🔴     | 26/29                    |
| Dosljednost              | Regio/Abo kontradikcije; 6 vs 3 vožnje; tipografija fragmentirana           | 🔴     | 25/30                    |
| Prevencija grešaka       | krivi CTA „Zurückziehen“, „Ja“ kao glavni destruktivni CTA                  | 🟡     | 26                       |
| Prepoznavanje > pamćenje | Duell skriven; nakon vožnje nema jasnog sljedećeg koraka                    | 🔴     | 28/29                    |
| Učinkovitost             | 5 s blokiranja tipkanja; višestruke potvrde; skrolanje nakon odgovora       | 🔴     | 26/29                    |
| Minimalizam              | baseline potvrđuje vrlo velike količine pomoćnog i ponovljenog teksta       | 🔴     | 25/28/29                 |
| Poruke o greškama        | relativno dobre                                                             | 🟢     | Ne kvariti               |
| Pomoć                    | postoji, ali je preduga i djelomično zastarjela                             | 🟡     | 25/27                    |
| Fitts                    | CTA ispod viewporta, sitne kontrole                                         | 🔴     | 26/30                    |
| Hick                     | dva modela pokretanja duela                                                 | 🔴     | 29                       |
| Jakob                    | browser Back krši očekivanje                                                | 🔴     | 29                       |
| Miller/Gestalt           | Fahrgast i Tagesbilanz pretrpani, Fahrtenbuch loša hijerarhija              | 🔴     | 28/29                    |
| Core feedback            | igra dobro pokazuje vozilo/rezultat, ali ne rijetkost odgovora              | 🟡     | 27                       |
| Onboarding               | pravilo igre nalazi se ispod velike karte                                   | 🔴     | 27                       |
| Dark patterns            | nema ozbiljnog obrasca manipulacije na baselineu                            | 🟢     | Paziti kod Abo           |
| Minimalni tekst 1.7      | pravilo je dobro; baseline ga još ne zadovoljava                            | 🔴     | 25+                      |
| Mobile-first             | responsive postoji, ali tok nije doista mobile-first                        | 🔴     | 26                       |
| Keyboard                 | nije testirano na stvarnom telefonu                                         | ⚪      | Obavezno dopuniti 26/21b |
| Screen reader            | djelomično analizirano u kodu, bez stvarnog AT testa                        | ⚪      | Dopuniti 30/21b          |
| Reduced motion           | djelomično                                                                  | 🟡     | 30                       |
| Kontrast                 | dokumentirano više neprolaza                                                | 🔴     | 30                       |
| Performanse              | nisu mjerene na produkcijskom buildu                                        | ⚪      | 07/08                    |
| Pravi korisnici          | nisu još testirani                                                          | ⚪      | 21b                      |
| Njemački native review   | nije još napravljen                                                         | ⚪      | 21b                      |

To je nešto stroža ocjena od Claudeove, ali ne zato što je Claude propustio velike funkcionalne probleme, nego zato što **„djelomično“ ne treba koristiti ondje gdje ključni mobilni tok trenutno objektivno zapinje**.

### Normativne korekcije koje treba upisati u Sprint 21

**Dodirne površine.** Dokument trenutačno ostavlja dojam da je 44 px WCAG 2.2 AA zahtjev. To nije točno. WCAG 2.2 kriterij 2.5.8 na razini AA traži najmanje 24 × 24 CSS px uz definirane iznimke; 44 × 44 CSS px pripada strožem kriteriju 2.5.5 na razini AAA. Za Wie weit? ipak bih zadržao **44 × 44 CSS px kao projektni minimum za većinu mobilnih kontrola**, jer Apple kao opće pravilo preporučuje najmanje 44 × 44 pt hit područje, a Material komponente često projektiraju ciljeve oko 48 dp. Dakle: 44 px ostaje, ali kao **UX standard projekta**, ne kao tvrdnja „WCAG AA traži 44“.

**Veličina teksta.** „Najmanje 12 px“ iz Sprinta 30 može ostati kao projektno pravilo, ali nije WCAG zahtjev. WCAG ne propisuje jednu univerzalnu minimalnu veličinu fonta; važni su povećanje, reflow, kontrast i čitljivost. Apple za vlastite platforme u općim UI savjetima navodi barem 11 pt, no za ovu web igru bih i dalje koristio najmanje 12–13 CSS px samo za sekundarne natpise, a normalni sadržaj osjetno veći.

**Kontrast.** Claudeovo mjerenje 4,5:1 za običan tekst i 3:1 za veliki tekst odgovara WCAG-u. Točne omjere 3,5:1, 3,9:1 itd. nisam ponovno izmjerio iz CSS-a; njih tretiram kao Claudeov automatski nalaz, a ne kao svoje nezavisno mjerenje.

**Core Web Vitals.** Sprint 21 treba eksplicitno navesti sva tri trenutna praga: LCP ≤ 2,5 s, INP ≤ 200 ms i CLS ≤ 0,1, ocjenjivano na 75. percentilu stvarnih posjeta i posebno za mobile/desktop. „Sve mora reagirati ispod 200 ms“ zato ne treba tretirati kao univerzalni hard limit svake interne funkcije; INP je metrika interaktivnosti, a ne isto što i mrežno trajanje svake operacije.

**WCAG 2.2 dopune.** U Sprint 30 treba eksplicitno dodati Focus Not Obscured, Dragging Movements, Consistent Help i Redundant Entry, jer su to područja koja standard WCAG 2.2 dodatno naglašava.

**Test s pet korisnika.** Pet sudionika je razuman broj za jedan kvalitativni iterativni krug, ali nije jamstvo da je pronađena „većina svih problema“. Aktualne NN/g preporuke i dalje podupiru male kvalitativne studije oko pet korisnika i ponavljanje nakon popravaka. Zato 21b treba provesti kao **najmanje jedan krug od pet, popravci, pa drugi kraći krug**, ako prvi nađe ozbiljne probleme.

**BFSG.** Tvrdnja u Sprintu 21 uglavnom je točna, ali treba precizirati: njemački BFSG stupio je na snagu 28. lipnja 2025.; §3(3) izuzima mikropoduzeća koja nude ili pružaju usluge, a mikropoduzeće je definirano kao manje od 10 zaposlenih uz promet ili bilančnu sumu do 2 milijuna eura. Primjenjivost ipak treba potvrditi prema stvarnom pravnom subjektu i vrsti usluge, a ne samo pretpostaviti izuzeće.

## Prioritetni nalazi nakon neovisnog pregleda snimaka

Claudeovih 87 nalaza uglavnom su dobro raspoređeni i ne treba ih duplicirati. Ispod su problemi koje potvrđujem kao najvažnije te nekoliko dodatnih stvari koje bih dopisao postojećim sprintovima.

| ID                 | Dokaz                             | T      | Korisnički rizik                                                                           | Rješenje                                                                                                    | DoD / test                                                                         |
| ------------------ | --------------------------------- | ------ | ------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| **P0-01**          | dokument O1                       | **4**  | Regio → Bundesliga može potpuno srušiti igru                                               | uzrok + null-safe obrada + error boundary                                                                   | 20 uzastopnih promjena liga bez pada; završena i nezavršena vožnja                 |
| **P0-02**          | 08/09/36                          | **3**  | igrač nakon završetka dobiva proturječan rezultat                                          | čekati server potvrdu pa atomarno osvježiti bodove i usporedbu                                              | bez refresha odmah isti podaci kao nakon refresha                                  |
| **MOB-01**         | 05, 06, 07, 13, 35                | **3**  | CTA „Nächste Frage“/dalje izvan vidljivog područja                                         | sticky action area neposredno iznad bottom nav ili kompaktirati rezultat                                    | 320/360/380/414 px: CTA vidljiv nakon svakog odgovora bez skrolanja                |
| **MOB-02 NOVO**    | 05, 06, 10, 13, 14, 27, 37        | **3**  | fiksni bottom nav i sadržaj konkuriraju za isti donji prostor                              | dodati `padding-bottom` prema visini nav + `env(safe-area-inset-bottom)`; sticky CTA mora sjediti iznad nav | nijedan fokusirani ili zadnji element nije prekriven navom na iOS/Androidu         |
| **MOB-03**         | B3; nema stvarne keyboard snimke  | **3?** | tipkovnica može sakriti pitanje/polje/CTA                                                  | posebno stanje „question mode“; kompaktirati kartu; koristiti vidljivi viewport                             | stvarni iPhone + Android; otvorena tipkovnica; pitanje, input i send dostupni      |
| **MOB-04 NOVO**    | 34, 35 + 01                       | **2**  | mapa zauzima velik dio mobilnog ekrana i natječe se s trenutnim zadatkom                   | karta je pomoćna tijekom inputa, primarna tek nakon odgovora                                                | u input fazi glavni zadatak vizualno dominantan                                    |
| **NAV-01**         | 01–37                             | **2**  | emoji/sistemski simboli u nav-u imaju neujednačen izgled i dostupnost                      | jedan vlastiti set ikona + tekstualni label + aktivno stanje                                                | isti izgled Android/iOS/desktop; accessibility name za svaki item                  |
| **NAV-02**         | 11–14, odluka D1                  | **3**  | Duell je najjači „još jedan krug“ mehanizam, ali je skriven                                | Duell u bottom nav umjesto Karte                                                                            | Duell dostupan jednim dodirom sa svih glavnih mobilnih zaslona                     |
| **FLOW-01**        | 01–02                             | **3**  | prvi korisnik mora prvo donijeti odluku prije nego što razumije mehaniku                   | samo jedna ključna rečenica iznad izbora; onboarding progresivno                                            | 5/5 testera vlastitim riječima objasni „rijedak odgovor = dalje“ prije prve vožnje |
| **FLOW-02**        | 08–10, 36                         | **3**  | završetak vožnje je 3+ zaslona dug, share i sljedeća radnja su zakopani                    | rezultat → share → nagrada → next actions → detalji                                                         | glavna vrijednost i sljedeća radnja unutar prvog viewporta                         |
| **DUEL-01**        | 12, 22, 23, 25                    | **3**  | korisnik mora razumjeti „random“, „open“, čekanje i novu potvrdu                           | jedan „Duell starten“; sustav bira način                                                                    | od tap-a do igre bez redundantne odluke                                            |
| **DUEL-02**        | 23–25                             | **3**  | „live“ duel djeluje mrtvo dok drugi igra cijeli blok                                       | online-online po rundama; jasna faza/runda; kratak polling/realtime                                         | drugi igrač uvijek vidi trenutnu rundu i zna kada je na redu                       |
| **DUEL-03**        | 24                                | **3**  | nakon završetka najistaknutiji gumb je povlačenje                                          | primarni status/next action; povlačenje kao sekundarna opcija                                               | nema destruktivnog CTA-a kao jedine/primarne akcije                                |
| **TEXT-01**        | 03, 09–16, 21–25, 31–32           | **3**  | čitanje usporava igru i razvodnjava hijerarhiju                                            | pravilo 1.7 + progressive disclosure                                                                        | nijedan informativni blok >12 riječi bez dokumentiranog razloga                    |
| **TEXT-02 NOVO**   | više zaslona                      | **2**  | ikona sama ponekad postaje nejasnija od kratke riječi                                      | ne skraćivati po svaku cijenu; tekstualni label za nepoznate ikone                                          | novi korisnik razumije kontrolu bez objašnjenja                                    |
| **A11Y-01**        | Claude mjerenja G1                | **3**  | dio teksta teško čitljiv slabovidnim/starijim korisnicima                                  | semantic color tokens s AA kombinacijama                                                                    | axe + ručna mjerenja; običan tekst ≥4,5:1                                          |
| **A11Y-02**        | G2                                | **2**  | sitne kontrole teško pogoditi                                                              | projektni standard ≥44×44 CSS px za glavne kontrole                                                         | automated hit-target audit + stvarni touch test                                    |
| **A11Y-03 NOVO**   | sticky nav + planirani sticky CTA | **3**  | fokus može završiti ispod fiksnog UI-a                                                     | obavezno testirati WCAG Focus Not Obscured                                                                  | tab kroz cijeli UI na 320/360; fokus nikad potpuno zaklonjen                       |
| **A11Y-04**        | dokument G5                       | **2**  | screen-reader struktura bez `h1` i pravilne hijerarhije                                    | jedan semantički H1 po prikazu                                                                              | heading outline logičan bez preskakanja                                            |
| **REGIO-01**       | 16,17,32                          | **3**  | korisniku se istodobno kaže besplatno i „uz Abo“                                           | globalno uskladiti s odlukom „kostenlos mit Konto“                                                          | grep svih Regio/Abo stringova + UX walkthrough                                     |
| **ABO-01**         | N1/F3                             | **3**  | nakon besplatnog Regio nije jasno što se zapravo plaća                                     | ne prodavati Abo dok vrijednosna ponuda nije odlučena                                                       | jedna jasna lista pogodnosti; bez kontradikcija                                    |
| **DELETE-01**      | 37                                | **1**  | sam flow je dobar; tekst je nužno duži                                                     | zadržati detalje jer je radnja nepovratna                                                                   | tekst eksplicitno kaže posljedice; cancel lakše dostupan                           |
| **SYSTEM-01 NOVO** | svi screenshotovi                 | **2**  | redizajn bez komponentnog sustava ponovno će stvoriti različite fontove, ikone, CTA stanja | tokens + component inventory prije širokog redizajna                                                        | jedna definicija za tip, boje, spacing, radius, hit area, focus, states            |

`MOB-02`, `NAV-01`, `TEXT-02`, `A11Y-03` i `SYSTEM-01` su moje stvarne dopune; ostalo uglavnom potvrđuje Claudeove nalaze. Claudeov Sprint 26 već dokazuje da je „Nächste Frage“ često ispod viewporta, a u Regio testu samo je jednom od šest pitanja bio vidljiv bez skrolanja.

Posebno za **pravilo 1.7**: Claudeov prvi prolaz procjenjuje oko 1570 → 530 riječi, a drugi prolaz predlaže dodatno smanjenje. Smjer je ispravan, ali „manje riječi“ ne smije postati metrika sama sebi. Tekst treba ostati kada objašnjava nepovratnu posljedicu, cijenu, privatnost, rok ili neuobičajenu kontrolu. To je već dobro ugrađeno u tvoje pravilo 1.7 i treba ga zadržati.

## Što već pokrivaju sprintovi 25–31 i što im treba dopisati

Ne preporučujem zamjenu Claudeova plana. Njegova osnovna struktura ima smisla: 25 uklanja kritične greške i tekstualne kontradikcije; 26 popravlja mobilni tok; 27 prvi dolazak; 28 kraj vožnje; 29 navigaciju i Duell; 30 pristupačnost i vizualnu dosljednost; 31 sekundarne stranice i nepregledane funkcije.

**Sprint 25 — zadržati.** Kritična greška O1 mora ostati prva. C1/C2/M2 moraju se riješiti kao jedna „post-save consistency“ greška, ne tri odvojena kozmetička popravka. Zadržati kompletan strogi text pass, ali prije svake izmjene koristiti pravilo „može li bez ovog teksta korisnik pogriješiti?“.

**Sprint 26 — proširiti.** Dodati `MOB-02`: safe area, stvarna visina bottom nav-a, sticky CTA sloj i obavezni `padding-bottom`. Dodati eksplicitnu matricu `320 / 360 / 380 / 414 px`, iPhone Safari + Android Chrome, otvorena tipkovnica, portrait i barem kontrolni landscape test. B3 ne smije završiti oznakom „vjerojatno“; Sprint 26 nije gotov dok se ne testira na stvarnom telefonu.

**Sprint 27 — zadržati, ali onboarding smanjiti.** Ne bih automatski radio „3 koraka + Los geht's“ kao modal ako se isto može postići jednom rečenicom i progresivnim otkrivanjem. Prvo testirati lakšu varijantu: **„Seltene Antworten bringen dich weiter.“** iznad stanica. Ako 21b pokaže da ljudi ne razumiju igru, tek onda dodati kratki first-run overlay. Sprint 27 već sadrži dobru odluku o prikazu rijetkosti odgovora.

**Sprint 28 — zadržati.** Novi redoslijed Tagesbilanza je ispravan. Preporučujem još strože: prvi viewport nakon završetka mora sadržavati **rezultat + Share + jednu sljedeću igračku radnju**, a ne račun, login, arhivu i duga objašnjenja. „Noch Lust?“ kao naslov nije nužan ako su CTA-i sami jasni.

**Sprint 29 — obavezno podijeliti na 29a i 29b.** Claude to i sam preporučuje jer trenutačni Sprint 29 kombinira informacijsku arhitekturu i promjenu serverskog modela duela. To su različiti rizici i ne trebaju biti jedan deployment.

**Sprint 30 — značajno dopuniti, ne stvarati novi „design system sprint“.** U postojeći Sprint 30 dodati dizajnerske tokene, jedinstveni icon set, sve interakcijske stateove i WCAG 2.2 dopune. Time se izbjegava moj raniji prijedlog zasebnog Sprinta 34, koji bi ovdje bio duplikat.

**Sprint 31 — zadržati.** Preuzimanje podataka, Paddle flow i admin ostaju stvarno neprovjereni. Ne označiti ih riješenima dok se funkcionalno ne prođu.

### Dopuna koju treba umetnuti u Sprint 26

md

Kopiraj

```md
## Dodatak — mobile viewport, safe area i tipkovnica

### Obavezni uređaji / širine
- 320 CSS px
- 360 CSS px
- 380 CSS px
- 414 CSS px
- najmanje jedan stvarni iPhone / Safari
- najmanje jedan stvarni Android / Chrome

### Fiksni elementi
Donja navigacija i sticky CTA ne smiju prekrivati sadržaj.

Glavni sadržaj mora imati donji razmak jednak najmanje:
visina bottom navigation + safe-area-inset-bottom.

Sticky „Nächste Frage“ / „Zur Tagesbilanz“ mora sjediti iznad bottom navigation,
nikada ispod nje.

### Tipkovnica
Kod otvorene virtualne tipkovnice:
- pitanje ostaje razumljivo,
- aktivno polje ostaje vidljivo,
- „Senden“ je dostupan,
- fokusirana kontrola nije zaklonjena,
- zatvaranje tipkovnice ne smije izazvati velik layout shift.

### DoD
Na svakoj ciljnoj širini nakon svakog pitanja korisnik može nastaviti bez
ručne korekcije skrola.

Nijedan zadnji element stranice nije zaklonjen donjom navigacijom.

Testirano na stvarnom iOS i Android uređaju.
```

### Dopuna koju treba umetnuti u Sprint 30

md

Kopiraj

```md
## Dodatak — UI foundation / design system

Prije vizualnog redizajna definirati semantičke tokene:

- color.background
- color.surface
- color.text.primary
- color.text.secondary
- color.action.primary
- color.action.destructive
- color.border
- color.focus
- spacing skala
- typography skala
- radius skala
- elevation
- hit target
- motion duration

Za zajedničke komponente definirati:
default / hover / focus / active / disabled / loading / error / success.

Obavezne komponente:
Button, IconButton, Input, Card, BottomNav, Header, Dialog,
Toast/Status, Tabs, Progress, EmptyState, ResultCard.

Emoji ne koristiti kao primarni trajni UI icon set.
Emoji mogu ostati unutar sadržaja igre gdje imaju semantički ili zabavni smisao.

WCAG 2.2 dodatno:
- Focus Not Obscured
- Dragging alternative
- Consistent Help
- Redundant Entry
- aria-live za rezultat vožnje
- prefers-reduced-motion za JS animacije

Projektni touch standard:
44 x 44 CSS px za većinu mobilnih kontrola.
Napomena: WCAG 2.2 AA minimum je 24 x 24 CSS px uz iznimke;
44 x 44 je projektni UX standard.
```

## Sprint dokumenti koji doista nedostaju

Nakon pregleda svega, ne vidim opravdanje za dodatne sprintove 33–36. Stvarno nedostaju **tri dokumenta**: `29a`, `29b` i `21b`; uz to je smislen unaprijed definirani Sprint 32 koji se pokreće samo ako 21b pronađe nove probleme. README već implicitno predviđa da nalazi 21b idu u Sprint 32.

### 29a_Sprint_NAVIGACIJA_I_STRUKTURA.md

md

Kopiraj

```md
# 29a — Navigacija, struktura i povijest

## Cilj

Učiniti glavne dijelove igre dostupnima tamo gdje ih korisnik očekuje,
bez promjene pravila Duella.

## Odluke

- Duell ulazi u donju navigaciju umjesto Karte.
- Karte prelazi u „Mein Spiel“.
- Fahrgast se dijeli na „Mein Spiel“ i „Konto“.

## Obuhvat

D1, D2, D4, J2, J8, L1, L2, L7 i pripadajuće tekstualne izmjene.

## Zadaci

1. Bottom navigation:
   Heute · Freunde · Duell · Reisen · Mehr.

2. Aktivno odredište mora biti vidljivo i semantički označeno.

3. Svaki glavni prikaz dobiva stabilan URL / history state.

4. Browser Back:
   prvo vraća prethodni prikaz unutar igre,
   ne izbacuje korisnika iz aplikacije.

5. „Mein Spiel“:
   Bilanz, Erfolge, Fahrtenbuch, Karte.

6. „Konto“:
   prijava, nadimak, Heimat, Abo, podaci, odjava.

7. Nakon prve prijave ili prije prve Freundesliga pozivnice:
   „Wie sollen dich deine Freunde sehen?“
   bez dodatnog objašnjenja ako nije potrebno.

8. Ne prikazivati Abo upsell kao prvu poruku nakon ulaska u ligu.

## Mobile zahtjevi

- nav target najmanje 44×44 CSS px,
- label ostaje vidljiv uz ikonu,
- respektirati safe-area-inset-bottom,
- nijedan sadržaj ne smije biti ispod nav-a,
- Duell dostupan jednim dodirom.

## DoD

- svih 5 nav odredišta radi,
- Back radi očekivano u najmanje 10 sekvenci navigacije,
- refresh zadržava smisleni prikaz,
- nema izgubljenog stanja vožnje,
- nema horizontalnog overflowa na 320–414 px,
- screen reader dobiva naziv i aktivno stanje nav stavke.

## Test

iOS Safari, Android Chrome, desktop.
Ručno: Heute → Duell → Freunde → Back → Back.
Ponoviti nakon refresh-a.
```

### 29b_Sprint_DUELL_V2.md

md

Kopiraj

```md
# 29b — Duell V2

## Cilj

Duell mora početi jednom odlukom i kod dva online igrača ponašati se kao
stvarni duel, bez dugog pasivnog čekanja.

## Odluke Kresimira

- jedan CTA: „Duell starten“
- ako su oba igrača online: igra po rundama
- ako protivnik nije online: asinkrono, rok 24 h
- tema koja je već ponuđena u istom duelu više se ne nudi
- koristiti 24 grupe Kataloga kao teme, kada sadržaj to dopušta

## Tok — online / online

1. Igrač A: Duell starten.
2. Match.
3. Runda 1: A igra 3 pitanja.
4. B dobiva istu rundu.
5. Oba vide rezultat runde.
6. Nastavlja se do Runde 5.

Ako jedan igrač ode:
duel prelazi u asinkroni način uz rok 24 h.

## Tok — asinkrono

Igrač igra svih 5 rundi.
Drugi dobiva izazov.
Prikaz:
„X fordert dich heraus · 15 Fragen“
Annehmen · Ablehnen
„noch 24 Std.“

## Tekst

Nema objašnjenja dva modela duela korisniku.

Čekanje:
„X spielt · Runde 2 von 5“

Odigrano:
„9 von 15 · X ist dran“

Kraj:
Revanche · Teilen
„X in Freundesliga einladen ›“

## Teme

Po duelu pamtiti sve ponuđene teme.
Ne nuditi ponovno.

Ako nema 15 različitih tema s ≥3 odobrena pitanja:
fallback pravilo mora biti eksplicitno dokumentirano prije implementacije.

„Regional“ se ne dodaje automatski dok Kresimir ne donese odluku.

## Status i polling/realtime

Status protivnika ažurirati dovoljno često da stranica ne djeluje mrtvo.
Svaka promjena runde mora biti vidljiva bez refresh-a korisnika.

## Prevencija grešaka

Nakon završetka izazova „Zurückziehen“ nije primarni CTA.

Ako korisnik odbije:
„Du hast abgelehnt.“

Izazivač vidi:
„X hat abgelehnt.“

## DoD

- jedan CTA pokreće duel,
- nema redundantnog „Mitspielen?“ neposredno nakon „Duell starten“,
- online igrači izmjenjuju runde,
- asinkroni tok radi nakon zatvaranja preglednika,
- teme se ne ponavljaju prema definiranom pravilu,
- korisnik uvijek zna tko je na redu,
- svi statusi rade nakon refresh-a,
- nema duplih duela zbog dvostrukog tapa.

## Testovi

- dva online igrača,
- jedan ode usred druge runde,
- protivnik offline,
- izazov odbijen,
- revanche,
- timeout 24 h,
- refresh tijekom čekanja,
- spora mreža,
- dvostruki tap na Duell starten.
```

### 21b_Sprint_TEST_STVARNI_KORISNICI_I_NJEMACKI.md

md

Kopiraj

```md
# 21b — Test sa stvarnim korisnicima i njemački tekstovi

## Preduvjet

Sprintovi 25–30 završeni i ponovno testirani.
Sprint 31 može teći paralelno ako ne mijenja glavne tokove.

## Cilj

Provjeriti ono što heuristička analiza i screenshotovi ne mogu potvrditi:
razumijevanje, očekivanja, mobilnu ergonomiju i prirodnost njemačkog jezika.

## Sudionici

Prvi krug: najmanje 5 reprezentativnih korisnika.

Po mogućnosti kombinirati:
- nove korisnike,
- osobu 50+,
- manje tehnički iskusnog korisnika,
- korisnika koji pretežno koristi mobitel.

Ako se pokažu ozbiljni problemi:
ispraviti ih i provesti drugi manji krug.

## Pravilo moderatora

Dati zadatak, ne objašnjavati kako ga napraviti.

Bilježiti:
- je li zadatak završen,
- gdje je korisnik zastao,
- pogrešne dodire,
- vraćanje,
- traženje pomoći,
- komentar korisnika.

## Zadaci

1. Prvi put otvoriti Wie weit? i objasniti kako igra radi.
2. Pokrenuti i završiti dnevnu vožnju.
3. Nastaviti nakon odgovora bez pomoći.
4. Nakon vožnje pronaći što može dalje raditi.
5. Pokrenuti Duell.
6. Prihvatiti Freundesliga pozivnicu.
7. Pronaći vlastitu statistiku.
8. Pronaći upravljanje računom.
9. Objasniti što Regio košta.
10. Objasniti što Abo nudi.
11. Pronaći kako obrisati podatke, ali ne potvrditi brisanje.

## Posebni mobile test

Na stvarnom telefonu:
- 360–390 px približna klasa,
- virtualna tipkovnica otvorena,
- jedna ruka,
- pitanje → unos → odgovor → Nächste Frage.

Moderator bilježi svaki trenutak kad korisnik mora:
- ručno popravljati scroll,
- zatvarati tipkovnicu radi CTA-a,
- pomicati ekran da pronađe radnju.

## Njemački native review

Izvorni govornik pregledava:
- sve CTA-e,
- sistemske poruke,
- Duell,
- Tagesbilanz,
- Abo,
- brisanje,
- Freundesliga pozivnicu.

Cilj nije „ljepši njemački“ nego:
kratko, prirodno i jednoznačno.

## Kriteriji

Kritični zadaci moraju biti završivi bez moderatorske pomoći.

Ako 2 ili više od 5 korisnika zapnu na istom mjestu:
otvoriti nalaz.

Ako korisnik razumije radnju tek nakon čitanja dugog odlomka:
pokušati zamijeniti odlomak boljim rasporedom ili kraćim labelom.

## Isporuka

Za svaki nalaz:
ID · zadatak · korisnik · dokaz · težina 0–4 · preporuka.

Novi problemi idu u Sprint 32.
```

### 32_Sprint_ZAVRSNA_UX_KOREKCIJA_I_ACCEPTANCE.md

md

Kopiraj

```md
# 32 — Završna UX korekcija i acceptance

## Kada se pokreće

Tek nakon 21b.
Ne puni se unaprijed problemima koje već pokrivaju 25–31.

## Cilj

Popraviti samo potvrđene nove probleme iz stvarnih korisničkih testova
i provesti završni UI/UX acceptance prije Sprinta 07/08.

## Ulaz

- nalazi 21b,
- rezultati stvarnih mobilnih testova,
- native German review,
- otvoreni P2/P3 problemi iz 25–31.

## Pravilo

Ne uvoditi novi redizajn u ovom sprintu.
Ovo je stabilizacija.

## Obavezni završni walkthrough

Guest:
prvi dolazak → vožnja → Tagesbilanz → Duell → share.

Account:
login → Regio → Freundesliga → Mein Spiel → Konto.

Social:
pozivnica → ulazak → vožnja → Duell.

Safety:
odjava → brisanje → otkaz Abo.

## Release gate

NO-GO ako postoji:
- bilo koji severity 4,
- neodobren severity 3 u glavnom toku,
- poznati gubitak stanja/podataka,
- neprohodan mobile flow,
- kritična Abo/Regio kontradikcija,
- poznati ozbiljan accessibility problem.

## Rezultat

GO / NO-GO dokument s:
- otvorenim nalazima,
- prihvaćenim iznimkama,
- dokazima testova,
- verzijom builda.
```

## Preporučeni redoslijed i završni kriterij

Konačan redoslijed koji smatram najboljim nakon pregleda svih materijala je:

**25 → 26 → 27 → 28 → 29a → 29b → 30 → 31 → 21b → 32 → 07 → 08.**

To je vrlo blizu tvojoj i Claudeovoj postojećoj odluci; jedina strukturna promjena je razdvajanje 29, formaliziranje 21b i dodavanje stvarnog završnog acceptance sprinta 32. Odluke da Duell ide u donju navigaciju, da postoji jedan „Duell starten“, da se tipka tijekom 5 s čitanja, da se pokaže rijetkost odgovora, da je Regio besplatan uz račun te da online duel ide po rundama sve su dobro usklađene s problemima koje baseline pokazuje.

Najvažnija preporuka za sam redizajn je da se **ne radi zaseban „veliki vizualni makeover“ prije nego što su 25–29 završeni**. Trenutačni najveći problemi nisu prvenstveno boje i estetika, nego slijed radnji, previše teksta, mobilni viewport, položaj CTA-a, konzistentnost podataka i informacijska arhitektura. Vizualni redizajn treba ući kroz prošireni Sprint 30 kao dizajnerski sustav koji zatim ujednačuje već popravljene tokove.

Na mobilnom zaslonu bih kao projektno pravilo usvojio ovo: **u svakom trenutku mora biti jasno što je glavna radnja, ona mora biti dohvatljiva bez preciznog gađanja i ne smije nestati iza karte, tipkovnice ili donje navigacije**. WCAG 2.2 zahtijeva i da fokusirana komponenta ne bude potpuno zaklonjena sadržajem koji je autor postavio preko nje, što je posebno relevantno kad uvedete sticky CTA iznad bottom navigationa.

A za tekst bih zadržao tvoje najjače pravilo gotovo doslovno: **svaka riječ mora opravdati mjesto**. Samo bih dodao zaštitnu rečenicu: *„Ako uklanjanje teksta povećava mogućnost pogreške, nejasnoće ili nepovratne štete, tekst ostaje.“* Time pravilo 1.7 ostaje agresivno prema suvišnom tekstu, ali ne pretvara minimalizam u cilj koji bi smanjio uporabljivost.


