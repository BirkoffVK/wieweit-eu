# 25-0 — Sprint (dodatak): Prijava Googleom, zatim Appleom

> **28. 11. 2026:** Google dio gotov (računalo + Android na test.wieweit.com, 27. 11.) – dokument premješten u `Done/`. **Dio B (Apple) → novi Sprint 43** (`43_Sprint_Prijava_Apple.md`).

> **Stanje:** Dio A (Google) **ugrađen 23. 11. 2026** (Claude, samo `tsc --noEmit` – prolazi); postavke u Googleu i Supabaseu napravio
> Kresimir 23. 11. **Test 23. 11. (Kresimir): na računalu radi** (gost → Google → račun). **Na mobitelu (iPhone i Android) u kućnoj mreži ne radi** –
> vidi odjeljak 8.1; odluka Kresimira: riješiti kad igra bude na pravoj domeni. Ostale točke testne liste još otvorene. Dio B (Apple) čeka plaćeni Apple Developer račun.
> **Odluke Kresimira 23. 11. 2026:** uz e-poštu s kodom dolazi prijava Googleom i Appleom („to je danas standard“); Google odmah, kao dodatak
> prije Sprinta 25, **bez prenumeriranja** sprintova 25–36; Apple kad bude plaćen račun (D-U-N-S broj postoji).
> Zlatna pravila: `KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md` (posebno 1.7 tekst i 1.8 prvo mobitel).

## 1. Cilj
Igrač se prijavljuje jednim dodirom na „Mit Google anmelden“. Sve što danas vrijedi za prijavu e-poštom vrijedi i ovdje:
igra se i dalje može igrati bez prijave, a gost koji se prijavi zadržava svoje vožnje.

## 2. Kako će raditi (isto kao e-pošta danas, samo bez koda)

| Situacija | Što se dogodi |
|---|---|
| Gost dodirne „Mit Google anmelden“, taj Google-račun još nije u igri | Odlazak na Google i natrag. **Isti igrač postaje račun** – vožnje, lige, dueli, Bahnpunkte i ime ostaju (kao „verbinden“ kod e-pošte). |
| Taj Google-račun (ili ista e-pošta) već ima račun u igri, npr. s drugog uređaja | Prijava na taj račun; vožnje ovog uređaja spajaju se na račun postojećim pravilom (isti dan: starija vožnja ostaje službena). |
| Igrač se prije prijavio e-poštom, sada dodirne Google s istom adresom | Isti račun – Supabase povezuje prijave s istom e-poštom. |
| Preglednik unutar aplikacije (Instagram, TikTok, Facebook) | Google ondje odbija prijavu → ostaje e-pošta s kodom (pouka iz Dokle, pravilo u `B_App/CLAUDE.md`). |
| Odjava | Kao danas. |

Baza se ne mijenja: „prijavljen“ je i dalje „nije gost i ima e-poštu“ – Google-račun to ispunjava. **Bez migracije i bez deploya funkcije `fahrt`.**

## 3. Prijedlozi Claudea – ugrađeni kako su predloženi
Kresimir ih je vidio više puta i nije prigovorio; izričito je potvrdio samo točku 3 (preuzeo je znak). **Sve četiri se lako mijenjaju** –
ako neka ne odgovara, dovoljno je reći broj.

1. **Mjesto i tekst gumba:** „Mit Google anmelden“ iznad polja za e-poštu, u oba prikaza prijave (Fahrgast i Tagesbilanz). Ostali tekst prijave se ne dira – kraćenje je u Sprintu 25.
2. **Preglednici unutar aplikacija:** gumb se ondje ne prikazuje (bez objašnjenja – pravilo 1.7).
3. **Googleov znak na gumbu:** pravilo projekta kaže „bez tuđih marki i logotipa u igri“. Prijedlog: iznimka za gumb prijave, sa službenim znakom
   koji Kresimir preuzme s Googleove stranice za brendiranje (Claude ga ne crta). **Izvedeno 23. 11.:** iz Googleova paketa uzeta je
   nepromijenjena ikona „Neutral, bez teksta, 40 × 40“ (`web/public/anmelden/google-g.png`); gumb ima Googleovu neutralnu podlogu i naš tekst.
   Cijeli paket je u `wieweit-eu/_tmp/google-signin-assets/` (premješten iz `web/public/preuzimanja/`, da ne ode u objavu).
