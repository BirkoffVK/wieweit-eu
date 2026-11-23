# 36_Sprint_FINAL_UX_QA_RELEASE_GATE.md

**Projekt:** Wie weit?  
**Prioritet:** Obavezan prije objave  
**Status:** Prijedlog  
**Ovisnosti:** Završeni i prihvaćeni prethodni sprintovi.

## 1. Cilj

Provesti neovisnu završnu kontrolu cijele aplikacije i dokumentirano utvrditi spremnost za javnu objavu.

Nijedna značajna UX/UI promjena ne smatra se završenom bez ponovnog testiranja.

## 2. Obuhvat

Cijela aplikacija, svi glavni korisnički tokovi, mobilni i desktop prikaz, svijetla i tamna tema, prijava, račun, pretplata, društvene funkcije, karta, pogreške i pravno relevantni zasloni.

## 3. Automatizirane provjere

- Build i postojeći projektni testovi.

- Funkcionalni i integracijski testovi glavnih tokova.

- Lighthouse za relevantne stranice.

- axe i dodatne ručne provjere pristupačnosti.

- Vizualni regresijski testovi.

- Testovi pri različitim širinama zaslona.

- Testovi sporije mreže i oporavka od pogrešaka.

- Provjera pogrešaka u konzoli i neuspjelih mrežnih zahtjeva.

## 4. Performanse

Ciljati:

- LCP ≤ 2,5 sekundi.

- INP ≤ 200 milisekundi.

- CLS ≤ 0,1.

Za stvarne korisničke podatke koristiti 75. percentil. Prije dostupnosti terenskih podataka koristiti laboratorijske testove kao privremenu provjeru, uz jasno navođenje ograničenja.

Provjeriti veličinu resursa, fontove, slike, nepotrebni JavaScript, blokiranje glavne niti i stabilnost rasporeda.

## 5. Ručni testovi

Testirati najmanje jedan stvarni Android i jedan iPhone.

Provesti testove pri 320, 360, 380, 414, 768 i 1280 CSS px te pri relevantnom povećanju sadržaja.

Ponoviti sve kritične korisničke tokove, uključujući pogreške i oporavak.

Provjeriti vidljivost fokusa, navigaciju tipkovnicom, čitače zaslona i smanjene animacije.

## 6. Kontrola teksta

Ponoviti pravilo 1.7 na svim zaslonima nakon redizajna.

Provjeriti jesu li uklonjena ponavljanja, nepotrebna objašnjenja i nedosljedni nazivi.

Provjeriti da pravne i sigurnosne informacije nisu izgubljene.

## 7. Kontrola povjerenja

Provjeriti prikaz cijena, pretplate, otkazivanja, privatnosti i brisanja računa.

Pravni status BFSG-a i drugih relevantnih obveza potvrditi odgovarajućom stručnom provjerom, ne samo UX testiranjem.

## 8. Kriteriji za odluku o objavi

Objava se ne odobrava ako postoji:

- Otvoreni potvrđeni problem težine 4.

- Neodobreni problem težine 3 u kritičnom toku.

- Poznata ozbiljna pogreška u kupnji ili otkazivanju.

- Kritičan gubitak korisničkih podataka ili napretka.

- Neprovjeren glavni mobilni tok.

- Poznato ozbiljno kršenje pristupačnosti bez odobrenog plana rješavanja.

Manji problemi moraju biti dokumentirani s vlasnikom i planom popravka.

## 9. Završna isporuka

- Jedinstveni izvještaj svih nalaza.

- Matrica pokrivenosti zlatnih pravila.

- Rezultati automatiziranih i ručnih testova.

- Snimke završnog stanja.

- Popis poznatih ograničenja.

- Preporuka GO / NO-GO.

- Evidencija odobrenja.

**Definition of Done:** Svi kriteriji za objavu ispunjeni su ili je iznimka izričito dokumentirana i prihvaćena tamo gdje je dopuštena.

**Konačna odluka:** Kresimir.
