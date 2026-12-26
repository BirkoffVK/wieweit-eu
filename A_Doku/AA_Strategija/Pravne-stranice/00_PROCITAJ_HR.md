# Pravne stranice – stanje i otvoreno (24. 12. 2026)

**Nacrt, nije pravni savjet.** Prije objave treba pregled odvjetnika. Ništa nije ugrađeno ni objavljeno.
Službeni jezik je engleski (odluka Kresimira 24. 12. 2026), prijevodi uz ogradu. Mjesta u [[…]] treba popuniti.

Svaka stranica postoji u `en/`, `de/` i `hr/`. Za pregled: `UPIT_ZA_GEMINI_I_CHATGPT.md` + tri datoteke `ZA-PREGLED_*.md` (sve stranice jednog jezika; nakon izmjena složiti ponovno).

Redoslijed (Kresimir 24. 12.): Claude piše i prevodi → Gemini i ChatGPT pregledaju → ispravci → svi ostali jezici igre → ugradnja → objava.

| Datoteka | Stranica |
|---|---|
| `01_Legal-notice.md` | Impressum |
| `02_Terms-of-use.md` | uvjeti korištenja (nova stranica) |
| `03_Privacy-policy.md` | Datenschutz |
| `04_Refund-policy.md` | povrat novca (nova stranica) |
| `05_Pricing.md` | javni cjenik (nova stranica; Paddle ga traži za odobrenje domene) |

## Jezik – zašto ograda ima iznimku za potrošače
Kammergericht Berlin (5 U 156/14, 2016., WhatsApp) smatra uvjete samo na engleskom za njemačke potrošače nevaljanima. Zato: engleski je
službeni, ali potrošač se smije pozvati na verziju na svom jeziku ako je za njega povoljnija. **Njemačka verzija mora postojati od prvog dana i
biti pažljivo prevedena**; za svaki jezik na kojem igru aktivno nudimo treba i prijevod uvjeta.

## Podaci (24. 12. 2026, iz Kresimirovih dokumenata)
Ime, dabrory.games, adresa, USt-IdNr. i poslovni telefon +49 163 7287284 upisani su u nacrte (jedini telefon koji se objavljuje). Steuernummer, IdNr., privatni telefon, datum rođenja i podaci o obitelji namjerno **nisu** nigdje upisani.
Zoho: MX zapisi domene su `zoho.eu`, dakle EU podatkovni centar. Nadzorno tijelo: Baden-Württemberg.
Kućna adresa je javna – prihvaćeno (Kresimir 24. 12.). Otvoreno:
W-IdNr. ako je dodijeljen; licence tekstova kolodvora.

## Odluke (Kresimir 24. 12. 2026: O3 promijenjen na 12 mjeseci, na ostale nije imao primjedbi)
| # | Pitanje | U nacrtu |
|---|---|---|
| O1 | povrat u prvih 14 dana bez razloga, i ako je pretplata korištena | da |
| O2 | dob: račun tek od 16 godina, i u Family; mlađi igraju kao gost (Kresimir 24. 12., zamjenjuje „uz dopuštenje roditelja“) | da |
| O3 | brisanje gostiju bez aktivnosti | nakon 12 mjeseci (Kresimir 24. 12.) |
| O4 | čuvanje zapisa o blokadi | 12 mjeseci nakon isteka |

## Što u igri još nedostaje da tekst bude istinit
- **napredak u Učenju na računu** (P3e iz Sprinta 52, nikad napravljeno; sada samo `localStorage`) – tekst već kaže da je na računu
- `paddle_events`: brisanje 3 godine nakon kraja godine u kojoj pretplata završi (rok provjeriti s poreznim savjetnikom)
- podnožje: „Prototyp“ maknuti prije otvaranja; adrese stranica u tekstu su `/terms/`, `/refunds/`, `/privacy/` (sada postoji samo `/datenschutz/`)
- stranice uvjeta, povrata i cjenika te poveznice u podnožju (igra i Worker)
- rečenica s poveznicom na uvjete i privatnost pri prvom pokretanju i pri prijavi
- automatsko brisanje starih gostiju (O3) i starih zapisa (O4)
- `paddle_events` nema vezu na igrača: sadržaj ostaje i nakon brisanja računa – odrediti rok i očistiti
- gumb „Vertrag widerrufen“ (§ 356a BGB, obvezan od 19. 6. 2026.): Paddle ga ima u svom portalu; treba jasna poveznica u igri – tko ga mora
  imati kad je prodavatelj Paddle, pita se odvjetnika
