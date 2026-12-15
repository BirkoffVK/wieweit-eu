-- Sučelje en-US: kraći tekstovi (23), isti rezovi kao hr-HR / de-DE / en-GB; Claude 12. 12. 2026 (Kresimir: „idemo“). Rad: B_App/_tmp/sucelje_kratko/rad/
update ui_texte u set wert = v.wert, geaendert = now()
from (values
  ($t$bahnhof.beschreibung$t$, $t$"{ort} in the quiz WieWeit?: {text}"$t$::jsonb),
  ($t$db.liga_nur_organisator$t$, $t$"Organizer only."$t$::jsonb),
  ($t$fahrtenbuch.aeltere_tage$t$, $t$"Older days: kilometers only."$t$::jsonb),
  ($t$karte.noch_keine_fahrt$t$, $t$"No trip yet."$t$::jsonb),
  ($t$klient.gefahren$t$, $t$"Trip: {strecke}."$t$::jsonb),
  ($t$konto.nicht_offiziell$t$, $t${"one":"{n} trip is unofficial.","other":"{n} trips are unofficial."}$t$::jsonb),
  ($t$ligen.st_leer$t$, $t$"Nobody has traveled yet."$t$::jsonb),
  ($t$regeln.antworten$t$, $t$"Not recognized? Submit the answer for review."$t$::jsonb),
  ($t$server.fahrplan_veraltet$t$, $t$"Schedule out of date – reload"$t$::jsonb),
  ($t$server.kein_fahrplan$t$, $t$"No schedule"$t$::jsonb),
  ($t$server.spitzname_zeichen$t$, $t$"Only letters, digits, spaces, periods, hyphens and underscores."$t$::jsonb),
  ($t$speicher.anderes$t$, $t$"ℹ️ Today’s trip is already on another device."$t$::jsonb),
  ($t$spiel.fahrplan_ungueltig$t$, $t$"Invalid schedule ({fehler})."$t$::jsonb),
  ($t$spiel.kein_fahrplan$t$, $t$"No schedule yet."$t$::jsonb),
  ($t$start.schon_gefahren$t$, $t$"🎈 Already played – now just for fun."$t$::jsonb),
  ($t$stat2.t_karte$t$, $t$"Conquered by region, stations, favorite routes."$t$::jsonb),
  ($t$tipp.abzeichen_lesen$t$, $t$"Color = group, picture = achievement, border = level."$t$::jsonb),
  ($t$tipp.fahrtenbuch_km$t$, $t$"Left your km, right the maximum."$t$::jsonb),
  ($t$tipp.liga_karte$t$, $t$"Color = a member's trip. Tap a name."$t$::jsonb),
  ($t$tipp.liga_schnitt$t$, $t$"Average percentage."$t$::jsonb),
  ($t$tipp.liga_statistik_karte$t$, $t$"A square has the color of the member who conquered it most."$t$::jsonb),
  ($t$worker.km_hinweis$t$, $t$"km: straight-line distance between stations."$t$::jsonb),
  ($t$worker.oeffentlich_hinweis$t$, $t$"Only the most common answers are public."$t$::jsonb)
) as v(schluessel, wert)
where u.bereich = 'spiel' and u.sprache = 'en-US' and u.schluessel = v.schluessel;
