-- 16. 12. 2026: dopuna odgovora IR-V4 gotova (wie-weit-ir-dopuna-uputa.md): 16.885 odgovora pl/cs/sk/hu/uk, linearna poznatost, isti pv, razlikovne riječi.
update public.ir_regije set dopuna_gotova = now() where sifra = 'IR-V4' and dopuna_gotova is null;