4. **Ime na Googleovom zaslonu:** dok brend nije provjeren, igrač vidi adresu Supabase projekta umjesto „Wie weit?“. Provjera traži javnu
   stranicu i izjavu o privatnosti → tek uz Sprintove 35 i 36. Prijedlog: do tada prihvatiti.

## 4. Što radi Kresimir (račune i tajne otvara samo on; tajna nikad u chat)

### 4.1 Google Cloud – besplatno, bez kartice
1. `console.cloud.google.com` → prijava Google-računom tvrtke (prijedlog: isti kojim vodiš dabrory.games, ne privatni) → **novi projekt**, npr. „Wie weit“.
2. **Google Auth Platform → Branding:** naziv aplikacije „Wie weit?“, e-pošta za podršku. Logo i provjera brenda kasnije.
3. **Audience:** vrsta „External“. Dok je stanje „Testing“, prijaviti se mogu samo računi upisani pod „Test users“ – upiši svoj i račune onih koji testiraju.
4. **Data Access:** dodaj `openid`; `userinfo.email` i `userinfo.profile` su već tu. Ništa drugo.
5. **Clients → Create OAuth client ID → Web application:**
   - *Authorized JavaScript origins:* `http://localhost:3000`
   - *Authorized redirect URIs:* adresa koju pokazuje Supabase na stranici Google-davatelja (oblik `https://<projekt>.supabase.co/auth/v1/callback`) – kopiraj je odande.
6. Spremi **Client ID** i **Client Secret**.

### 4.2 Supabase (projekt wieweit-dev)
1. **Authentication → Sign In / Providers → Google:** uključi, zalijepi Client ID i Client Secret, spremi.
2. Na istoj stranici uključi **„Allow manual linking“** – bez toga gost ne može postati račun, nego bi nastao novi igrač.
3. **Authentication → URL Configuration → Redirect URLs:** dodaj adrese s kojih se igra lokalno:
   `http://localhost:3000/**`, `http://127.0.0.1:3000/**` i adresu koju ispiše `npm run mobil` (npr. `http://192.168.x.x:3000/**`); ako igraš preko Workera, i `http://localhost:8787/**`.

## 5. Što je ugrađeno (23. 11. 2026)
- **`web/lib/server.ts`** – `oauthStarten("google")`: gost → `linkIdentity` (isti igrač postaje račun); `oauthRueckkehr()`: obrada povratka
  s Googlea – uspjeh, „taj Google-račun već ima račun“ → automatski još jedan odlazak na Google (prijava) i spajanje vožnji postojećim
  `zusammenfuehren()`, odustajanje (bez poruke), greška (poruka); adresa se nakon povratka očisti. Stanje čekanja: `localStorage` `wieweit-oauth` (15 min).
- **`web/components/Konto.tsx`** – gumb „Mit Google anmelden“ iznad polja za e-poštu (u otvorenom obrascu prijave – Fahrgast i Tagesbilanz);
  ne prikazuje se u preglednicima unutar aplikacija; poruke nakon povratka u postojećem prozoru `KontoHinweis` (ostaje do „OK“).
- **`web/app/globals.css`** – `.google-knopf` (visina 48 px, puna širina, Googleova neutralna tema), `.konto-trenner`.
- **`web/public/anmelden/google-g.png`** – službeni znak, nepromijenjen.
- **Bez migracije, bez deploya funkcije `fahrt`.** Kopije prije izmjena: `B_App/web/_tmp/sprint25-0-vorher-2026-11-23/`.
- Novi tekstovi u igri (njemački, prijedlog Claudea – čita ih izvorni govornik u Sprintu 33): „Mit Google anmelden“ ·
  „Gespeichert ✓ Deine Fahrten sind jetzt mit deinem Google-Konto verbunden.“ ·
  „Die Anmeldung mit Google hat nicht geklappt. Versuch es noch einmal oder nimm deine E-Mail.“
- Nije ugrađeno: prijava Appleom (Dio B); provjera brenda kod Googlea (uz Sprintove 35 i 36).

## 6. Na što paziti kasnije
- **Objava (Sprint 36):** produkcija ide u novi Supabase projekt → nova adresa za povratak u Google klijentu, novi unos Client ID / Secret, „Allow manual linking“ i Redirect URLs za `https://wieweit.com/**`; iz Google klijenta maknuti `localhost`.
- **Prije objave:** Audience prebaciti iz „Testing“ u „In production“; provjera brenda (ime i logo na Googleovom zaslonu) traje nekoliko radnih dana.
- **Privatnost (Sprint 35):** u izjavu o privatnosti upisati Google (i Apple) kao davatelje prijave i koje podatke dobivamo (e-pošta; ime i slika se ne koriste).
- **Brisanje računa i preuzimanje podataka:** provjeriti u testu da rade i za račun nastao Googleom.

