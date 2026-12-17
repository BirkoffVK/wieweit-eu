-- IR V4 (pl-V4): cs/sk za 11.03.160_029–065 i 11.03.71_025–048 ostali na poljskom (Haiku nije preveo) – prijevod Claude 2026-12-17
update public.katalog_antworten_text t set name = v.cs, geaendert = now() from (values
('11.03.160_029','neurochirurg','neurochirurg'),('11.03.160_030','kardiochirurg','kardiochirurg'),('11.03.160_031','plastický chirurg','plastický chirurg'),
('11.03.160_032','cévní chirurg','cievny chirurg'),('11.03.160_033','dětský chirurg','detský chirurg'),('11.03.160_034','hrudní chirurg','hrudníkový chirurg'),
('11.03.160_035','čelistní chirurg','maxilofaciálny chirurg'),('11.03.160_036','ortodontista','ortodontista'),('11.03.160_037','parodontolog','parodontológ'),
('11.03.160_038','protetik','protetik'),('11.03.160_039','anesteziolog','anestéziológ'),('11.03.160_040','radiolog','rádiológ'),('11.03.160_041','patolog','patológ'),
('11.03.160_042','závodní lékař','lekár pracovného lekárstva'),('11.03.160_043','soudní lékař','súdny lekár'),('11.03.160_044','geriatr','geriater'),
('11.03.160_045','neonatolog','neonatológ'),('11.03.160_046','venerolog','venerológ'),('11.03.160_047','infekcionista','infektológ'),('11.03.160_048','imunolog','imunológ'),
('11.03.160_049','genetik','genetik'),('11.03.160_050','foniatr','foniater'),('11.03.160_051','audiolog','audiológ'),('11.03.160_052','sexuolog','sexuológ'),
('11.03.160_053','sportovní lékař','športový lekár'),('11.03.160_054','paliativní lékař','paliatívny lekár'),('11.03.160_055','urgentní lékař','urgentný lekár'),
('11.03.160_056','intenzivista','intenzivista'),('11.03.160_057','mikrobiolog','mikrobiológ'),('11.03.160_058','toxikolog','toxikológ'),('11.03.160_059','flebolog','flebológ'),
('11.03.160_060','radioterapeut','rádioterapeut'),('11.03.160_061','traumatolog','traumatológ'),('11.03.160_062','epidemiolog','epidemiológ'),
('11.03.160_063','transplantolog','transplantológ'),('11.03.160_064','lékař nukleární medicíny','lekár nukleárnej medicíny'),('11.03.160_065','balneolog','balneológ'),
('11.03.71_025','prsa','prsia'),('11.03.71_026','hrtan','hrtan'),('11.03.71_027','koleno','koleno'),('11.03.71_028','čelist','čeľusť'),
('11.03.71_029','cévy','cievy'),('11.03.71_030','nervy','nervy'),('11.03.71_031','dutiny','dutiny'),('11.03.71_032','varlata','semenníky'),
('11.03.71_033','krev','krv'),('11.03.71_034','dásně','ďasná'),('11.03.71_035','vlasy','vlasy'),('11.03.71_036','nehty','nechty'),
('11.03.71_037','chodidlo','chodidlo'),('11.03.71_038','svaly','svaly'),('11.03.71_039','kyčel','bedro'),('11.03.71_040','tepny','tepny'),
('11.03.71_041','sítnice','sietnica'),('11.03.71_042','obličej','tvár'),('11.03.71_043','krk','krk'),('11.03.71_044','mízní uzliny','lymfatické uzliny'),
('11.03.71_045','kostní dřeň','kostná dreň'),('11.03.71_046','hypofýza','hypofýza'),('11.03.71_047','nadledviny','nadobličky'),('11.03.71_048','průdušky','priedušky')
) v(c, cs, sk)
where t.edition = '03' and t.zielgruppe = 'pl-V4' and t.sprache = 'cs' and t.code = v.c;
update public.katalog_antworten_text t set name = v.sk, geaendert = now() from (values
('11.03.160_029','neurochirurg'),('11.03.160_030','kardiochirurg'),('11.03.160_031','plastický chirurg'),('11.03.160_032','cievny chirurg'),('11.03.160_033','detský chirurg'),
('11.03.160_034','hrudníkový chirurg'),('11.03.160_035','maxilofaciálny chirurg'),('11.03.160_036','ortodontista'),('11.03.160_037','parodontológ'),('11.03.160_038','protetik'),
('11.03.160_039','anestéziológ'),('11.03.160_040','rádiológ'),('11.03.160_041','patológ'),('11.03.160_042','lekár pracovného lekárstva'),('11.03.160_043','súdny lekár'),
('11.03.160_044','geriater'),('11.03.160_045','neonatológ'),('11.03.160_046','venerológ'),('11.03.160_047','infektológ'),('11.03.160_048','imunológ'),('11.03.160_049','genetik'),
('11.03.160_050','foniater'),('11.03.160_051','audiológ'),('11.03.160_052','sexuológ'),('11.03.160_053','športový lekár'),('11.03.160_054','paliatívny lekár'),
('11.03.160_055','urgentný lekár'),('11.03.160_056','intenzivista'),('11.03.160_057','mikrobiológ'),('11.03.160_058','toxikológ'),('11.03.160_059','flebológ'),
('11.03.160_060','rádioterapeut'),('11.03.160_061','traumatológ'),('11.03.160_062','epidemiológ'),('11.03.160_063','transplantológ'),('11.03.160_064','lekár nukleárnej medicíny'),
('11.03.160_065','balneológ'),('11.03.71_025','prsia'),('11.03.71_026','hrtan'),('11.03.71_027','koleno'),('11.03.71_028','čeľusť'),('11.03.71_029','cievy'),('11.03.71_030','nervy'),
('11.03.71_031','dutiny'),('11.03.71_032','semenníky'),('11.03.71_033','krv'),('11.03.71_034','ďasná'),('11.03.71_035','vlasy'),('11.03.71_036','nechty'),('11.03.71_037','chodidlo'),
('11.03.71_038','svaly'),('11.03.71_039','bedro'),('11.03.71_040','tepny'),('11.03.71_041','sietnica'),('11.03.71_042','tvár'),('11.03.71_043','krk'),
('11.03.71_044','lymfatické uzliny'),('11.03.71_045','kostná dreň'),('11.03.71_046','hypofýza'),('11.03.71_047','nadobličky'),('11.03.71_048','priedušky')
) v(c, sk)
where t.edition = '03' and t.zielgruppe = 'pl-V4' and t.sprache = 'sk' and t.code = v.c;
