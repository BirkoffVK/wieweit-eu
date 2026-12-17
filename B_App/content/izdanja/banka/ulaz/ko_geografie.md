# Topic bank 97-04 – KO – area `geografie`

You write a bank of NEW quiz topics for the daily game "WieWeit?" ("Name …" – the player types one answer; rarer correct answers
earn more). The bank feeds the next three editions (ed_04, ed_05, ed_06). Later a cheaper model writes the actual questions and answer
lists from your topics, so each topic must be clear and unambiguous.

**KO bank – the continent game "Europe and the Americas".** Every topic must work for players from EVERY European and American country, in every
language: never about one country, region or language. Answers come from all of Europe and both Americas. Topics are language-neutral
(no words, letters, spelling, sayings).

## Task
Write **about 81 topics** for area `geografie`, spread over its 18 subgroups below (≈ 4.5 per subgroup; more where the subgroup is rich,
fewer where it is thin – every subgroup at least 3).

Every topic:
1. **Open category**: many correct answers (at least ~30 possible, ideally 100+); everybody knows at least 3–5. No small closed sets,
   no trick or expert questions.
2. **NEW**: not on the forbidden list below and not a rewording of one (also not the same kind of answers under another name).
   Topics in your own list must not repeat each other either.
3. Clear limits: what counts and what does not, in one short sentence.
4. Expected difficulty: L (easy – obvious answers), M (medium), S (hard – needs knowledge, but no expert terms).
   Aim for roughly L : M : S = 5 : 2 : 1.
Subgroup names come from the British edition – read them as generic categories.

## Output
Write ONE file with the Write tool: `C:\B_U_26\wieweit-eu\B_App\content\izdanja\banka\izlaz\ko_geografie.tsv`
Tab-separated, header line exactly as below, one topic per line, nothing else:

```
podgrupa	tema	granice	tezina	napomena
01.02	cities with a famous cathedral	only cities, not villages; the cathedral must be well known	M	
```
- `tema` in English, 3–10 words; `granice` in English; `napomena` optional (e.g. "not for small countries").
- Do not write anything else, no other files.

## Subgroups of `geografie`
- 01.01 – British Towns & Regions › Towns on Rivers
- 01.02 – British Towns & Regions › Cities & Counties
- 01.03 – British Towns & Regions › Place Names & Their Endings
- 01.04 – British Towns & Regions › Regions & Landscapes
- 01.05 – British Towns & Regions › Seaside Resorts & Holiday Spots
- 01.06 – British Towns & Regions › Metropolitan Areas & Conurbations
- 02.01 – Europe & Our Neighbours › Austria: Cities & States
- 02.02 – Europe & Our Neighbours › Switzerland: Cantons & Cities
- 02.03 – Europe & Our Neighbours › European Capitals
- 02.04 – Europe & Our Neighbours › Mediterranean & Holiday Islands
- 02.05 – Europe & Our Neighbours › Rivers & Mountains of Europe
- 02.06 – Europe & Our Neighbours › Neighbouring Countries & Border Regions
- 05.01 – Travel & Holidays › Suitcase & Packing List
- 05.02 – Travel & Holidays › Popular Holiday Destinations
- 05.03 – Travel & Holidays › Camping & the Great Outdoors
- 05.04 – Travel & Holidays › Famous Sights of Europe
- 05.05 – Travel & Holidays › Beach, Sea & Swimming Pool
- 05.06 – Travel & Holidays › Hotels, Accommodation & Flights

## Forbidden – topics that already exist (11)
- european capital cities
- european coastal holiday regions
- european mountain ranges
- greek islands
- items in hand luggage
- mediterranean holiday islands
- polish cities
- toiletry bag items
- travel electronics and accessories
- types of holiday
- world-famous european museums

## Existing KO questions in this area (do not repeat)
- 02.03.01 Name a European capital.
- 02.04.01 Name a popular holiday island in the Mediterranean.
- 02.04.02 Name a Greek island.
- 02.05.02 Name a well-known mountain range in Europe.
- 02.06.04 Name a well-known city in Poland.
- 05.01.02 What must you have in your hand luggage when flying?
- 05.01.03 What do you pack in your toiletry bag when travelling?
- 05.01.08 Name an electronic device or accessory for travel.
- 05.02.09 Name a type of holiday.
- 05.04.05 Name a world-famous museum in Europe.
- 05.05.10 Name a well-known coast or beach region in Europe.
