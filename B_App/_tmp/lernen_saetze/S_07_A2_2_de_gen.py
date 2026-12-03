import re
codes={}
for l in open('C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/S_07_A2_2.txt',encoding='utf-8'):
    m=re.match(r'(W-07-\d+) \| \w+ \| de: (\w+)',l)
    if m: codes[m.group(2)]=m.group(1)
D="""Eintrittskarte;die Eintrittskarte;Eintritskarte|Eintrittskarthe|Eintrittscarte;Ich kaufe zwei {Eintrittskarten} für das Konzert.;Wiese:Wiesen,Welle:Wellen,Ente:Enten;Ohne {Eintrittskarte} kommst du nicht ins Stadion.;Küste:Küste,Rose:Rose,Spinne:Spinne
Ausweis;der Ausweis;Auswais|Ausweiß|Ausweies;Am Eingang zeige ich meinen {Ausweis}.;Bach:Bach,Wolf:Wolf,Sturm:Sturm;Der {Ausweis} liegt in meiner Tasche.;Frosch:Frosch,Regenbogen:Regenbogen,Löwe:Löwe
Genehmigung;die Genehmigung;Genehmigunk|Genehmiegung|Genemigung;Für den Bau brauchen wir eine {Genehmigung}.;Welle:Welle,Biene:Biene,Wüste:Wüste;Ohne {Genehmigung} darf man hier nicht parken.;Ziege:Ziege,Rose:Rose,Küste:Küste
Gepäck;das Gepäck;Gepack|Gepäk|Gepeck;Wir geben unser {Gepäck} am Flughafen ab.;Laub:Laub,Küken:Küken,Tal:Tal;Das {Gepäck} kommt auf das Band.;Insekt:Insekt,Haustier:Haustier,Tal:Tal
Koffer;der Koffer;Kofer|Koffa|Koffär;Ich packe meinen {Koffer} für die Reise.;Esel:Esel,Bär:Bären,Turm:Turm;Der {Koffer} steht im Flur.;Delfin:Delfin,Ozean:Ozean,Regenbogen:Regenbogen
Unterkunft;die Unterkunft;Unterkunfft|Unterkumft|Unterkunt;Wir suchen eine billige {Unterkunft} für die Ferien.;Mücke:Mücke,Ameise:Ameise,Wiese:Wiese;Die {Unterkunft} liegt direkt am Strand.;Prognose:Prognose,Dunkelheit:Dunkelheit,Schlange:Schlange
Reservierung;die Reservierung;Reserfierung|Resevierung|Reservirung;Ich habe eine {Reservierung} im Restaurant gemacht.;Wüste:Wüste,Spinne:Spinne,Rose:Rose;Die {Reservierung} gilt für drei Personen.;Welle:Welle,Fliege:Fliege,Ente:Ente
Rezeption;die Rezeption;Rezepzion|Rezeptzion|Rezäption;Den Schlüssel gebe ich an der {Rezeption} ab.;Wiese:Wiese,Küste:Küste,Biene:Biene;Die {Rezeption} im Hotel ist rund um die Uhr geöffnet.;Ameise:Ameise,Wüste:Wüste,Ziege:Ziege
Reiseleiter;der Reiseleiter;Reiselaiter|Reisseleiter|Reiseleitar;Der {Reiseleiter} erklärt uns die Altstadt.;Frosch:Frosch,Sturm:Sturm,Bär:Bär;Wir folgen dem {Reiseleiter} durch das Museum.;Hahn:Hahn,Nebel:Nebel,Delfin:Delfin
Campingplatz;der Campingplatz;Campingplaz|Kampingplatz|Campinplatz;Wir übernachten auf dem {Campingplatz} am See.;Fuchs:Fuchs,Blitz:Blitz,Wolf:Wolf;Der {Campingplatz} hat viele Duschen.;Ozean:Ozean,Esel:Esel,Regenbogen:Regenbogen
Zelt;das Zelt;Zeld|Zält|Zellt;Wir bauen das {Zelt} am Fluss auf.;Küken:Küken,Laub:Laub,Tal:Tal;Im {Zelt} ist es nachts kalt.;Küken:Küken,Insekt:Insekt,Haustier:Haustier
Abreise;die Abreise;Abreiße|Abraise|Apreise;Am Tag der {Abreise} müssen wir früh aufstehen.;Welle:Welle,Taube:Taube,Wiese:Wiese;Nach der {Abreise} ist das Zimmer leer.;Ente:Ente,Spinne:Spinne,Rose:Rose
Verspätung;die Verspätung;Verspätunk|Verspähtung|Verspetung;Der Zug hat zehn Minuten {Verspätung}.;Ente:Ente,Wüste:Wüste,Biene:Biene;Wegen der {Verspätung} verpassen wir den Anschluss.;Küste:Küste,Ameise:Ameise,Mücke:Mücke
Sitz;der Sitz;Sitzt|Siz|Sitss;Der {Sitz} im Auto ist sehr bequem.;Nebel:Nebel,Donner:Donner,Frosch:Frosch;Das Kind sitzt im Auto auf dem hinteren {Sitz}.;Bach:Bach,Bär:Bär,Löwe:Löwe
Schalter;der Schalter;Schalta|Shalter|Schallter;Am {Schalter} kaufe ich eine Briefmarke.;Wolf:Wolf,Affe:Affen,Bach:Bach;Vor dem {Schalter} warten viele Leute.;Nebel:Nebel,Regenbogen:Regenbogen,Esel:Esel
Rad;das Rad;Raad|Rahd|Radd;Das {Rad} des Wagens dreht sich schnell.;Tal:Tal,Küken:Küken,Laub:Laub;Der Wagen hat ein neues {Rad} bekommen.;Haustier:Haustier,Insekt:Insekt,Rathaus:Rathaus
Reifen;der Reifen;Reifenn|Raifen|Reiffen;Der {Reifen} hat Luft verloren.;Bär:Bär,Sturm:Sturm,Frosch:Frosch;Ich muss den {Reifen} wechseln.;Wolf:Wolf,Affe:Affen,Tiger:Tiger
Benzin;das Benzin;Bensin|Benzien|Benzinn;Das Auto braucht neues {Benzin}.;Laub:Laub,Küken:Küken,Insekt:Insekt;Das {Benzin} ist teuer geworden.;Tal:Tal,Zelt:Zelt,Rathaus:Rathaus
Entfernung;die Entfernung;Entfehrnung|Entfernunk|Entfernnung;Die {Entfernung} zwischen den Städten ist groß.;Rose:Rose,Taube:Taube,Ziege:Ziege;Aus der {Entfernung} sieht der Berg klein aus.;Ente:Ente,Spinne:Spinne,Biene:Biene
Landschaft;die Landschaft;Lantschaft|Landshaft|Landschafft;Die {Landschaft} in den Bergen ist wunderschön.;Rose:Rose,Fliege:Fliege,Ameise:Ameise;Wir genießen die schöne {Landschaft} vom Zug aus.;Mücke:Mücke,Ente:Ente,Taube:Taube
Tal;das Tal;Thal|Tahl|Tall;Der Fluss fließt durch das {Tal}.;Zelt:Zelt,Haustier:Haustier,Insekt:Insekt;Im {Tal} liegt ein kleines Dorf.;Küken:Küken,Laub:Laub,Gepäck:Gepäck
Sand;der Sand;Sant|Sandt|Sahnd;Die Kinder spielen im {Sand}.;Turm:Turm,Hahn:Hahn,Wolf:Wolf;Der {Sand} am Strand ist sehr heiß.;Esel:Esel,Tiger:Tiger,Elefant:Elefant
Wiese;die Wiese;Wise|Wihse|Wiesse;Die Kühe stehen auf der {Wiese}.;Welle:Welle,Rose:Rose,Ameise:Ameise;Wir machen ein Picknick auf der grünen {Wiese}.;Dunkelheit:Dunkelheit,Prognose:Prognose,Welle:Welle
Bach;der Bach;Bahch|Baach|Bak;Im Wald fließt ein kleiner {Bach}.;Löwe:Löwe,Turm:Turm,Hahn:Hahn;Die Kinder springen über den {Bach}.;Sturm:Sturm,Fuchs:Fuchs,Esel:Esel
Ozean;der Ozean;Ozehan|Ozeahn|Osean;Das Schiff fährt über den {Ozean}.;Turm:Turm,Esel:Esel,Hahn:Hahn;Der Atlantische {Ozean} liegt zwischen Europa und Amerika.;Wolf:Wolf,Bär:Bär,Kiosk:Kiosk
Küste;die Küste;Kuste|Küsste|Köste;Wir machen Urlaub an der {Küste}.;Rose:Rose,Ente:Ente,Spinne:Spinne;Das Schiff fährt entlang der {Küste}.;Wiese:Wiese,Biene:Biene,Taube:Taube
Welle;die Welle;Wele|Wellle|Wälle;Eine große {Welle} schlägt gegen das Boot.;Wiese:Wiese,Rose:Rose,Spinne:Spinne;Die Kinder springen in die hohe {Welle}.;Wüste:Wüste,Fliege:Fliege,Ziege:Ziege
Wüste;die Wüste;Wuste|Wühste|Wüstä;In der {Wüste} regnet es fast nie.;Taube:Taube,Rose:Rose,Welle:Welle;Die {Wüste} ist heiß und trocken.;Ente:Ente,Ameise:Ameise,Wiese:Wiese
Schatten;der Schatten;Schaten|Shatten|Schattten;Ich sehe meinen {Schatten} an der Wand.;Hahn:Hahn,Esel:Esel,Fuchs:Fuchs;Am Abend wird der {Schatten} des Baumes lang.;Bach:Bach,Bär:Bär,Turm:Turm
Dunkelheit;die Dunkelheit;Dunkelhait|Dunkelheid|Dunckelheit;Das Kind hat Angst vor der {Dunkelheit}.;Wiese:Wiese,Ente:Ente,Biene:Biene;Bei {Dunkelheit} schalten wir das Licht an.;Rose:Rose,Ziege:Ziege,Welle:Welle
Prognose;die Prognose;Prognoze|Prognosse|Proknose;Die {Prognose} sagt Regen für morgen voraus.;Rose:Rose,Ente:Ente,Ameise:Ameise;Laut der {Prognose} wird es morgen sonnig.;Biene:Biene,Spinne:Spinne,Mücke:Mücke
Sturm;der Sturm;Schturm|Sturmm|Stuhrm;Der {Sturm} bricht viele Äste ab.;Esel:Esel,Hahn:Hahn,Fuchs:Fuchs;Das Schiff gerät in einen starken {Sturm}.;Bär:Bären,Wolf:Wolf,Löwe:Löwen
Donner;der Donner;Doner|Donnar|Donnär;Nach dem Blitz hören wir den {Donner}.;Esel:Esel,Bär:Bären,Wolf:Wolf;Der laute {Donner} erschreckt den Hund.;Fuchs:Fuchs,Turm:Turm,Kiosk:Kiosk
Blitz;der Blitz;Blits|Blizt|Plitz;Der {Blitz} schlägt in den Baum ein.;Frosch:Frosch,Bach:Bach,Löwe:Löwe;Erst sehen wir den {Blitz}, dann hören wir den Donner.;Hahn:Hahn,Affe:Affen,Esel:Esel
Nebel;der Nebel;Nebbel|Nebell|Nehbel;Bei dichtem {Nebel} fährt das Auto langsam.;Löwe:Löwen,Tiger:Tiger,Hahn:Hahn;Der {Nebel} liegt am Morgen über dem See.;Affe:Affe,Frosch:Frosch,Pilot:Pilot
Regenbogen;der Regenbogen;Regenbogn|Regenbohgen|Rägenbogen;Nach dem Regen sehen wir einen {Regenbogen}.;Esel:Esel,Bär:Bären,Fuchs:Fuchs;Ein bunter {Regenbogen} steht am Himmel.;Wolf:Wolf,Tiger:Tiger,Turm:Turm
Wärme;die Wärme;Wärmme|Wehrme|Wärne;Wir genießen die {Wärme} der Sonne.;Ente:Ente,Rose:Rose,Ziege:Ziege;Die {Wärme} des Ofens tut gut.;Spinne:Spinne,Ameise:Ameise,Biene:Biene
Hitze;die Hitze;Hize|Hitse|Hietze;Im Sommer leiden wir unter der großen {Hitze}.;Wiese:Wiese,Taube:Taube,Ziege:Ziege;Die {Hitze} in der Wüste ist unerträglich.;Ente:Ente,Rose:Rose,Mücke:Mücke
Kälte;die Kälte;Kählte|Kälde|Kelte;Im Winter spüren wir die eisige {Kälte}.;Wiese:Wiese,Rose:Rose,Fliege:Fliege;Die {Kälte} im Januar war schlimm.;Spinne:Spinne,Ente:Ente,Taube:Taube
Haustier;das Haustier;Haustir|Haustihr|Hausstier;Mein Bruder hat ein {Haustier}.;Tal:Tal,Laub:Laub,Rathaus:Rathaus;Das {Haustier} schläft im Wohnzimmer auf dem Sofa.;Tal:Tal,Laub:Laub,Gepäck:Gepäck
Ziege;die Ziege;Zige|Ziehge|Ziegge;Die {Ziege} frisst Gras auf der Wiese.;Welle:Welle,Landschaft:Landschaft,Küste:Küste;Aus der Milch der {Ziege} machen wir Käse.;Rose:Rose,Wüste:Wüste,Spinne:Spinne
Esel;der Esel;Essel|Ezel|Ehsel;Der {Esel} trägt schwere Säcke den Berg hinauf.;Turm:Turm,Sturm:Sturm,Bach:Bach;Der Bauer füttert den {Esel} mit Heu.;Nebel:Nebel,Sand:Sand,Regenbogen:Regenbogen
Hahn;der Hahn;Han|Haan|Hahnn;Am Morgen kräht der {Hahn} im Hof.;Turm:Turm,Sand:Sand,Nebel:Nebel;Der stolze {Hahn} steht auf dem Misthaufen.;Bach:Bach,Sturm:Sturm,Donner:Donner
Küken;das Küken;Kuken|Kükken|Kühken;Das kleine {Küken} schlüpft aus dem Ei.;Zelt:Zelt,Tal:Tal,Laub:Laub;Die Henne wärmt das {Küken} unter ihren Flügeln.;Tal:Tal,Laub:Laub,Rathaus:Rathaus
Ente;die Ente;Entte|Ennte|Enthe;Eine {Ente} schwimmt auf dem Teich.;Rose:Rose,Wüste:Wüste,Prognose:Prognose;Die Kinder füttern die {Ente} mit Brot.;Welle:Welle,Landschaft:Landschaft,Dunkelheit:Dunkelheit
Hase;der Hase;Haze|Hasse|Hahse;Der {Hase} läuft schnell über das Feld.;Turm:Turm,Sand:Sand,Nebel:Nebel;Der {Hase} hat lange Ohren und frisst Karotten.;Kiosk:Kiosk,Sturm:Sturm,Bach:Bach
Bär;der Bär;Ber|Bähr|Bärr;Im Winter schläft der {Bär} in einer Höhle.;Turm:Turm,Sand:Sand,Kiosk:Kiosk;Der {Bär} brummt und isst gern Honig.;Nebel:Nebel,Reifen:Reifen,Sitz:Sitz
Wolf;der Wolf;Wollf|Wolph|Wolfh;Nachts heult der {Wolf} im Wald.;Turm:Turm,Reifen:Reifen,Sand:Sand;Die Schafe haben Angst vor dem {Wolf}.;Kiosk:Kiosk,Sand:Sand,Reifen:Reifen
Fuchs;der Fuchs;Fux|Fuks|Fuchss;Der {Fuchs} hat ein rotes Fell.;Turm:Turm,Sand:Sand,Nebel:Nebel;Der {Fuchs} stiehlt ein Huhn aus dem Stall.;Regenbogen:Regenbogen,Bach:Bach,Ozean:Ozean
Löwe;der Löwe;Lowe|Löve|Löhwe;Der {Löwe} brüllt laut im Zoo.;Turm:Turm,Bach:Bach,Sand:Sand;Der {Löwe} hat eine große Mähne.;Ozean:Ozean,Kiosk:Kiosk,Sitz:Sitz
Tiger;der Tiger;Tiga|Thiger|Tigger;Im Zoo sehen wir einen {Tiger} mit Streifen.;Ozean:Ozean,Turm:Turm,Regenbogen:Regenbogen;Der {Tiger} hat ein gestreiftes Fell.;Sand:Sand,Nebel:Nebel,Reifen:Reifen
Elefant;der Elefant;Elefand|Ellefant|Elefannt;Der {Elefant} spritzt Wasser mit dem Rüssel.;Turm:Turm,Ast:Ast,Sand:Sand;Im Zoo bewundern die Kinder einen großen {Elefanten}.;Reifen:Reifen,Sand:Sand,Nebel:Nebel
Affe;der Affe;Afe|Aphe|Affä;Der {Affe} klettert auf den Baum.;Ozean:Ozean,Kiosk:Kiosk,Sand:Sand;Der {Affe} schält eine Banane.;Turm:Turm,Nebel:Nebel,Reifen:Reifen
Schlange;die Schlange;Schlaange|Schlangge|Schlanga;Die {Schlange} liegt im Gras.;Welle:Welle,Prognose:Prognose,Dunkelheit:Dunkelheit;Die {Schlange} kriecht ohne Beine durch den Sand.;Rose:Rose,Wärme:Wärme,Landschaft:Landschaft
Frosch;der Frosch;Froschh|Frosh|Frosck;Der {Frosch} quakt am Teich.;Turm:Turm,Sand:Sand,Nebel:Nebel;Ein grüner {Frosch} springt ins Wasser.;Sitz:Sitz,Reifen:Reifen,Kiosk:Kiosk
Delfin;der Delfin;Delfien|Delffin|Delfinn;Der {Delfin} springt aus dem Meer.;Turm:Turm,Sand:Sand,Kiosk:Kiosk;Wir sehen einen {Delfin} neben dem Schiff.;Reifen:Reifen,Sitz:Sitz,Kiosk:Kiosk
Taube;die Taube;Tauve|Tauba|Taubbe;Auf dem Platz füttert die Frau die {Tauben}.;Welle:Wellen,Rose:Rosen,Wiese:Wiesen;Die {Taube} sitzt auf dem Dach.;Welle:Welle,Rose:Rose,Wärme:Wärme
Insekt;das Insekt;Insek|Insect|Insäkt;Ein {Insekt} sitzt auf dem Blatt.;Tal:Tal,Zelt:Zelt,Rathaus:Rathaus;Das {Insekt} hat sechs Beine.;Laub:Laub,Gepäck:Gepäck,Zelt:Zelt
Biene;die Biene;Bine|Bihne|Biehne;Die {Biene} sammelt Nektar auf der Blume.;Welle:Welle,Landschaft:Landschaft,Küste:Küste;Aus dem Nektar macht die {Biene} Honig.;Wüste:Wüste,Welle:Welle,Prognose:Prognose
Fliege;die Fliege;Flige|Fliehge|Fligge;Eine {Fliege} sitzt auf dem Tisch.;Welle:Welle,Prognose:Prognose,Wüste:Wüste;Die {Fliege} summt am Fenster.;Landschaft:Landschaft,Dunkelheit:Dunkelheit,Wärme:Wärme
Mücke;die Mücke;Mucke|Mükke|Müke;Eine {Mücke} hat mich in der Nacht gestochen.;Welle:Welle,Wiese:Wiese,Wüste:Wüste;Die {Mücke} sticht und saugt Blut.;Landschaft:Landschaft,Prognose:Prognose,Dunkelheit:Dunkelheit
Ameise;die Ameise;Ameiße|Amaise|Ammeise;Die {Ameise} trägt ein Blatt zum Bau.;Wiese:Wiese,Welle:Welle,Küste:Küste;Viele {Ameisen} leben in einem Bau.;Welle:Wellen,Wiese:Wiesen,Wüste:Wüsten
Schmetterling;der Schmetterling;Schmeterling|Schmetterlink|Schmetterlieng;Ein bunter {Schmetterling} fliegt über die Wiese.;Turm:Turm,Sand:Sand,Kiosk:Kiosk;Der {Schmetterling} hat bunte Flügel.;Reifen:Reifen,Nebel:Nebel,Sitz:Sitz
Spinne;die Spinne;Spine|Spinnee|Schpinne;Die {Spinne} spinnt ein Netz in der Ecke.;Welle:Welle,Wiese:Wiese,Prognose:Prognose;Ich habe Angst vor der {Spinne} im Bad.;Küste:Küste,Landschaft:Landschaft,Wärme:Wärme
Flügel;der Flügel;Flugel|Flügell|Flühgel;Der Vogel schlägt mit den {Flügeln}.;Turm:Türmen,Tal:Tälern,Welle:Wellen;Der Schmetterling bewegt seine bunten {Flügel}.;Turm:Türme,Tal:Täler,Welle:Wellen
Schwanz;der Schwanz;Schwans|Schwantz|Schwahnz;Der Hund wedelt mit dem {Schwanz}.;Turm:Turm,Bach:Bach,Sand:Sand;Der Fuchs hat einen langen buschigen {Schwanz}.;Ozean:Ozean,Kiosk:Kiosk,Nebel:Nebel
Ast;der Ast;Asd|Asst|Ahst;Der Vogel sitzt auf dem {Ast}.;Ozean:Ozean,Sand:Sand,Nebel:Nebel;Der starke Wind bricht einen dicken {Ast} ab.;Sitz:Sitz,Kiosk:Kiosk,Reifen:Reifen
Laub;das Laub;Laup|Laubb|Lawb;Im Herbst fällt das {Laub} von den Bäumen.;Zelt:Zelt,Tal:Tal,Gepäck:Gepäck;Wir fegen das bunte {Laub} im Garten zusammen.;Haustier:Haustier,Rathaus:Rathaus,Insekt:Insekt
Rose;die Rose;Rohse|Roße|Rosee;Er schenkt ihr eine rote {Rose}.;Welle:Welle,Prognose:Prognose,Wüste:Wüste;Die {Rose} hat Dornen und duftet schön.;Ente:Ente,Wärme:Wärme,Küste:Küste
Kiosk;der Kiosk;Kiosc|Kiosck|Kihosk;Am {Kiosk} kaufe ich eine Zeitung.;Turm:Turm,Sand:Sand,Bach:Bach;Der {Kiosk} an der Ecke öffnet früh.;Ozean:Ozean,Nebel:Nebel,Regenbogen:Regenbogen
Werkstatt;die Werkstatt;Werkstat|Werkstadt|Wärkstatt;Der Tischler arbeitet in seiner {Werkstatt}.;Welle:Welle,Wiese:Wiese,Ente:Ente;In der {Werkstatt} liegen viele Werkzeuge.;Wüste:Wüste,Dunkelheit:Dunkelheit,Prognose:Prognose
Pilot;der Pilot;Pilod|Pilott|Pihlot;Der {Pilot} landet das Flugzeug sicher.;Turm:Turm,Kiosk:Kiosk,Sand:Sand;Die Passagiere danken dem {Piloten} für den guten Flug.;Kiosk:Kiosk,Ozean:Ozean,Reifen:Reifen
Rathaus;das Rathaus;Rathauß|Ratthaus|Rathauz;Das Paar heiratet im {Rathaus}.;Tal:Tal,Laub:Laub,Küken:Küken;Das {Rathaus} steht mitten auf dem Marktplatz.;Gepäck:Gepäck,Insekt:Insekt,Laub:Laub
Turm;der Turm;Thurm|Turmm|Tuhrm;Der {Turm} der Kirche ist sehr hoch.;Sand:Sand,Nebel:Nebel,Frosch:Frosch;Wir steigen auf den {Turm} und sehen die Stadt.;Bach:Bach,Esel:Esel,Hase:Hasen"""
def dd(s):
    out=[]
    for p in s.split(','):
        b,f=p.split(':'); out.append(codes[b]+':'+f)
    assert len(out)==3,s
    return '|'.join(out)
rows=[];n=0
for line in D.split('\n'):
    base,disp,wr,s1,d1,s2,d2=line.split(';')
    c=codes[base]; assert len(wr.split('|'))==3,line
    rows.append('\t'.join(['W',c,disp,wr]))
    rows.append('\t'.join(['S',c+'-S1',c,s1,dd(d1)]))
    rows.append('\t'.join(['S',c+'-S2',c,s2,dd(d2)]))
    n+=1
open('C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/S_07_A2_2_de.tsv','w',encoding='utf-8',newline='\n').write('\n'.join(rows)+'\n')
print(n,len(rows)-n,len(codes))
