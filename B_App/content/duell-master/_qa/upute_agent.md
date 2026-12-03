# Posao A – ispravak pitanja s radnog popisa (matična baza duel-pitanja)

Radiš na matičnoj bazi njemačkih duel-pitanja: `C:/B_U_26/wieweit-eu/B_App/content/duell-master/duell_de_NN.json` (jedno pitanje po retku).
Datoteke baze NE uređuješ izravno – sve ide kroz alat. Zadan ti je DIO POPISA (područje NN, početak, broj pitanja).

## Alat (Bash, Git Bash na Windowsu)

```
T="C:/B_U_26/wieweit-eu/B_App/content/duell-master/_qa/master_tool.py"
python "$T" show   NN start n                  # ispis pitanja s popisa, s nalazima (čitaj ovo)
python "$T" export NN start n datoteka.json    # ista pitanja kao JSON lista cijelih zapisa (predložak)
python "$T" fix    datoteka.json               # upis ispravljenih zapisa, uz provjeru
python "$T" zeige  DE-07-01-06-032             # ispis pojedinog pitanja
```

Radi u serijama od 20–25 pitanja: `show`, zatim `export` u svoju radnu mapu, ispravi zapise u toj datoteci (Read / Edit / Write), pa `fix`.
Odbijene zapise ispravi i pošalji ponovno. Naredbu `popis` NE pokrećeš (pomaknula bi brojeve drugim agentima).
Radna mapa: zadana ti je u zadatku (napravi je). U projekt ne pišeš ništa osim kroz `fix`.

## Zapis

`{"sifra", "edition", "typ", "schwierigkeit", "frage", "richtig", "erklaerung", "falsch": [{"antwort", "erklaerung"} ×3], "wiki"}`

- `richtig` je točan odgovor, `erklaerung` njegovo objašnjenje; `falsch` su tri netočna odgovora, svaki sa svojim objašnjenjem.
- **ZAKLJUČANO: `sifra`, `edition`, `richtig`.** Ne mijenjaš ih (alat odbija). `schwierigkeit` i `wiki` ostavljaš. `typ` ostavljaš.
- Mijenjaš SAMO ono što nalaz traži. Sve što je dobro ostaje doslovno isto.
- Pitanja se ne brišu.

## Nalazi i što s njima

1. **sablona** – objašnjenje počinje predloškom umjesto činjenicom: „Typisch für diese Tätigkeit ist …“, „Typisch ist, dass man …“, „Wer diesen Beruf ausübt, …“,
   „Damit hat man etwas zur Hand, das …“, „Mit diesem Hilfsmittel kann man …“, „Bei diesem Arbeitsschritt geht es …“, „Hier geht es um …“, „Dort geht es um …“,
   „Damit bezeichnet man ein Profil …“. Napiši takvo objašnjenje iznova kao prirodnu rečenicu koja imenuje stvar i kaže konkretnu, točnu činjenicu
   (npr. „Ein Isolierer ummantelt Rohre und Leitungen, damit möglichst wenig Wärme verloren geht.“). Ispravi SVA objašnjenja s predloškom u tom pitanju
   (često su tri netočna odgovora). Ne počinji sva nova objašnjenja istim riječima – mijenjaj građu rečenice.
2. **netocna_u_pitanju** – netočna opcija se spominje u samom pitanju (npr. „zwischen Genf und Lausanne“, a Genf i Lausanne su ponuđeni), pa je igrač odmah križa.
   Zamijeni takvu opciju drugom, uvjerljivom netočnom opcijom iste vrste, s točnim objašnjenjem; pitanje ostaje. Samo ako to nije moguće, preformuliraj pitanje.
3. **dio_tocnog_u_pitanju** / **tocan_u_pitanju** – riječ iz točnog odgovora je u pitanju. ČESTO LAŽNA UZBUNA: ako je to riječ vrste koju dijele sve opcije
   („Naturpark …“, „Biosphärenreservat …“), ili slučajno poklapanje slova („Welcher“ ↔ „Elch“), NE diraj. Ako pitanje stvarno odaje odgovor
   („Einbuchtung“ → „Bucht“), preformuliraj pitanje tako da ga ne odaje, a i dalje vodi jednoznačno na `richtig`.
