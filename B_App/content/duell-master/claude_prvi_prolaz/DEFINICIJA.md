# Claude – prvi prolaz provjere točnosti

U svakom pitanju matične baze (`../duell_de_NN.json`) stoji polje:

```json
"pruefung": {"claude_1": "ok", "gemini_1": null, "chatgpt_1": null}
```

Ova mapa sadrži primjedbe prvog Claudeova prolaza: **jedna datoteka po ulaznoj datoteci** (`claude1_duell_de_NN.tsv` uz `duell_de_NN.json`). Prefiks `claude1_` = model i prolaz,
da datoteke svih modela (`gemini1_…`, `chatgpt1_…`) mogu stajati u istoj mapi.
U datoteci primjedbi su samo pitanja s oznakom `greska` ili `nesigurno`. Pitanje s oznakom `ok` nema redak.

## Kako je prolaz rađen

- Model: Claude (agenti u Claude Codeu), **bez pretraživanja weba** – samo iz znanja modela.
- Agent čita pitanje, točan odgovor, tri netočna odgovora i sva četiri objašnjenja. **Ništa ne ispravlja**, samo ocjenjuje.
- Ocjena vrijedi za tekst pitanja kakav je bio u trenutku ocjenjivanja. Kad se pitanje kasnije ispravi (alat `_qa/master_tool.py fix`),
  sve tri oznake se brišu (`null`) i pitanje treba ocijeniti ponovno.

## Značenje oznaka

| Oznaka | Značenje |
|---|---|
| `null` | pitanje još nije ocijenjeno (ili je nakon ocjene izmijenjeno) |
| `ok` | po znanju modela vrijedi SVE od navedenog niže; model nije našao ništa sporno |
| `greska` | model je uvjeren da barem jedna točka ne vrijedi – u primjedbi piše koja i zašto |
| `nesigurno` | model ne zna dovoljno da potvrdi barem jednu točku (malo mjesto, godina, broj, podatak koji se mijenja, manje poznata osoba ili marka) |

### Što mora vrijediti za `ok`

1. **Točan odgovor odgovara pitanju** – tvrdnje u pitanju su istinite i vode na `richtig`.
2. **Odgovor je jednoznačan** – nijedan od tri netočna odgovora nije također točan odgovor na to pitanje (ni sinonim, ni nadskup).
3. **Objašnjenje točnog odgovora je istinito.**
4. **Sva tri objašnjenja netočnih odgovora su istinita** (govore istinu o toj opciji).
5. **Pitanje je razumljivo i jezično ispravno** toliko da ga igrač može riješiti (gruba gramatička greška ili besmislena rečenica = `greska`).

### Što `ok` NE znači

- **Nije provjereno na webu.** `ok` znači „modelu poznato i uvjerljivo“, ne „potvrđeno izvorom“.
- Ne govori ništa o težini pitanja, stilu, duljini ni o tome je li pitanje zanimljivo.
- Prelagano pitanje (netočne opcije iz posve druge skupine) i dalje je `ok`.
- Ista pitanja pod dvije šifre i objašnjenja u obliku natuknice („Pojam: opis“) nisu greška (odluke 30. 11. 2026).

### Granica između `greska` i `nesigurno`

- `greska`: model može reći što je točno umjesto toga (npr. „E3 ulazi iz Luksemburga, ne iz Belgije“).
- `nesigurno`: model sumnja ili ne zna, ali ne može tvrditi suprotno (npr. „ne znam leži li mjesto južno od A8“).
- U dvojbi između `ok` i `nesigurno` bira se `nesigurno` – ta pitanja idu na provjeru uz web.

## Stupci datoteke primjedbi

| Stupac | Sadržaj |
|---|---|
| `sifra` | šifra pitanja |
| `oznaka` | `greska` ili `nesigurno` |
| `sporno` | na što se primjedba odnosi: `pitanje`, `tocan_odgovor`, `jednoznacnost`, `objasnjenje_tocnog`, `netocna_1` / `netocna_2` / `netocna_3` (opcija ili njezino objašnjenje, redom kao u pitanju), `jezik` |
| `napomena` | što točno ne stoji i, kod greške, što je točno |

Datoteke su tablice odvojene tabulatorom (UTF-8) – otvaraju se u Excelu.

## Pristranost

Pitanja su pisali i ispravljali Claudeovi agenti, pa isti model lakše previdi vlastitu grešku. Oznaka `claude_1` je zato jedan od tri glasa
(uz `gemini_1` i `chatgpt_1`), ne konačna presuda.
