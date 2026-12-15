-- Sučelje fr-CA: kraći tekstovi (24), isti rezovi kao hr-HR / de-DE / en-GB; Claude 12. 12. 2026 (Kresimir: „idemo“). Rad: B_App/_tmp/sucelje_kratko/rad/
update ui_texte u set wert = v.wert, geaendert = now()
from (values
  ($t$abo.bezahlung_hinweis$t$, $t$"Renouvellement automatique, résiliable à tout moment. Paiement : Paddle."$t$::jsonb),
  ($t$abo.danke$t$, $t$"Merci! Ton abonnement est en cours d'activation…"$t$::jsonb),
  ($t$abo.konto_noetig$t$, $t$"Connecte-toi pour t'abonner."$t$::jsonb),
  ($t$abo.konto_oben$t$, $t$"Connecte-toi d'abord."$t$::jsonb),
  ($t$bp.hoechste_stufe$t$, $t$"Niveau maximum!"$t$::jsonb),
  ($t$db.duell_einladen_konto$t$, $t$"Connecte-toi pour inviter."$t$::jsonb),
  ($t$db.duell_konto$t$, $t$"Connecte-toi pour les duels."$t$::jsonb),
  ($t$db.liga_gruenden_konto$t$, $t$"Connecte-toi pour créer une ligue."$t$::jsonb),
  ($t$db.probe_konto$t$, $t$"Connecte-toi pour l'essai."$t$::jsonb),
  ($t$fahrscheine.fehler_konto$t$, $t$"Lance des duels avec un compte."$t$::jsonb),
  ($t$fahrt.mehrdeutig$t$, $t$"Ambigu : {liste}?"$t$::jsonb),
  ($t$konto.code_geschickt$t$, $t$"Code envoyé à {email}. Regarde aussi les pourriels."$t$::jsonb),
  ($t$konto.email_ungueltig$t$, $t$"Adresse courriel non valide."$t$::jsonb),
  ($t$konto.email_verbunden$t$, $t$"Lié au courriel ✓"$t$::jsonb),
  ($t$konto.google_fehler$t$, $t$"Échec de la connexion Google. Essaie avec le courriel."$t$::jsonb),
  ($t$ligen.link_neu_frage$t$, $t$"Nouveau lien? L'ancien lien et le code ne marcheront plus."$t$::jsonb),
  ($t$ligen.name_frage$t$, $t$"Ton nom dans la ligue?"$t$::jsonb),
  ($t$mitspieler.blockieren_frage$t$, $t$"Bloquer {name}? Il ne pourra plus te défier."$t$::jsonb),
  ($t$regeln.antworten$t$, $t$"Réponse non reconnue? Soumets-la pour vérification."$t$::jsonb),
  ($t$sperre.einspruch$t$, $t$"Contestation : kontakt@wieweit.com"$t$::jsonb),
  ($t$tipp.duell_rang_label$t$, $t$"Comment la cote est-elle calculée?"$t$::jsonb),
  ($t$tipp.duell_rangliste$t$, $t$"Seule la cote compte."$t$::jsonb),
  ($t$tipp.fahrtenbuch_km$t$, $t$"À gauche tes km, à droite le maximum."$t$::jsonb),
  ($t$worker.hinfahrt_wie_weit$t$, $t$"Jusqu'où tout le monde est-il allé?"$t$::jsonb)
) as v(schluessel, wert)
where u.bereich = 'spiel' and u.sprache = 'fr-CA' and u.schluessel = v.schluessel;
