# 45 – Sprint: Admin aplikacija – jednostavna, jasna, vrhunska kao igra

> **Stanje:** dogovoreno 28. 11. 2026 (Kresimir + Claude u projektu). **Samo dokument – ništa se ne izvodi dok Kresimir ne da znak.**
> **Način rada:** Claude u projektu piše sprintove i vodi stanje; kod izvodi **Claude Code u VS Codeu (Opus 5.5, high)**.
> **Redoslijed (28. 11., nova numeracija):** 43 Apple → 44 višejezičnost → **45 admin (ovaj; podsprintovi 45-01 … 45-03)** → 46 editor → 47 Weiche.
> Zamjenjuje mali „44-01“ iz dokumenta 44. Sve izvodi Claude Code u VS Codeu.
> Vrijede zlatna pravila UI/UX (`KORIJEN-Sprint-21/…`, odj. 1), pravilo 1.7 (tekst), 1.8 (prvo mobitel), pristupačnost i pravila iz `B_App/CLAUDE.md`.

---

## 1. Zašto (Kresimir 28. 11. 2026)

- Admin danas čita i piše u bazu, ali se nakupilo toliko toga da i Kresimir mora razmišljati gdje je što – a kamoli dati nekome drugome.
- Cilj: **prava admin aplikacija, jednostavna i jasna za upotrebu, na vrhunskom nivou kvalitete kao i osnovna igra** – za **administriranje cijelog sustava**.
- **Prva faza: koristi samo Kresimir**, prvenstveno **na računalu**; **mobitel mora raditi jednostavno, isto kao igra**.
- Kasnije možda djeca ili Marijeta. **Mjerilo:** netko tko nije „kompjuteraš“ mora je moći koristiti **bez objašnjavanja**.

## 2. Što admin radi danas (popis iz koda 28. 11., bez izmjena)

Statična stranica `B_App/admin` (`admin.wieweit.com`), ~2250 redaka JS/HTML/CSS, 429 tekstova (`admin.*`), 22 funkcije `admin_*` u bazi.
Zaštita: Cloudflare Access + e-pošta/lozinka + TOTP + tablica `admins` (jedna uloga, bez igre, bez jezika).

| Dio (navigacija) | Što radi | Funkcije u bazi |
|---|---|---|
| **Moderation** | red prijavljenih odgovora; filter po 7 statusa (offen, erledigt, heute, dauerhaft, alias, falsch, alle) i datumu; odluka po odgovoru (danas / trajno / alias / netočno); preračun; **LLM-pomoć** (kopiraj prompt → zalijepi odgovor → „Anwenden“); broj otvorenih u zaglavlju | `admin_queue`, `admin_decide`, `admin_frage`, `admin_pending_count`, `admin_vorschlaege` |
| **Statistik** | razdoblje (od–do, 7/30/90 dana, od starta), grupiranje dan/tjedan/mjesec, igra; pločice, dijagram, tablica tijeka, igre u razdoblju; **unutra još:** zakupi sponzora i ponuda mjesta, statistika Fahrscheina, poveznica na Cloudflare Analytics, „preračunaj razdoblje“; CSV i ispis | `admin_statistik`, `admin_statistik_spiele`, `admin_statistik_nachholen`, `admin_sponsoren`, `admin_fahrscheine` |
| **Einstellungen** | ~32 postavke karata (Fahrscheini, prozori Frühzug/Pendlerzug/Mittagszug/Feierabendzug, Abo, paket, grupni izazov, proba) + popis testera; opisi u bazi **na hrvatskom** | `admin_einstellungen`, `admin_einstellung_setzen` |
| **Erfolge** | svi Erfolgi s razinama, Bahnpunkte, Stufe, zamjena; „Alle neu berechnen“ | `admin_erfolge`, `admin_erfolg_setzen`, `admin_bp_setzen`, `admin_fortschritt_neu` |
| **Partner** | raspored vozila po tjednima, zakup, logo (Storage), tjedna cijena / TKP / jamstvo, storno, izvještaj za partnera (ispis/PDF), osnova za račun, Mediadaten | `admin_partner`, `admin_partner_konfig`, `admin_partner_speichern`, `admin_partner_storno`, `admin_partner_bericht` |

Ostatak: `admin_lustig` (od ukinute „Perle des Tages“ – više se ne koristi).

