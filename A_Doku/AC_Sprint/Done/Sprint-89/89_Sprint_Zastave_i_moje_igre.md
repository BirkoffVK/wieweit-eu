# Sprint 89 – Zastave u zaglavlju i „Meine Spiele“ na naslovnici

Složeno i izvedeno 12. 12. 2026 (Kresimir + Claude Code). Status: **izveden i deployan 12. 12. – Kresimir: „sada radi sve ok“.**

## Zašto

Izbor igre bio je tekst na Heute koji nestane čim vožnja krene; zastavice u zaglavlju tek kad igrač u Putniku doda drugu igru („Meine Spiele“) –
to gotovo nitko ne zna.

## Odluke Kresimira (12. 12. 2026)

1. Izbornik pokazuje **sve objavljene igre**.
2. Zemlja se smije promijeniti **i usred vožnje** (vožnja svake igre sprema se posebno).
3. **„Meine Spiele“ ostaje** i na naslovnici mora biti istaknuto da ga igrač može izabrati. S Interrailom i igrama zemalja: uvijek tri igre kojima
   igrač prirodno pripada – dio onboardinga (88).
4. **Zadane tri igre (privremeno):** zemlja igrača + Njemačka + GB; igrač iz Njemačke ili GB kao treću dobiva Austriju („glupo, ali će poslužiti“).

## Izvedeno

- `lib/liga.ts`: `eigeneMerken` (prva igra s kojom je igrač došao = njegova zemlja, pamti se jednom), `standardSpiele` (tri zadane igre kad profil
  nema izbor), `alleSpiele()`. `Spiel.tsx` pamti prvu igru.
- Zaglavlje (`Teile.tsx` `SpielFlaggen`, sada i u zaglavlju vožnje `spiel/Teile.tsx`): **uvijek** tri zastave igrača + **▾ „Alle Länder“** (sve
  objavljene igre); izbor mijenja igru, kartu i jezik odjednom. Na uskom ekranu zastavice uže (`kopf.css`).
- Heute (`LigaWahl.tsx` `LigaLeiste`): igre igrača sa zastavom + poveznica **„Deine Spiele wählen“** → Putnik › Meine Spiele (`fg-sprache`).
- Putnik: bez izbora prikazuju se tri zadane igre (moguće ukloniti / dodati – zapisuje se u profil).
- Karta (`Karte.tsx`): trasa tanja (8 → 5, segmenti vožnje 9 → 5,5) – Kresimir: „predebela u oba zooma“.
- Tekstovi `liga.spiele_waehlen`, `kopf.alle_spiele` (de/en/hr u bazi).

## Dopuna nakon prvog testa (12. 12. 2026)

- **Zastave na Windowsu** bile su slova (HR DE GB – Windows ne crta emoji zastava): font `TwemojiCountryFlags.woff2` (country-flag-emoji-polyfill, MIT;
  grafika Twemoji CC-BY 4.0) u `web/public/fonts/` s našom domenom, `@font-face` samo za znakove zastava (`kopf.css` – igra i Worker). Sve zastave u igri
  (zaglavlje, „Moje igre“, izbornik, Fahrtenbuch) sada su slike.
- **„Moje igre“** (`SpracheTeil`) premješten s dna Putnika (bio pod „Jezici pitanja“) **na vrh**, ispod postavki; naslov `fahrgast.moje_igre`, objašnjenje `tipp.moje_igre`.
- Linije karte u bliskom zoomu tanje (faktor 0,6 samo za pruge i trasu).

## Otvoreno

- „Deine Spiele wählen“ je na Heute prije vožnje; nakon vožnje igre su u zaglavlju (zastave) – ako treba i u Tagesbilanzu, dopuniti.
- Pravi izbor „tri igre kojima igrač pripada“ – s Interrailom i onboardingom (88).
