# Istraživanje pozadina i modularni vizualni sustav (Gemini)

**Datum:** 12. 12. 2026.  
**Cilj:** Vizualni smjerovi za pozadine dnevne web kviz-igre o željezničkim putovanjima (mobilni ekran 375 px, čista i ravna estetika, `#F5F6F3` baza, prigušene boje zastava isključivo na rubovima bez teksta i grbova).

> **Napomena za slike:** Slike iz ovog razgovora spremi u mapu `A_Doku/AB_Art/pozadine_ideje/gemini/` pod nazivima navedenima u linkovima ispod (ili prilagodi putanje svojim nazivima datoteka).

---

## 1. Stilizirani detalj karte (Njemačka, Hrvatska, Švicarska)

**Koncept:** Sredina ekrana (gdje se nalaze kartice s pitanjima i gumbi) ostaje potpuno mirna i svijetla (`#F5F6F3`). Dekoracija živi isključivo u gornjem desnom kutu i uz donji rub ekrana: tanke linije pruga, točke stanica i apstraktni obrisi obale, rijeka ili planina u prigušenim bojama zastave.

### Njemačka (crna, crvena, zlatna – prigušeno)
![Stilizirani detalj karte - Njemačka](./01_njemacka_karta.jpg)
* **Gornji desni kut:** Stilizirano željezničko čvorište i linije pruga uz nježnu zlatnu rijeku/obalu.
* **Donji rub:** Horizontalna trasa pruge s crvenim i zlatnim točkama stanica.

### Hrvatska (crvena, bijela, plava – prigušeno)
![Stilizirani detalj karte - Hrvatska](./01_hrvatska_karta.jpg)
* **Gornji desni kut:** Stilizirani obris obale i otoka s mrežom pruga u plavoj i koraljno-crvenoj boji.
* **Donji rub:** Valovita linija jadranske obale s prugom koja prati reljef.

### Švicarska (crvena, bijela – prigušeno)
![Stilizirani detalj karte - Švicarska](./01_svicarska_karta.jpg)
* **Gornji desni kut:** Gušća mreža alpskih pruga u prigušenoj terakota-crvenoj boji.
* **Donji rub:** Slojevite, pol prozirne konture planinskih vrhova kroz koje vijuga tanka linija pruge.

---

## 2. Traka u zaglavlju (Austrija – 3 stila)

**Koncept:** Dekorativna traka za zaglavlje (`1125 × 300 px`) iza bijelog naslova. Podloga je dovoljno tamna i mirna da bijeli tekst ostane savršeno čitljiv.

![Traka u zaglavlju - Austrija 3 stila](./02_austrija_zaglavlje.jpg)

1. **Flat geometric (gore):** Oštri, poligonalni planinski vrhovi, vijadukt i mali stilizirani vlak. Najbliže trenutnom *flat* dizajnu igre.
2. **Soft gradient sa suptilnim šumom (sredina):** Mekši prijelazi boja i dubina atmosfere; daje topliji, moderniji dojam.
3. **Line-art map (dolje):** Topografske izohipse i tanke bijele/crvene linije na tamnocrvenoj podlozi. Izuzetno čitljivo za tekst i vrlo lagano za SVG izvedbu.

---

## 3. Animirana pozadina – Storyboard (Srbija)

**Koncept:** Suptilna CSS/SVG petlja koja se odvija isključivo na rubovima ekrana kako ne bi ometala čitanje pitanja.

![Animirana pozadina - Srbija 4 kadra](./03_srbija_animacija.jpg)

* **Gornji desni kut (Valovi boja):** Meki slojevi crvene i plave polako klize i mijenjaju oblik (CSS `@keyframes` ili SVG morphing, trajanje petlje ~12–16 sekundi).
* **Donji rub (Iscrtavanje pruge):** Tanka linija pruge postupno se iscrtava s lijeva na desno (`stroke-dashoffset`), a točke stanica nježno pulsiraju kad linija prođe kroz njih (može biti vezano i uz napredak kroz 8 dnevnih pitanja).

---

## 4. Moodboard – 6 smjerova (Ujedinjeno Kraljevstvo)

**Koncept:** Usporedba 6 različitih dizajnerskih pristupa na istom mobilnom sučelju (zaglavlje, bijela kartica, 4 okrugla gumba).

![Moodboard - 6 smjerova UK](./04_uk_moodboard.jpg)

1. **Stilizirani kut karte (gore lijevo):** Najčišći za čitanje; u *dark modeu* linije dobivaju blagi sjaj.
2. **Gradijentni rub u bojama zastave (gore sredina):** Vrlo suptilan, ne smeta karticama; u *dark modeu* stvara efekt ambijentalnog svjetla uz rubove.
3. **Apstraktni pejzaž na dnu (gore desno):** Odlično uokviruje donje gumbe; u *dark modeu* prelazi u noćnu siluetu brda.
4. **Tekstura papirnate karte s naborima (dolje lijevo):** Najviše „putničkog“ karaktera, ali zahtijeva oprez s kontrastom; u *dark modeu* prelazi u tamni nacrt (*blueprint*).
5. **Geometrijski uzorak tračnica (dolje sredina):** Razigran i moderan, lak za CSS/SVG ponavljanje.
6. **Noćni vlak / Dark Mode (dolje desno):** Tamnoplava baza (`#12181E`) s tankim, blago osvijetljenim prugama — izvrsna čitljivost i snažan ugođaj.

