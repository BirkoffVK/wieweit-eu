# Zadatak: pitanja Vožnje s hrvatskog (hr) prevesti na albanski jezik – skupina sq-XK (Kosovo)

Igra „WieWeit? – Quiz“: igrač na pitanje **upisuje** odgovor; svaki odgovor s popisa vrijedi, rjeđi donosi više km.
Ova pitanja su **zajednička za sve jezike igre (1:1)**: isto pitanje, **isti odgovori, iste šifre** – mijenja se samo jezik.
Igrač iz Kosovo (npr. Priština (Prishtinë)) upisuje na albanskom; ti daješ albanskom naziv i albanskom aliase.

## Pravila
1. **Jezik:** standardni albanski (gjuha standarde), kako se piše na Kosovu i u Albaniji; ne gegijski dijalekt.
2. **Pismo:** latinica (ç, ë). Naziv u obliku koji igrač najčešće upiše (obično neodređeni oblik: Prishtinë, Tiranë); drugi oblik (određeni: Prishtina, Tirana) ide u alias.
3. **Pitanje (frage)** prevedi prirodno, uvijek istim glagolom: „Përmend …“. **Granice** prevedi vjerno; prazno ostaje prazno.
   Sadržaj pitanja se NE mijenja (ako piše „Njemačka“, „Švicarska“, „Europa“ – tako i ostaje).
4. **Odgovor (naziv):** kako bi ga igrač upisao – kratko, uobičajeno. Mjesta: albanski oblici: Vjenë, Romë, Paris, Mynih, Zagreb, Beograd, Shkup, Prishtinë, Prizren, Tiranë, Selanik, Stamboll; strana imena osoba u uobičajenom albanskom zapisu.
   Marke, imena osoba i kratice ostaju (osim pisma, vidi 2.). Hrvatski oblik nikad ne ostaje ako postoji albanskom oblik.
   Uz hrvatski naziv u ulazu je i engleski naziv (zadnji stupac) – samo kao pomoć za značenje.
5. **Aliasi:** samo albanskom varijante koje bi igrač upisao (sinonim, kraći oblik, drugi uobičajeni zapis ili oblik riječi).
   Ne ponavljaj naziv, ne piši hrvatski ni engleski oblik, najviše 5, odvojeni s ` | `. Bez aliasa: prazno.
   **Alias mora sam za sebe jasno značiti taj odgovor** – nikad opća riječ (za „planinski sir“ NE „sir“).
6. **Isti broj odgovora i iste šifre, istim redom**: ništa ne izostavljaš, ništa ne dodaješ. Ako bi dva odgovora istog pitanja
   na albanskom imala isti naziv, napiši ga ipak i u alias stavi `?dvostruko`.

## Ulaz
`Q⇥šifra⇥pitanje⇥granice`, zatim za svaki odgovor `A⇥šifra⇥hrvatski naziv⇥hrvatski aliasi⇥engleski naziv` (⇥ = TAB).

## Izlaz – isti oblik, bez engleskog stupca:
```
Q⇥šifra⇥pitanje⇥granice
A⇥šifra⇥naziv⇥aliasi
```
Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza točno jednom, istim redom. Stvarni TAB znakovi.
