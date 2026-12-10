-- Sprint 73-05 (8. 12. 2026): vožnja – istek vremena i preskok različitim riječima; izlaz iz vožnje s potvrdom (odluka
-- Kresimira 8. 12.). Novi ključevi u svim jezicima sučelja igre; zrcalo web/texte/*.json usklađeno.
begin;

-- 1) u svakom jeziku ukloniti dio s ligama (opis igre, uvod popisa kolodvora)

-- 2) njemački izvor (uklj. nove ključeve)

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'de-DE', to_jsonb(v.w), 'quelle', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Zeit abgelaufen – der Zug steht.'),
    ('fahrt.uebersprungen', 'Übersprungen – der Zug steht.'),
    ('fahrt.beenden', '✕ Fahrt beenden'),
    ('fahrt.beenden_frage', 'Fahrt hier beenden? Die übrigen Fragen zählen als übersprungen.'),
    ('fahrt.beenden_offiziell', 'Das Ergebnis zählt als deine Fahrt des Tages.'),
    ('fahrt.beenden_ja', 'Ja, beenden'),
    ('fahrt.weiterfahren', 'Weiterfahren')
  ) as v(k, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = t.qa, veraltet = false, geaendert = now();

-- 3) prijevodi

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hr-HR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Vrijeme je isteklo – vlak stoji.'),
    ('fahrt.uebersprungen', 'Preskočeno – vlak stoji.'),
    ('fahrt.beenden', '✕ Završi vožnju'),
    ('fahrt.beenden_frage', 'Završiti vožnju ovdje? Preostala pitanja računaju se kao preskočena.'),
    ('fahrt.beenden_offiziell', 'Rezultat se računa kao tvoja vožnja dana.'),
    ('fahrt.beenden_ja', 'Da, završi'),
    ('fahrt.weiterfahren', 'Vozi dalje')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'en-GB', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Time''s up – the train has stopped.'),
    ('fahrt.uebersprungen', 'Skipped – the train has stopped.'),
    ('fahrt.beenden', '✕ End journey'),
    ('fahrt.beenden_frage', 'End the journey here? The remaining questions count as skipped.'),
    ('fahrt.beenden_offiziell', 'The result counts as your journey of the day.'),
    ('fahrt.beenden_ja', 'Yes, end it'),
    ('fahrt.weiterfahren', 'Keep going')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'bg-BG', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Времето изтече – влакът стои.'),
    ('fahrt.uebersprungen', 'Пропуснато – влакът стои.'),
    ('fahrt.beenden', '✕ Край на пътуването'),
    ('fahrt.beenden_frage', 'Да се приключи ли пътуването тук? Останалите въпроси се броят за пропуснати.'),
    ('fahrt.beenden_offiziell', 'Резултатът се брои като твоето пътуване за деня.'),
    ('fahrt.beenden_ja', 'Да, приключи'),
    ('fahrt.weiterfahren', 'Продължи')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'cs-CZ', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Čas vypršel – vlak stojí.'),
    ('fahrt.uebersprungen', 'Přeskočeno – vlak stojí.'),
    ('fahrt.beenden', '✕ Ukončit jízdu'),
    ('fahrt.beenden_frage', 'Ukončit jízdu tady? Zbývající otázky se počítají jako přeskočené.'),
    ('fahrt.beenden_offiziell', 'Výsledek se počítá jako tvoje jízda dne.'),
    ('fahrt.beenden_ja', 'Ano, ukončit'),
    ('fahrt.weiterfahren', 'Jet dál')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'da-DK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Tiden er gået – toget holder stille.'),
    ('fahrt.uebersprungen', 'Sprunget over – toget holder stille.'),
    ('fahrt.beenden', '✕ Afslut turen'),
    ('fahrt.beenden_frage', 'Afslut turen her? De resterende spørgsmål tæller som sprunget over.'),
    ('fahrt.beenden_offiziell', 'Resultatet tæller som din tur i dag.'),
    ('fahrt.beenden_ja', 'Ja, afslut'),
    ('fahrt.weiterfahren', 'Kør videre')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'el-GR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Ο χρόνος τελείωσε – το τρένο σταμάτησε.'),
    ('fahrt.uebersprungen', 'Παραλείφθηκε – το τρένο σταμάτησε.'),
    ('fahrt.beenden', '✕ Τέλος διαδρομής'),
    ('fahrt.beenden_frage', 'Να τελειώσει η διαδρομή εδώ; Οι υπόλοιπες ερωτήσεις μετράνε ως παραλειφθείσες.'),
    ('fahrt.beenden_offiziell', 'Το αποτέλεσμα μετράει ως η διαδρομή σου της ημέρας.'),
    ('fahrt.beenden_ja', 'Ναι, τέλος'),
    ('fahrt.weiterfahren', 'Συνέχεια')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'es-ES', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Se acabó el tiempo: el tren está parado.'),
    ('fahrt.uebersprungen', 'Saltada: el tren está parado.'),
    ('fahrt.beenden', '✕ Terminar el viaje'),
    ('fahrt.beenden_frage', '¿Terminar el viaje aquí? Las preguntas restantes cuentan como saltadas.'),
    ('fahrt.beenden_offiziell', 'El resultado cuenta como tu viaje del día.'),
    ('fahrt.beenden_ja', 'Sí, terminar'),
    ('fahrt.weiterfahren', 'Seguir')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'et-EE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Aeg sai otsa – rong seisab.'),
    ('fahrt.uebersprungen', 'Vahele jäetud – rong seisab.'),
    ('fahrt.beenden', '✕ Lõpeta sõit'),
    ('fahrt.beenden_frage', 'Kas lõpetada sõit siin? Ülejäänud küsimused loetakse vahele jäetuks.'),
    ('fahrt.beenden_offiziell', 'Tulemus läheb kirja sinu päeva sõiduna.'),
    ('fahrt.beenden_ja', 'Jah, lõpeta'),
    ('fahrt.weiterfahren', 'Sõida edasi')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fi-FI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Aika loppui – juna seisoo.'),
    ('fahrt.uebersprungen', 'Ohitettu – juna seisoo.'),
    ('fahrt.beenden', '✕ Lopeta matka'),
    ('fahrt.beenden_frage', 'Lopetetaanko matka tähän? Loput kysymykset lasketaan ohitetuiksi.'),
    ('fahrt.beenden_offiziell', 'Tulos lasketaan päivän matkaksesi.'),
    ('fahrt.beenden_ja', 'Kyllä, lopeta'),
    ('fahrt.weiterfahren', 'Jatka matkaa')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fr-FR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Temps écoulé – le train est à l''arrêt.'),
    ('fahrt.uebersprungen', 'Question passée – le train est à l''arrêt.'),
    ('fahrt.beenden', '✕ Terminer le trajet'),
    ('fahrt.beenden_frage', 'Terminer le trajet ici ? Les questions restantes comptent comme passées.'),
    ('fahrt.beenden_offiziell', 'Le résultat compte comme ton trajet du jour.'),
    ('fahrt.beenden_ja', 'Oui, terminer'),
    ('fahrt.weiterfahren', 'Continuer')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ga-IE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Tá an t-am istigh – tá an traein ina stad.'),
    ('fahrt.uebersprungen', 'Scipeáilte – tá an traein ina stad.'),
    ('fahrt.beenden', '✕ Críochnaigh an turas'),
    ('fahrt.beenden_frage', 'An turas a chríochnú anseo? Áirítear na ceisteanna eile mar cheisteanna scipeáilte.'),
    ('fahrt.beenden_offiziell', 'Áirítear an toradh mar do thuras an lae.'),
    ('fahrt.beenden_ja', 'Críochnaigh'),
    ('fahrt.weiterfahren', 'Ar aghaidh leat')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hu-HU', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Lejárt az idő – a vonat áll.'),
    ('fahrt.uebersprungen', 'Kihagyva – a vonat áll.'),
    ('fahrt.beenden', '✕ Utazás befejezése'),
    ('fahrt.beenden_frage', 'Befejezed itt az utazást? A hátralévő kérdések kihagyottnak számítanak.'),
    ('fahrt.beenden_offiziell', 'Az eredmény a napi utazásodnak számít.'),
    ('fahrt.beenden_ja', 'Igen, befejezem'),
    ('fahrt.weiterfahren', 'Tovább')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'is-IS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Tíminn er búinn – lestin stendur kyrr.'),
    ('fahrt.uebersprungen', 'Sleppt – lestin stendur kyrr.'),
    ('fahrt.beenden', '✕ Ljúka ferð'),
    ('fahrt.beenden_frage', 'Ljúka ferðinni hér? Hinar spurningarnar teljast slepptar.'),
    ('fahrt.beenden_offiziell', 'Niðurstaðan gildir sem ferð dagsins hjá þér.'),
    ('fahrt.beenden_ja', 'Já, ljúka'),
    ('fahrt.weiterfahren', 'Halda áfram')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'it-IT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Tempo scaduto – il treno è fermo.'),
    ('fahrt.uebersprungen', 'Saltata – il treno è fermo.'),
    ('fahrt.beenden', '✕ Termina il viaggio'),
    ('fahrt.beenden_frage', 'Terminare il viaggio qui? Le domande rimanenti contano come saltate.'),
    ('fahrt.beenden_offiziell', 'Il risultato conta come il tuo viaggio del giorno.'),
    ('fahrt.beenden_ja', 'Sì, termina'),
    ('fahrt.weiterfahren', 'Continua')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'la-VA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Tempus elapsum est – tramen stat.'),
    ('fahrt.uebersprungen', 'Praetermissum – tramen stat.'),
    ('fahrt.beenden', '✕ Iter finire'),
    ('fahrt.beenden_frage', 'Iterne hic finire vis? Reliquae quaestiones pro praetermissis habentur.'),
    ('fahrt.beenden_offiziell', 'Eventus pro itinere tuo diei numeratur.'),
    ('fahrt.beenden_ja', 'Ita, fini'),
    ('fahrt.weiterfahren', 'Perge')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lt-LT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Laikas baigėsi – traukinys stovi.'),
    ('fahrt.uebersprungen', 'Praleista – traukinys stovi.'),
    ('fahrt.beenden', '✕ Baigti kelionę'),
    ('fahrt.beenden_frage', 'Baigti kelionę čia? Likę klausimai laikomi praleistais.'),
    ('fahrt.beenden_offiziell', 'Rezultatas skaičiuojamas kaip tavo dienos kelionė.'),
    ('fahrt.beenden_ja', 'Taip, baigti'),
    ('fahrt.weiterfahren', 'Važiuoti toliau')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lv-LV', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Laiks beidzies – vilciens stāv.'),
    ('fahrt.uebersprungen', 'Izlaists – vilciens stāv.'),
    ('fahrt.beenden', '✕ Beigt braucienu'),
    ('fahrt.beenden_frage', 'Beigt braucienu šeit? Atlikušie jautājumi skaitās izlaisti.'),
    ('fahrt.beenden_offiziell', 'Rezultāts skaitās kā tavs dienas brauciens.'),
    ('fahrt.beenden_ja', 'Jā, beigt'),
    ('fahrt.weiterfahren', 'Braukt tālāk')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mk-MK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Времето истече – возот стои.'),
    ('fahrt.uebersprungen', 'Прескокнато – возот стои.'),
    ('fahrt.beenden', '✕ Заврши го патувањето'),
    ('fahrt.beenden_frage', 'Да заврши патувањето тука? Останатите прашања се сметаат за прескокнати.'),
    ('fahrt.beenden_offiziell', 'Резултатот се смета за твое патување на денот.'),
    ('fahrt.beenden_ja', 'Да, заврши'),
    ('fahrt.weiterfahren', 'Продолжи')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mt-MT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Il-ħin spiċċa – il-ferrovija waqfet.'),
    ('fahrt.uebersprungen', 'Maqbuża – il-ferrovija waqfet.'),
    ('fahrt.beenden', '✕ Temm il-vjaġġ'),
    ('fahrt.beenden_frage', 'Ittemm il-vjaġġ hawn? Il-mistoqsijiet l-oħra jgħoddu bħala maqbużin.'),
    ('fahrt.beenden_offiziell', 'Ir-riżultat jgħodd bħala l-vjaġġ tiegħek tal-ġurnata.'),
    ('fahrt.beenden_ja', 'Iva, temm'),
    ('fahrt.weiterfahren', 'Kompli')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nb-NO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Tiden er ute – toget står stille.'),
    ('fahrt.uebersprungen', 'Hoppet over – toget står stille.'),
    ('fahrt.beenden', '✕ Avslutt turen'),
    ('fahrt.beenden_frage', 'Avslutte turen her? De resterende spørsmålene teller som hoppet over.'),
    ('fahrt.beenden_offiziell', 'Resultatet teller som dagens tur for deg.'),
    ('fahrt.beenden_ja', 'Ja, avslutt'),
    ('fahrt.weiterfahren', 'Kjør videre')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nl-NL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Tijd is om – de trein staat stil.'),
    ('fahrt.uebersprungen', 'Overgeslagen – de trein staat stil.'),
    ('fahrt.beenden', '✕ Rit beëindigen'),
    ('fahrt.beenden_frage', 'De rit hier beëindigen? De overige vragen tellen als overgeslagen.'),
    ('fahrt.beenden_offiziell', 'Het resultaat telt als jouw rit van de dag.'),
    ('fahrt.beenden_ja', 'Ja, beëindigen'),
    ('fahrt.weiterfahren', 'Doorrijden')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pl-PL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Czas minął – pociąg stoi.'),
    ('fahrt.uebersprungen', 'Pominięte – pociąg stoi.'),
    ('fahrt.beenden', '✕ Zakończ jazdę'),
    ('fahrt.beenden_frage', 'Zakończyć jazdę tutaj? Pozostałe pytania liczą się jako pominięte.'),
    ('fahrt.beenden_offiziell', 'Wynik liczy się jako twoja jazda dnia.'),
    ('fahrt.beenden_ja', 'Tak, zakończ'),
    ('fahrt.weiterfahren', 'Jedź dalej')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-BR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'O tempo acabou – o trem está parado.'),
    ('fahrt.uebersprungen', 'Pulada – o trem está parado.'),
    ('fahrt.beenden', '✕ Encerrar a viagem'),
    ('fahrt.beenden_frage', 'Encerrar a viagem aqui? As perguntas restantes contam como puladas.'),
    ('fahrt.beenden_offiziell', 'O resultado conta como a sua viagem do dia.'),
    ('fahrt.beenden_ja', 'Sim, encerrar'),
    ('fahrt.weiterfahren', 'Continuar')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-PT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'O tempo acabou – o comboio está parado.'),
    ('fahrt.uebersprungen', 'Saltada – o comboio está parado.'),
    ('fahrt.beenden', '✕ Terminar a viagem'),
    ('fahrt.beenden_frage', 'Terminar a viagem aqui? As perguntas restantes contam como saltadas.'),
    ('fahrt.beenden_offiziell', 'O resultado conta como a tua viagem do dia.'),
    ('fahrt.beenden_ja', 'Sim, terminar'),
    ('fahrt.weiterfahren', 'Continuar')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ro-RO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Timpul a expirat – trenul stă pe loc.'),
    ('fahrt.uebersprungen', 'Sărită – trenul stă pe loc.'),
    ('fahrt.beenden', '✕ Încheie călătoria'),
    ('fahrt.beenden_frage', 'Încheiem călătoria aici? Întrebările rămase contează ca sărite.'),
    ('fahrt.beenden_offiziell', 'Rezultatul contează drept călătoria ta a zilei.'),
    ('fahrt.beenden_ja', 'Da, încheie'),
    ('fahrt.weiterfahren', 'Mergi mai departe')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sk-SK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Čas vypršal – vlak stojí.'),
    ('fahrt.uebersprungen', 'Preskočené – vlak stojí.'),
    ('fahrt.beenden', '✕ Ukončiť jazdu'),
    ('fahrt.beenden_frage', 'Ukončiť jazdu tu? Zostávajúce otázky sa počítajú ako preskočené.'),
    ('fahrt.beenden_offiziell', 'Výsledok sa počíta ako tvoja jazda dňa.'),
    ('fahrt.beenden_ja', 'Áno, ukončiť'),
    ('fahrt.weiterfahren', 'Ísť ďalej')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sl-SI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Čas je potekel – vlak stoji.'),
    ('fahrt.uebersprungen', 'Preskočeno – vlak stoji.'),
    ('fahrt.beenden', '✕ Končaj vožnjo'),
    ('fahrt.beenden_frage', 'Končati vožnjo tukaj? Preostala vprašanja štejejo kot preskočena.'),
    ('fahrt.beenden_offiziell', 'Rezultat šteje kot tvoja vožnja dneva.'),
    ('fahrt.beenden_ja', 'Da, končaj'),
    ('fahrt.weiterfahren', 'Vozi naprej')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sq-AL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Koha mbaroi – treni është ndalur.'),
    ('fahrt.uebersprungen', 'E kapërcyer – treni është ndalur.'),
    ('fahrt.beenden', '✕ Përfundo udhëtimin'),
    ('fahrt.beenden_frage', 'Të përfundojë udhëtimi këtu? Pyetjet e mbetura numërohen si të kapërcyera.'),
    ('fahrt.beenden_offiziell', 'Rezultati numërohet si udhëtimi yt i ditës.'),
    ('fahrt.beenden_ja', 'Po, përfundo'),
    ('fahrt.weiterfahren', 'Vazhdo')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sr-RS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Време је истекло – воз стоји.'),
    ('fahrt.uebersprungen', 'Прескочено – воз стоји.'),
    ('fahrt.beenden', '✕ Заврши вожњу'),
    ('fahrt.beenden_frage', 'Завршити вожњу овде? Преостала питања рачунају се као прескочена.'),
    ('fahrt.beenden_offiziell', 'Резултат се рачуна као твоја вожња дана.'),
    ('fahrt.beenden_ja', 'Да, заврши'),
    ('fahrt.weiterfahren', 'Вози даље')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sv-SE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Tiden är ute – tåget står still.'),
    ('fahrt.uebersprungen', 'Överhoppad – tåget står still.'),
    ('fahrt.beenden', '✕ Avsluta resan'),
    ('fahrt.beenden_frage', 'Avsluta resan här? Resterande frågor räknas som överhoppade.'),
    ('fahrt.beenden_offiziell', 'Resultatet räknas som dagens resa för dig.'),
    ('fahrt.beenden_ja', 'Ja, avsluta'),
    ('fahrt.weiterfahren', 'Kör vidare')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'tr-TR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Süre doldu – tren duruyor.'),
    ('fahrt.uebersprungen', 'Atlandı – tren duruyor.'),
    ('fahrt.beenden', '✕ Yolculuğu bitir'),
    ('fahrt.beenden_frage', 'Yolculuk burada bitsin mi? Kalan sorular atlanmış sayılır.'),
    ('fahrt.beenden_offiziell', 'Sonuç, günün yolculuğu olarak sayılır.'),
    ('fahrt.beenden_ja', 'Evet, bitir'),
    ('fahrt.weiterfahren', 'Devam et')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'uk-UA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('fahrt.zeit_abgelaufen', 'Час вийшов – потяг стоїть.'),
    ('fahrt.uebersprungen', 'Пропущено – потяг стоїть.'),
    ('fahrt.beenden', '✕ Завершити поїздку'),
    ('fahrt.beenden_frage', 'Завершити поїздку тут? Решта питань рахуються як пропущені.'),
    ('fahrt.beenden_offiziell', 'Результат зараховується як твоя поїздка дня.'),
    ('fahrt.beenden_ja', 'Так, завершити'),
    ('fahrt.weiterfahren', 'Їхати далі')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

-- 4) varijante s vlastitim retkom

commit;
