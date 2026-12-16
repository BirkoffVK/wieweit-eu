-- Duel ed_03 el-GR iz 152 zajedničkih pitanja (2; prijevod en-GB Haiku Batch + Haiku provjere, 15. 12. 2026). Izvor: B_App/_tmp/duel_152/tr.py
drop table if exists pg_temp.x;
create temp table x as select * from jsonb_to_recordset($ex$[{"id": "GR3-24.05.03-005", "kat": "24.05.03", "thema": "24", "bereich": "kultur", "schw": "mittel", "izvor": "24.05.03_008", "stil": "B", "tx": [["el", "Ποια σλαβική γλώσσα είναι επίσημη στη χώρα της οποίας η πρωτεύουσα είναι το Βελιγράδι;", [[1, "Βουλγαρικά", "Επίσημη στη Βουλγαρία, της οποίας η πρωτεύουσα είναι η Σόφια, όχι το Βελιγράδι.", false], [2, "Σερβικά", "Σωστό: επίσημη γλώσσα της Σερβίας, της οποίας η πρωτεύουσα είναι το Βελιγράδι.", true], [3, "Σλοβακικά", "Επίσημη στη Σλοβακία, της οποίας η πρωτεύουσα είναι η Μπρατισλάβα, όχι το Βελιγράδι.", false], [4, "Μακεδονικά", "Επίσημη στη Βόρεια Μακεδονία, της οποίας η πρωτεύουσα είναι τα Σκόπια, όχι το Βελιγράδι.", false]]]]}, {"id": "GR3-24.05.03-006", "kat": "24.05.03", "thema": "24", "bereich": "kultur", "schw": "mittel", "izvor": "24.05.03_011", "stil": "B", "tx": [["el", "Ποια σλαβική γλώσσα είναι επίσημη στη χώρα της οποίας η πρωτεύουσα είναι η Λιουμπλιάνα;", [[1, "Σλοβακικά", "Επίσημη στη Σλοβακία, της οποίας η πρωτεύουσα είναι η Μπρατισλάβα, όχι η Λιουμπλιάνα.", false], [2, "Μακεδονικά", "Επίσημη στη Βόρεια Μακεδονία, της οποίας η πρωτεύουσα είναι τα Σκόπια, όχι η Λιουμπλιάνα.", false], [3, "Βουλγαρικά", "Επίσημη στη Βουλγαρία, της οποίας η πρωτεύουσα είναι η Σόφια, όχι η Λιουμπλιάνα.", false], [4, "Σλοβενικά", "Σωστό: επίσημη γλώσσα της Σλοβενίας, της οποίας η πρωτεύουσα είναι η Λιουμπλιάνα.", true]]]]}]$ex$::jsonb) as x(id text, kat text, thema text, bereich text, schw text, izvor text, stil text, tx jsonb);
insert into public.duell_fragen (id, liga, paket, typ, bereich, schwierigkeit, quelle, test, aktiv, thema, sprache, katalog_code, edition, pruefung, zielgruppe)
select x.id, 'de', 'ed_03_el-GR_' || x.thema, 'dazu', x.bereich, x.schw, 'duell-ed_03-152', false, true, x.thema, 'el', x.kat, 'ed_03',
  jsonb_build_object('haiku_gen', x.stil, 'izvor_gb', x.izvor), 'el-GR' from x
on conflict (id) do nothing;
insert into public.duell_optionen (code, frage_id, nr, richtig)
select x.id || '-' || (e->>0), x.id, (e->>0)::int, (e->>3)::boolean from x, jsonb_array_elements(x.tx->0->2) e
on conflict (code) do nothing;
insert into public.duell_texte as t (code, sprache, text, erklaerung, qa)
select x.id, s->>0, s->>1, null, 'ki' from x, jsonb_array_elements(x.tx) s
union all select x.id || '-' || (e->>0), s->>0, e->>1, e->>2, 'ki' from x, jsonb_array_elements(x.tx) s, jsonb_array_elements(s->2) e
on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, version = t.version + 1, geaendert = now();
insert into public.duell_izdanje_status (zielgruppe, edition, status) values ('el-GR', 'ed_03', 'fertig') on conflict do nothing;