### Što se vidi iz strukture (procjena iz koda – nije testirano u pregledniku)
- **Nema početnog ekrana** – nakon prijave odmah red za moderaciju; nigdje „što danas traži pažnju“.
- **Miješanje tema:** Statistik sadrži i zakupe sponzora i Fahrscheine; sponzori su i u Statistiku i u Partneru.
- **Sirove postavke:** 32 brojke u jednom popisu, opisi pisani za programera (i na hrvatskom u njemačkom sučelju); nema skupina, zadanih vrijednosti ni upozorenja za rizične promjene.
- **Moderacija:** 7 filtera i LLM-blok otvoren po zadanome – previše odjednom za svakodnevni posao.
- **Nema alata za igrače** (traženje igrača, blokiranje, dodjela Fahrscheina, DSGVO izvoz/brisanje) ni za imena (neprimjereni Spitzname / naziv Freundeslige).
- **Nema pregleda sustava:** do kada je plan dana, koliko pitanja i duel-pitanja ima u rezervi, kad istječu ključevi (Scaleway 18. 11. 2027, Apple svakih 6 mj.), jesu li noćni poslovi prošli.
- **Nema dnevnika radnji** (tko je što odobrio / promijenio).
- Vlastiti izgled (`admin.css`), odvojen od igre – razilazi se od igre kao nekad CSS igre i Workera.

## 3. Cilj – 4 osnovne grupe (odluka Kresimira 28. 11. 2026)

**Sve u adminu smisleno je podijeljeno u 4 grupe – iste na mobitelu i na računalu.** Mobitel: 4 ikone dolje (kao navigacija igre);
računalo: iste 4 stavke (sa strane ili gore). Unutar grupe kartice.

| Grupa | Kartice | Što sadrži |
|---|---|---|
| **Heute** | – (jedan ekran) | zadaci koji traže pažnju, s brojem („12 odgovora čeka“, „plan dana do 5. 1.“, „vozilo X završava za 3 dana“, „ključ istječe za 30 dana“) – dodir vodi na zadatak; semafor sustava (zeleno / žuto / crveno) |
| **Inhalte** | Antworten · Bestand | **Antworten:** moderacija – jedan odgovor po kartici (pitanje, odgovor, sličnosti, prijedlog), velike tipke (Heute gültig · Dauerhaft · Alias · Falsch), na računalu tipkovnica; LLM-pomoć na zahtjev; filteri iza „Filter“. **Bestand:** stanje sadržaja po igri (plan dana do kojeg datuma, rezerva Kataloga, duel-pitanja po području, Weiche tvrdnje) – samo čitanje, uređivanje u editoru (46) |
| **Spieler** | Suche · Namen & Ligen | **Suche:** ime, Gast-broj, e-pošta → kartica igrača kao u igri + admin podaci (Abo, Fahrscheini, duelli, blokade); radnje: blokirati / odblokirati, dodijeliti Fahrscheine, DSGVO izvoz i brisanje. **Namen & Ligen:** neprimjereni Spitzname i nazivi Freundeslige – preimenovanje |
| **Betrieb** | Partner · Zahlen · Regeln · System | **Partner:** kalendar tjedana po igri i vozilu, zakup, logo, izvještaj / PDF / CSV, osnova za račun, Mediadaten (sve o partnerima samo ovdje). **Zahlen:** statistika po razdoblju i igri, Fahrscheini, Abo, CSV / ispis. **Regeln:** postavke u skupinama (Fahrscheine, Züge, Abo & Paket, Gruppe, Probe, Erfolge & Bahnpunkte) – uz svaku kratko objašnjenje, zadana vrijednost, „vrati zadano“, potvrda za rizične promjene. **System** (samo glavni admin): admini i uloge (45-03), testeri, rokovi ključeva (Scaleway, Apple), noćni poslovi, dnevnik radnji |

**Uputa za korištenje (Kresimir 28. 11.: „i ja to zaboravim“):** admin dobiva **uputu** – u samoj aplikaciji (ⓘ uz svaku karticu, 1–2 rečenice,
i stranica „Hilfe“ s kratkim opisom svake grupe i čestih zadataka) **i** kao dokument (`B_App/admin/ANLEITUNG.md`, jezik sučelja admina).
Uputa se dopunjuje u svakom podsprintu 45-01 … 45-03 – sprint nije gotov bez nje.

**Načela izgleda i rada:**
- **Isti izgled kao igra:** iste komponente, boje, ikone, `kopf.css` – admin izgleda kao dio iste obitelji.
- **Računalo prvo za rad, mobitel jednako jednostavan:** na računalu više stupaca i tipkovnica; na mobitelu jedan stupac, velike tipke (44 px+), isti zadaci.
- **Svaka radnja ili se može poništiti, ili traži potvrdu**; poslije radnje kratka poruka „Gespeichert · Rückgängig“.
- **Dnevnik radnji** za sve što mijenja podatke (tko, što, kada, staro → novo).
- **Jezik sučelja odvojen od igre** (Sprint 44); tekstovi u jezičnom paketu, **opisi postavki više ne u bazi na hrvatskom**.
- **Igra koja se administrira** bira se u zaglavlju (44).
- Pravilo 1.7: bez objašnjenja na ekranu gdje nije potrebno; ⓘ za 1–2 rečenice.

## 4. Tehnika (prijedlog – Claude Code razrađuje)

