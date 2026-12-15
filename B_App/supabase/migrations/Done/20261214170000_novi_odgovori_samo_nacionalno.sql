-- 14. 12. 2026 (Kresimir): novi odgovori igrača (trajno) samo u nacionalnim pitanjima; IR i zajednička (kontinentalna) bez novih odgovora.
CREATE OR REPLACE FUNCTION public.review_entscheiden(p_review bigint, p_action text, p_canonical text, p_reason text, p_via text, p_actor uuid, p_kod text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_old public.answer_reviews;
  v_new public.answer_reviews;
  v_status public.review_status;
  v_event bigint;
  v_jobs integer := 0;
begin
  if p_action not in ('heute', 'dauerhaft', 'alias', 'falsch', 'pending') then
    raise exception 'unbekannte Aktion %', p_action;
  end if;
  v_status := p_action::public.review_status;

  select * into v_old from public.answer_reviews where id = p_review for update;
  if not found then raise exception 'Eintrag % nicht gefunden', p_review; end if;
  -- 14. 12. 2026 (Kresimir): novi trajni odgovor samo u nacionalnim pitanjima; u zajedničkim (kontinent) i IR pitanjima velike jezične skupine
  -- nadjačale bi male. Admin dobiva grešku (izabrati „samo danas“ ili alias), KI-ov „neu“ postaje „heute“.
  if v_status = 'dauerhaft' and exists (select 1 from public.katalog_fragen f where f.kat_id = v_old.question_id and f.razina is not null and f.razina not like 'nac:%') then
    if p_via = 'admin' then
      raise exception 'admin:samo_nacionalno' using errcode = 'P0001';
    end if;
    v_status := 'heute';
  end if;
  if v_status = 'alias' and coalesce(btrim(p_canonical), '') = '' then
    raise exception 'Alias braucht die bestehende Antwort';
  end if;

  update public.answer_reviews set
    status = v_status,
    canonical = case
      when v_status = 'alias' then btrim(p_canonical)
      when v_status in ('heute', 'dauerhaft') then coalesce(nullif(btrim(p_canonical), ''), v_old.sample)
      else null end,
    antwort_kod = case when v_status = 'alias' then nullif(btrim(p_kod), '') else v_old.antwort_kod end, -- 65-04b2: šifra ciljnog odgovora (okidač provjerava)
    reason = p_reason,
    auto = false,
    decided_by = case when v_status = 'pending' then null else p_actor end,
    decided_at = case when v_status = 'pending' then null else now() end,
    decided_via = case when v_status = 'pending' then null else p_via end
  where id = p_review
  returning * into v_new;

  if v_status in ('dauerhaft', 'alias', 'falsch') then
    insert into public.answer_rules as ru (question_id, sprache, normalized, kind, display, canonical, antwort_kod, review_id)
    values (v_new.question_id, v_new.sprache, v_new.normalized, v_status, v_old.sample, v_new.canonical,
            case when v_status = 'alias' then v_new.antwort_kod end, v_new.id)  -- 65-04b2: alias nosi šifru pregleda
    on conflict (question_id, sprache, normalized) do update set
      kind = excluded.kind,
      display = excluded.display,
      canonical = excluded.canonical,
      antwort_kod = excluded.antwort_kod,
      review_id = excluded.review_id,
      yaml_done_at = null,
      updated_at = now();
  else
    delete from public.answer_rules where review_id = v_new.id;
  end if;

  insert into public.moderation_events (review_id, actor, action, before, after, reason, via)
  values (p_review, p_actor, p_action, to_jsonb(v_old), to_jsonb(v_new), p_reason, p_via)
  returning id into v_event;

  if v_old.status is distinct from v_new.status or v_old.canonical is distinct from v_new.canonical
     or v_old.antwort_kod is distinct from v_new.antwort_kod then
    v_jobs := public.recalc_enqueue(p_review, 'review:' || p_review || ':' || v_event);
  end if;

  return jsonb_build_object('review', to_jsonb(v_new), 'preracun', v_jobs);
end;
$function$;
