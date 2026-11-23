# Zvukovi igre (Sprint 24)

Generirani programom (`B_App/tools/klang_erzeugen.py`, odluka Kresimira 23. 11. 2026: varijanta A – bez licenci).
**Zamjena:** bolji zvuk spremi pod istim imenom (mp3, mono, kratko, ~1 s) – kod se ne mijenja. Novi zvukovi iz
programa: `python tools/klang_erzeugen.py web/public/klang` (iz `B_App`; treba numpy, scipy, ffmpeg).

| datoteka | kada |
|---|---|
| zu_fuss, fahrrad, bus, auto, zug, schnellzug, flugzeug, rakete | točan odgovor – vozilo (kao u content/regeln.yaml) |
| signal | nema pogotka („Signalstörung“) |
| ziel | stigao na cilj |
| radar | geblitzt |
| erfolg | novi Erfolg (Tagesbilanz) |
| duell_tick | duel: zadnjih 5 sekundi |
| duell_richtig / duell_falsch | duel: odgovor |
| duell_sieg / duell_niederlage | duel: kraj (pobjeda / poraz; remis bez zvuka) |
