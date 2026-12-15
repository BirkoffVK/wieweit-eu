# 90-10 – Prompt za ikone Interrail regija (ChatGPT / Gemini)

Složeno 12. 12. 2026. Za Kresimira: prompt ispod (engleski) zalijepi u ChatGPT i u Gemini.
- **Priloži sliku** `A_Doku/AB_Art/blender/render/_kategorien.png` (naše ikone kategorija) – to je stil koji moraju pogoditi.
- Prvo traži **prvih 6** (zajednička, DACH, Ex-YU, Britanski otoci, Francuska, Apenini); kad stil sjedne, ostale u skupinama po 6–8.
- Rezultate spremi u `A_Doku/AB_Art/znakovi/` pod imenima iz stupca „File“ (npr. `ir-dach.png`). Upis u igru: admin, nakon podsprinta 90-10.
- Izvor popisa regija: `Sprint-87/87-01a_Interrail_popis_regija.md` (27 regija, dogovoreno 12. 12.).

---

## PROMPT (copy everything below)

You are designing a **set of 28 small round icons** for a daily railway quiz game called "WieWeit?". Players travel by train across a map
and answer questions. Besides national games (which use the country flag), the game has **"Interrail" games: each one covers a region made of
several countries, or a part of a very large country**. Regions have no flag, so each needs its own icon. One more icon is for the
**"Common ride"** – the same questions played in every country.

I attach a picture of our existing category icons. **Match that style exactly** – the new icons must look like part of the same family.

### Style (same for all 28)

- A **round disc** in one saturated colour, with a soft 3D look (slightly raised rim, gentle shadow, light from the top left) – like a glossy button or token.
- On the disc **one simple raised symbol**, built from clean, chunky shapes. Symbol colours: **white, warm yellow and dark charcoal only**
  (the disc colour is the only other colour).
