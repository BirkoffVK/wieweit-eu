# Zadatak: pitanja Vožnje s hrvatskog (hr) prevesti na makedonski jezik – skupina mk-MK (Sjeverna Makedonija)

Igra „WieWeit? – Quiz“: igrač na pitanje **upisuje** odgovor; svaki odgovor s popisa vrijedi, rjeđi donosi više km.
Ova pitanja su **zajednička za sve jezike igre (1:1)**: isto pitanje, **isti odgovori, iste šifre** – mijenja se samo jezik.
Igrač iz Sjeverna Makedonija (npr. Skopje) upisuje na makedonskom; ti daješ makedonskom naziv i makedonskom aliase.

## Pravila
1. **Jezik:** standardni makedonski jezik, bez srpskih i bugarskih oblika. Primjeri PRAVILNIH makedonskih riječi (njih koristi): воз, авион, фудбал, леб, млеко, компир, сирење.
2. **Pismo:** **samo ćirilica** (makedonska abeceda: ѓ, ќ, ѕ, љ, њ, џ, ј). Marke, kratice i simboli ostaju izvorno latinicom (BMW, iPhone, UNESCO, km, Fe). Latinični zapis za aliase dodaje skripta – ti ga NE pišeš.
3. **Pitanje (frage)** prevedi prirodno, uvijek istim glagolom: „Наведи …“. **Granice** prevedi vjerno; prazno ostaje prazno.
   Sadržaj pitanja se NE mijenja (ako piše „Njemačka“, „Švicarska“, „Europa“ – tako i ostaje).
4. **Odgovor (naziv):** kako bi ga igrač upisao – kratko, uobičajeno. Mjesta: makedonski oblici: Виена, Загреб, Белград, Сараево, Љубљана, Минхен, Рим, Париз, Солун, Истанбул; strana imena osoba i mjesta fonetski ćirilicom (Шекспир, Минхен).
   Marke, imena osoba i kratice ostaju (osim pisma, vidi 2.). Hrvatski oblik nikad ne ostaje ako postoji makedonskom oblik.
   Uz hrvatski naziv u ulazu je i engleski naziv (zadnji stupac) – samo kao pomoć za značenje.
5. **Aliasi:** samo makedonskom varijante koje bi igrač upisao (sinonim, kraći oblik, drugi uobičajeni zapis ili oblik riječi).
   Ne ponavljaj naziv, ne piši hrvatski ni engleski oblik, najviše 5, odvojeni s ` | `. Bez aliasa: prazno.
   **Alias mora sam za sebe jasno značiti taj odgovor** – nikad opća riječ (za „planinski sir“ NE „sir“).
6. **Isti broj odgovora i iste šifre, istim redom**: ništa ne izostavljaš, ništa ne dodaješ. Ako bi dva odgovora istog pitanja
   na makedonskom imala isti naziv, napiši ga ipak i u alias stavi `?dvostruko`.

## Ulaz
`Q⇥šifra⇥pitanje⇥granice`, zatim za svaki odgovor `A⇥šifra⇥hrvatski naziv⇥hrvatski aliasi⇥engleski naziv` (⇥ = TAB).

## Izlaz – isti oblik, bez engleskog stupca:
```
Q⇥šifra⇥pitanje⇥granice
A⇥šifra⇥naziv⇥aliasi
```
Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza točno jednom, istim redom. Stvarni TAB znakovi.
