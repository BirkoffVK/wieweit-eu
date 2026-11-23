# 32_Sprint_MOBILE_FIRST_TEMELJ.md

**Projekt:** Wie weit?  
**Prioritet:** Visok  
**Status:** Prijedlog — potrebna usporedba s postojećim sprintovima  
**Preduvjet:** Završena inventura zaslona i potvrđen opseg.

## 1. Cilj

Osigurati da se cijela aplikacija može ugodno, razumljivo i pouzdano koristiti na mobilnim uređajima, bez oslanjanja na desktop raspored.

Mobile-first mora biti osnovni način izrade i provjere sučelja.

## 2. Obuhvat

Svi zasloni: Heute, Freunde, Duell, Reisen, Bahnhöfe, Karte, Mehr, Fahrgast, Regio, pozivnice, prijava, pretplata i dijalozi.

## 3. Zadaci

1. Popisati sve rute, zaslone, modalne prozore i fiksne elemente.

2. Pregledati postojeće breakpointove i pronaći elemente koji ovise o fiksnim širinama.

3. Testirati širine 320, 360, 380, 414, 768 i 1280 CSS px.

4. Pregledati mobilnu navigaciju i predložiti raspored najvažnijih odredišta.

5. Provjeriti dodirne površine; projektni cilj je najmanje 44 × 44 CSS px za većinu kontrola.

6. Provjeriti safe-area prostor, virtualnu tipkovnicu i dinamičnu visinu viewporta.

7. Provjeriti rad s jednom rukom, posebno na zaslonu Heute.

8. Provjeriti skrolanje, dijaloge, povratak i očuvanje stanja pri promjeni orijentacije.

9. Provjeriti tekst pri povećanju i korisničkim postavkama veličine fonta.

10. Dokumentirati sve razlike između Androida, iOS-a i desktopa.

## 4. Pravila izvedbe

- Ne skrivati bitne funkcije samo zato što nema dovoljno prostora.

- Ne koristiti smanjivanje fonta kao glavni način rješavanja problema.

- Izbjegavati vodoravno skrolanje cijele stranice.

- Ne uvoditi geste bez dostupne alternativne kontrole.

- Ne mijenjati poslovnu logiku bez odobrenja.

- Mobilna navigacija mora biti stabilna i predvidljiva.

## 5. Kriteriji prihvaćanja

- Nema nenamjernog horizontalnog skrolanja na testiranim širinama.

- Nema preklapanja teksta, gumba, navigacije i modalnih prozora.

- Tipkovnica ne zaklanja aktivno polje ni nužnu radnju.

- Glavni korisnički tokovi rade na stvarnom Androidu i iPhoneu.

- Sve važne kontrole dostupne su bez preciznog pogađanja sitnih elemenata.

- Na 320 CSS px i pri povećanju sadržaj se prilagođava u skladu s primjenjivim WCAG kriterijima.

## 6. Testovi

Izvesti automatizirane responsive testove i ručne testove na stvarnim uređajima. Snimiti početno i završno stanje svakog promijenjenog zaslona, u svijetloj i tamnoj temi.

Testirati i sporu mrežu, promjenu orijentacije, povratak iz drugog taba i prekid rada tijekom dnevne vožnje.

## 7. Isporuka

- Popis mobilnih problema s težinom 0–4.

- Evidencija izmijenjenih komponenti.

- Snimke prije i poslije.

- Rezultati testova.

- Popis preostalih ograničenja.

**Definition of Done:** Nema otvorenih potvrđenih problema težine 4 i nijednog neodobrenog problema težine 3 u obuhvaćenim mobilnim tokovima.

**Odobrenje:** Kresimir potvrđuje promjene navigacije i strukture prije implementacije.
