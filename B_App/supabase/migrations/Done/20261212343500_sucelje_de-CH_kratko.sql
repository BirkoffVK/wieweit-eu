-- Sučelje de-CH: kraći tekstovi (15), isti rezovi kao hr-HR / de-DE / en-GB; Claude 12. 12. 2026 (Kresimir: „idemo“). Rad: B_App/_tmp/sucelje_kratko/rad/
update ui_texte u set wert = v.wert, geaendert = now()
from (values
  ($t$abo.konto_noetig$t$, $t$"Für das Abo bitte anmelden."$t$::jsonb),
  ($t$antwort.eingereicht_auto$t$, $t$"Eingereicht: «{text}»"$t$::jsonb),
  ($t$bilanz.nochmal$t$, $t$"Nochmal zum Spass"$t$::jsonb),
  ($t$fahrgast.heisst_wieder$t$, $t$"Du bist wieder {name}."$t$::jsonb),
  ($t$fahrtenbuch.tag_fahren$t$, $t$"Diesen Tag zum Spass fahren"$t$::jsonb),
  ($t$gruppe.niemand_da$t$, $t$"Ausser dir ist niemand da."$t$::jsonb),
  ($t$karte.felder_zuordnung$t$, $t$"Ein Feld zählt zur Region, in der es grösstenteils liegt."$t$::jsonb),
  ($t$konto.nicht_offiziell$t$, $t${"one":"{n} Fahrt ist nicht offiziell.","other":"{n} Fahrten sind nicht offiziell."}$t$::jsonb),
  ($t$start.nur_spass_heute$t$, $t$"🎈 Zum Spass – offiziell zählt nur heute."$t$::jsonb),
  ($t$start.schon_gefahren$t$, $t$"🎈 Schon gefahren – jetzt zum Spass."$t$::jsonb),
  ($t$stat.nicht_offiziell$t$, $t${"one":"Dazu {n} nicht offizielle Fahrt.","other":"Dazu {n} nicht offizielle Fahrten."}$t$::jsonb),
  ($t$tipp.duell_rangliste$t$, $t$"Es zählt nur die Wertung."$t$::jsonb),
  ($t$tipp.eine_fahrt$t$, $t$"Nur die erste Fahrt des Tages zählt."$t$::jsonb),
  ($t$tipp.liga_serie$t$, $t$"Tage in Folge mit Fahrt."$t$::jsonb),
  ($t$tipp.stat_halt$t$, $t$"Wie oft du welchen Teil der Strecke schaffst."$t$::jsonb)
) as v(schluessel, wert)
where u.bereich = 'spiel' and u.sprache = 'de-CH' and u.schluessel = v.schluessel;
