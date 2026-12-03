import re
inp=open('C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/S_05_B1_2.txt',encoding='utf-8').read().splitlines()
codes=[];name2code={}
for l in inp:
    if not l.strip(): continue
    p=[x.strip() for x in l.split('|')]
    c=p[0]; w=re.sub(r'\s*\(.*\)','',p[2].replace('de:','').strip())
    codes.append(c); name2code.setdefault(w,c)
D="""0286|der Verstand|Verstant,Ferstand,Verstandt|Er hat bei dem Streit seinen {Verstand} nicht verloren.|Darm,Bauchnabel,Spitzname|Benutze deinen {Verstand}, bevor du das teure Handy kaufst.|Schnurrbart,Oberschenkel,Bluterguss
0287|das Selbstvertrauen|Selbstfertrauen,Selpstvertrauen,Selbstvertraun|Nach dem Erfolg wuchs sein {Selbstvertrauen} deutlich.|Ehepaar,Handgelenk,Gedächtnis|Dem Jungen fehlt das {Selbstvertrauen}, vor der Klasse zu sprechen.|Handgelenk,Ehepaar,Gedächtnis
0288|die Schwäche|Schweche,Schwäce,Schwächee|Ungeduld ist seine größte {Schwäche} im Beruf.|Herkunft,Taille,Hüfte|Schokolade ist meine {Schwäche}, ich sage nie nein.|Rippe,Wimper,Verdauung
0289|das Talent|Talend,Thalent,Tallent|Das Mädchen hat ein großes {Talent} für Musik.|Ehepaar,Handgelenk,Selbstvertrauen|Er zeigte schon als Kind ein {Talent} zum Zeichnen.|Ehepaar,Handgelenk,Gedächtnis
0290|die Fähigkeit|Fehigkeit,Fähikeit,Fähigkeidt|Sie hat die {Fähigkeit}, Menschen schnell zu beruhigen.|Taille,Rippe,Falte|Die {Fähigkeit} zu lernen bleibt auch im Alter wichtig.|Wimper,Blutung,Übelkeit
0291|die Ehre|Ere,Ehrre,Eehre|Es ist mir eine große {Ehre}, Sie hier zu begrüßen.|Taille,Rippe,Augenbraue|Ich schwöre bei meiner {Ehre}, dass ich die Wahrheit sage.|Hüfte,Wimper,Falte
0292|die Aufregung|Auffregung,Aufrehgung,Aufregunk|Vor der Reise war die {Aufregung} im ganzen Haus spürbar.|Rippe,Taille,Hüfte|Die Kinder waren vor der Reise voller {Aufregung}.|Rippe,Augenbraue,Wimper
0293|die Erleichterung|Erleichterug,Erleichtärung,Erleichterunk|Als der Test negativ war, seufzte sie vor {Erleichterung}.|Wimper,Rippe,Taille|Zu seiner {Erleichterung} kam der Zug pünktlich.|Hüfte,Falte,Augenbraue
0294|der Zweifel|Zweifl,Zwiefel,Zweiffel|Ohne jeden {Zweifel} ist das die richtige Entscheidung.|Darm,Puls,Knöchel|Ich habe keinen {Zweifel}, dass er die Wahrheit sagt.|Darm,Puls,Schnurrbart
0295|die Eigenschaft|Eigenschaf,Eigenschafft,Eigenshaft|Geduld ist eine wichtige {Eigenschaft} für Lehrer.|Taille,Hüfte,Rippe|Humor ist die beste {Eigenschaft} meines Freundes.|Hüfte,Bakterie,Blutung
0296|der Charakter|Karakter,Charackter,Charakther|Man erkennt einen starken {Charakter} in schwierigen Zeiten.|Darm,Puls,Bluterguss|Sein {Charakter} ist freundlich und ehrlich.|Puls,Durchfall,Schnurrbart
0297|die Persönlichkeit|Personlichkeit,Persönlickeit,Persöhnlichkeit|Sie hat eine starke {Persönlichkeit} und viel Humor.|Taille,Hüfte,Falte|Die {Persönlichkeit} des Kindes entwickelt sich in der Familie.|Rippe,Wimper,Blutung
0298|der Dummkopf|Dumkopf,Dummkopff,Dummkopft|Sei kein {Dummkopf} und lauf nicht bei Rot über die Straße!|Darm,Puls,Bluterguss|Er fühlte sich wie ein {Dummkopf}, als er den Fehler sah.|Schnurrbart,Bauchnabel,Oberschenkel
0303|die Partnerin|Partnerrin,Pahrtnerin,Partnerinn|Meine {Partnerin} und ich führen gemeinsam ein kleines Geschäft.|Rippe,Taille,Falte|Beim Tanzkurs sucht jeder eine {Partnerin}.|Wimper,Hüfte,Impfung
0304|der Sinn|Sin,Sihn,Sinnn|Der Geruch ist der älteste {Sinn} des Menschen.|Darm,Puls,Schnurrbart|Bei ihm funktioniert ein {Sinn} nicht mehr, er hört nichts.|Bauchnabel,Schnurrbart,Dummkopf
0306|die Impfung|Impfunk,Imfung,Impffung|Die {Impfung} gegen Grippe wird im Herbst empfohlen.|Rippe,Taille,Hüfte|Nach der {Impfung} tat mir der Arm weh.|Wimper,Falte,Augenbraue
0313|das Ehepaar|Eepaar,Ehepar,Ehepahr|Das alte {Ehepaar} wohnt seit vierzig Jahren im selben Haus.|Talent,Gedächtnis,Handgelenk|Ein junges {Ehepaar} hat die Wohnung nebenan gemietet.|Handgelenk,Talent,Selbstvertrauen
0314|die Trennung|Trenung,Trennunk,Treenung|Nach der {Trennung} zog er in eine kleine Wohnung.|Rippe,Taille,Falte|Die {Trennung} der Eltern war für die Kinder schwer.|Wimper,Hüfte,Augenbraue
0315|der Liebling|Lieblink,Libling,Liebeling|Die Schülerin ist der {Liebling} der ganzen Klasse.|Darm,Puls,Bluterguss|Er war immer der {Liebling} der Lehrerin.|Schnurrbart,Bauchnabel,Oberschenkel
0316|der Schatz|Schaz,Schatts,Schazz|Die Kinder haben auf der Insel einen {Schatz} gefunden.|Darm,Puls,Schnurrbart|Im alten Haus lag ein vergessener {Schatz} im Keller.|Bauchnabel,Oberschenkel,Knochenbruch
0322|der Senior|Senier,Sennior,Seniorr|Der {Senior} bekommt im Museum einen günstigeren Eintritt.|Darm,Puls,Bluterguss|Im Café sitzt ein {Senior} und liest die Zeitung.|Knochenbruch,Herzinfarkt,Durchfall
0324|der Bewohner|Bewoner,Bewohnner,Bewonher|Jeder {Bewohner} des Hauses hat einen eigenen Schlüssel.|Darm,Puls,Knöchel|Der neue {Bewohner} hat sich im Treppenhaus vorgestellt.|Bluterguss,Schnurrbart,Oberschenkel
0331|die Figur|Figuhr,Fiegur,Figurr|Sie hat eine schöne {Figur}, weil sie viel Sport macht.|Wimper,Augenbraue,Rippe|Auf ihre {Figur} achtet sie beim Essen sehr genau.|Bakterie,Blutung,Impfung
0332|die Haut|Haud,Hauth,Hawt|Im Winter wird meine {Haut} sehr trocken.|Rippe,Wimper,Bakterie|Creme schützt die empfindliche {Haut} im Gesicht.|Impfung,Hüfte,Rippe
0334|die Praxis|Praksis,Praxiss,Praxies|In der {Praxis} funktioniert die Idee leider nicht.|Hüfte,Rippe,Falte|In der Theorie ist es einfach, aber in der {Praxis} schwer.|Wimper,Augenbraue,Bakterie
0336|der Krebs|Krebbs,Krebz,Krebss|Im Bach unter dem Stein sitzt ein {Krebs}.|Darm,Puls,Schnurrbart|Der {Krebs} bewegt sich im Wasser rückwärts.|Bluterguss,Oberschenkel,Bauchnabel
0339|der Ärger|Erger,Ärgerr,Ärgr|Wenn du so spät kommst, gibt es {Ärger}.|Schnurrbart,Bauchnabel,Oberschenkel|Wegen der falschen Rechnung bekam er viel {Ärger}.|Darm,Puls,Knöchel
0340|die Stimmung|Stimmunk,Stimung,Stiemung|Auf dem Fest war die {Stimmung} sehr gut.|Rippe,Hüfte,Wimper|Die {Stimmung} im Stadion war riesig.|Augenbraue,Falte,Bakterie
0341|die Spannung|Spanung,Spannunk,Spahnung|Der Film hat von Anfang an viel {Spannung}.|Hüfte,Rippe,Falte|Die {Spannung} im Krimi stieg mit jeder Seite.|Wimper,Augenbraue,Bakterie
0342|die Stärke|Sterke,Stärcke,Stärkhe|Die {Stärke} des Windes nahm in der Nacht zu.|Hüfte,Taille,Rippe|Der Arzt erklärt die {Stärke} der Medizin genau.|Falte,Wimper,Augenbraue
0343|die Stärke|Sterke,Stärcke,Stärkhe|Mathe ist seine {Stärke}, aber Sport liegt ihm nicht.|Wimper,Falte,Hüfte|Ihre größte {Stärke} ist, dass sie gut zuhören kann.|Rippe,Taille,Augenbraue
0344|der Verband|Ferband,Verbandt,Verbant|Der {Verband} vertritt die Interessen der Verbraucher.|Darm,Puls,Bluterguss|Er ist Mitglied in einem {Verband} für Tierschutz.|Bauchnabel,Schnurrbart,Oberschenkel
0345|die Herkunft|Herkunnft,Herkunfft,Herkuft|Seine {Herkunft} spielt bei der Bewerbung keine Rolle.|Wimper,Rippe,Falte|Sie ist stolz auf ihre kroatische {Herkunft}.|Hüfte,Augenbraue,Bakterie
0346|der Täter|Teter,Täther,Tätter|Die Polizei hat den {Täter} noch nicht gefunden.|Darm,Puls,Bauchnabel|Der {Täter} wurde vom Gericht verurteilt.|Oberschenkel,Bluterguss,Knochenbruch
0347|das Gedächtnis|Gedechtnis,Gedächtniss,Gedächnis|Meine Oma hat ein gutes {Gedächtnis} für Namen.|Handgelenk,Ehepaar,Selbstvertrauen|Sie hat ein sehr gutes {Gedächtnis} und vergisst nie etwas.|Handgelenk,Ehepaar,Selbstvertrauen
0350|der Verlierer|Ferlierer,Verliehrer,Verlirer|Der {Verlierer} gratulierte dem Sieger fair.|Darm,Puls,Bluterguss|Er ist ein guter {Verlierer} und lacht trotzdem.|Schnurrbart,Bauchnabel,Oberschenkel
0351|der Rivale|Riwale,Rivahle,Rivalle|Mein {Rivale} hat das Rennen gewonnen.|Darm,Puls,Bluterguss|Der {Rivale} meines Teams hat gestern neue Spieler gekauft.|Schnurrbart,Bauchnabel,Oberschenkel
0352|der Freiwillige|Freiwilige,Freywillige,Freiwillike|Ein {Freiwilliger} hat im Altenheim beim Kochen geholfen.|Darm,Puls,Bluterguss|Das Rote Kreuz sucht einen {Freiwilligen} für den Sommer.|Bauchnabel,Oberschenkel,Schnurrbart
0353|der Obdachlose|Opdachlose,Obdachlosse,Obdachlohse|Ein {Obdachloser} schläft nachts auf der Bank am Bahnhof.|Darm,Puls,Bluterguss|Ein {Obdachloser} bat mich um etwas Geld für Essen.|Schnurrbart,Bauchnabel,Oberschenkel
0354|der Arme|Ahrme,Arrme,Aarme|Ein {Armer} bat vor der Kirche um Brot.|Darm,Puls,Bluterguss|Auf der Straße sitzt ein {Armer} und hält einen Becher.|Schnurrbart,Bauchnabel,Oberschenkel
0355|der Reiche|Raiche,Reische,Reichee|Ein {Reicher} hat der Stadt viel Geld gespendet.|Darm,Puls,Bluterguss|Der Weg führt zur Villa, in der ein {Reicher} wohnt.|Schnurrbart,Bauchnabel,Knochenbruch
0358|die Volljährigkeit|Voljährigkeit,Volljärigkeit,Volljährikeit|Mit achtzehn beginnt in Deutschland die {Volljährigkeit}.|Rippe,Taille,Hüfte|Nach der {Volljährigkeit} darf man selbst Verträge unterschreiben.|Wimper,Falte,Augenbraue
0359|der Spitzname|Spizname,Spitsname,Spitznahme|Sein {Spitzname} kommt von seinen roten Haaren.|Darm,Puls,Bluterguss|Mein {Spitzname} in der Familie ist Max.|Schnurrbart,Oberschenkel,Bauchnabel
0360|die Pubertät|Pubertet,Puberdät,Pupertät|In der {Pubertät} verändert sich der Körper von Kindern.|Hüfte,Falte,Rippe|Seine Tochter ist mitten in der {Pubertät} und streitet viel.|Wimper,Augenbraue,Bakterie
0361|die Verlobung|Ferlobung,Verlobunk,Verlopung|Zur {Verlobung} schenkte er ihr einen Ring.|Hüfte,Rippe,Falte|Die {Verlobung} wurde mit der ganzen Familie gefeiert.|Wimper,Augenbraue,Bakterie
0366|die Witwe|Wittwe,Widwe,Wietwe|Die {Witwe} lebt seit dem Tod ihres Mannes allein.|Rippe,Hüfte,Falte|Die alte {Witwe} bekommt eine kleine Rente.|Wimper,Augenbraue,Bakterie
0370|der Kleine|Klaine,Kleinne,Kleihne|Komm her, {Kleiner}, ich helfe dir mit der Jacke.|Darm,Puls,Bluterguss|Na, {Kleiner}, hast du dich verlaufen?|Schnurrbart,Bauchnabel,Oberschenkel
0371|die Schwangere|Schwanngere,Schwanghere,Schwanggere|Die {Schwangere} setzt sich im Bus auf einen freien Platz.|Rippe,Hüfte,Falte|Eine {Schwangere} wartet beim Arzt auf ihren Termin.|Wimper,Augenbraue,Bakterie
0372|die Reife|Raife,Reiffe,Reihfe|Er zeigt für sein Alter erstaunliche {Reife}.|Rippe,Taille,Falte|Die {Reife} eines Menschen zeigt sich in Krisen.|Wimper,Augenbraue,Hüfte
0373|der Ruhestand|Ruhestant,Ruestand,Ruhestandt|Nach dem {Ruhestand} reist sie viel mit ihrem Mann.|Darm,Puls,Bluterguss|Mein Opa geht nächstes Jahr in den {Ruhestand}.|Schnurrbart,Bauchnabel,Oberschenkel
0376|die Tante|Tande,Tannte,Thante|Die Frau von Papas Bruder ist meine {Tante} Helga.|Wimper,Taille,Rippe|Meine {Tante} ist mit dem Bruder meines Vaters verheiratet.|Hüfte,Augenbraue,Bakterie
0377|die Tante|Tande,Tannte,Thante|Sie ist mit dem Bruder meiner Mutter verheiratet, also meine {Tante}.|Falte,Rippe,Wimper|Die Ehefrau vom Bruder meiner Mutter ist meine {Tante}.|Taille,Hüfte,Augenbraue
0378|der Neffe|Nefe,Neffee,Nephe|Mein {Neffe} ist der Sohn meiner Schwester.|Darm,Puls,Bluterguss|Mein {Neffe} spielt gern mit meinem Sohn Fußball.|Schnurrbart,Bauchnabel,Oberschenkel
0379|die Nichte|Nihte,Nichtee,Niechte|Meine {Nichte} ist die Tochter meines Bruders.|Rippe,Hüfte,Falte|Zum Geburtstag habe ich meiner {Nichte} ein Buch geschenkt.|Wimper,Augenbraue,Bakterie
0380|der Schwiegervater|Schwigervater,Schwiegerfater,Schwiegervatter|Der Vater meiner Frau ist mein {Schwiegervater}.|Darm,Puls,Bluterguss|Meine Frau ist seine Tochter, er ist mein {Schwiegervater}.|Schnurrbart,Bauchnabel,Oberschenkel
0381|die Schwiegermutter|Schwiegermuter,Schwigermutter,Schwiegermuther|Die Mutter meiner Frau ist meine {Schwiegermutter}.|Rippe,Hüfte,Falte|Meine Frau ist ihre Tochter, sie ist meine {Schwiegermutter}.|Wimper,Augenbraue,Taille
0383|die Schwiegermutter|Schwiegermuter,Schwigermutter,Schwiegermuther|Die Mutter meines Mannes ist meine {Schwiegermutter}.|Bakterie,Blutung,Impfung|Mein Mann ist ihr Sohn, sie ist meine {Schwiegermutter}.|Rippe,Falte,Hüfte
0384|der Schwiegersohn|Schwigersohn,Schwiegerson,Schwiegersohm|Der Mann meiner Tochter ist mein {Schwiegersohn}.|Darm,Puls,Bluterguss|Mein {Schwiegersohn} kam sonntags zum Mittagessen zu uns.|Schnurrbart,Bauchnabel,Oberschenkel
0385|die Schwiegertochter|Schwigertochter,Schwiegertohter,Schwiegertochtter|Die Frau meines Sohnes ist meine {Schwiegertochter}.|Rippe,Hüfte,Falte|Meine {Schwiegertochter} hilft mir oft beim Kochen.|Wimper,Augenbraue,Bakterie
0386|der Schwager|Schwagger,Schwahger,Schwaker|Der Bruder meiner Frau ist mein {Schwager}.|Darm,Puls,Bluterguss|Mein {Schwager} ist mit meiner Schwester verheiratet.|Schnurrbart,Bauchnabel,Oberschenkel
0387|die Schwägerin|Schwägerinn,Schwegerin,Schwägerrin|Die Schwester meines Mannes ist meine {Schwägerin}.|Rippe,Hüfte,Falte|Meine {Schwägerin} ist mit meinem Bruder verheiratet.|Wimper,Augenbraue,Bakterie
0388|die Patin|Pathin,Patinn,Pahtin|Bei der Taufe wurde sie zur {Patin} des Babys.|Rippe,Hüfte,Falte|Meine {Patin} schenkt mir jedes Jahr etwas zum Geburtstag.|Wimper,Augenbraue,Bakterie
0389|der Urgroßvater|Urgrosvater,Urgroßfater,Urgroßvatter|Mein {Urgroßvater} wurde vor hundert Jahren geboren.|Darm,Puls,Bluterguss|Der Vater meiner Oma ist mein {Urgroßvater}.|Schnurrbart,Bauchnabel,Oberschenkel
0390|die Urgroßmutter|Urgrosmutter,Urgroßmuter,Urgroßmutterr|Meine {Urgroßmutter} erinnert sich noch an den Krieg.|Rippe,Hüfte,Falte|Die Mutter meines Opas ist meine {Urgroßmutter}.|Wimper,Augenbraue,Bakterie
0392|die Stiefmutter|Stifmutter,Stiefmuter,Stiefmutterr|Der Vater heiratete neu, nun hat sie eine {Stiefmutter}.|Rippe,Hüfte,Falte|Im Märchen ist die {Stiefmutter} oft böse.|Wimper,Augenbraue,Bakterie
0393|der Verlobte|Ferlobte,Verlopte,Verlohbte|Ihr {Verlobter} hat ihr einen Heiratsantrag gemacht.|Darm,Puls,Bluterguss|Auf der Party stellte sie uns ihren {Verlobten} vor.|Bauchnabel,Oberschenkel,Schnurrbart
0394|die Verlobte|Ferlobte,Verlopte,Verlohbte|Seine {Verlobte} trägt einen schönen Ring.|Rippe,Hüfte,Falte|Er küsste seine {Verlobte} am Bahnhof zum Abschied.|Wimper,Augenbraue,Bakterie
0395|der Bräutigam|Breutigam,Bräutigamm,Bräudigam|Der {Bräutigam} wartete nervös vor der Kirche.|Darm,Puls,Bluterguss|Alle Gäste gratulierten dem {Bräutigam} nach der Trauung.|Schnurrbart,Bauchnabel,Oberschenkel
0396|die Braut|Braud,Brautt,Brout|Die {Braut} trug ein langes weißes Kleid.|Rippe,Hüfte,Falte|Der Vater führte die {Braut} zum Altar.|Wimper,Augenbraue,Bakterie
0398|die Nachbarschaft|Nahbarschaft,Nachbahrschaft,Nachbarschafft|Wir wohnen in einer ruhigen {Nachbarschaft} am Stadtrand.|Rippe,Hüfte,Falte|Die ganze {Nachbarschaft} half beim Umzug.|Wimper,Augenbraue,Bakterie
0399|der Schnurrbart|Schnurbart,Schnurrbard,Schnurrbahrt|Mein Opa trägt einen grauen {Schnurrbart}.|Darm,Puls,Bluterguss|Er ließ sich im Urlaub einen {Schnurrbart} wachsen.|Bauchnabel,Oberschenkel,Knochenbruch
0400|die Taille|Talje,Taile,Taillie|Das Kleid ist an der {Taille} zu eng.|Wimper,Augenbraue,Falte|Sie legte den Gürtel um die {Taille}.|Wimper,Bakterie,Blutung
0401|der Bauchnabel|Bauchnabbel,Bauchnahbel,Bauknabel|Das Kind zeigte lachend auf seinen {Bauchnabel}.|Schnurrbart,Puls,Bluterguss|Sie trägt einen kleinen Ring im {Bauchnabel}.|Dummkopf,Verband,Charakter
0403|der Knöchel|Knochel,Knöchell,Knöhel|Beim Fußball verletzte er sich den {Knöchel}.|Schnurrbart,Dummkopf,Verband|Der {Knöchel} ist nach dem Sturz stark angeschwollen.|Schnurrbart,Verband,Charakter
0404|der Oberschenkel|Oberschänkel,Oberschenckel,Oberschenkell|Beim Radfahren schmerzt mir der {Oberschenkel}.|Schnurrbart,Dummkopf,Verband|Die Spritze bekam er in den {Oberschenkel}.|Charakter,Verband,Spitzname
0405|die Hüfte|Hüffte,Hufte,Hühfte|Die alte Frau bekam eine neue {Hüfte}.|Reife,Herkunft,Spannung|Beim Tanzen bewegte sie die {Hüfte} im Takt.|Herkunft,Reife,Stimmung
0406|das Handgelenk|Handgelenck,Handgelenkt,Handgelänk|Er trägt seine Uhr am linken {Handgelenk}.|Ehepaar,Talent,Selbstvertrauen|Beim Tennis tat ihr das {Handgelenk} weh.|Ehepaar,Gedächtnis,Talent
0409|der Darm|Dahrm,Darmm,Tarm|Nach dem Essen schmerzte ihm der {Darm}.|Schnurrbart,Dummkopf,Verband|Der Arzt untersucht den {Darm} mit einer Kamera.|Schnurrbart,Spitzname,Verband
0410|die Ader|Ahder,Adder,Aader|Die Ärztin nahm mir Blut aus der {Ader}.|Stimmung,Herkunft,Reife|In der {Ader} fließt das Blut zum Herzen.|Spannung,Praxis,Stimmung
0413|die Rippe|Ripe,Riepe,Rihpe|Beim Sturz hat er sich eine {Rippe} gebrochen.|Reife,Herkunft,Stimmung|Sie spürte einen Schmerz in der {Rippe}.|Reife,Praxis,Herkunft
0414|die Wimper|Winper,Wimpher,Wiemper|Mir ist eine {Wimper} ins Auge gefallen.|Reife,Praxis,Herkunft|Sie malte jede {Wimper} mit Mascara schwarz.|Stimmung,Spannung,Praxis
0415|die Augenbraue|Augenbrauhe,Augenbrawe,Augenbrae|Er zog überrascht eine {Augenbraue} hoch.|Reife,Praxis,Herkunft|Ihre linke {Augenbraue} ist etwas dunkler als die rechte.|Stimmung,Spannung,Impfung
0417|die Verdauung|Ferdauung,Verdauunk,Verdaung|Ein Spaziergang nach dem Essen hilft der {Verdauung}.|Reife,Praxis,Herkunft|Ballaststoffe fördern eine gute {Verdauung}.|Stimmung,Spannung,Herkunft
0418|der Puls|Pulz,Pulss,Buls|Nach dem Lauf war sein {Puls} sehr schnell.|Schnurrbart,Dummkopf,Verband|Die Krankenschwester kontrolliert den {Puls} des Patienten.|Schnurrbart,Spitzname,Dummkopf
0419|die Falte|Faltte,Fahlte,Falde|Neben dem Mund hat er eine tiefe {Falte}.|Reife,Praxis,Herkunft|Mit dem Alter bekommt man eine {Falte} nach der anderen.|Stimmung,Spannung,Impfung
0421|die Bakterie|Pakterie,Bakterrie,Bakteerie|Diese {Bakterie} verursacht eine Krankheit im Magen.|Reife,Praxis,Herkunft|Unter dem Mikroskop sieht man jede einzelne {Bakterie}.|Stimmung,Spannung,Impfung
0422|der Bluterguss|Blutergus,Bluterkus,Bluterrguss|Nach dem Sturz hatte er einen großen {Bluterguss}.|Schnurrbart,Dummkopf,Spitzname|Der {Bluterguss} am Bein wurde langsam blau und gelb.|Charakter,Spitzname,Dummkopf
0423|der Knochenbruch|Knokenbruch,Knochenbruck,Knochenbrug|Der Arzt vermutet einen {Knochenbruch} im Arm.|Schnurrbart,Dummkopf,Spitzname|Nach dem {Knochenbruch} musste er sechs Wochen Gips tragen.|Ruhestand,Charakter,Täter
0424|die Verbrennung|Ferbrennung,Verbrenung,Verbrennunk|Die {Verbrennung} an der Hand muss gekühlt werden.|Reife,Praxis,Herkunft|Er erlitt eine schwere {Verbrennung} am Arm.|Stimmung,Spannung,Impfung
0425|die Blutung|Bluttung,Blutunk,Bluhtung|Mit einem Tuch stoppte sie die {Blutung} an seinem Finger.|Reife,Praxis,Herkunft|Nach der Operation trat eine starke {Blutung} auf.|Stimmung,Spannung,Impfung
0427|der Diabetes|Diabethes,Diabettes,Diabetis|Der {Diabetes} wird mit Insulin behandelt.|Schnurrbart,Dummkopf,Spitzname|Gegen den {Diabetes} hilft eine gesunde Ernährung.|Charakter,Ruhestand,Spitzname
0429|der Herzinfarkt|Herzinfakt,Herzinfarckt,Herzienfarkt|Der Mann erlitt einen {Herzinfarkt} und kam ins Krankenhaus.|Schnurrbart,Dummkopf,Spitzname|Der Notarzt kam schnell, es war ein {Herzinfarkt}.|Schnurrbart,Dummkopf,Spitzname
0430|die Übelkeit|Ubelkeit,Übelkeid,Üebelkeit|Im Bus bekam sie eine starke {Übelkeit}.|Reife,Praxis,Herkunft|Gegen die {Übelkeit} nahm er einen Tee.|Stimmung,Spannung,Impfung
0431|der Durchfall|Durchfal,Durchvall,Durchfahl|Das Kind hatte gestern einen starken {Durchfall}.|Schnurrbart,Dummkopf,Spitzname|Bei einem {Durchfall} sollte man viel Wasser trinken.|Charakter,Ruhestand,Verband"""
rows=[l.split('|') for l in D.split('\n')]
assert [r[0] for r in rows]==[c.split('-')[-1] for c in codes],"order"
out=[]
nS=0
for c,r in zip(codes,rows):
    _,disp,wr,s1,d1,s2,d2=r
    assert len(wr.split(','))==3
    out.append(f"W\t{c}\t{disp}\t{'|'.join(wr.split(','))}")
    for i,(s,d) in enumerate([(s1,d1),(s2,d2)],1):
        m=re.search(r'\{([^}]+)\}',s); assert m
        ds=d.split(','); assert len(ds)==3
        for x in ds: assert x in name2code,x
        out.append(f"S\t{c}-S{i}\t{c}\t{s}\t"+'|'.join(f"{name2code[x]}:{x}" for x in ds)); nS+=1
open('C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/S_05_B1_2_de.tsv','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(len(codes),nS)
