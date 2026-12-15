# Prijevod novih tekstova sučelja (13. 12. 2026)

Kresimir: „idemo to napraviti – pusti agente, imam tokena u pretplati“. 34 nova ključa (vodič, dobrodošlica, uvod u Lernen, tri vožnje, „Nächste Fahrt“,
„Duell: …“, skupine igara, ljestvica „Gesamt“) bila su samo na de / en / hr – 42 od 51 jezika sučelja pokazivalo ih je na njemačkom.
- `izvor.json` (de / en / hr), `rjecnik_<jezik>.json` (postojeći pojmovi sučelja), `UPUTE.md`; 5 agenata (Sonnet, pretplata) × 6 jezika → `izlaz/<jezik>.json`.
- Claudeov pregled: `spoji.js` (34 ključa, ista rezervirana mjesta – 0 grešaka); ujednačeno „zajednička“ = Comune / Gezamenlijk / Comum / Común (ne „zajedno“).
- U BAZI: `migrations/Done/20261213310000_ui_prijevod_novi_texte.sql` – 30 osnovnih jezika × 34 = 1.020 redaka (qa 'import'); varijante (de-AT, fr-CH, es-MX, sr-ME, sq-XK …)
  nasljeđuju osnovni jezik. Svih 33 osnovna jezika potpuno. Trošak API: 0 $.