---

## 5. Interrail / Posebne međunarodne linije

**Koncept:** Specijalne rute kroz više država (npr. *Orient Express*: Njemačka → Austrija → Mađarska → Rumunjska → Bugarska → Turska).

![Interrail i Orient Express](./05_interrail_orient_express.jpg)

* **Traka u zaglavlju:** Kontinuirani putnički poster (*vintage travel-poster* štih u *flat* izvedbi) gdje se boje i motivi pejzaža pretapaju iz jedne zemlje u drugu duž iste željezničke linije.
* **Kutna karta:** Prikazuje stvarni prijelaz rute preko granica, pri čemu linija pruge mijenja boju ulaskom u svaku novu državu.

---

## 6. Globalno proširenje (Europa, Rusija, Kazahstan, Amerike, Australija)

**Koncept:** Prikaz kako isti vizualni sustav (karta gore + pejzaž dolje + mirna sredina) funkcionira za vrlo različite regije i palete boja.

![Globalno proširenje - 8 regija](./06_svijet_primjeri.jpg)

* **Gornji red:** SAD (kanjoni, plavo-crveno), Australija (outback, oker-terakota), Rusija (tajga/jezera, tamnoplava-crvena), Kazahstan (stepe, tirkizna-zlatna).
* **Donji red:** Brazil (zeleno-žuto-plavo), Francuska (tamnoplava-crvena mreža), Italija (maslinasto-terakota obala), Kanada (crvena-bijela-borovi).

---

## 7. Tehnički koncept: Modularni sustav za 50+ država (CSS + SVG)

Ručno crtanje pozadina za svaku državu nije održivo. Umjesto toga, pozadina se u aplikaciji sastavlja dinamički iz **3 lagana sloja**.

### A. Troslojna arhitektura
![Troslojna arhitektura pozadine](./07_arhitektura_slojevi.jpg)

1. **Sloj 1 – Baza i atmosfera (CSS varijable):** Mirna pozadina (`#F5F6F3` u svijetlom ili `#12181E` u tamnom načinu).
2. **Sloj 2 – Geografski biom (biblioteka od 6 SVG predložaka):** Donji rub i zaglavlje.
3. **Sloj 3 – Fragment karte (dinamički SVG):** Gornji desni kut, obojen varijablama aktivne države.

### B. Isti SVG predložak, različite države
Jedan te isti SVG za planine ili obalu automatski mijenja izgled promjenom CSS varijabli (`--c-primary`, `--c-secondary`, `--c-accent`):

![Isti SVG predložak u 3 palete](./08_isti_svg_razlicite_drzave.jpg)

| SVG Biom (predložak) | Vizualni motiv | Države koje ga koriste |
| :--- | :--- | :--- |
| `mountains` | Slojeviti alpski vrhovi i tuneli | Švicarska, Austrija, Norveška, Čile, Peru |
| `coast_islands` | Valovita obala i otoci | Hrvatska, Grčka, Italija, UK, Irska, Malta, Portugal |
| `plains_rivers` | Brežuljci, rijeke i mostovi | Njemačka, Francuska, Poljska, Mađarska, Srbija, Ukrajina |
| `steppe_desert` | Ravnice, kanjoni i dine | Kazahstan, Australija, SAD (Zapad), Meksiko, Argentina |
| `taiga_lakes` | Borovi i jezera | Rusija, Finska, Švedska, Kanada, Estonija, Latvija |
| `urban_grid` | Geometrijske pruge i čvorišta | Nizozemska, Belgija, SAD (Istok), Brazil |

### C. Automatski Dark Mode (Noćni vlak)
Nisu potrebne posebne slike za tamni način rada — isti SVG slojevi koriste se na tamnoj podlozi uz smanjen `opacity` bioma i blagi `drop-shadow` sjaj na linijama pruga.

![Automatski Dark Mode](./09_dark_mode_usporedba.jpg)

### D. Primjer konfiguracije u kodu (JSON + CSS)

Svaka država definira se malim konfiguracijskim objektom:

```json
{
  "HR": {
    "biome": "coast_islands",
    "headerStyle": "line-art",
    "palette": {
      "primary": "#4A7B9D",
      "secondary": "#C85A53",
      "accent": "#E8EEF2",
      "headerBg": "#2B4C65"
    },
    "mapSvg": "/assets/maps/hr-corner.svg"
  },
  "KZ": {
    "biome": "steppe_desert",
    "headerStyle": "soft-gradient",
    "palette": {
      "primary": "#4EA3A8",
      "secondary": "#E5B95C",
      "accent": "#F2E6C9",
      "headerBg": "#2D6B70"
    },
    "mapSvg": "/assets/maps/kz-corner.svg"
  }
}
```

CSS automatski animira prijelaz kad igrač promijeni državu ili napreduje duž međunarodne rute (npr. Orient Express):

```css
.bg-biome-layer .layer-back  { fill: var(--c-accent); transition: fill 0.6s ease; }
.bg-biome-layer .layer-front { fill: var(--c-primary); transition: fill 0.6s ease; }
.bg-rail-line                { stroke: var(--c-secondary); transition: stroke 0.6s ease; }
```