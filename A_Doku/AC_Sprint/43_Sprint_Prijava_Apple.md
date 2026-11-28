# 43 – Sprint: Prijava s Appleom

> **Stanje:** **Apple Developer Program plaćen 28. 11. 2026, 19:18** (pojedinac, Apple račun `nova.rjesenja@gmail.com` – kao Cloudflare; adresa se može kasnije promijeniti;
> godišnja pretplata **98,99 €**, obnova **28. 11. 2027** – otkaz najkasnije dan prije). Čeka aktivaciju članstva (u Accountu se pojavi
> „Certificates, Identifiers & Profiles“), zatim koraci odj. 2 s Kresimirom. Izvodi **Claude Code u VS Codeu**.
> Prenumerirano 28. 11. 2026: prije **25-0, dio B** (`Done/25-0_Sprint_Prijava_Google_Apple.md`, odj. 7). Google dio iz 25-0 je gotov
> (radi na računalu i na Androidu od 27. 11.).
> Odluke: `A_Doku/AA_Strategija/odluke_2026-11-28_jezici_abo_domene_prijava.md`, odj. 5.

## 1. Odluke (Kresimir 28. 11. 2026)
- Prijava **e-pošta + Google + Apple** – Apple dolazi odmah nakon upisa, ne čeka objavu.
- Upis kao **pojedinac** (Einzelunternehmen = Apple: obrt / jednočlana firma upisuje se kao pojedinac; D-U-N-S nije potreban).
- Naziv na Apple ekranu: **„WieWeit? – Quiz“** (isti naziv svugdje).
- Samo PWA – bez iOS aplikacije; Apple prijava je samo za web.

## 2. Što treba (Kresimir – Apple i Supabase, korak po korak s Claudeom)
1. Apple Developer: **App ID** sa „Sign in with Apple“, **Services ID** za web (naziv „WieWeit? – Quiz“), domena i adresa povratka
   **`https://auth.wieweit.com/auth/v1/callback`** (aktivno od 28. 11.; domena `wieweit.com`, povratak `auth.wieweit.com`).
2. **Ključ (.p8)** → tajni ključ (JWT) u Supabase → Authentication → Providers → Apple. Tajne nikad u chat.
3. Supabase Redirect URLs: `https://test.wieweit.com/**` (već postoji za Google).

## 3. Što radi Claude Code
- Gumb **„Mit Apple anmelden“** uz Google u obrascu prijave (Fahrgast, Tagesbilanz) – isti tok kao Google (`web/components/Konto.tsx`).
- Tekstovi u jezičnom paketu (`web/texte/`).
- **Povezivanje računa:** Apple „Hide My Email“ daje skrivenu adresu (…@privaterelay.appleid.com) – ako se isti igrač poslije prijavi kodom
  na pravu adresu ili Googleom, ne smije nastati drugi račun bez izbora: ponuditi povezivanje (kao „Allow manual linking“ kod Googlea).
- **Podsjetnik na obnovu ključa:** tajni ključ vrijedi najviše 6 mjeseci – datum isteka upisati u admin (System, Sprint 45) i zakazati podsjetnik
  dva tjedna prije isteka.

## 4. Što Kresimir testira
1. iPhone (Safari i instalirana PWA) i računalo: „Mit Apple anmelden“ → povratak u igru prijavljen.
2. Prijava s „Hide My Email“ → račun radi; kasnija prijava kodom na pravu adresu nudi povezivanje, ne pravi novi račun bez pitanja.
3. Gost s vožnjom → prijava Appleom → vožnja ostaje na računu.
4. Odjava i ponovna prijava Appleom → isti račun.
