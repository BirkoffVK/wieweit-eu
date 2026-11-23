# 34_Sprint_DESIGN_SYSTEM_I_REDESIGN.md

**Projekt:** Wie weit?  
**Prioritet:** Visok  
**Status:** Prijedlog  
**Ovisnosti:** Rezultati sprintova 32 i 33.

## 1. Cilj

Izgraditi dosljedan, pristupačan i održiv dizajnerski sustav koji omogućuje redizajn cijele aplikacije bez različitih stilova i ponašanja na pojedinim zaslonima.

## 2. Dizajnerski tokeni

Definirati zajedničke vrijednosti za:

- Boje i njihove semantičke uloge.

- Tipografiju, veličine, težine i prorede.

- Razmake i raspored.

- Zaobljenja i obrube.

- Sjene i slojeve.

- Ikone.

- Stanja fokusa i interakcije.

- Svijetlu i tamnu temu.

- Animacije i smanjeno kretanje.

Vrijednosti ne smiju biti nasumično definirane u svakoj komponenti.

## 3. Zajedničke komponente

Pregledati ili izraditi standardizirane komponente za gumbe, kartice, navigaciju, obrasce, dijaloge, obavijesti, prikaz napretka, prazna stanja, učitavanje, pogreške i potvrde.

Za svaku komponentu dokumentirati:

- Namjenu.

- Varijante.

- Stanja.

- Mobilno ponašanje.

- Tipkovničku interakciju.

- Pristupačne nazive i semantiku.

- Pravila upotrebe i zabranjene obrasce.

## 4. Vizualna hijerarhija

Svaki zaslon mora imati prepoznatljiv naslov ili kontekst, jasnu primarnu radnju i vizualno podređene sekundarne informacije.

Ne koristiti više vizualno jednako naglašenih primarnih gumba u istoj odluci.

Razmake koristiti za grupiranje sadržaja, a ne samo za dekoraciju.

## 5. Stanja interakcije

Obavezno definirati normalno, hover gdje je primjenjivo, fokus, pritisnuto, onemogućeno, učitavanje, uspjeh i pogrešku.

Onemogućena kontrola ne smije biti jedini način objašnjavanja zašto radnja nije dostupna.

## 6. Pristupačnost

Provjeriti kontrast, vidljiv fokus, semantiku, navigaciju tipkovnicom i čitače zaslona.

Podržati prefers-reduced-motion.

Animacija ne smije biti jedini način prenošenja rezultata ili stanja.

## 7. Kriteriji prihvaćanja

- Nema neobjašnjenih razlika između istovrsnih komponenti.

- Svijetla i tamna tema koriste iste semantičke uloge.

- Sve nove komponente imaju dokumentirana stanja.

- Primjenjivi kriteriji WCAG 2.2 AA prolaze provjeru.

- Mobilni prikaz ne gubi funkcionalnost.

- Redizajn ne mijenja logiku igre bez zasebnog odobrenja.

## 8. Testovi

Provesti vizualne regresijske testove, provjere kontrasta, tipkovničke testove, testove čitača zaslona i pregled stvarnih mobilnih uređaja.

## 9. Isporuka

- Dokument dizajnerskog sustava.

- Tokeni i zajedničke komponente.

- Primjeri svih stanja.

- Evidencija zamijenjenih starih stilova.

- Snimke prije i poslije.

- Izvještaj o pristupačnosti.

**Definition of Done:** Novi dizajnerski sustav koristi se dosljedno u dogovorenom opsegu, bez kritičnih vizualnih ili funkcionalnih regresija.

**Odobrenje:** Vizualni smjer i ključne komponente potvrđuje Kresimir prije masovne primjene.
