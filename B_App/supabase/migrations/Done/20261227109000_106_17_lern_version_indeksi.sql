-- Sprint 106-17 k: lern_version i lern_saetze traže max(geaendert) po jeziku – bez indeksa čitaju sve retke jezika (lern_saetze: 0,75 s)
create index if not exists lern_saetze_sprache_geaendert on public.lern_saetze (sprache, geaendert desc);
create index if not exists lern_woerter_sprache_geaendert on public.lern_woerter (sprache, geaendert desc);
create index if not exists lern_fragen_text_sprache_geaendert on public.lern_fragen_text (sprache, geaendert desc);