## 7. Dio B – Apple (čeka račun)
- Preduvjet: plaćeno članstvo u Apple Developer Programu (99 USD godišnje). Gewerbe bez pravne osobe prijavljuje se, prema Appleovim pravilima, kao pojedinac – provjeriti pri prijavi.
- U Appleu: App ID sa „Sign in with Apple“, Services ID za web, ključ (.p8) → tajni ključ u Supabase. **Tajni ključ vrijedi najviše 6 mjeseci** – staviti podsjetnik, inače prijava prestane raditi bez upozorenja.
- Kod: isti tok kao Google, drugi davatelj. Napraviti **prije Sprinta 33** (test s pravim ljudima), da prijavu isprobaju ljudi.

## 8. Testna lista za Kresimira
Server (`npm run mobil`) može ostati upaljen. Za „novog gosta“ koristi anonimni prozor preglednika. Google-računi moraju biti na popisu
„Test users“. **Ako šalješ sliku ili adresu, pazi da u adresi nema `access_token=…`.**

1. **Gost postaje račun (računalo, `http://localhost:3000`):** novi gost → odigraj vožnju → Fahrgast → Anmelden. Gumb „Mit Google anmelden“
   je iznad polja za e-poštu. Dodir → Google → račun koji još nije u igri → povratak u igru → prozor „Gespeichert ✓ … mit deinem
   Google-Konto verbunden“. Fahrgast: „Angemeldet als …“, isti Fahrgast-broj, vožnja je ostala.
2. **Račun već postoji:** novi anonimni prozor → odigraj vožnju → prijava **istim** Google-računom. Preglednik kratko ode na Google dvaput →
   poruka „Angemeldet ✓ …“ (uz napomenu „nicht offiziell“ ako je isti dan već vožena). Vožnje s prvog „uređaja“ su tu.
3. **Ista e-pošta kao postojeći račun:** novi gost → Google s `nova.rjesenja@gmail.com` → mora završiti u **istom** računu kao prijava kodom (isti Fahrgast-broj i vožnje).
4. **Odustajanje:** na Googleovom zaslonu odustani → povratak bez poruke, i dalje gost, vožnje netaknute.
5. **Odjava i ponovna prijava:** Abmelden → gost; ponovno Google → račun je natrag.
6. **Mobitel (`http://192.168.178.173:3000`):** kao točka 1. Gumb je lako pogoditi, znak nije razvučen; svijetla i tamna tema.
7. **Tagesbilanz:** gost nakon vožnje → „Anmelden“ → u otvorenom obrascu je i gumb za Google.
8. **Regio liga** je nakon prijave Googleom otvorena.
9. **Podaci:** za račun nastao Googleom rade „Meine Daten herunterladen“ i brisanje računa.
10. **Račun izvan popisa „Test users“:** Google ga odbije – to je očekivano dok je aplikacija u stanju „Testing“.

### 8.1 Nalaz s testa 23. 11. 2026 – mobitel u kućnoj mreži
- **Što se dogodi:** nakon Googlea mobitel završi na `http://localhost:3000` → „ERR_CONNECTION_REFUSED“. Igra je na mobitelu otvorena na
  ispravnoj adresi (`http://192.168.178.173:3000`), a ta adresa je upisana u Supabase „Redirect URLs“.
- **Što to znači:** Supabase nije prihvatio adresu mobitela za povratak i poslao je igrača na zadanu („Site URL“ = localhost). Zašto je nije
  prihvatio, nije utvrđeno (nije isproban unos sa zvjezdicom `http://192.168.178.*:3000/**`). Kod i Google su u redu – na računalu radi.
- **Odluka Kresimira 23. 11.:** ne rješavati sada; provjeriti na pravoj domeni.
- **Za Sprint 36 (obavezno):** „Site URL“ = `https://wieweit.com`, „Redirect URLs“ = `https://wieweit.com/**`; **prijavu Googleom isprobati
  na pravom iPhoneu i Androidu prije objave** – do tada na mobitelu nije potvrđena (točka 6 testne liste ostaje otvorena).

## 9. Pravila izvedbe
Kao svaki sprint: kopije prije izmjena u `_tmp`, ništa se ne briše, git i deploy samo Kresimir, bez testiranja bez izričite dozvole; na kraju „Što je ugrađeno“ i testna lista za Kresimira.