- **One clear motif per icon**, strong silhouette, very little detail. The icon is shown at **22–40 px** on a phone, so it must stay readable when tiny.
- Same disc size, same camera angle (straight on), same margin on every icon.
- **Square image, 1024 × 1024 px, transparent background** (if transparency is not possible: a plain flat light background #F5F6F3). PNG.

### Hard rules

- **No text, letters, numbers or abbreviations.**
- **No flags, no flag colour patterns, no coats of arms, no national emblems, no stars-and-stripes, no maple-leaf-as-flag.**
- **No famous buildings or monuments** (no Eiffel Tower, Big Ben, Colosseum, Statue of Liberty, Sydney Opera House …) and no brand logos.
  Use nature, landscape, plants, animals or a generic everyday object that people of the region recognise as theirs.
- No people, no faces.
- Every icon must be **clearly different from the others** in both motif and disc colour; regions that are neighbours should get clearly different colours.
- Do not reuse motifs that already exist in the attached category set as the only motif (globe, train front, plain mountain, suitcase, plain tree).

### The 28 icons

"Area covered" tells you exactly which countries or parts belong to the region. "Idea" is only a suggestion – propose something better if it is
clearer at small size, as long as it follows the rules.

**Common**

| # | File | Name | Area covered | Idea |
|---|---|---|---|---|
| 0 | `zajednicko` | Common ride (everyone, every country) | all countries of the game | a compass rose, or a ring of railway track forming a circle |

**Europe – 12 regions**

| # | File | Name | Area covered | Idea |
|---|---|---|---|---|
| 1 | `ir-dach` | DACH | Germany, Austria, Switzerland, Liechtenstein | alpine peak with a fir tree and a small railway viaduct |
| 2 | `ir-benelux` | Benelux | Netherlands, Belgium, Luxembourg | windmill with a tulip |
| 3 | `ir-brit` | British Isles | United Kingdom (England, Scotland, Wales, Northern Ireland), Ireland | lighthouse on a sea cliff |
| 4 | `ir-fr` | France and Monaco | France (mainland with Corsica), Monaco, plus the French-speaking part of Switzerland (Geneva, Vaud, Neuchâtel, Jura, Fribourg, Valais) | bunch of grapes with a vine leaf, or a sprig of lavender |
| 5 | `ir-iber` | Iberia | Spain (with Balearic and Canary Islands), Portugal (with Azores and Madeira), Andorra, Gibraltar | sun over the sea with an orange on a branch |
| 6 | `ir-apen` | Apennines and Malta | Italy, San Marino, Vatican City, Malta, plus Italian-speaking Switzerland (Ticino) | cypress trees on a rolling hill, or an olive branch |
| 7 | `ir-nord` | North and Baltic | Sweden, Norway, Denmark, Faroe Islands, Finland, Iceland, Estonia, Latvia, Lithuania | fjord between steep cliffs with a pine tree, or a snowflake over water |
| 8 | `ir-v4` | Central Europe (V4) | Poland, Czechia, Slovakia, Hungary | river bend with an arched bridge, or a generic hilltop castle tower |
| 9 | `ir-exyu` | Ex-YU | Croatia, Slovenia, Bosnia and Herzegovina, Serbia, Montenegro, North Macedonia, Kosovo | rocky coast with small islands and a sailing boat |
| 10 | `ir-jie` | Southeast | Romania, Moldova, Bulgaria, Greece, Cyprus, Albania | olive tree by the sea, or a clay amphora |
| 11 | `ir-istok` | East and Caucasus | Ukraine, Georgia, Armenia, Azerbaijan | sunflower in front of a high mountain |
| 12 | `ir-tr` | Turkey | Turkey | hot-air balloon over cone-shaped rocks, or a tulip-shaped tea glass |

**United States – 6 regions**

| # | File | Name | Area covered | Idea |
|---|---|---|---|---|
| 13 | `ir-us-ne` | Northeast | Connecticut, Maine, Massachusetts, New Hampshire, Rhode Island, Vermont, New Jersey, New York, Pennsylvania | generic skyline of tall skyscrapers |
| 14 | `ir-us-mw` | Midwest | Illinois, Indiana, Michigan, Ohio, Wisconsin, Iowa, Kansas, Minnesota, Missouri, Nebraska, North Dakota, South Dakota | barn with a grain silo and an ear of corn |
| 15 | `ir-us-se` | Southeast | Delaware, Washington D.C., Florida, Georgia, Maryland, North Carolina, South Carolina, Virginia, West Virginia, Alabama, Kentucky, Mississippi, Tennessee | palm tree on a beach, or a peach |
| 16 | `ir-us-sc` | Texas and South Central | Texas, Louisiana, Oklahoma, Arkansas | cowboy hat (no star) |
| 17 | `ir-us-mt` | Mountain West | Arizona, Colorado, Idaho, Montana, Nevada, New Mexico, Utah, Wyoming | flat-topped red rock (mesa) with a cactus |
| 18 | `ir-us-pac` | Pacific | California, Oregon, Washington, Alaska, Hawaii | big ocean wave with a surfboard |

**Canada – 3 regions**

| # | File | Name | Area covered | Idea |
|---|---|---|---|---|
| 19 | `ir-ca-e` | Eastern Canada | Québec, New Brunswick, Nova Scotia, Prince Edward Island, Newfoundland and Labrador | whale tail rising from the sea, or a small fishing boat |
| 20 | `ir-ca-on` | Ontario | Ontario | wide waterfall, or a canoe on a lake |
| 21 | `ir-ca-w` | West and North | Manitoba, Saskatchewan, Alberta, British Columbia, Yukon, Northwest Territories, Nunavut | moose (or bear) in front of a snowy peak |

**Brazil – 4 regions**

| # | File | Name | Area covered | Idea |
|---|---|---|---|---|
| 22 | `ir-br-se` | Southeast | São Paulo, Rio de Janeiro, Minas Gerais, Espírito Santo | rounded coastal rock rising from a bay, or a coffee branch with beans |
| 23 | `ir-br-ne` | Northeast | Maranhão, Piauí, Ceará, Rio Grande do Norte, Paraíba, Pernambuco, Alagoas, Sergipe, Bahia | coconut palm with a small sail raft on the beach |
| 24 | `ir-br-s` | South | Paraná, Santa Catarina, Rio Grande do Sul | araucaria pine (umbrella-shaped tree) |
| 25 | `ir-br-nco` | North and Centre-West | Acre, Amapá, Amazonas, Pará, Rondônia, Roraima, Tocantins, Goiás, Mato Grosso, Mato Grosso do Sul, Federal District | toucan, or a big rainforest leaf over a river |

**Australia – 2 regions**

| # | File | Name | Area covered | Idea |
|---|---|---|---|---|
| 26 | `ir-au-e` | East | New South Wales, Australian Capital Territory, Queensland | coral with a reef fish |
| 27 | `ir-au-sw` | South and West | Victoria, South Australia, Tasmania, Western Australia, Northern Territory | kangaroo in front of a large red rock |

### What I need from you

1. **First only these six**, so we can agree on the style: `zajednicko`, `ir-dach`, `ir-exyu`, `ir-brit`, `ir-fr`, `ir-apen`.
   One image per icon, plus one sheet with all six side by side on a light and on a dark background.
2. For each icon tell me in one line: motif and disc colour (hex).
3. After I approve the style, make the rest in groups (Europe, United States, Canada + Brazil + Australia), keeping exactly the same style.
4. At the end, one overview sheet with all 28 at small size (40 px each) so I can check they are all readable and different.

---

## Jedna ikona posebno (ako alat radi samo sliku po sliku)

```
Round game icon, same style as the attached set: one saturated colour disc with a soft 3D raised rim and gentle shadow, light from top left;
on it one simple raised symbol in white, warm yellow and dark charcoal only. Motif: <IDEA FROM THE TABLE>. Represents the region: <AREA COVERED>.
No text, no letters, no numbers, no flags, no coats of arms, no famous buildings, no people. Strong silhouette, readable at 32 px.
Square 1024 × 1024, transparent background, icon centred with a small even margin.
```
