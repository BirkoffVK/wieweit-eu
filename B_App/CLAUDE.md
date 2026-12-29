# Wie weit? – pravila projekta (igra)

Dnevna web-igra na više od 40 jezika (wieweit.com): 8 pitanja dnevno, rjeđi točan odgovor vozi dalje. Uz Vožnju još Duel, Skretnica i Lernen.
Koncept i odluke: `../A_Doku/AA_Strategija/wie-weit-projekt-sazetak.md`.

Ovdje je samo ono što vrijedi **uvijek**. Detalji su po temama; otvori datoteku kad radiš na toj temi:

| Radiš na … | Pročitaj |
|---|---|
| sučelju, tekstovima, naslovnici, zvuku, stranicama kolodvora i Reisen | `pravila/sucelje.md` |
| vožnji, bodovanju, rijetkosti, prepoznavanju odgovora, danima i paketima | `pravila/voznja.md` |
| računu, ligama, duelu, Erfolgima, Fahrscheinima, pretplati, statistici igrača | `pravila/igraci.md` |
| sponzorima i statistici za partnere | `pravila/poslovno.md` |
| bazi, Workeru, Edge funkcijama, izvoru sadržaja, općim pravilima | `pravila/baza.md` |
| strukturi mapa, prototipu, Testmodusu | `pravila/projekt.md` |
| starim YAML formatima i skriptama sadržaja | `pravila/sadrzaj-povijest.md` |
| **pitanjima, odgovorima, prijevodu, duel pitanjima, novom izdanju** | skill `sadrzaj-izdanje` (i `sadrzaj-pitanja`, `-odgovori`, `-duel`, `-baza`) |

Kad se dva zapisa razlikuju, vrijedi noviji datum. Nova odluka ide u tematsku datoteku ili skill, ne ovamo.

## Uvijek vrijedi

**Sadržaj i baza**
- Supabase je jedini izvor istine. Sadržaj, pravila i brojke igre mijenjaju se u adminu, ne u kodu; build i deploy samo za promjenu koda.
- Baza ima malo memorije, a igrači igraju: upiti i upisi uvijek po izvoru i izdanju, u obrocima ≤ 1 MB, nikad cijela velika tablica. Nikad `VACUUM FULL`.
- `DELETE` / `UPDATE` uvijek s `WHERE`, i u funkcijama koje zove admin.
- Novi okidač nikad ne pokreće puni izračun ni čitanje povijesti igrača.
- Migracije: nove u `supabase/migrations/`, izvedene u `migrations/Done/`.
  SQL koji mijenja **bazu** (tablice, funkcije, prava, okidači) je kod i ide u git: `git add -f …/Done/<datoteka>.sql` (mapa je inače isključena).
  SQL sa **sadržajem** (pitanja, odgovori, prijevodi, oznake) ne ide. Prije dodavanja: bez tajni, e-adresa i podataka igrača.
- Ništa se ne briše; zastarjelo ide u `_arhiva/`.

**Jezik**
- Tekst koji igrač vidi nikad u kodu: ključ u `web/texte/de-DE.json`, čitanje preko `t()` / `tn()` / `tx()`. Postojeći tekst mijenja se samo u adminu.
- Sve što igrač vidi je na njegovu jeziku. Greške baze su kod (`podrucje:kod`), ne tekst.
- Jezik sučelja i jezik igre dvije su različite stvari.
- Kod: engleski ili njemački nazivi, dosljedno u datoteci. Komentari, dokumenti i razgovor s Kresimirom: hrvatski.

**Kod**
- `web/lib/` (logika igre) dijeli se sa serverom: bez DOM-a, samo relativni importi; nakon promjene `npm run supabase:sync` i deploy funkcije.
- Podatke lige čitati pri iscrtavanju, nikad u konstanti na razini modula.
- Zaglavlje, navigacija i čipovi imaju jedan izvor: `web/app/kopf.css`.
- Stanje koje se ne smije prekinuti dobiva `useVersionSperre`.
- Admin: bez `window.confirm` / `prompt` / `alert`, samo `admin-app/components/Dialog.tsx`.

**Sučelje**
- Što izgleda dodirljivo mora nešto raditi.
- Pojam koji treba objašnjenje dobiva ⓘ (`Tipp`), nikad unutar gumba.

**Sigurnost i pravo**
- Tajni ključevi samo u `web/.env.local` i Supabase secrets, nikad `NEXT_PUBLIC_` ni git.
- Klijent ne piše rezultate; rješenje pitanja ne ide u preglednik prije odgovora.
- Bez osobnih podataka igrača u repozitoriju; UUID i e-pošta se nikad ne prikazuju.
- Ne kopirati Dokle (izgled, tekstovi, nazivi). Bez tuđih marki i logotipa, osim označenog sponzora.
