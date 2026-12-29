# Poveznice za objave (Krešimir 29. 12. 2026.)

Svaka objava i oglas dobiva **svoju** poveznicu, da se u adminu vidi odakle ljudi dolaze.

`https://wieweit.com/?von=<mreža>-<video>-<jezik>`

| Dio | Vrijednosti |
|---|---|
| mreža | `tiktok`, `instagram`, `facebook`, `youtube` … (uvijek puni naziv, isti svaki put) |
| video | `ep25`; stalna poveznica u profilu: `profil` |
| jezik | `hr`, `de`, `en`, `es` … jezik videa, ne zemlja |

Primjeri: `?von=tiktok-ep25-hr`, `?von=instagram-ep25-de`, `?von=instagram-profil`.
Plaćeni oglas uz istu objavu: dodaj `-ad`, npr. `?von=tiktok-ep25-hr-ad`.

- Samo mala slova bez kvačica, brojke i crtica; **najviše 30 znakova**. Neispravna oznaka se zanemari, a dolazak se svrsta po stranici s koje je došao.
- Poveznica vodi na početnu adresu; igra sama odabere zemlju i jezik. Za točno određenu zemlju: `https://wieweit.com/hr/?von=…`.
- U samom videu piše samo `wieweit.com`. Tko adresu upiše sam, broji se kao „Izravno“.
- Oznaka ne nosi ništa o osobi (ni ime, ni nadimak, ni broj kampanje po osobi).
- Uz predaju videa napiši gotove poveznice za sve mreže i jezike tog videa i zapiši ih u datoteku epizode.
- Rezultat: admin › statistika › „Dolasci po izvoru“. Broje se dolasci, ne osobe. Više od 200 različitih oznaka u danu ide pod „Druge stranice“.

Kako radi: `B_App/pravila/poslovno.md`, kod `B_App/worker/src/dolasci.ts`.