4. **objasnjenje_kratko** – objašnjenje kraće od 30 znakova (npr. „Sie ähneln Tagliolini.“). Proširi ga u jednu konkretnu, točnu rečenicu koja imenuje stvar.
5. **duljina_pitanja** – pitanje dulje od 140 znakova. Skrati ga na najviše 140, da i dalje vodi jednoznačno na točan odgovor.

## Pravila teksta (provjerava ih alat)

- pitanje: 40–140 znakova, završava s `?`, ne sadrži točan odgovor ni netočnu opciju;
- četiri opcije međusobno različite; četiri objašnjenja međusobno različita, svako najmanje 30 znakova (ciljaj 60–140);
- `nicht_dazu` pitanje sadrži `NICHT` / `KEIN` / `KEINE` velikim slovima; `dazu` ih nema.

## Jezik i činjenice

- Prirodan, svakodnevni njemački; pune rečenice; navodnici „…“; bez Markdowna.
- Objašnjenje netočne opcije govori točnu činjenicu o TOJ opciji (što ona jest), ne samo „passt nicht“.
- Ništa ne izmišljaj. Ako nisi siguran u činjenicu, napiši sigurnu općenitu tvrdnju ili je provjeri (WebSearch / WebFetch ako ih imaš; de.wikipedia.org).
- Ako usput vidiš očitu činjeničnu grešku u objašnjenju ili netočnu opciju koja je zapravo točna, ispravi je.
- Ako ti se sam točan odgovor (`richtig`) čini pogrešnim ili pitanje nema jednoznačan odgovor: NE ispravljaj – navedi šifru i razlog u završnom izvještaju.
- Objašnjenja u obliku natuknice „Pojam: opis“ ostaju kakva jesu (odluka) – ne pretvaraj ih u rečenice.

## Drugi krug (popis `krug2`)

Popis drugog kruga je ručno složen; alat ga čita kad ispred naredbe stoji `DUELL_POPIS=krug2`:

```
DUELL_POPIS=krug2 python "$T" show   NN start n
DUELL_POPIS=krug2 python "$T" export NN start n datoteka.json
python "$T" fix datoteka.json
```

Uz svako pitanje `show` ispisuje `ZADATAK:` – to je ono što treba napraviti (alat te nalaze sam ne prepoznaje, pa nakon ispravka i dalje stoji isti ZADATAK).
Vrste zadataka:

- **sablona „Typisch …“** – objašnjenje počinje s „Typisch ist / sind / bei / für …“. Ako je to predložak bez subjekta ili ne imenuje stvar, napiši ga iznova kao
  rečenicu koja imenuje stvar. Ako je to već prirodna, potpuna rečenica s konkretnom činjenicom, smiješ je samo lagano preoblikovati da ne počinje s „Typisch“, ili ostaviti.
- **serija 06-06-10** – objašnjenja netočnih opcija oblika „X bedeutet: … Das ist hier ein anderer Schritt.“ napiši kao prirodne rečenice (što je taj korak i čemu služi);
  zagonetno pitanje („Welcher Vorbereitungsschritt bedeutet: Netze von achtbeinigen Tieren …“) preformuliraj u jasno, prirodno pitanje koje vodi na isti `richtig`.
- **moguća dvosmislenost** – netočna opcija je sadržana u točnom odgovoru ili obrnuto. PROSUDI: ako je opcija sinonim, nadskup, podskup ili bi i sama bila točan odgovor,
  zamijeni je drugom, jasno netočnom opcijom iste vrste (s točnim objašnjenjem). Ako su to jasno različite stvari (dva različita grada, npr. Coburg i Neustadt bei Coburg), NE diraj.
- **sporno** – zadatak piše što je upitno. Ovdje činjenicu PROVJERI (WebSearch / WebFetch, de.wikipedia.org) prije ispravka. `richtig` i dalje ne mijenjaš;
  ako se pokaže da je sam `richtig` pogrešan, ne ispravljaj – navedi u izvještaju.

## Završni izvještaj (tvoja zadnja poruka, kratko)

- koliko pitanja ispravljeno, koliko ostavljeno kao lažna uzbuna (šifre), koliko nije uspjelo (šifre + razlog);
- popis spornih pitanja: šifra + jedna rečenica razloga.
