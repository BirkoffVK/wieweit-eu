import re
D='C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/'
hr={}
for l in open(D+'S_03_B1_4_lex.txt',encoding='utf-8'):
    p=[x.strip() for x in l.split('|')]
    if len(p)<4: continue
    hr[p[0]]=re.sub(r'\s*\(.*?\)','',p[3].replace('hr:','')).strip()
hr['W-03-0412']='zabijati golove'
wr="""0358 nasijeckati|nasjećkati|nazjeckati
0362 ugrasiti|ukrašiti|ukrassiti
0367 isdati|izdatti|izdadi
0368 islagati|izlagatti|izlakati
0369 štornirati|stornnirati|sturnirati
0370 vladadi|vlladati|vlatati
0371 pokoršati se|pogoršati ce|pogoršatti se
0372 srjediti|sredditi|zrediti
0373 nastubiti|nastupitti|nastupidi
0375 prehranjivatti|prehranivati|prehranjifati
0376 izmjeniti|izmijenitti|ismijeniti
0377 blockirati|blokkirati|plokirati
0378 uvestti|ufesti|uvjesti
0379 pritržati|pridržatti|pridršati
0380 jamćiti|jammčiti|jamčidi
0382 škotiti|škodditi|šćoditi
0383 razbiati|rasbijati|razbijatti
0384 šifati|šivatti|čivati
0387 zalipiti|zalepiti|zalijepitti
0388 zavesati|zavezatti|zavjezati
0389 sadditi|zaditi|sadidi
0390 pozaditi|posadditi|posadidi
0391 sijatti|sijadi|zijati
0392 posijatti|pozijati|posijadi
0393 bratti|brrati|brathi
0394 ubbrati|ubratti|upbrati
0395 kfariti|kvaritti|kvarriti
0398 točćiti|točitti|tošiti
0399 natočitti|natoćiti|nadočiti
0400 lijefati|ljevati|lijevvati
0401 ulitti|ulliti|uljiti
0402 prolitti|broliti|prolliti
0403 gulitti|kuliti|gulidi
0404 ogulitti|okuliti|ogulidi
0405 masati|mazzati|mazatti
0406 namasati|namazzati|namazatti
0407 solitti|zoliti|solliti
0408 pozoliti|posolitti|posolliti
0410 trezti|trestti|dresti
0411 poterati|poderrati|podjerati
0412 zabiati golove|zabijati golofe|zabijati gollove
0413 pomizati|pomicatti|pomićati
0414 premiestiti|premještiti|prejmestiti
0415 rastavitti|rastafiti|raztaviti
0416 mjesti|mestti|mezti
0417 pomjesti|pomestti|pomezti
0418 recikirati|resiklirati|recyklirati
0419 topitti se|dopiti se|toppiti se
0420 otopitti se|otobiti se|ottopiti se
0421 izradživati|izrađivatti|israđivati
0422 snišavati|snižavatti|sniževati
0423 snisiti|snizitti|zniziti
0424 uplačivati|uplaćivatti|upplaćivati
0425 isplačivati|isplaćivatti|ispplaćivati
0426 pregofarati|pregovaratti|prekovarati
0427 nabavlati|nabavljatti|napavljati
0428 predplatiti se|pretplatitti se|pretblatiti se
0429 obilježavatti|obiležavati|obilješavati
0430 mirriti se|miritti se|mireti se
0431 dočekifati|dočekivatti|doćekivati
0432 poikrati se|poigratti se|poigrrati se
0433 kažnjavatti|kašnjavati|kažnjafati
0434 nagradživati|nakrađivati|nagrađivatti
0435 potrajatti|podrajati|potraiati
0436 jaćati|jačatti|jačadi
0437 slabitti|zlabiti|slapiti
0438 oslabitti|ozlabiti|oslapiti
0439 obnavlati|obnavljatti|opnavljati
0440 sazrijetti|sasrijeti|sazrieti
0446 osvaiati|osvajatti|ozvajati
0448 natoknaditi|nadoknadditi|nadoknatiti
0449 uvijeriti se|uvjeritti se|ufjeriti se
0450 zadovoljavatti|zadovolavati|zatovoljavati
0451 požalitti|požaljiti|požalidi
0453 narezatti|narežati|narrezati
0454 kasiti|gasitti|gassiti
0455 pripremitti|pribremiti|priprmiti
0457 štrajkatti|štrajgati|štrajkkati
0458 istraživatti|istrašivati|istražifati
0459 prosvijedovati|prosvjedofati|prozvjedovati
0460 operrirati|operiratti|oberirati
0461 usimati|uzimatti|uzzimati
0462 razvrztati|rasvrstati|razvrstatti
0464 razipati|rasipatti|rassipati
0465 uređiti|ureditti|urjediti
0467 vladadi|vlladati|vlatati"""
WR={'W-03-'+l[:4]:l[5:] for l in wr.split('\n')}
S="""0358-S1|Moram {nasjeckati} luk za umak.
0358-S2|Prije kuhanja on treba {nasjeckati} povrće.
0362-S1|U nedjelju želimo {ukrasiti} božićno drvce.
0362-S2|Djeca smiju {ukrasiti} sobu girlandama.
0367-S1|Ured ti sutra može {izdati} novu putovnicu.
0367-S2|Liječnik mi mora {izdati} potvrdu.
0368-S1|Umjetnica želi {izlagati} svoje slike u galeriji.
0368-S2|Muzej ljeti želi {izlagati} moderne skulpture.
0369-S1|Nažalost moram {stornirati} rezervaciju u hotelu.
0369-S2|On želi još danas {stornirati} narudžbu.
0370-S1|Predsjednik će još četiri godine {vladati} zemljom.
0370-S2|Nova stranka uskoro želi {vladati} državom.
0371-S1|Za vikend će se vrijeme znatno {pogoršati}.
0371-S2|Ako ništa ne učiniš, tvoj će se položaj {pogoršati}.
0372-S1|On želi najprije {srediti} papire na stolu.
0372-S2|Ona najprije mora {srediti} misli.
0373-S1|Bend će večeras {nastupiti} na stadionu.
0373-S2|Pjevač sutra smije {nastupiti} pred tisuću gledatelja.
0375-S1|Svojom plaćom mora {prehranjivati} cijelu obitelj.
0375-S2|Roditelji mogu dobro {prehranjivati} četvero djece.
0376-S1|Na sastanku želimo {izmijeniti} iskustva.
0376-S2|Učenici smiju međusobno {izmijeniti} adrese.
0377-S1|Nesreća može {blokirati} cijelu ulicu.
0377-S2|Prosvjednici žele {blokirati} ulaz u gradsku vijećnicu.
0378-S1|Vlada želi {uvesti} novi zakon.
0378-S2|Tvrtka sljedeće godine želi {uvesti} novi sustav.
0379-S1|Možeš li mi, molim te, {pridržati} ljestve?
0379-S2|Moraš dobro {pridržati} uže, inače ćeš pasti.
0380-S1|Mogu ti {jamčiti} da će sve uspjeti.
0380-S2|Tvrtka želi {jamčiti} urednu isporuku.
0382-S1|Previše šećera može {škoditi} tvome zdravlju.
0382-S2|Pušenje može dugoročno {škoditi} tijelu.
0383-S1|Čekićem mora {razbijati} led.
0383-S2|Policija napokon želi {razbijati} zločinačku bandu.
0384-S1|Moja baka zna {šivati} prekrasne haljine.
0384-S2|Moram na jaknu {šivati} gumb.
0387-S1|Moraš još {zalijepiti} marku na omotnicu.
0387-S2|Želimo {zalijepiti} plakat na zid.
0388-S1|Dijete već samo može {zavezati} cipele.
0388-S2|Ona želi {zavezati} kosu u rep.
0389-S1|U proljeće želimo u vrtu {saditi} cvijeće.
0389-S2|On želi iza kuće {saditi} stablo.
0390-S1|Danas smijemo još {posaditi} mladu trešnju.
0390-S2|Za rođendan svaki gost treba {posaditi} grm.
0391-S1|Seljak želi u jesen {sijati} pšenicu.
0391-S2|U travnju moramo {sijati} sjeme u gredici.
0392-S1|Želimo u vrtu {posijati} novi travnjak.
0392-S2|Ona želi u svibnju {posijati} mrkvu i salatu.
0393-S1|Ljeti djeca smiju {brati} jabuke s drveta.
0393-S2|Ona želi na livadi {brati} šareno cvijeće.
0394-S1|Želim ti {ubrati} crvenu ružu.
0394-S2|On želi u vrtu brzo {ubrati} nekoliko jagoda.
0395-S1|Loše vrijeme će nam {kvariti} cijeli odmor.
0395-S2|Ne želim si {kvariti} raspoloženje.
0398-S1|Konobar želi gostima brzo {točiti} vino.
0398-S2|Smijem li ti još {točiti} čaja?
0399-S1|Možeš li mi, molim te, {natočiti} čašu vode?
0399-S2|Za zdravicu moram svakome još {natočiti} pjenušca.
0400-S1|Moram oprezno {lijevati} vodu u lonac.
0400-S2|Ona želi svako jutro {lijevati} vodu na cvijeće.
0401-S1|Možeš polako {uliti} mlijeko u kavu.
0401-S2|On želi {uliti} vruću vodu u šalicu.
0402-S1|Pazi, upravo ćeš {proliti} svu kavu.
0402-S2|Pri nošenju se juha ne smije {proliti}.
0403-S1|Moram još {guliti} krumpir za večeru.
0403-S2|Možeš li mi {guliti} jabuke za kolač?
0404-S1|On želi nožem {oguliti} naranču.
0404-S2|Ona smije {oguliti} kuhana jaja.
0405-S1|Želim {mazati} kruh maslacem.
0405-S2|Djeca smiju {mazati} lepinje marmeladom.
0406-S1|Za doručak on treba {namazati} tost medom.
0406-S2|Ona još mora {namazati} krišku sirnim namazom.
0407-S1|Juhu ne smiješ previše {soliti}.
0407-S2|Prije posluživanja on želi još načas {soliti} meso.
0408-S1|Moram {posoliti} tjesteninu u vodi.
0408-S2|On želi {posoliti} krumpir tek kasnije.
0410-S1|On želi snažno {tresti} stablo jabuke.
0410-S2|Prije pijenja treba dobro {tresti} bocu.
0411-S1|Pazi, još ćeš si {poderati} hlače.
0411-S2|Bijesan je htio {poderati} pismo na komadiće.
0412-S1|Napadač danas svakako želi {zabijati golove}.
0412-S2|U finalu je naš kapetan napokon mogao {zabijati golove}.
0413-S1|Moramo teški ormar malo {pomicati} ulijevo.
0413-S2|Možeš li stol {pomicati} bliže prozoru?
0414-S1|U dnevnoj sobi želimo iznova {premjestiti} namještaj.
0414-S2|Za vikend ćemo sve stolice {premjestiti} u kut.
0415-S1|Mehaničar najprije mora {rastaviti} motor.
0415-S2|Dječak želi {rastaviti} pokvareni sat.
0416-S1|Moram još {mesti} dvorište ispred kuće.
0416-S2|On treba svaki dan {mesti} terasu.
0417-S1|Prije posjeta ona želi brzo {pomesti} kuhinju.
0417-S2|Možeš li, molim te, {pomesti} stubište?
0418-S1|Trebali bismo pravilno {reciklirati} plastični otpad.
0418-S2|Ova tvrtka može jednostavno {reciklirati} stare mobitele.
0419-S1|Snijeg će se uskoro u planinama {topiti}.
0419-S2|Maslac se u tavi može {topiti}.
0420-S1|Sladoled će se na suncu brzo {otopiti}.
0420-S2|Pri ovoj vrućini će se čokolada uskoro {otopiti}.
0421-S1|Krojačica može {izrađivati} odijelo po mjeri.
0421-S2|Zlatar bi mi trebao {izrađivati} srebrni prsten.
0422-S1|Vlada želi sljedeće godine {snižavati} poreze.
0422-S2|Tržnica mora {snižavati} cijene voća.
0423-S1|Banka napokon želi {sniziti} kamate.
0423-S2|On mora {sniziti} troškove projekta.
0424-S1|Ona svaki mjesec želi {uplaćivati} novac na štedni račun.
0424-S2|Moram još brzo {uplaćivati} gotovinu na svoj račun.
0425-S1|Tvrtka želi uvijek petkom {isplaćivati} plaće.
0425-S2|Banka mu mora odmah {isplaćivati} novac.
0426-S1|Šefovi sutra žele {pregovarati} o cijeni.
0426-S2|Na tržnici moraš tvrdo {pregovarati}.
0427-S1|Za proslavu još mora {nabavljati} piće.
0427-S2|Možeš li nam, molim te, {nabavljati} dvije ulaznice?
0428-S1|Želim se online {pretplatiti} na novine.
0428-S2|Ona se želi besplatno {pretplatiti} na newsletter.
0429-S1|Planinari žele {obilježavati} put crvenim strelicama.
0429-S2|Opasna mjesta treba jasno {obilježavati}.
0430-S1|Nakon svađe se napokon žele {miriti}.
0430-S2|Dva brata se uskoro moraju opet {miriti}.
0431-S1|Ona će ljubazno {dočekivati} goste na vratima.
0431-S2|Voditelj hotela želi osobno {dočekivati} nove goste.
0432-S1|Nakon škole se želimo još malo {poigrati} sa psom.
0432-S2|Djeca se smiju prije jela još malo {poigrati} loptom.
0433-S1|Učitelj želi strogo {kažnjavati} lijene učenike.
0433-S2|Roditelji nikada ne bi trebali pretvrdo {kažnjavati} svoju djecu.
0434-S1|Trenerica želi svoje marljive igrače {nagrađivati} peharima.
0434-S2|Trebali bismo dijete {nagrađivati} za dobru ocjenu.
0435-S1|Popravak će još cijeli tjedan {potrajati}.
0435-S2|Film nažalost može prilično dugo {potrajati}.
0436-S1|Redovit sport može {jačati} cijelo tijelo.
0436-S2|Zdrava prehrana treba {jačati} imunološki sustav.
0437-S1|Duga bolest će ga još više {slabiti}.
0437-S2|Vrućina može jako {slabiti} tijelo.
0438-S1|Gripa ga može {oslabiti} na tjedne.
0438-S2|Svađa neće {oslabiti} momčad.
0439-S1|Ljeti želimo {obnavljati} cijelu kuću.
0439-S2|Grad hitno mora {obnavljati} staru crkvu.
0440-S1|Rajčice će uskoro na suncu {sazrijeti}.
0440-S2|S godinama čovjek može {sazrijeti} u snažnu osobnost.
0446-S1|Vojska u proljeće želi {osvajati} cijeli grad.
0446-S2|Mladi pjevač će uskoro {osvajati} srca publike.
0448-S1|Prekovremenim satima može {nadoknaditi} izgubljeno vrijeme.
0448-S2|Dobit treba {nadoknaditi} prošlogodišnji gubitak.
0449-S1|Želim se i sam {uvjeriti} da su vrata zatvorena.
0449-S2|On se želi na licu mjesta {uvjeriti} da je sve sigurno.
0450-S1|Novi proizvod treba {zadovoljavati} sve kupce.
0450-S2|Rješenje nažalost ne može {zadovoljavati} svakoga.
0451-S1|Uskoro će {požaliti} svoju pogrešnu odluku.
0451-S2|Još ćeš jednom {požaliti} ovu svađu.
0453-S1|Moram još brzo {narezati} kruh za sve.
0453-S2|On želi {narezati} kobasicu na tanke kriške.
0454-S1|Vatrogasci moraju {gasiti} požar u šumi.
0454-S2|Svijeće moramo {gasiti} prije spavanja.
0455-S1|On želi večeras {pripremiti} ukusno jelo.
0455-S2|Ona može {pripremiti} tjesteninu za deset minuta.
0457-S1|Piloti sljedeći tjedan opet žele {štrajkati}.
0457-S2|Vozači autobusa će u ponedjeljak po cijelom gradu {štrajkati}.
0458-S1|Ona želi na sveučilištu {istraživati} rak.
0458-S2|On želi kasnije kao znanstvenik {istraživati} u laboratoriju.
0459-S1|Građani sutra žele na trgu {prosvjedovati} protiv plana.
0459-S2|Mnogo ljudi će glasno {prosvjedovati} pred parlamentom.
0460-S1|Kirurg mora pacijenta još noćas {operirati}.
0460-S2|Liječnica želi sljedeći tjedan {operirati} bolesno koljeno.
0461-S1|Tablete moraš {uzimati} triput na dan.
0461-S2|Pacijent treba {uzimati} lijek nakon jela.
0462-S1|Moramo kod kuće pravilno {razvrstati} smeće.
0462-S2|Ona želi {razvrstati} knjige po bojama.
0464-S1|Ne bismo trebali {rasipati} vodu.
0464-S2|Ne smiješ {rasipati} novac na nepotrebne stvari.
0465-S1|Novi zakon treba {urediti} promet u gradu.
0465-S2|Moramo još danas {urediti} tu stvar.
0467-S1|Ona želi nakon tečaja sigurno {vladati} trima jezicima.
0467-S2|Dobar pijanist mora savršeno {vladati} svojim instrumentom."""
SD={}
for l in S.split('\n'):
    k,v=l.split('|',1); SD['W-03-'+k]=v
SEOUT={'W-03-0371','W-03-0419','W-03-0420','W-03-0428','W-03-0430','W-03-0432','W-03-0449'}
out=[];nw=ns=0
for l in open(D+'S_03_B1_4_de.tsv',encoding='utf-8').read().split('\n'):
    if not l.strip(): continue
    p=l.split('\t')
    if p[0]=='W':
        c=p[1]
        out.append('\t'.join(['W',c,hr[c],WR[c]])); nw+=1
    else:
        sid,c=p[1],p[2]
        ds=[]
        for x in p[4].split('|'):
            dc=x.split(':')[0]; f=hr[dc]
            if c in SEOUT and f.endswith(' se'): f=f[:-3]
            ds.append(dc+':'+f)
        out.append('\t'.join(['S',sid,c,SD[sid],'|'.join(ds)])); ns+=1
open(D+'S_03_B1_4_hr.tsv','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(nw,ns)