- **Admin na istoj osnovi kao igra** (isti okvir, komponente, jezični sustav), ali kao **zasebna aplikacija** na `admin.wieweit.com` –
  kod admina nikad u javnom paketu igre. Zajednički dijelovi (izgled, komponente, tekstovi) dijele se iz jednog izvora, kao `kopf.css`.
- **Sigurnost ostaje:** Cloudflare Access + lozinka + TOTP + provjera u bazi (`is_admin`, kasnije uloga i igra).
- Postojeće funkcije `admin_*` ostaju temelj; nove (Spieler, Inhalte, System, dnevnik) dodaju se kao funkcije s istom provjerom.
- **Stari admin radi usporedno** dok novi ne pokrije sve – zatim u `_tmp` (ništa se ne briše).

## 5. Podsprintovi (jedinstveni brojevi – odluka 28. 11.)

| Podsprint | Sadržaj |
|---|---|
| **45-01** | okvir aplikacije (isti izgled kao igra, 4 grupe), prijava, **Heute**, **Inhalte → Antworten**, **Betrieb → Regeln** (prijenos svih postojećih postavki i Erfolga u skupine), **Zahlen**, **Partner** – sve što danas postoji, u novoj strukturi; uputa za to |
| **45-02** | **Spieler** (Suche, kartica, radnje, DSGVO; Namen & Ligen), **Inhalte → Bestand**, **Betrieb → System** (testeri, ključevi, noćni poslovi), **dnevnik radnji**; uputa dopunjena |
| **45-03** | **uloge i delegiranje** (kad se netko pridruži): npr. glavni admin, moderator (odgovori svojih igara), partneri, samo čitanje; pozivnica, obavezni TOTP, Cloudflare Access po osobi, uklanjanje jednim klikom |

## 6. Prije gradnje – izgled na odobrenje

Prije nego Claude Code išta gradi: **makete ključnih ekrana** (Heute, Antworten, Spieler, Regeln – računalo i mobitel) na Kresimirovo odobrenje.
Makete radi Claude u projektu (ili Claude Code – odlučuje Kresimir); tek odobreni izgled ide u izvedbu.

## 7. Otvoreno – za razgovor

| # | Pitanje | Prijedlog Claudea |
|---|---|---|
| O1 | ~~Dijelovi i nazivi~~ | **odlučeno 28. 11.: 4 grupe Heute · Inhalte · Spieler · Betrieb, iste na mobitelu i računalu** (odj. 3) |
| O2 | Alati za igrače u 45-02: blokiranje, dodjela Fahrscheina, preimenovanje, DSGVO izvoz/brisanje | da, svi – DSGVO je ionako obaveza prije objave |
| O3 | Sadržaj u adminu samo za čitanje, uređivanje ostaje u editoru | da (editor je i dalje Kresimirov alat) |
| O4 | Zasebna aplikacija na istoj osnovi kao igra | da |
| O5 | Tko radi makete (odj. 6) | Claude u projektu, kao klikabilni prikaz |
| O6 | `admin_lustig` (ostatak Perle des Tages) | ukloniti iz sučelja; funkcija ostaje dok se ne pospremi baza |

## 8. Što Kresimir testira (po fazama, kad bude izvedeno)
- **45-01:** prijava kao danas; Heute pokazuje stvarne brojke i vodi na zadatke; moderacija jednog odgovora s mobitela i s računala (tipkovnica);
  sve postavke i Erfolgi postoje u Regeln s objašnjenjem; promjena postavke + „Rückgängig“; Partner i Zahlen daju iste brojke kao stari admin.
- **45-02:** traženje igrača po imenu / Gast-broju / e-pošti; dodjela Fahrscheina i blokada vidljivi u igri; DSGVO izvoz; dnevnik bilježi svaku radnju.
- **45-03:** drugi admin s ulogom moderatora vidi samo Antworten svoje igre.

## 9. Prompt za Claude Code (kad Kresimir da znak – nakon odobrenih maketa)

```
Komunikacija na hrvatskom. Prije rada pročitaj B_App/CLAUDE.md, A_Doku/AC_Sprint/45_Sprint_Admin_aplikacija.md (cijeli),
44_Sprint_Visejezicnost_temelj.md i B_App/admin/README.md. Odobrene makete: (Kresimir dopisuje putanju).
Pravila: ne testiraj bez mog zahtjeva (samo tsc / deno check / parser SQL-a / texte:pruefen), git, deploy i SQL radim ja,
ništa ne briši (kopije u _tmp), tekstovi u jezičnom paketu, zlatna pravila UI/UX, stari admin radi usporedno.
Korak 1 (pa stani): tehnički prijedlog (struktura aplikacije, dijeljenje izgleda i komponenti s igrom, deploy na admin.wieweit.com,
sigurnost) i plan podsprinta 45-01 – javi mi prije izmjena. Otvorena pitanja iz odj. 7 ne odlučuj sam.
Na kraju svakog koraka upiši „Stanje provedbe“ na dno dokumenta 45 i napiši mi što pokrenuti i što testirati.
```
