# Wie weit? – ideja: sve besplatno, zarada od sponzora vozila (21. 11. 2026)

> **Stanje:** ideja iz razgovora s mobitela (Kresimir, 21. 11. 2026, 12:15–12:22). **Još nije odluka.**
> **Odgođeno (odluka Kresimira 21. 11. 2026, 12:29):** na pretplatu i opseg besplatnog/plaćenog vraćamo se tek kad su
> gotovi Reisen, Bahnhöfe, Duell i korisničke lige (`Done/PLAN_sljedeci_sprintovi.md`). Do tada pravila iz 06b ostaju.

## Kresimirove misli (njegovim riječima, sažeto)
1. **Regio-lige preko dnevnog trokuta:** tri kolodvora dnevnog trokuta svaki dan postaviti u područja triju Regio-liga;
   te tri lige su tog dana otvorene svima, a za ne-pretplatnika vrijede ista pravila vidljivosti kao u Bundesligi.
2. **„Ako se reklamiramo kao besplatna stranica, onda trebamo i biti besplatni.“**
3. Cijelo vrijeme razmišlja o **prodaji vozila kao reklamnih mjesta**. Za bolju cijenu trebaju posjeti, a za posjete
   igra mora biti (besplatna) usluga.

## Kako bi to izgledalo (Claudeov prijedlog za razgovor)
- **Model:** sve igre besplatne (Bundesliga, Regio-lige, Freundesligen); zarada od **sponzora vozila**; pretplata samo
  za dodatke.
- **Sponzor vozila:** vozila ostaju neutralna, marka samo kao označeni sponzor („Schnellzug – präsentiert von …“) – u skladu
  s pravilom iz `B_App/CLAUDE.md`. 8 odgovora = 8 vozila po vožnji → više prikaza po igraču dnevno.
- **Regio = regionalni sponzori** (regionalna banka, prijevoznik, turizam): plaćaju za publiku svoje regije → otvorene
  Regio-lige imaju vrijednost, zatvorene malo igrača.
- **Bez AdSensea** (već odlučeno 19. 11.) → bez reklamnih kolačića i praćenja; „čista stranica“ kao prodajni argument.
- **Pretplata (dodaci umjesto otključavanja):** cijeli Fahrtenbuch i povijest, više Freundesliga, Duell, statistika,
  možda „bez sponzora“. Paddle i cijena mogu ostati.

## Što treba
- **Brojke od prvog dana:** dnevni igrači (ukupno i po regiji), prikazi po vozilu – brojati na serveru iz vožnji, bez
  praćenja osoba. Sponzor će to tražiti.
- **Označavanje reklame** (DE: „Anzeige“ / „präsentiert von“) → pravni tekstovi, Sprint 07.
- **Mjesto za sponzora uz vozila** u igri (zasad prazno ili probni natpis).

## Otvorena pitanja (kad dođemo na pretplatu)
1. Je li model „sve igre besplatne, zarada od sponzora, pretplata za dodatke“? (mijenja dio odluka iz Sprinta 06b:
   Regio samo s Aboom, proba 14 dana)
2. Ako jest: Regio-lige **uvijek** otvorene ili samo **tri dnevno** preko trokuta (ideja 1)?
3. Što ostaje u pretplati, ostaje li proba od 14 dana i cijena 3,99 € / 29,99 €?
4. Što s tekstovima iz Sprinta 15 (zaključana Regio stranica s cijenom, „mit dem Abo“ tekstovi)?

## Pogođeno u kodu (ako se odluči)
- `public.recht()` / `mein_status()` (prava za `spiel…`), `RegioSperre` u `web/components/Abo.tsx`, `LigaWahl.tsx` (🔒),
  `AboTeil` tekstovi, Edge funkcija `fahrt` (403 za Regio bez prava), `06_…` dokument.
- Plan trokuta: ako vrijedi ideja 1 – tri kolodvora u tri različite regije (`web/scripts/plan.mjs`, regije iz Bundeslanda).
