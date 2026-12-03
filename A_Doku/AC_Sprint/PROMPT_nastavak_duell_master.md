# Nastavak rada – matična baza duel-pitanja (stanje 1. 12. 2026)

Radimo na projektu WieWeit? (repo `c:\B_U_26\wieweit-eu`). Komunikacija na hrvatskom. Prvo pročitaj `CLAUDE.md`, `B_App/CLAUDE.md` i memoriju (`MEMORY.md`, posebno `project_sadrzaj_izdanja.md`).

## Pravila rada (Kresimir)
- Ja (Kresimir) izvodim SQL, deploy, build i git. Ti pišeš kod i skripte. Ništa ne commitaš ni ne pushaš bez izričitog zahtjeva; git samo za čitanje.
- Ne pokrećeš aplikacije. Python skripte za čitanje / slaganje sadržaja smiješ.
- Ništa se ne briše; prije izmjene postojeće datoteke kopija u `B_App/_tmp/` (ili `A_Doku/AC_Sprint/_tmp/`). `web/.env.local` se ne otvara.
- Datoteke LF; dugačak tekst ne kroz bash heredoc s ne-ASCII znakovima u kodu – Write alat ili Python.
- Agente puštaj na Opusu (`model: opus`), najviše 20 odjednom. Tokeni nisu problem.
- Nakon svakog koraka upiši stanje u `A_Doku/AC_Sprint/PLAN_Duell_Spil_i_Sifre.md` i u memoriju; tijekom dužeg rada kratke međuporuke.

## Matična baza
- `B_App/content/duell-master/duell_de_NN.json` – 24 datoteke (područja 01–24), 81.839 pitanja, jedno pitanje po retku. Zapis: `sifra` (`DE-04-01-01-001`), `edition` (`ed_01`), `typ` (`dazu` / `nicht_dazu`), `schwierigkeit`, `frage`, `richtig`, `erklaerung`, `falsch` (3 × antwort + erklaerung), `wiki` (neobavezno), `pruefung` {`claude_1`, `gemini_1`, `chatgpt_1`, `web_1`}.
- Zaključano (nikad se ne mijenja): `sifra`, `richtig`, `schwierigkeit`, `wiki`. Polje `edition` NIJE zaključano: na kraju (kad stignu ChatGPT i Gemini) `ed_01` dobivaju samo pitanja s `ok` od sva tri modela.
- Pitanja se ne odbacuju; pogrešan opis uz valjan odgovor → pitanje se prilagodi odgovoru; pogrešan sam pojam → čeka urednika.
- `B_App/content/duell-generator/4_sastavi_master.py` NE pokretati (pregazilo bi sve ispravke).

## Što je napravljeno
1. Slaganje matične baze iz izvora + tri kruga QA ispravaka (`_qa/master_tool.py`).
2. Claudeov prvi prolaz bez weba: ok 93 %, primjedbe u `duell-master/claude_prvi_prolaz/claude1_duell_de_NN.tsv` (povijesni zapis, ne mijenjati), definicija `claude_prvi_prolaz/DEFINICIJA.md`.
3. Ispravak primjedbi uz web (1. 12.): 5.146 stavki (`_qa/web/stavke_NN.json`, alat `_qa/web_tool.py`, upute `_qa/upute_web.md`) – ispravljeno 4.573, potvrđeno 389, otvoreno 184; 5.165 pitanja sadržajno izmijenjeno. Ishodi `_qa/web/ishod_NN.tsv`, otvoreni `_qa/web/otvoreno_za_urednika.tsv` (184), bilješke agenata za urednika `_qa/web/za_urednika.md`. Kopija prije: `B_App/_tmp/duell_master_vorher_web/`.
4. Kresimir: pregledano uz web = ok → skripta `_qa/claude_ok_web.py` upisala `claude_1 = ok` u 5.539 pitanja (web_1 ispravljeno / potvrđeno). Stanje `claude_1`: ok 81.622, greska 31, nesigurno 157, prazno 29 (= 217 pitanja s web_1 otvoreno). Kopija prije: `B_App/_tmp/duell_master_vorher_claude_ok/`.
5. Baza provjerena nakon svega: 81.839 pitanja, šifre jedinstvene, zaključana polja netaknuta, LF. Ništa od `duell-master` nije commitano (zadnji commit `df659273`).

## Pravilo za prvo izdanje (Kresimir)
Pitanja koja imaju `ok` od sva tri modela (claude_1, gemini_1, chatgpt_1) idu u prvo izdanje (ed_01); pitanja koja je bilo koji model označio kao problem ostaju za sljedeće izdanje.

## Gdje smo stali / sljedeće
- Kresimir je ChatGPT-u dao cijelu (ispravljenu) bazu u batch na provjeru. Kad rezultati stignu: upisati ih u `chatgpt_1`. Željeni oblik: `duell-master/chatgpt_prvi_prolaz/chatgpt1_duell_de_NN.tsv` (stupci `sifra, oznaka, sporno, napomena`; samo greska / nesigurno, ostala pitanja = ok). Ako stigne drugi oblik (npr. JSON batcha) – napisati pretvorbu. `master_tool.py ocjene` zasad zna samo mapu za `claude_1` (`PRUEF_ORDNER`) – dodati ChatGPT (i Gemini).
- Gemini: Kresimirove datoteke `duell-master/gemini_prvi_prolaz/gemini1_duell_de_NN.tsv` (01 i 22 su na starom tekstu, prije ispravaka) – bolje Gemini ponovno pustiti na ispravljenu bazu; upis u `gemini_1` čeka odluku.
- Nakon toga: izdvojiti pitanja s ok od sva tri modela za ed_01.
- Otvoreno za urednika: 184 stavke + napomene u `za_urednika.md` (sporni točni odgovori, pitanja u kojima je greška ostala jer je stavka smjela mijenjati samo objašnjenje, svježi događaji 2025.–2026. koje treba provjeriti).
- Ostalo otvoreno (čeka Kresimira): ujednačavanje jezičnih oznaka na 01–14; editor (Sprint 46); admin (prijevod hr-HR, objava).
