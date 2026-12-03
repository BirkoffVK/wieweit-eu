import re
names="""0022 Vertrag
0026 Verantwortung
0050 Bildung
0058 Wissenschaft
0064 Steuer
0072 Wert
0075 Antrag
0076 Frist
0079 Daten
0081 Inhalt
0082 Dienst
0102 Technologie
0104 System
0105 Anwalt
0107 Leitung
0111 Stimme
0115 Wirtschaft
0119 Bericht
0123 Medium
0127 Virus
0135 Arbeitgeber
0136 Arbeitnehmer
0138 Betrieb
0154 Landwirt
0162 Architekt
0163 Programmierer
0164 Wissenschaftler
0166 Wächter
0167 Sachbearbeiter
0168 Manager
0169 Leiter
0170 Moderator
0171 Unternehmer
0172 Zusammenarbeit
0173 Fachgebiet
0174 Handwerk
0175 Fähigkeit
0177 Beschäftigung
0178 Arbeitslosigkeit
0179 Karriere
0180 Schicht
0181 Urlaub
0183 Ausschreibung
0185 Pflicht
0186 Abteilung
0187 Industrie
0188 Produktion
0189 Ökonomie
0190 Export
0191 Import
0192 Klient
0193 Kündigung
0197 Diplom
0198 Vorlesung
0200 Schulleiter
0209 Literatur
0213 Forschung
0214 Theorie
0217 Stipendium
0218 Einschreibung
0225 Kredit
0226 Rate
0227 Zinsen
0228 Schulden
0230 Einzahlung
0231 Auszahlung
0232 Verbrauch
0233 Einkommen
0234 Gewinn
0235 Verdienst
0236 Verlust
0237 Reichtum
0238 Armut
0239 Budget
0240 Haushalt
0243 Aktion
0250 Sendung
0254 Währung
0255 Entschädigung
0256 Abonnement
0257 Vermietung
0258 Nebenkosten
0259 Verbraucher
0260 Betrag
0264 Stempel
0265 Bestätigung"""
N={}
for l in names.split("\n"):
    c,n=l.split(" ");N[n]="W-08-"+c
D=open("C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/S_08_B1_1_de_data.txt",encoding="utf-8").read().strip().split("\n")
out=[]
for l in D:
    f=l.split("##")
    c,disp,wr,s1,d1,s2,d2=f
    code="W-08-"+c
    out.append(f"W\t{code}\t{disp}\t{wr}")
    for i,(s,d) in enumerate([(s1,d1),(s2,d2)],1):
        ds="|".join(N[x]+":"+x for x in d.split(","))
        assert len(d.split(","))==3 and "{" in s and "\t" not in s,l
        out.append(f"S\t{code}-S{i}\t{code}\t{s}\t{ds}")
open("C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/S_08_B1_1_de.tsv","w",encoding="utf-8",newline="\n").write("\n".join(out)+"\n")
print(len(D),sum(1 for o in out if o[0]=="W"),sum(1 for o in out if o[0]=="S"))