- brisanje računa: dok platitelj ima pretplatu, gumb ne briše, nego upućuje na otkaz i na brisanje nakon kraja plaćenog razdoblja ili e-poštom (uvjeti, točka 7)
- prijava s Appleom je u tekstu (Kresimir 24. 12.) – mora biti uključena prije objave stranica; Cloudflare Web Analytics samo ako se uključi

## Provjeriti s pružateljima
Ugovori o obradi podataka (AVV / DPA) sa Supabase, Cloudflare, Scaleway i Zoho – sklopljeni i spremljeni.

## Povrat novca (Kresimir 24. 12. 2026)
Povrat ide preko Paddlea na izvorni način plaćanja. Platitelj ne može izbrisati račun gumbom dok pretplata traje; ranije brisanje e-poštom = povrat neiskorištenog vremena. Mi blokiramo dulje od 7 dana, izbrišemo
račun ili bitno smanjimo plaćeno: neiskorišteni dio se vraća. Puni povrat u 14 dana ostaje. Paddle vraća karticu do 120, a PayPal do 179 dana od uplate
(https://www.paddle.com/help/manage/your-customers/how-do-i-issue-refunds); nakon toga naš povrat ide doznakom. To ne piše u tekstu za igrače.

## Posebna pravila po zemljama (Kresimir 24. 12. 2026)
Sve iznimke su zajedno u točki 15 uvjeta; zaštita podataka i povrat samo upućuju na nju. Što igra mora raditi da tekst bude istinit:
- dob: kod otvaranja računa jasno „od 16 godina“ (i kod poziva u Family); račun mlađeg igrača briše se iz admina
- Québec: francuski uvjeti prikazani prvi, drugi jezik tek nakon izričitog izbora
- Argentina: gumb za odustanak i gumb za otkazivanje lako dostupni, bez dodatnih koraka
- Kalifornija: zaseban pristanak na automatsko produljenje, godišnji podsjetnik, obavijest o promjeni cijene 7–30 dana prije. Paddle sam pokazuje pristanak (samo Kalifornija) i šalje podsjetnik za pretplate od 6 mjeseci nadalje (Kalifornija i još 10 saveznih država, EU, UK); mjesečne pretplate dulje od godine dana ne pokriva – naš podsjetnik treba najkasnije 12 mjeseci nakon prve prodaje
- Brazil: zatvoren kao i UK (24. 12., igra se ondje ne nudi). Zakon ECA Digital (15.211/2025, vrijedi od 17. 3. 2026.) vrijedi i za besplatne igre kojima mogu pristupiti maloljetnici, i za strane pružatelje: čl. 40 traži pravnog zastupnika u Brazilu za svakog pružatelja (bez praga korisnika), a to nemamo. Ispravak 24. 12. nakon čitanja teksta zakona: zabrana same izjave o dobi (čl. 9) vrijedi samo za sadržaj neprimjeren mlađima od 18, ne za igru poput naše; za nas bi vrijedili čl. 8, 10 i 14 (iskustvo primjereno dobi) i čl. 21 (igre s kontaktom među igračima). Kresimir 24. 12.: za početak bez Brazila.
- Australija: nova pravila za pretplate od 1. 7. 2027.
Izvori rokova: Argentina Ley 24.240 čl. 34, Kolumbija Ley 1480 čl. 47, Meksiko LFPC čl. 56, Čile SERNAC, Brazil CDC čl. 49. Švicarska nema opće pravo na odustanak (SECO).

## ChatGPT-ov pregled (24. 12. 2026) – uneseno
Rok od 14 dana veže se uz zahtjev; učinak punog i djelomičnog povrata (D3); blokada = povrat za dane blokade, brisanje ili trajna blokada = ostatak razdoblja;
brisanjem računa ne gubi se povrat u 14 dana; potvrda dobi i kod Familyja; Njemačka: produljena godišnja pretplata otkaziva uz mjesec dana (§ 309 br. 9 BGB);
UK: zatvoreno 24. 12. (igra se ondje ne nudi); Québec i za povezane stranice; Latinska Amerika: rokovi imaju vlastite uvjete.
Nije uneseno: rečenica o zatvorenoj prodaji u Brazilu (to pokazuje igra, uvjeti se ne bi morali mijenjati i prevoditi pri otvaranju).
Obavijest o promjeni cijene slati točno 30 dana prije (Kalifornija dopušta 7–30, mi obećavamo najmanje 30).

## Odluke bez odvjetnika (24. 12. 2026, Kresimir: Geminijev pristup + „u dvojbi uvijek u korist igrača“)
Najbolja procjena prema zakonu, ne jamstvo. Uneseno u en/de/hr.
1. Jezik (13): ostaje. Igrač se smije pozvati na povoljniji prijevod.
2. Otkaz i odustanak: vlastita stranica bez prijave, poveznica na dnu svake stranice (§ 312k, § 356a BGB). Sama poveznica na Paddle nije dovoljna (LG München I, 12. 1. 2026, 3 HK O 13796/24). Potvrda e-poštom odmah, s datumom i satom (iznimka od pravila „e-pošta samo za kod“). U zaštiti podataka novi redak „Obrazac za otkazivanje ili odustanak“.
3. Godišnje produljenje: opće pravilo u točki 6 za sve zemlje – nakon produljenja otkaz uz mjesec dana i povrat ostatka (§ 309 br. 9 BGB). Zamjenjuje iznimku za Njemačku u točki 15.
4. Brisanje računa dok platitelj ima pretplatu: gumb u igri ne briše; najprije otkaz, brisanje kad plaćeno razdoblje završi. Zahtjev e-poštom za ranije brisanje: brišemo u 30 dana i vraćamo neiskorišteno vrijeme (zamjenjuje odluku „bez povrata“).
5. Dob 16: ostaje.
6. Cijena aktivne pretplate samo uz pristanak; bez pristanka pretplata završava na kraju plaćenog razdoblja (KG Berlin 23 U 15/22, 23 U 112/22). Promjena uvjeta bez pristanka: stari uvjeti do kraja plaćenog razdoblja. Odgovornost (10): ostaje.
7. Blokada: o mjeri odlučuje čovjek, obavijest u igri (i gostu).
8. Rokovi čuvanja: ostaju.
9. **Ujedinjeno Kraljevstvo zatvoreno:** igra se ondje ne nudi (točka 15), jer čl. 27 UK GDPR traži predstavnika; iznimka za „povremenu“ obradu ne pokriva igru s računima. Igra mora zatvoriti pristup posjetiteljima iz UK-a. Paddle (London) ostaje prodavatelj. **Brazil zatvoren** na isti način (ECA Digital; vidi „Posebna pravila po zemljama“).
10. Mirenje (§ 36 VSBG): ostaje.

## Pitanja za odvjetnika (ako ga jednom bude)
Njemačka: produljenje godišnje pretplate · § 312k i § 356a BGB (gumb za otkaz i odustanak) kad je prodavatelj Paddle · Točka 15 (zemlje) · predstavnik u UK-u prema čl. 27 UK GDPR · Smijemo li ne vratiti ostatak kad igrač sam izbriše račun (Terms 7) · Jezična odredba (Terms 13) · dob i maloljetnici · odgovornost (Terms 10) · promjena cijene (Terms 6) · Widerruf uz Paddle ·
rokovi čuvanja · blokada igrača (`45-02c2`) · sudjelovanje u VSBG-postupku.

## Dopuna nakon provjere igre (Sprint 105, 24. 12. 2026)
U sve tri verzije ispravljeno: proba otključava i sve stanice Učenja; IP adresa se sprema uz sesiju prijave; zapis o prikazanoj verziji uvjeta (čeka
Kresimirovu potvrdu, D1); Paddle se povezuje i na stranici cijena i kod aktivne pretplate; zapisi o povratima imaju isti rok kao Paddleove obavijesti.
Za odvjetnika / Paddle: hoće li Paddle provesti naš povrat u 14 dana i kad je pretplata korištena; je li Paddleov portal dovoljan za § 356a BGB.

## Ispravci nakon provjere prijevoda (24. 12. 2026, Kresimir odobrio)
Neovisna provjera prijevoda našla je nejasna mjesta u izvornim tekstovima; smisao se ne mijenja. U en, de i hr:
- Povrat u 14 dana: svugdje piše da povrat **možeš zatražiti** 14 dana od prve uplate (prije se moglo čitati kao rok isplate).
- Uvjeti 6: „ovi uvjeti korištenja“ (da se ne miješa s Paddleovim uvjetima); otkaz preko poveznice na dnu stranice „(bez prijave)“.
- de: „Arbeitstage“ umjesto „Werktage“, „Probe“ umjesto „Probezeit“, „Abschnitt 7“, „eines Elternteils“, „rechtliche Verpflichtungen“, Paddle kao „Vertragspartner für den Kauf (Merchant of Record)“; Australija: „Vertrag beenden“ na oba mjesta.
- hr: „privola“ (GDPR) umjesto „pristanak“, „znatan nedostatak“ i „raskinuti ugovor“ (Australija), „koji posluje pod nazivom“, FDPIC, „nadležnom za mjesto u kojem živiš“, Paddle kao „trgovac koji prodaje u svoje ime“, poveznica „Pravila o zaštiti podataka“.
- Zaštita podataka, redak o obrascu za otkaz ili odustanak: dodano „razlog ako ga navedeš“ te „jezik i vremenska zona“ (igra to sprema, 105-10). Isti dodatak ide u svih 36 prijevoda.
