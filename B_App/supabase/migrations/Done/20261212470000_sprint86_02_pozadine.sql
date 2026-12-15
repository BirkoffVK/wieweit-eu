-- Sprint 86-02 (12. 12. 2026, A_Doku/AC_Sprint/Done/Sprint-86/86_Sprint_Izgled_pozadine.md): pozadine u bojama zemlje – varijanta D.
-- Katalog paleta (Gemini-dokument str. 9–13, kao A_Doku/AB_Art/krajolici/krajolici.py: 88 zemalja), boje po karti (prijedlog iz kataloga,
-- mijenja se u adminu), područja krajolika po karti (podrucja.json, potvrdio Kresimir 12. 12.), bucket „krajolici“ (<KARTA>.svg, <KARTA>-<područje>.svg).
-- Bez krajolika → donji rub prazan (bez zamjene). Igra: Worker /daten/pozadina/<KARTA>.json (karta_pozadina), /krajolici/<ime>.svg.
begin;

create table if not exists public.farben_katalog (
  land    text primary key check (land ~ '^[A-Z]{2}$'),
  name    text not null,
  a       text not null check (a ~ '^#[0-9A-F]{6}$'),
  b       text not null check (b ~ '^#[0-9A-F]{6}$'),
  c       text not null check (c ~ '^#[0-9A-F]{6}$'),
  tema    text
);
comment on table public.farben_katalog is '86-02: katalog paleta po zemlji (A, B, C – prigušene boje zastave) i tema krajolika; prijedlog za novu kartu';
alter table public.farben_katalog enable row level security;
drop policy if exists farben_katalog_lesen on public.farben_katalog;
create policy farben_katalog_lesen on public.farben_katalog for select using (true);
grant select on public.farben_katalog to anon, authenticated;
insert into public.farben_katalog (land, name, a, b, c, tema) values
($q$DE$q$, $q$Njemačka$q$, $q$#383B40$q$, $q$#B84A49$q$, $q$#D8A533$q$, $q$brda$q$),
($q$FR$q$, $q$Francuska$q$, $q$#456C9C$q$, $q$#C65A5D$q$, $q$#F5F1EC$q$, $q$brda$q$),
($q$GB$q$, $q$Ujedinjeno Kraljevstvo$q$, $q$#354E78$q$, $q$#B84D56$q$, $q$#F5F2ED$q$, $q$obala$q$),
($q$IE$q$, $q$Irska$q$, $q$#55936F$q$, $q$#D28B47$q$, $q$#F5F2EA$q$, $q$brda$q$),
($q$NL$q$, $q$Nizozemska$q$, $q$#426C9C$q$, $q$#B95A59$q$, $q$#F5F2EC$q$, $q$ravnica$q$),
($q$BE$q$, $q$Belgija$q$, $q$#3A3C40$q$, $q$#C45D59$q$, $q$#D6AA40$q$, $q$ravnica$q$),
($q$LU$q$, $q$Luksemburg$q$, $q$#6BA4CB$q$, $q$#CA686B$q$, $q$#F4F3EF$q$, $q$brda$q$),
($q$DK$q$, $q$Danska$q$, $q$#B94D55$q$, $q$#F1D9D8$q$, $q$#F7F5F0$q$, $q$ravnica$q$),
($q$SE$q$, $q$Švedska$q$, $q$#4C78A2$q$, $q$#D7B849$q$, $q$#EAF0F3$q$, $q$jezera$q$),
($q$NO$q$, $q$Norveška$q$, $q$#405A81$q$, $q$#B8595E$q$, $q$#F4F2EE$q$, $q$fjord$q$),
($q$FI$q$, $q$Finska$q$, $q$#4F78A7$q$, $q$#DBE5EE$q$, $q$#F8F7F2$q$, $q$jezera$q$),
($q$IS$q$, $q$Island$q$, $q$#537BA8$q$, $q$#BE5D60$q$, $q$#F4F4F0$q$, $q$vulkan$q$),
($q$EE$q$, $q$Estonija$q$, $q$#5998C8$q$, $q$#45484C$q$, $q$#F4F3EF$q$, $q$obala$q$),
($q$LV$q$, $q$Latvija$q$, $q$#914A56$q$, $q$#D9A5A9$q$, $q$#F6F2EF$q$, $q$ravnica$q$),
($q$LT$q$, $q$Litva$q$, $q$#58846A$q$, $q$#C96B59$q$, $q$#D6B34E$q$, $q$jezera$q$),
($q$AT$q$, $q$Austrija$q$, $q$#BD5058$q$, $q$#E6A3A6$q$, $q$#F6F4EF$q$, $q$alpe$q$),
($q$CH$q$, $q$Švicarska$q$, $q$#BF5059$q$, $q$#E8B4B5$q$, $q$#F7F5F0$q$, $q$alpe$q$),
($q$LI$q$, $q$Lihtenštajn$q$, $q$#496B9B$q$, $q$#BA565E$q$, $q$#D6B65F$q$, $q$alpe$q$),
($q$PL$q$, $q$Poljska$q$, $q$#C36070$q$, $q$#E8B9BE$q$, $q$#F6F3EF$q$, $q$ravnica$q$),
($q$CZ$q$, $q$Češka$q$, $q$#506F9E$q$, $q$#B9505A$q$, $q$#F6F4EF$q$, $q$brda$q$),
($q$SK$q$, $q$Slovačka$q$, $q$#5078A5$q$, $q$#C05A62$q$, $q$#F4F2EE$q$, $q$brda$q$),
($q$HU$q$, $q$Mađarska$q$, $q$#68926F$q$, $q$#BB5B61$q$, $q$#F5F2EC$q$, $q$ravnica$q$),
($q$RO$q$, $q$Rumunjska$q$, $q$#4F77A8$q$, $q$#D7B348$q$, $q$#BF5C62$q$, $q$brda$q$),
($q$BG$q$, $q$Bugarska$q$, $q$#609674$q$, $q$#C66265$q$, $q$#F4F3EC$q$, $q$brda$q$),
($q$SI$q$, $q$Slovenija$q$, $q$#497BA9$q$, $q$#C35F64$q$, $q$#F4F2EF$q$, $q$alpe$q$),
($q$HR$q$, $q$Hrvatska$q$, $q$#527EAE$q$, $q$#C85A60$q$, $q$#F6F3EF$q$, $q$jadran$q$),
($q$BA$q$, $q$Bosna i Hercegovina$q$, $q$#4E73A6$q$, $q$#DAB74B$q$, $q$#F5F3EE$q$, $q$klanac$q$),
($q$RS$q$, $q$Srbija$q$, $q$#5078A3$q$, $q$#B9545D$q$, $q$#F6F3EF$q$, $q$ravnica$q$),
($q$ME$q$, $q$Crna Gora$q$, $q$#B74E58$q$, $q$#C9A453$q$, $q$#F5EEE4$q$, $q$obala$q$),
($q$MK$q$, $q$Sjeverna Makedonija$q$, $q$#BC5357$q$, $q$#D9B34B$q$, $q$#F6EFD9$q$, $q$brda$q$),
($q$AL$q$, $q$Albanija$q$, $q$#BC5158$q$, $q$#40444A$q$, $q$#F3E9E6$q$, $q$sredozemlje$q$),
($q$XK$q$, $q$Kosovo$q$, $q$#4D76A8$q$, $q$#D0AD55$q$, $q$#F5F3EE$q$, $q$brda$q$),
($q$UA$q$, $q$Ukrajina$q$, $q$#4C83B8$q$, $q$#DDB94D$q$, $q$#EDF0E8$q$, $q$ravnica$q$),
($q$MD$q$, $q$Moldova$q$, $q$#4C77A8$q$, $q$#D4B34F$q$, $q$#B95C62$q$, $q$brda$q$),
($q$BY$q$, $q$Bjelorusija$q$, $q$#BE585C$q$, $q$#62936F$q$, $q$#F4F0EB$q$, $q$jezera$q$),
($q$ES$q$, $q$Španjolska$q$, $q$#BE5355$q$, $q$#D9A83D$q$, $q$#F3E6CB$q$, $q$sredozemlje$q$),
($q$PT$q$, $q$Portugal$q$, $q$#4D8A6C$q$, $q$#BC5358$q$, $q$#D6B44E$q$, $q$obala$q$),
($q$IT$q$, $q$Italija$q$, $q$#59936F$q$, $q$#C25F65$q$, $q$#F6F4EF$q$, $q$toskana$q$),
($q$GR$q$, $q$Grčka$q$, $q$#4D81B4$q$, $q$#DCE7F1$q$, $q$#F7F5F0$q$, $q$sredozemlje$q$),
($q$MT$q$, $q$Malta$q$, $q$#C06066$q$, $q$#E1B4B7$q$, $q$#F6F2E9$q$, $q$obala$q$),
($q$CY$q$, $q$Cipar$q$, $q$#C98A52$q$, $q$#7F9270$q$, $q$#F6F2E7$q$, $q$sredozemlje$q$),
($q$AD$q$, $q$Andora$q$, $q$#4D76A9$q$, $q$#D8B54D$q$, $q$#C45F64$q$, $q$alpe$q$),
($q$MC$q$, $q$Monako$q$, $q$#C35962$q$, $q$#E8B6B8$q$, $q$#F6F4EF$q$, $q$grad$q$),
($q$SM$q$, $q$San Marino$q$, $q$#6FA9D0$q$, $q$#DCEAF1$q$, $q$#F7F6F2$q$, $q$grad$q$),
($q$VA$q$, $q$Vatikan$q$, $q$#D6B94C$q$, $q$#EAE5CE$q$, $q$#F7F5F0$q$, $q$grad$q$),
($q$TR$q$, $q$Turska$q$, $q$#BA5159$q$, $q$#E0B1B2$q$, $q$#F7F3ED$q$, $q$visoravan$q$),
($q$RU$q$, $q$Rusija$q$, $q$#547DA9$q$, $q$#BC5C63$q$, $q$#F5F3EE$q$, $q$stepa$q$),
($q$KZ$q$, $q$Kazahstan$q$, $q$#56A6B8$q$, $q$#D8B64D$q$, $q$#EAF2ED$q$, $q$stepa$q$),
($q$GE$q$, $q$Gruzija$q$, $q$#C45A61$q$, $q$#E6B3B7$q$, $q$#F6F4EF$q$, $q$brda$q$),
($q$AM$q$, $q$Armenija$q$, $q$#BD5B61$q$, $q$#537DAA$q$, $q$#D69A4C$q$, $q$visoravan$q$),
($q$AZ$q$, $q$Azerbajdžan$q$, $q$#5B9DC6$q$, $q$#C65F64$q$, $q$#62A17C$q$, $q$obala$q$),
($q$CA$q$, $q$Kanada$q$, $q$#BB545B$q$, $q$#E4B2B3$q$, $q$#F7F4EF$q$, $q$alpe$q$),
($q$US$q$, $q$SAD$q$, $q$#3D5A86$q$, $q$#B85761$q$, $q$#F4F1EB$q$, $q$kanjon$q$),
($q$MX$q$, $q$Meksiko$q$, $q$#568C6D$q$, $q$#BA565B$q$, $q$#F5F0E7$q$, $q$visoravan$q$),
($q$BZ$q$, $q$Belize$q$, $q$#4E77A9$q$, $q$#BF6066$q$, $q$#F5F1EB$q$, $q$tropi$q$),
($q$CR$q$, $q$Kostarika$q$, $q$#456C99$q$, $q$#C36067$q$, $q$#F4F3ED$q$, $q$prasuma$q$),
($q$SV$q$, $q$El Salvador$q$, $q$#527FB0$q$, $q$#D5E4F0$q$, $q$#F5F4EE$q$, $q$vulkan$q$),
($q$GT$q$, $q$Gvatemala$q$, $q$#71ADD0$q$, $q$#D7E8F0$q$, $q$#F5F4EE$q$, $q$vulkan$q$),
($q$HN$q$, $q$Honduras$q$, $q$#63AFC1$q$, $q$#D7EAF0$q$, $q$#F6F5EF$q$, $q$tropi$q$),
($q$NI$q$, $q$Nikaragva$q$, $q$#5285B6$q$, $q$#DCE8F2$q$, $q$#F5F4EE$q$, $q$vulkan$q$),
($q$PA$q$, $q$Panama$q$, $q$#4F7AA8$q$, $q$#C05C64$q$, $q$#F6F4EF$q$, $q$prasuma$q$),
($q$AG$q$, $q$Antigva i Barbuda$q$, $q$#C15D63$q$, $q$#5A89B8$q$, $q$#D7AE49$q$, $q$tropi$q$),
($q$BS$q$, $q$Bahami$q$, $q$#54A9B6$q$, $q$#D9C253$q$, $q$#41474B$q$, $q$tropi$q$),
($q$BB$q$, $q$Barbados$q$, $q$#4C70A8$q$, $q$#D8B547$q$, $q$#3F444B$q$, $q$tropi$q$),
($q$CU$q$, $q$Kuba$q$, $q$#527EAF$q$, $q$#C25C62$q$, $q$#F6F3EF$q$, $q$ravnica$q$),
($q$DM$q$, $q$Dominika$q$, $q$#5A956F$q$, $q$#D6B848$q$, $q$#BB6465$q$, $q$prasuma$q$),
($q$DO$q$, $q$Dominikanska Republika$q$, $q$#426D9C$q$, $q$#C15B61$q$, $q$#F4F2EF$q$, $q$tropi$q$),
($q$GD$q$, $q$Grenada$q$, $q$#60946E$q$, $q$#D7B84F$q$, $q$#C15E64$q$, $q$tropi$q$),
($q$HT$q$, $q$Haiti$q$, $q$#4A70A5$q$, $q$#B95661$q$, $q$#F0ECE6$q$, $q$tropi$q$),
($q$JM$q$, $q$Jamajka$q$, $q$#5B936F$q$, $q$#D8B948$q$, $q$#41484C$q$, $q$tropi$q$),
($q$KN$q$, $q$Sveti Kristofor i Nevis$q$, $q$#5A936E$q$, $q$#BE5D62$q$, $q$#D3B04D$q$, $q$tropi$q$),
($q$LC$q$, $q$Sveta Lucija$q$, $q$#69ADD0$q$, $q$#D6B84F$q$, $q$#43484F$q$, $q$tropi$q$),
($q$VC$q$, $q$Sveti Vincent i Grenadini$q$, $q$#5B93BA$q$, $q$#D6B84D$q$, $q$#639871$q$, $q$tropi$q$),
($q$TT$q$, $q$Trinidad i Tobago$q$, $q$#BE545D$q$, $q$#41444A$q$, $q$#F5F1EC$q$, $q$tropi$q$),
($q$AR$q$, $q$Argentina$q$, $q$#74AFD2$q$, $q$#D8B84D$q$, $q$#F6F4EF$q$, $q$pampa$q$),
($q$BO$q$, $q$Bolivija$q$, $q$#C45B62$q$, $q$#D5B648$q$, $q$#63966F$q$, $q$ande$q$),
($q$BR$q$, $q$Brazil$q$, $q$#518D69$q$, $q$#D2B849$q$, $q$#4F78A6$q$, $q$prasuma$q$),
($q$CL$q$, $q$Čile$q$, $q$#4B78AA$q$, $q$#BE5C63$q$, $q$#F5F2ED$q$, $q$pustinja$q$),
($q$EC$q$, $q$Ekvador$q$, $q$#D7B64A$q$, $q$#4E79A9$q$, $q$#BD5F65$q$, $q$vulkan$q$),
($q$GY$q$, $q$Gvajana$q$, $q$#65966E$q$, $q$#D5B64D$q$, $q$#BF5E62$q$, $q$prasuma$q$),
($q$CO$q$, $q$Kolumbija$q$, $q$#D7B64D$q$, $q$#507BA8$q$, $q$#C06065$q$, $q$ande$q$),
($q$PY$q$, $q$Paragvaj$q$, $q$#BD5A63$q$, $q$#537DAA$q$, $q$#F5F2EE$q$, $q$pampa$q$),
($q$PE$q$, $q$Peru$q$, $q$#C25C65$q$, $q$#E7B8BA$q$, $q$#F6F3EE$q$, $q$ande$q$),
($q$SR$q$, $q$Surinam$q$, $q$#64996F$q$, $q$#BE5D63$q$, $q$#D7B74E$q$, $q$prasuma$q$),
($q$UY$q$, $q$Urugvaj$q$, $q$#639AC8$q$, $q$#D6B74A$q$, $q$#F6F4EF$q$, $q$obala$q$),
($q$VE$q$, $q$Venezuela$q$, $q$#D7B84B$q$, $q$#4D78A8$q$, $q$#BE5B63$q$, $q$visoravan$q$),
($q$AU$q$, $q$Australija$q$, $q$#3F6391$q$, $q$#B85C63$q$, $q$#F5F2EC$q$, $q$zaledje$q$),
($q$NZ$q$, $q$Novi Zeland$q$, $q$#416B9A$q$, $q$#B85961$q$, $q$#F5F3EF$q$, $q$alpe$q$)
on conflict (land) do update set name = excluded.name, a = excluded.a, b = excluded.b, c = excluded.c, tema = excluded.tema;

-- boje karte: { a, b, c } (svijetla tema; tamnu igra računa iz istih boja)
alter table public.karte add column if not exists farben jsonb;
update public.karte k set farben = jsonb_build_object('a', f.a, 'b', f.b, 'c', f.c)
  from public.farben_katalog f where f.land = k.kod and k.farben is null;

-- područja krajolika: skupine regija obrisa (šifre kao karte.obris → laender[].iso)
create table if not exists public.karte_podrucja (
  karta        text not null references public.karte (kod) on update cascade on delete cascade,
  kod          text not null check (kod ~ '^[a-z_]+$'),
  regije       text[] not null,
  reihenfolge  int not null default 0,
  primary key (karta, kod)
);
comment on table public.karte_podrucja is '86-02: područja krajolika po karti (krajolik <KARTA>-<kod>.svg vrijedi za kolodvore u tim regijama)';
alter table public.karte_podrucja enable row level security;
drop policy if exists karte_podrucja_lesen on public.karte_podrucja;
create policy karte_podrucja_lesen on public.karte_podrucja for select using (true);
grant select on public.karte_podrucja to anon, authenticated;
drop trigger if exists inhalt_verzija_karte_podrucja on public.karte_podrucja;
create trigger inhalt_verzija_karte_podrucja after insert or update or delete or truncate on public.karte_podrucja
  for each statement execute function public.inhalt_verzija_hoch('karte');
insert into public.karte_podrucja (karta, kod, regije, reihenfolge)
select x.karta, x.kod, x.regije, x.n from (values
  ($q$DE$q$, $q$sjever$q$, array[$q$DE-SH$q$, $q$DE-HH$q$, $q$DE-NI$q$, $q$DE-HB$q$, $q$DE-MV$q$]::text[], 1),
  ($q$DE$q$, $q$alpe$q$, array[$q$DE-BY$q$]::text[], 2),
  ($q$DE$q$, $q$svarcvald$q$, array[$q$DE-BW$q$]::text[], 3),
  ($q$DE$q$, $q$rajna$q$, array[$q$DE-RP$q$, $q$DE-SL$q$, $q$DE-HE$q$, $q$DE-NW$q$]::text[], 4),
  ($q$DE$q$, $q$istok$q$, array[$q$DE-BB$q$, $q$DE-BE$q$, $q$DE-ST$q$, $q$DE-SN$q$, $q$DE-TH$q$]::text[], 5),
  ($q$GB$q$, $q$skotska$q$, array[$q$GB-SC$q$]::text[], 1),
  ($q$GB$q$, $q$sjever$q$, array[$q$GB-NE$q$]::text[], 2),
  ($q$GB$q$, $q$wales$q$, array[$q$GB-MW$q$]::text[], 3),
  ($q$GB$q$, $q$jugozapad$q$, array[$q$GB-SW$q$]::text[], 4),
  ($q$GB$q$, $q$jugoistok$q$, array[$q$GB-LS$q$]::text[], 5),
  ($q$GB$q$, $q$sjeverna_irska$q$, array[$q$GB-NI$q$]::text[], 6),
  ($q$AT$q$, $q$alpe$q$, array[$q$AT-8$q$, $q$AT-7$q$, $q$AT-5$q$, $q$AT-2$q$]::text[], 1),
  ($q$AT$q$, $q$dunav$q$, array[$q$AT-3$q$, $q$AT-4$q$, $q$AT-9$q$]::text[], 2),
  ($q$AT$q$, $q$istok$q$, array[$q$AT-1$q$, $q$AT-6$q$]::text[], 3),
  ($q$CH$q$, $q$alpe$q$, array[$q$CH-VS$q$, $q$CH-GR$q$, $q$CH-UR$q$, $q$CH-GL$q$, $q$CH-OW$q$, $q$CH-NW$q$]::text[], 1),
  ($q$CH$q$, $q$tesin$q$, array[$q$CH-TI$q$]::text[], 2),
  ($q$CH$q$, $q$jura$q$, array[$q$CH-JU$q$, $q$CH-NE$q$, $q$CH-SO$q$, $q$CH-BL$q$, $q$CH-BS$q$, $q$CH-SH$q$]::text[], 3),
  ($q$CH$q$, $q$zenevsko$q$, array[$q$CH-GE$q$, $q$CH-VD$q$, $q$CH-FR$q$]::text[], 4),
  ($q$CH$q$, $q$srediste$q$, array[$q$CH-ZH$q$, $q$CH-AG$q$, $q$CH-LU$q$, $q$CH-ZG$q$, $q$CH-SZ$q$, $q$CH-SG$q$, $q$CH-TG$q$, $q$CH-AR$q$, $q$CH-AI$q$, $q$CH-BE$q$]::text[], 5),
  ($q$HR$q$, $q$istra$q$, array[$q$HR-IK$q$]::text[], 1),
  ($q$HR$q$, $q$dalmacija$q$, array[$q$HR-DA$q$]::text[], 2),
  ($q$HR$q$, $q$slavonija$q$, array[$q$HR-SL$q$]::text[], 3),
  ($q$HR$q$, $q$zagorje$q$, array[$q$HR-SJ$q$]::text[], 4),
  ($q$HR$q$, $q$sredisnja$q$, array[$q$HR-SR$q$]::text[], 5),
  ($q$BA$q$, $q$hercegovina$q$, array[$q$BA-BIH#Herzegovina-Neretva$q$, $q$BA-X07~#Trebinje$q$, $q$BA-BIH#West Herzegovina$q$]::text[], 1),
  ($q$BA$q$, $q$krajina$q$, array[$q$BA-X02~#Banja Luka$q$, $q$BA-BIH#Una-Sana$q$, $q$BA-BIH#West Bosnia$q$]::text[], 2),
  ($q$BA$q$, $q$posavina$q$, array[$q$BA-X01~#Doboj$q$, $q$BA-SRP#Posavina$q$, $q$BA-BRC#Brčko Distrikt$q$, $q$BA-X03~#Bijeljina$q$, $q$BA-BIH#Tuzla$q$]::text[], 3),
  ($q$BA$q$, $q$planine$q$, array[$q$BA-BIH#Central Bosnia$q$, $q$BA-BIH#Zenica-Doboj$q$, $q$BA-BIH#Sarajevo$q$, $q$BA-X05~#Sarajevo-romanija$q$, $q$BA-X06~#Foča$q$, $q$BA-X04~#Vlasenica$q$, $q$BA-BIH#Bosnian Podrinje$q$]::text[], 4),
  ($q$RS$q$, $q$vojvodina$q$, array[$q$RS-01$q$, $q$RS-02$q$, $q$RS-03$q$, $q$RS-04$q$, $q$RS-05$q$, $q$RS-06$q$, $q$RS-07$q$]::text[], 1),
  ($q$RS$q$, $q$dunav$q$, array[$q$RS-00$q$, $q$RS-10$q$, $q$RS-11$q$, $q$RS-14$q$]::text[], 2),
  ($q$RS$q$, $q$sumadija$q$, array[$q$RS-08$q$, $q$RS-09$q$, $q$RS-12$q$, $q$RS-13$q$, $q$RS-17$q$, $q$RS-19$q$]::text[], 3),
  ($q$RS$q$, $q$zapad$q$, array[$q$RS-16$q$, $q$RS-18$q$]::text[], 4),
  ($q$RS$q$, $q$jug$q$, array[$q$RS-15$q$, $q$RS-20$q$, $q$RS-21$q$, $q$RS-22$q$, $q$RS-23$q$, $q$RS-24$q$]::text[], 5),
  ($q$US$q$, $q$sjeveroistok$q$, array[$q$US-ME$q$, $q$US-NH$q$, $q$US-VT$q$, $q$US-MA$q$, $q$US-RI$q$, $q$US-CT$q$, $q$US-NY$q$, $q$US-NJ$q$, $q$US-PA$q$, $q$US-DE$q$, $q$US-MD$q$, $q$US-DC$q$]::text[], 1),
  ($q$US$q$, $q$apalaci$q$, array[$q$US-WV$q$, $q$US-VA$q$, $q$US-KY$q$, $q$US-TN$q$, $q$US-NC$q$]::text[], 2),
  ($q$US$q$, $q$jug$q$, array[$q$US-SC$q$, $q$US-GA$q$, $q$US-FL$q$, $q$US-AL$q$, $q$US-MS$q$, $q$US-LA$q$, $q$US-AR$q$]::text[], 3),
  ($q$US$q$, $q$ravnice$q$, array[$q$US-ND$q$, $q$US-SD$q$, $q$US-NE$q$, $q$US-KS$q$, $q$US-OK$q$, $q$US-IA$q$, $q$US-MN$q$, $q$US-WI$q$, $q$US-MI$q$, $q$US-IL$q$, $q$US-IN$q$, $q$US-OH$q$, $q$US-MO$q$]::text[], 4),
  ($q$US$q$, $q$stjenjak$q$, array[$q$US-MT$q$, $q$US-WY$q$, $q$US-CO$q$, $q$US-ID$q$]::text[], 5),
  ($q$US$q$, $q$jugozapad$q$, array[$q$US-AZ$q$, $q$US-NM$q$, $q$US-UT$q$, $q$US-NV$q$, $q$US-TX$q$]::text[], 6),
  ($q$US$q$, $q$pacifik$q$, array[$q$US-CA$q$, $q$US-OR$q$, $q$US-WA$q$]::text[], 7)
) x(karta, kod, regije, n)
where exists (select 1 from public.karte k where k.kod = x.karta)
on conflict (karta, kod) do update set regije = excluded.regije, reihenfolge = excluded.reihenfolge;

-- bucket krajolici: SVG (samo <path class="k1…ks">), javno čitanje, upis samo admin
do $$
begin
  if exists (select 1 from information_schema.schemata where schema_name = 'storage') then
    insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
    values ('krajolici', 'krajolici', true, 51200, array['image/svg+xml'])
    on conflict (id) do update set public = true, file_size_limit = 51200, allowed_mime_types = array['image/svg+xml'];
    drop policy if exists krajolici_admin_upload on storage.objects;
    create policy krajolici_admin_upload on storage.objects for insert to authenticated with check (bucket_id = 'krajolici' and public.is_admin());
    drop policy if exists krajolici_admin_update on storage.objects;
    create policy krajolici_admin_update on storage.objects for update to authenticated using (bucket_id = 'krajolici' and public.is_admin());
    drop policy if exists krajolici_admin_delete on storage.objects;
    create policy krajolici_admin_delete on storage.objects for delete to authenticated using (bucket_id = 'krajolici' and public.is_admin());
  end if;
end $$;

-- igra (Worker /daten/pozadina/<KARTA>.json): boje, ima li osnovni krajolik, područja s regijama i krajolikom
create or replace function public.karta_pozadina(p_karta text)
returns jsonb
language sql stable security definer set search_path = '' as $f$
  select jsonb_build_object(
    'farben', k.farben,
    'krajolik', exists (select 1 from storage.objects o where o.bucket_id = 'krajolici' and o.name = k.kod || '.svg'),
    'podrucja', coalesce((select jsonb_agg(jsonb_build_object('kod', p.kod, 'regije', to_jsonb(p.regije),
                     'krajolik', exists (select 1 from storage.objects o where o.bucket_id = 'krajolici' and o.name = k.kod || '-' || p.kod || '.svg'))
                     order by p.reihenfolge) from public.karte_podrucja p where p.karta = k.kod), '[]'::jsonb))
    from public.karte k where k.kod = upper(p_karta);
$f$;
grant execute on function public.karta_pozadina(text) to anon, authenticated;

-- admin: boje karte; nakon upisa krajolika verzija karte raste (igra i Worker vide novi krajolik)
create or replace function public.admin_karta_farben_setzen(p_karta text, p_a text, p_b text, p_c text)
returns jsonb
language plpgsql security definer set search_path = '' as $f$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not (p_a ~ '^#[0-9A-Fa-f]{6}$' and p_b ~ '^#[0-9A-Fa-f]{6}$' and p_c ~ '^#[0-9A-Fa-f]{6}$') then
    raise exception 'karta:farbe' using errcode = 'P0001';
  end if;
  update public.karte set farben = jsonb_build_object('a', upper(p_a), 'b', upper(p_b), 'c', upper(p_c)) where kod = p_karta;
  perform public.admin_protokoll_schreiben('karta_farben', null, p_karta, jsonb_build_object('a', p_a, 'b', p_b, 'c', p_c));
  return public.karta_pozadina(p_karta);
end;
$f$;
revoke all on function public.admin_karta_farben_setzen(text, text, text, text) from public, anon;
grant execute on function public.admin_karta_farben_setzen(text, text, text, text) to authenticated;

create or replace function public.admin_krajolik_gespeichert(p_karta text)
returns jsonb
language plpgsql security definer set search_path = '' as $f$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.inhalt_verzija set verzija = verzija + 1, geaendert = now() where bereich = 'karte';
  perform public.admin_protokoll_schreiben('krajolik', null, p_karta, null);
  return public.karta_pozadina(p_karta);
end;
$f$;
revoke all on function public.admin_krajolik_gespeichert(text) from public, anon;
grant execute on function public.admin_krajolik_gespeichert(text) to authenticated;

commit;
