# 65-08 – Prolaz kroz igru na hr-HR i en-GB

> Sprint 65 (Sve na jeziku igrača), zadnji korak. Cilj: sve što igra kaže, javi ili pokaže je na izabranom jeziku –
> nigdje njemački tekst sučelja, sirov ključ ili kod. Sadržaj (pitanja, odgovori, duel, kolodvori) se prevodi **tek nakon** ovog prolaza
> (Übersetzung › Batch) – do tada je njemački i to je u redu, ali mora se prikazati čisto.

## Automatska provjera (Claude, 6. 12. 2026)

- `npm run texte:pruefen`: „tekst u kodu“ – samo lažni nalazi (znakovi u pravilima prepoznavanja, njemački brojevi za Lernen – namjerno,
  interni dijelovi admina).
- Sučelje igre hr-HR / en-GB: nedostaje **54** ključa – svi novi od 6. 12. (`region.*` – pokrajine DE/AT/CH, `land.*`). → Batch.
- Admin hr-HR / en-GB: nedostaje 10 ključeva KI-prompta (`admin.llm_prompt_*`, `admin.p_*`, `admin.auch`) – **namjerno**: prompt je uvijek
  na jeziku igre (de).
- Ostala 30 jezika: po ~108 novijih ključeva – popunjava se kad se jezik uvodi (E15).

## Priprema

1. Admin › Übersetzung › Batch – „Sučelje igre“ za **hr-HR** i **en-GB** (54 ključa: pokrajine i zemlje) → spremiti → deploy Workera
   (`cd C:\B_U_26\wieweit-eu\B_App\worker` · `npm run deploy`).
2. Predlošci e-pošte (65-07b) upisani u Supabase (Authentication → Emails → Templates).
3. Testni račun s popisa testera (Testmodus: broj kao odgovor = km vozila) + jedan drugi račun / preglednik za duel i ligu.

## Znakovi greške (zapisati: ekran · jezik · što piše · što bi trebalo; po mogućnosti slika)

- vidljiv ključ ili kod: `region.DE_BW`, `db.liga_…`, `auth.…`, `moderation.grund_…`, `duell.thema_…`
- njemački tekst **sučelja** (gumbi, naslovi, poruke, greške) na hr / en
- engleska poruka Supabasea (npr. „Invalid login“, „Email rate limit“) umjesto teksta igre
- prazno mjesto gdje bi trebao biti tekst; pogrešan oblik množine (1 / 2–4 / 5+ na hr)
- datum, broj ili valuta u njemačkom formatu na hr / en

## Prolaz (najprije hr-HR, zatim en-GB kraće)

### 1. Jezik i početna
- [ ] Zaglavlje → jezik **HR** → igra se iznova učita; zaglavlje, navigacija (Heute · Reisen · Karte · Mehr), podnožje na hr
- [ ] Kartica „Heute ab X“ – naziv kolodvora na hr (egzonim iz Wikidate gdje postoji, inače izvorni), vozila 2 × 4 s nazivima
- [ ] Duel kartica, sljedeći prozor (Frühzug …), ⓘ oblačići

### 2. Vožnja
- [ ] Pitanja i granice: njemački dok nema prijevoda – bez praznih mjesta
- [ ] Upis bez kvačica / s padežom (npr. naziv grada + „u“) – prihvaćen; „Meinst du?“ na hr
- [ ] Krivi upis → kandidat za popis (izbor nakon vožnje)
- [ ] Kraj vožnje: Endstation, km², %, cilj otkriven; karta i nazivi kolodvora na hr
- [ ] Tagesbilanz, „Im Vergleich“, popis odgovora, Teilen (tekst za dijeljenje na hr)

### 3. Fahrgast
- [ ] Prijava kodom: **e-pošta stiže na hr** (predmet i tekst); kod radi
- [ ] Heimat: izbor zemlje (Njemačka / Austrija / Švicarska na hr nakon Batcha), pokrajina uz mjesto
- [ ] Statistik (pokrajine na hr), Fahrtenbuch (kalendar, datumi hr), Bilanz
- [ ] Meldungen: odbijeni prijedlog s razlogom na hr (nakon koraka 7)
- [ ] Abo / proba – tekstovi i cijene u hr formatu
- [ ] Greške: npr. prekratki Spitzname, krivi kod → poruka na hr (ne kod)

### 4. Freunde
- [ ] Freundesliga: osnivanje, pozivnica (kriv kod → poruka na hr), tablica
- [ ] Duel s drugim računom: pitanja na hr ako postoji prijevod (inače de), objašnjenja, rezultat, Revanche, Elo
- [ ] Grupni izazov: pitanja, rezultat, poruke
- [ ] Fahrscheine / Bahnpunkte zamjena – poruke i greške na hr

### 5. Erfolge
- [ ] Stranica Erfolge, proslava nove razine, značke – nazivi i tekstovi na hr (ili de osnova bez ključeva)

### 6. Javne stranice (Worker, jezik iz zaglavlja)
- [ ] `/de/reisen/` i stranica dana: pitanja (hr ako prevedena), najčešći odgovori, statistika, datumi
- [ ] Popis kolodvora: naslovi saveznih zemalja na hr; stranica kolodvora (naziv, rečenica, činjenice)
- [ ] `/de/erfolge/` na hr

### 7. Moderacija (admin)
- [ ] Prijedlog iz hrvatske vožnje (korak 2) u Inhalte › Antworten: oznaka **Hrvatski**, filtar „Sprache“
- [ ] KI-prompt: blok sa „Sprache der Eingaben: Kroatisch“ i popisom „Code: Name“
- [ ] Alias po šifri → hrvatski igrač preračunat (vožnja dobiva bodove); isti upis s drugim padežom = isti prijedlog
- [ ] Odbijanje s razlogom → igrač vidi razlog na hr (Meldungen)

### 8. en-GB
- [ ] Koraci 1–6 ukratko: zaglavlje **EN**, vožnja, prijava (e-pošta na en), Fahrgast, Freunde, Reisen

## Nakon prolaza

Nalazi → Claude ispravlja (mali podsprintovi 65-08a …). Zatim: prijevod sadržaja na hr / en (Übersetzung › Batch: Katalog, Duell, Netz,
Lernen) i zajednički pregled; zatim pregled i aktualizacija strategije.
