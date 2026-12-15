mozes li predloziti koncept kako bi se pozadine i vizuali jednostavno mijenjali u app zavisno od drzave i karte koja je izabrana

Za igru koja će pokrivati cijelu Europu, Rusiju, Kazahstan, obje Amerike i Australiju (50+ država + međunarodne rute), ručno crtanje jedinstvenih slika za svaku državu je neodrživo. Najbolje rješenje je **modularni, podatkovno vođen sustav (CSS varijable + slojeviti SVG)** u kojem se svaka pozadina sastavlja dinamički u kodu.

## 1. Troslojna arhitektura pozadine (SVG + CSS)

Umjesto jedne teške slike, pozadina ekrana sastoji se od 3 lagana sloja koja se neovisno mijenjaju:

- **Sloj 1 – Boje i atmosfera (CSS Custom Properties):** Osnova je uvijek mirna `#F5F6F3` (ili tamna u *dark modeu*), a prigušene boje zastave definiraju se kao CSS varijable (`--c-primary`, `--c-secondary`, `--c-accent`).

- **Sloj 2 – Geografski biom / donji rub (Biblioteka od 6–8 SVG-ova):** Umjesto 60 različitih pejzaža, napraviš malu biblioteku univerzalnih SVG silueta za donji rub i zaglavlje. Isti SVG automatski prima boje odabrane države preko `fill="var(--c-primary)"`.

- **Sloj 3 – Fragment željezničke karte (Dinamički SVG u gornjem desnom kutu):** Budući da igra već ima podatke o stvarnim rutama, gornji desni kut može prikazivati pojednostavljeni SVG isječak (ili generičku mrežu pruga) obojen varijablama države.

### Primjer mapiranja bioma (kako 6 predložaka pokriva cijeli svijet)

| SVG Biom (predložak) | Vizualni motiv                       | Države koje ga koriste (uz vlastitu paletu)              |
| -------------------- | ------------------------------------ | -------------------------------------------------------- |
| **`mountains`**      | Slojeviti alpski vrhovi i tuneli     | Švicarska, Austrija, Norveška, Čile, Peru                |
| **`coast_islands`**  | Valovita obala i mali otoci          | Hrvatska, Grčka, Italija, UK, Irska, Malta, Portugal     |
| **`plains_rivers`**  | Blagi brežuljci, rijeke i mostovi    | Njemačka, Francuska, Poljska, Mađarska, Srbija, Ukrajina |
| **`steppe_desert`**  | Široke ravnice, kanjoni ili dine     | Kazahstan, Australija, SAD (Zapad), Meksiko, Argentina   |
| **`taiga_lakes`**    | Siluete borova i jezera              | Rusija, Finska, Švedska, Kanada, Estonija, Latvija       |
| **`urban_grid`**     | Geometrijske linije pruga i čvorišta | Nizozemska, Belgija, SAD (Istočna obala), Brazil         |

## 2. Konfiguracija po državi (jedan JSON / TS objekt)

Svaka država u aplikaciji treba samo kratki zapis koji povezuje paletu, biom i eventualni specijalni detalj. Kad igrač odabere državu, aplikacija samo promijeni `data-country="hr"` na glavnom kontejneru (ili učita objekt iz konfiguracije):

JSON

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

U CSS-u SVG elementi jednostavno čitaju te varijable:

CSS

```css
.bg-biome-layer .layer-back  { fill: var(--c-accent); transition: fill 0.6s ease; }
.bg-biome-layer .layer-front { fill: var(--c-primary); transition: fill 0.6s ease; }
.bg-rail-line                { stroke: var(--c-secondary); transition: stroke 0.6s ease; }
```

## 3. Kako riješiti međunarodne rute (Interrail / Orient Express)

Za specijalne rute koje prolaze kroz više država, ovaj sustav daje jako efektan rezultat bez dodatnog crtanja:

1. **Prijelaz boja kroz 8 pitanja:** Kako igrač odgovara na pitanja (npr. pitanje 1–2 u Njemačkoj, 3–4 u Austriji, 5–6 u Mađarskoj, 7–8 u Turskoj), aplikacija samo mijenja aktivni `palette` objekt na temelju trenutne stanice na ruti. Zbog CSS `transition: fill 0.8s ease`, pozadina se **neprimjetno i glatko pretapa** iz palete jedne države u drugu dok vlak napreduje.

2. **Traka u zaglavlju (Header Strip):** Za međunarodne rute zaglavlje koristi dinamički CSS `linear-gradient` koji spaja `--c-primary` svake države na ruti u jedan kontinuirani pojas (npr. `linear-gradient(90deg, #2B2E30, #C85A53, #5C8A68, #4A7B9D)`), preko kojeg ide jedan zajednički SVG sloj vlaka i pruge.

## 4. Automatski Dark Mode

Budući da su sve boje u CSS varijablama, *Dark Mode* (tema noćnog vlaka) ne zahtijeva nove slike:

- Pozadina se mijenja iz `#F5F6F3` u tamnoplavu/antracit `#12181E`.

- SVG slojevi ostaju potpuno isti, ali im se smanji `opacity` (npr. na `0.25–0.35`) ili se linijama pruge doda suptilni `filter: drop-shadow(0 0 4px var(--c-secondary))` za efekt osvijetljene noćne karte.

Želiš li da ti napišem konkretan, minimalni **HTML/CSS/JS prototip** (jedan fajl) u kojem možeš klikati između 4–5 država (npr. Hrvatska, Njemačka, Kazahstan, SAD, Orient Express) i odmah uživo vidjeti kako se pozadina i zaglavlje mijenjaju?
