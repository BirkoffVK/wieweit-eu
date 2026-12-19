# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga TR

Igra: Interrail liga TR – igrači iz regije (TR i turska dijaspora u DE, AT, NL, BE, FR); odgovori na turskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na turskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\dopuna\ciscenje\izlaz_02.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D2404_01 – Söyle klavyede bulunan bir tuş veya işaret.
Granice: Klavyedeki tuşlar, harfler ve rakamlar hariç; yazılı işaretler, noktalama işaretleri, özel semboller ve kontrol tuşları sayılır; kısayol kombinasyonları ve emojiler sayılmaz.
Osnovni popis: Enter; Shift; Ctrl; Alt; Tab; Esc; Boşluk; Backspace; Caps Lock; Delete; Home; End; Insert; Page Up; Page Down; Fn; Windows tuşu; Print Screen; Scroll Lock; Pause/Break; Nokta; Virgül; Noktalı virgül; Ünlem işareti; Soru işareti; Tire; Alt çizgi; Eğik çizgi; Ters eğik çizgi; At işareti; Diyez; Dolar işareti; Yüzde işareti; Ve işareti; Yıldız işareti; Artı işareti; Eşittir işareti; Parantez; Köşeli parantez; Süslü parantez; Tilde; Kesme işareti; Çift tırnak; Şapka işareti
Novi:
1. Num Lock (Sayı kilidi)
2. Menü tuşu (Uygulama tuşu)
3. Alt Gr (AltGr; Sağ Alt)
4. Yukarı ok (Yön tuşları; Ok tuşları)
5. Aşağı ok
6. Sol ok
7. Sağ ok
8. İki nokta üst üste (Çift nokta; Kolon)
9. Büyüktür işareti (Büyüktür)
10. Küçüktür işareti (Küçüktür)
11. Eksi işareti (Eksi)
12. Ters tırnak (Backtick; Grave aksan)
13. Dikey çizgi (Boru işareti; Pipe)
14. Euro işareti (Euro)
15. Türk lirası işareti (Türk lirası simgesi)
16. Derece işareti (Derece)
17. Paragraf işareti (Bölüm işareti)
18. Mikro işareti (Mikro)
19. Sterlin işareti (Sterlin)
20. Aksan işareti (Aksan)
21. F tuşları (Fonksiyon tuşları; F1)
22. Command (Cmd; Komut tuşu)
23. Option (Opsiyon tuşu)
24. Süper tuşu
25. Ses açma tuşu (Ses kısma tuşu; Sessiz tuşu)
26. Parlaklık tuşu
27. Güç tuşu (Uyku tuşu)
28. Sayı işareti (Hashtag)
29. Bölü işareti (Bölme işareti)
30. Çarpı işareti (Çarpma işareti)
31. Sistem isteği (SysRq)

### D2405_01 – Avrupa'da ana dili olarak konuşulan bir dil söyle.
Granice: Sayılır: Avrupa'da en az bir ülkede ana dil olarak konuşulan diller. Sayılmaz: Türk dilleri (Türkçe, Azerice vb.), Latince, Arapça ve diğer Avrupa dışı diller.
Osnovni popis: İngilizce; Fransızca; Almanca; İspanyolca; İtalyanca; Portekizce; Felemenkçe; Flamanca; Lehçe; Rusça; Ukraynaca; Romence; Yunanca; Macarca; Fince; İsveççe; Danca; Norveççe; Çekçe; Slovakça; Bulgarca; Sırpça; Hırvatça; Boşnakça; Slovence; Katalanca; Galiçyaca; Baskça; Galce; İrlandaca; İskoççe; Maltaca; Estonca; Letonca; Litvanca; İzlandaca; Arnavutça; Makedonca; Lüksemburgca
Novi:
1. Romani (Çingenece; Roman dili)
2. Bretonca
3. Korsikaca
4. Oksitanca (Provansça)
5. Frizce (Batı Frizce; Frisian)
6. Sorbca (Yukarı Sorbca; Aşağı Sorbca)
7. Faroece (Faroe dili)
8. Samice (Saamca; Kuzey Samice)
9. Limburgca
10. Plattdeutsch (Aşağı Almanca; Düşük Almanca)
11. Yidiş (Yiddish)
12. Romanşça (Retoromanca; Romanş)
13. Ladin (Ladinca)
14. Friulyanca (Friuli dili)
15. Sardunya dili (Sardca)
16. Sicilyaca
17. Napolitenca
18. Venedikçe
19. Lombardca
20. Piyemontece
21. Valonca
22. Pikardça
23. Alsasça (Alsas dili)
24. Manks (Man dili)
25. Kernevekçe (Cornish)
26. İskoç Galcesi (Gaelic; Scottish Gaelic)
27. Belarusça (Beyaz Rusça)
28. Rusinca
29. Karadağca (Montenegrince)
30. Kalmukça (Kalmıkça)
31. Udmurtça
32. Komi dili (Zırya dili)
33. Mari dili (Çerçemişçe)
34. Mordvinca (Erzya)
35. Karelce
36. Vepsçe
37. Aromanca (Ulah dili; Arumence)
38. Asturyasça (Asturca)
39. Aragonca
40. Leonca
41. Nynorsk (Yeni Norveççe)
42. Bokmål (Kitap Norveççesi)
43. Kaşupça (Kashubian)
44. Silezyaca (Silesian)
45. Sırp-Hırvatça (Sırpça-Hırvatça)
46. Osetçe
