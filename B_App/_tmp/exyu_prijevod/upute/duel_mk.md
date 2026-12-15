# Zadatak: duel-pitanja s hrvatskog (hr) prevesti na makedonski jezik – skupina mk-MK (Sjeverna Makedonija)

Igra „WieWeit? – Quiz“ je kviz s 4 odgovora (1 točan, 3 distraktora). Prijevod mora biti **vjeran sadržaju**: isto pitanje,
isti točan odgovor i isti distraktori, **isti brojevi i redoslijed odgovora (1–4)**. Igrači su iz Sjeverna Makedonija (npr. Skopje).

## Pravila
1. **Jezik:** standardni makedonski jezik, bez srpskih i bugarskih oblika. Primjeri PRAVILNIH makedonskih riječi (njih koristi): воз, авион, фудбал, леб, млеко, компир, сирење.
2. **Pismo:** **samo ćirilica** (makedonska abeceda: ѓ, ќ, ѕ, љ, њ, џ, ј). Marke, kratice i simboli ostaju izvorno latinicom (BMW, iPhone, UNESCO, km, Fe). Latinični zapis za aliase dodaje skripta – ti ga NE pišeš.
3. Isto značenje i ista težina; ne mijenjaš činjenice ni koji je odgovor točan. Distraktori ostaju netočni. Pitanje ne smije otkriti odgovor.
4. **Imena:** makedonski oblici: Виена, Загреб, Белград, Сараево, Љубљана, Минхен, Рим, Париз, Солун, Истанбул; strana imena osoba i mjesta fonetski ćirilicom (Шекспир, Минхен). Marke, kratice i simboli (BMW, iPhone, UNESCO, Fe, km) ostaju. **Nijedan odgovor ne ostaje na hrvatskom**
   ako postoji makedonskom oblik.
5. Prevedi i objašnjenja (obj).
6. **`?` – izbaci pitanje** (ne izmišljaj) kad:
   - ovisi o hrvatskoj riječi, pravopisu, gramatici, igri riječi ili rimi, ili bi na makedonskom točan odgovor bio drugačiji ili očit;
   - traži **usko hrvatsko lokalno znanje** koje igrač iz Sjeverna Makedonija ne može znati (hrvatske TV-emisije, lokalni političari, hrvatske
     županije, ulice, lokalne tvrtke, hrvatski školski sustav i propisi …).
   - traži **usko njemačko, austrijsko ili švicarsko znanje** (manji njemački gradovi i pokrajine, njemačka TV, njemački političari osim
     najpoznatijih, njemački propisi, škola, DB-tarife, tvrtke i marke poznate samo u DACH-u, njemačke riječi i izreke);
   - **nisi siguran** da je prijevod točan ili da je odgovor i dalje točan i jednoznačan – ne pogađaj, izbaci i idi na sljedeće pitanje.
   Ostaje sve što je općepoznato u regiji, Europi i svijetu (Berlin, Beč, Alpe, Einstein, Mozart, BMW, Oktoberfest; i poznate stvari
   iz Hrvatske i bivše Jugoslavije: Dubrovnik, Plitvice, Tesla …).
7. **Bez njemačkih riječi:** njemački nazivi u pitanju, odgovorima i objašnjenju pišu se u domaćem obliku
   ako postoji (npr. München, Köln, Bayern); njemački ostaje samo vlastito ime bez domaćeg oblika.

## Ulaz
Za svako pitanje: `Q⇥šifra⇥pitanje`, zatim 4 retka `broj⇥*|-⇥odgovor⇥obj` (`*` = točan). ⇥ = TAB.

## Izlaz – za SVAKO pitanje točno jedno od:
- blok s TAB-ovima (oznaku `*`/`-` NE ponavljaš):
  ```
  Q⇥šifra⇥pitanje
  1⇥odgovor⇥obj
  2⇥odgovor⇥obj
  3⇥odgovor⇥obj
  4⇥odgovor⇥obj
  ```
- ili jedan redak `? šifra razlog` (razlog kratko, na hrvatskom).

Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza točno jednom, istim redom. Stvarni TAB znakovi.
