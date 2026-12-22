# Ujednacavanje hrvatskih naslova i imena u KO duelu ed_04 -> prijevod/hr/pregled/z_rucno.txt
import json,re
from pathlib import Path
d=Path('content/izdanja/ed_04/duel/ko')
G=json.loads((d/'gotovo_en-GB.json').read_text(encoding='utf-8'))
F={q['c']:q for q in json.loads((d/'prijevod/final/hr.json').read_text(encoding='utf-8'))}
# engleski odgovor -> (dosadasnji oblici, novi)
A={'Alien':('Alien|Tuđin','Osmi putnik'),'Jaws':('Jaws','Ralje'),'Transformers':('Transformeri','Transformers'),'Ghostbusters':('Ghostbusters','Lovci na duhove'),
'Navajo':('Navaho','Navajo'),'Hades':('Had','Hades'),'Anne of Green Gables':('Anne od Zelenih zabata','Anne iz Zelenih zabata'),'Ghoul':('Ghoul|Ghul','Gul'),
'Count Dooku':('Count Dooku','Grof Dooku'),'Evil Queen':('Evil Queen','Zla kraljica'),'Yogi Bear':('Yogi Bear','Medo Yogi'),'Cyclops':('Ciklop','Kiklop'),'Pinocchio':('Pinocchio','Pinokio'),
'Hansel and Gretel':('Hansel i Gretel','Ivica i Marica'),'Teenage Mutant Ninja Turtles':('Kornjače Ninja','Ninja kornjače'),'Captain America':('Captain America','Kapetan Amerika'),
'Green Goblin':('Green Goblin','Zeleni Goblin'),'Cars':('Cars','Auti'),'Men in Black':('Muškarci u crnom','Ljudi u crnom'),'A Nightmare on Elm Street':('Noćna mora u Ulici brijestova','Strava u Ulici brijestova'),
'Tinker Bell':('Tinker Bell','Zvončica'),'The Golden Girls':('The Golden Girls','Zlatne djevojke'),'The A-Team':('The A-Team','A-Team'),"Dexter's Laboratory":("Dexter's Laboratory",'Dexterov laboratorij'),
'Mother Gothel':('Mother Gothel','Majka Gothel'),'The Da Vinci Code':('Da Vinci kod','Da Vincijev kod'),'Fathers and Sons':('Oci i djeca','Očevi i djeca'),'Prison Break':('Prison Break|Bijeg iz zatvora','Zakon braće'),
'Count Olaf':('Olaf','Grof Olaf'),'Draco Malfoy':('Biff Tannen','Draco Malfoy'),'Phineas and Ferb':('Phineas and Ferb','Phineas i Ferb'),'Donald Duck':('Paško Patak','Pajo Patak'),'Mad Hatter':('Ludi Šeširdžija|Ludi klobučar','Ludi Klobučar'),
'Tooth Fairy':('Vila zubića','Zubić vila'),'Easter Bunny':('Uskršnji zec','Uskrsni zec'),'Smurfs':('Štrumfovi','Štrumpfovi'),'Rick and Morty':('Rick and Morty','Rick i Morty'),'Comet':('Kometa','Komet'),'Parsnip':('Pastrnjak','Pastinak'),
'Quesadilla':('Kesadilja','Quesadilla'),'Sumo wrestler':('Sumotori','Sumo hrvač'),'Google Earth':('Google Zemlja','Google Earth'),'Moana':('Moana','Vaiana'),'Money Heist':('Money Heist','Kuća od papira'),
'Only Fools and Horses':('Only Fools and Horses','Mućke'),'Murder, She Wrote':('Murder, She Wrote','Ubojstvo, napisala je'),'Midsomer Murders':('Midsomer Murders','Umorstva u Midsomeru'),'The Fugitive':('The Fugitive','Bjegunac'),
'The Muppet Show':('The Muppet Show','Muppet Show'),'The Cosby Show':('The Cosby Show','Cosby Show'),'Care Bears':('Care Bears','Medvjedići dobra srca'),'The Six Million Dollar Man':('The Six Million Dollar Man','Čovjek od šest milijuna dolara'),
'MP3 player':('MP3 player','MP3 svirač'),'Walkie-talkie':('Walkie-talkie','Voki-toki'),'Enter the Dragon':('Enter the Dragon','U zmajevu gnijezdu'),'Ode to Joy':('Ode to Joy','Oda radosti'),"Brahms' Lullaby":("Brahms' Lullaby",'Brahmsova uspavanka'),
'His Dark Materials':('His Dark Materials','Njegove tamne tvari'),'Duke of Weselton':('Duke of Weselton','Vojvoda od Weseltona'),'Silent Night':('Silent Night','Tiha noć'),'Trainspotting':('',''),'Web browser':('Web preglednik','Web-preglednik'),'Webcam':('Web kamera','Web-kamera')}
# ista zamjena u pitanju i objasnjenjima (samo jednoznacni nizovi)
T=[('Da Vinci kod','Da Vincijev kod'),('Muškarci u crnom','Ljudi u crnom'),('Silent Night','Tiha noć'),('Moana','Vaiana'),('Moane','Vaiane'),('Paško Patak','Pajo Patak'),('Štrumfov','Štrumpfov'),('Navaho','Navajo'),('Money Heist','Kuća od papira'),('Only Fools and Horses','Mućke')]
def main():
    B=[];stari=d/'prijevod/hr/pregled/z_rucno.txt'
    for g in G:
        q=F[g['c']];n=json.loads(json.dumps(q))
        def t(s):
            for a,b in T: s=s.replace(a,b)
            return s
        for a,o in zip(g['o'],n['o']):
            if a['t'] in A and o['t'] in A[a['t']][0].split('|') and o['t']: o['t']=A[a['t']][1]
            o['e']=t(o['e'])
        n['q']=t(n['q'])
        if n!=q:
            if len({o['t'].lower() for o in n['o']})<4: print('DUPLO',g['c'],[o['t'] for o in n['o']])
            print(g['c'],n['q'][:110],'|',' / '.join(o['t'] for o in n['o']))
            B.append('\n'.join([f"Q\t{g['c']}\t{n['q']}"]+[f"{i}\t{'*' if a['r'] else '-'}\t{o['t']}\t{o['e']}" for i,(a,o) in enumerate(zip(g['o'],n['o']),1)]))
    (d/'prijevod/hr/pregled/z_naslovi.txt').write_text('\n\n'.join(B),encoding='utf-8');print(len(B))
main()
