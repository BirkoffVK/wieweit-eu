-- 14. 12. 2026: az-AZ, hy-AM, ka-GE, ru-RU prevedeni (sučelje 1.654 ključa, Erfolgi) → vidljivi u izborniku jezika
update public.ui_sprachen set im_menue = true, geaendert = now() where code in ('az-AZ', 'hy-AM', 'ka-GE', 'ru-RU');
