-- Kavkaz (az-ISTOK): zaostali ukrajinski odgovori isključeni, hy/ka prijevodi s krivim pismom ispravljeni (Claude, 2026-12-17)
update public.katalog_antworten set aktiv = false, version = version + 1, geaendert = now()
 where zielgruppe='az-ISTOK' and edition='03' and code in
 ('03.05.71_001','03.05.71_002','03.05.71_003','03.05.71_009','03.05.71_010',
  '06.02.70_028','06.02.70_029','06.02.70_030','06.02.70_031',
  '15.01.70_022','15.01.70_023','15.01.70_025','16.04.70_101','16.05.70_027','24.05.220_003');
update katalog_antworten_text t set name=v.n from (values
 ('07.04.70_001','Միասնական սպասարկման կենտրոն'),('07.04.70_002','Միգրացիոն ծառայություն'),
 ('07.04.70_007','Հարկային ծառայություն'),('07.04.70_012','Կենսաթոշակային հիմնադրամ'),
 ('07.04.70_014','Ոստիկանության տարածքային սպասարկման կենտրոն'),('07.04.70_015','Զինկոմիսարիատ'),
 ('16.02.70_019','Դեյլիմոուշն'),('16.03.70_019','Քլաուդ Սթրայֆ'),('13.02.70_059','«Դե՛, սպասիր» նապաստակը')) v(c,n)
 where t.zielgruppe='az-ISTOK' and t.edition='03' and t.sprache='hy' and t.code=v.c;
update katalog_antworten_text t set name=v.n from (values
 ('04.04.221_026','თელა'),('14.03.71_004','ჰევი-მეტალი'),('19.02.220_003','თხილამურის რბოლა')) v(c,n)
 where t.zielgruppe='az-ISTOK' and t.edition='03' and t.sprache='ka' and t.code=v.c;
