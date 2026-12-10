# 77-10 – Ponovno slaganje kroz admin i provjera

Dio Sprinta 77. Nakon zajedničkog deploya (baza, Edge, Worker, igra, admin – Kresimir).

## Koraci (Kresimir u adminu, Claude provjerava bazu)

1. **Igre:** IG001-K-DE-L-de, IG002-K-HR-L-hr, IG003-K-GB-L-en aktivne; Dan 1 po igri.
2. **Rute:** za DE, HR, GB složiti rute (npr. 100 po karti).
3. **Paketi:** za de, hr, en složiti pakete iz izvora igre (izdanje 02).
4. **Raspored:** za svaku aktivnu igru od Dana 1 do +30 dana.
5. Noćni poslovi ponovno uključeni (pauzirani u 77-02).
6. **Provjera u igri:** gost (uređaj hr-HR → IG002), prijava, vožnja, rezultat, ljestvica dana, duel (hr protiv hr), promjena igre u Fahrgastu.
7. **Testdaten:** napraviti za sve igre, provjeriti statistiku, obrisati.
8. **Dokumentacija:** `A_Doku/AA_Strategija/wie-weit-izvor-istine.md` (novi pojmovi i tablice), `B_App/CLAUDE.md`, README sprintova, NASTAVAK.

## Gotovo kad

- Sve tri igre igraju se od početka do kraja; u bazi nema starih pojmova (`spiele`, `zielgruppen`, `country`, `daily_offer_gruppe`).
- Izvor istine opisuje karte, jezike, igre, rute, pakete i raspored.
