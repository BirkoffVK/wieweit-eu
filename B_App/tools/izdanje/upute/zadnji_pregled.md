# Zadnji pregled lista (samo točnost)

Igra „WieWeit?“: igrač upiše jedan odgovor, a rjeđi TOČAN odgovor donosi više kilometara. Kriv odgovor na listi šteti igri. Svaki paket `ulaz_NN.md` ima pitanja s granicama i cijelom listom odgovora (razdvojeni s „; “). Haiku ih je napisao i jednom očistio; ti tražiš greške koje su ostale.

Pročitaj svaku listu cijelu i zapiši odgovore koje treba maknuti:
- krivo ili ne postoji: kriva osoba (nije iz te zemlje, nije to bila, krivo ime), grad u krivoj pokrajini ili državi, tvrtka koja ne radi u toj zemlji, film ili knjiga krivog autora, izmišljen naziv;
- ne odgovara pitanju ili granicama (npr. marka kruha kod pitanja o pekarama, dućan cipela kod namještaja);
- isti pojam drugi put pod drugim nazivom, u množini ili s drugim redom riječi – makni slabiji, bolji ostaje;
- rečenica, opis ili objašnjenje u zagradi umjesto kratkog naziva; predug opisni naziv koji nitko ne bi upisao.

Ne miči točne odgovore samo zato što su rijetki, obični ili bi vrijedili i drugdje. Kad ozbiljno sumnjaš da je nešto točno, makni.

Izlaz: za svaki paket jedna datoteka `izlaz_NN.json` u istoj mapi: {"<id>": ["naziv točno kako piše", …], …}, samo pitanja gdje nešto mičeš. Odlučuj sam čitajući, bez skripti koje odlučuju, bez weba, bez drugih agenata. Ništa drugo ne diraj i ne briši. Na kraju provjeri da je svaki JSON ispravan. Javi kratko: broj maknutih po paketu i pitanja koja su ti i dalje sumnjiva u cjelini.
