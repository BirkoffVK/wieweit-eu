-- Sučelje en-CA: kraći tekstovi (7), isti rezovi kao hr-HR / de-DE / en-GB; Claude 12. 12. 2026 (Kresimir: „idemo“). Rad: B_App/_tmp/sucelje_kratko/rad/
update ui_texte u set wert = v.wert, geaendert = now()
from (values
  ($t$db.liga_nur_organisator$t$, $t$"Organizer only."$t$::jsonb),
  ($t$regeln.antworten$t$, $t$"Not recognized? Submit the answer for review."$t$::jsonb),
  ($t$server.fahrplan_veraltet$t$, $t$"Schedule out of date – reload"$t$::jsonb),
  ($t$server.kein_fahrplan$t$, $t$"No schedule"$t$::jsonb),
  ($t$server.spitzname_zeichen$t$, $t$"Only letters, digits, spaces, periods, hyphens and underscores."$t$::jsonb),
  ($t$spiel.fahrplan_ungueltig$t$, $t$"Invalid schedule ({fehler})."$t$::jsonb),
  ($t$spiel.kein_fahrplan$t$, $t$"No schedule yet."$t$::jsonb)
) as v(schluessel, wert)
where u.bereich = 'spiel' and u.sprache = 'en-CA' and u.schluessel = v.schluessel;
