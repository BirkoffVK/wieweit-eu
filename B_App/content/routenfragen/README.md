# Pitanja s rute

Svaki dan jedno pitanje s rute nasumično zamjenjuje jedno od 8 pitanja.
Pitanje se bira iz točaka kroz koje prolazi ruta dana.

## Šifarski sustav

| Razina | Format | Primjer |
| --- | --- | --- |
| Zemlja | ISO kod | `DE`, `AT`, `CH` |
| Regija | Bundesland (ISO 3166-2), austrijska kratica, kanton | `SH`, `BY`, `NOE`, `T`, `ZH`, `GR` |
| Točka | 3 slova, jedinstveno unutar zemlje | `FLE` Flensburg, `MUC` München, `BER` Berlin, `GAP` Garmisch |
| Pitanje | redni broj 01–99 | `DE-SH-FLE-01` |

Cijeli popis točaka sa šiframa i stanjem (`fragen: n`) je u `codes.yaml`.

## Struktura mapa

```
routenfragen/
  codes.yaml
  DE/
    SH_Schleswig-Holstein/
      FLE_Flensburg/
        DE-SH-FLE-01.yaml   ← jedno pitanje = jedna datoteka (isti format kao kategorije)
        …
  AT/
    T_Tirol/INN_Innsbruck/…
  CH/
    GR_Graubuenden/CHU_Chur/…
```

## Format

Isti kao `content/kategorien/`, uz dodatna polja:
`code` (šifra pitanja), `ort` (id točke iz `routen/orte*.yaml`), `bereich: route`, `basis: routenfrage`.

## Cilj

5 pitanja po točki: DE 81 × 5 = 405, AT 30 × 5 = 150, CH 35 × 5 = 175. Ukupno 730.
Pitanja ne smiju biti preuska (barem ~10 odgovora); dobro je kad se vežu uz grad ili regiju
(Stadtteile, specijaliteti, dijalekt, lokalna povijest, okolica).
