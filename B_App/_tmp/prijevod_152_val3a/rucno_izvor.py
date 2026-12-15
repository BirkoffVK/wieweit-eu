import json
J=['pl','cs','sk','hu','uk']
R={}
def s(k,**kw):
    for j,v in kw.items(): R[f'{k}|{j}']=v if isinstance(v,list) else [v]
def red(k,*v):
    for j,x in zip(J,v): R[f'{k}|{j}']=x if isinstance(x,list) else [x]
# 17.01.08_193-211: pomak u paketu, prijevod iz izvora
red('17.01.08_193','czarna porzeczka','černý rybíz','čierna ríbezľa','fekete ribizli','чорна смородина')
red('17.01.08_194',['borówka brusznica','brusznica'],'brusinka','brusnica',['vörös áfonya','áfonya'],'брусниця')
red('17.01.08_195','ananas','ananas','ananás','ananász','ананас')
red('17.01.08_196','galaretka z czerwonej porzeczki','rybízové želé','ríbezľové želé','ribizlizselé','желе з червоної смородини')
red('17.01.08_197',['marmolada pomarańczowa','marmolada'],['pomerančová marmeláda','marmeláda'],['pomarančová marmeláda','marmeláda'],['narancslekvár','narancsdzsem'],['апельсиновий джем','мармелад'])
red('17.01.08_198',['krem cytrynowy','lemon curd'],['citronový krém','lemon curd'],['citrónový krém','lemon curd'],['citromkrém','lemon curd'],['лимонний курд','лимонний крем'])
red('17.01.08_199',['mus jabłkowy','sos jabłkowy'],['jablečné pyré','jablečná omáčka'],['jablkové pyré','jablková omáčka'],['almapüré','almaszósz'],['яблучне пюре','яблучний соус'])
red('17.01.08_200','dulce de leche','dulce de leche','dulce de leche','dulce de leche',['дульсе де лече','варена згущівка'])
red('17.01.08_201','karmel','karamel','karamel','karamell','карамель')
red('17.01.08_202','piloncillo','piloncillo','piloncillo','piloncillo','пілонсільо')
red('17.01.08_203','syrop kukurydziany','kukuřičný sirup','kukuričný sirup','kukoricaszirup','кукурудзяний сироп')
red('17.01.08_204','syrop glukozowy','glukózový sirup','glukózový sirup','glükózszirup','глюкозний сироп')
red('17.01.08_205','cukier cynamonowy','skořicový cukr','škoricový cukor','fahéjas cukor','цукор з корицею')
red('17.01.08_206','lukier królewski','královská poleva','kráľovská poleva',['tojásfehérjés cukormáz','royal icing'],'королівська глазур')
red('17.01.08_207',['masa cukrowa','fondant'],['potahová hmota','fondán'],['poťahová hmota','fondán'],['fondant','cukormassza'],['мастика','фондан'])
red('17.01.08_208','posypka',['cukrové zdobení','posyp'],['cukrový posyp','posyp'],'cukorszórás',['кондитерська посипка','посипка'])
red('17.01.08_209','srebrne kuleczki','stříbrné perličky','strieborné perličky','ezüstgolyó','срібні кульки')
red('17.01.08_210','żelatyna','želatina','želatína','zselatin','желатин')
red('17.01.08_211',['budyń w proszku','budyń'],['pudinkový prášek','pudink'],['pudingový prášok','puding'],['pudingpor','puding'],['порошок для заварного крему','заварний крем'])
# uk gramatika „жахи“
s('13.04.01_097',uk=['Психологічний горор','Психологічні жахи','Психо-хорор'])
s('13.04.01_100',uk=['Науково-фантастичний горор','Науково-фантастичні жахи'])
s('13.04.01_114',uk=['Надприродний горор','Надприродні жахи'])
s('13.04.01_117',uk=['Готичний горор','Готичні жахи','Готика'])
s('13.04.01_183',uk=['Космічний горор','Космічні жахи','Лавкрафтівський'])
# krivi nazivi
s('20.03.10_027',hu=['süvöltő','pirók süvöltő'])
red('21.02.01_121',['rannik zimowy','rannik'],['talovín zimní','talovín'],['tavolín zimný','tavolín'],['téltemető','kis téltemető'],['ерантис зимовий','ерантис'])
s('02.04.01_164',hu='Iž')
s('23.02.05_502',sk=['Pivný puč','Mníchovský puč'])
# uk miješano pismo
s('04.02.01_141',uk='Дан-Парше'); s('05.05.10_050',uk=['Саленто','Салентський півострів'])
s('09.04.02_229',uk='Мюске де Прованс'); s('10.05.09_132',uk=['Клітка для телефона','риг для смартфона'])
s('11.02.02_017',uk=["Зап'ясткова кістка","Зап'ястя"]); s('12.02.04_127',uk='Сукня з паєтками'); s('12.02.04_170',uk='Спідниця з паєтками')
s('13.04.01_060',uk=['Незалежний фільм','Інді']); s('14.06.08_060',uk=['Майкл Бубле','Бубле']); s('15.03.05_100',uk='Піньята')
s('16.02.03_141',uk=['Тихий спостерігач','луркер']); s('16.04.01_130',uk=["роз'єм ATX","24-піновий роз'єм"])
s('16.06.09_272',uk=['знижка на перше замовлення','вітальна знижка']); s('18.02.05_004',uk=['Арсенал','Каноніри'])
s('23.05.08_369',uk=['Баміан','Баміян']); s('17.04.03_095',sk=['Roš hašana','Židovský nový rok'])
# sk s češkim slovima / hu
s('03.02.08_113',sk='Odesa'); s('03.02.08_226',sk='Przemyśl')
s('05.01.08_168',cs=['Měnič napětí do auta','Automěnič'],sk=['Menič napätia do auta','Automenič'])
s('05.01.08_173',sk=['Detská pestúnka','Elektronická pestúnka']); s('10.06.04_063',sk=['Inteligentná detská pestúnka','Wi-Fi pestúnka'])
s('06.01.05_019',sk=['šabľová píla','chvostová píla']); s('07.05.06_078',sk=['colný maklér','colný deklarant'])
s('08.01.09_029',sk='pomalobežný odšťavovač'); s('12.02.04_049',sk=['Šaty s náprsenkou','Laclové šaty']); s('12.02.04_180',sk=['Sukňa s náprsenkou','Laclová sukňa'])
s('21.05.03_186',sk=['ľadenec rožkatý','ľadenec']); s('22.02.04_178',sk='navádzací systém')
s('23.02.03_317',sk='malý okrúhly štít',hu=['kerek pajzs','kis kerek pajzs']); s('23.02.03_328',sk=['rýchly kôň','tátoš'])
s('24.03.08_239',sk=['Ivan Denisovič','Ivan Denisovič Šuchov']); s('12.05.01_148',hu='usánka')
s('19.06.09_011',cs=['kraťas','dropšot'],sk=['skrátená loptička','dropšot'],hu=['rövidítés','dropshot'])
json.dump(R,open('rucno.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(R))
