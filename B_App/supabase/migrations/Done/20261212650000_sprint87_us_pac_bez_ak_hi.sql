-- Sprint 87 (Kresimir 12. 12. 2026): Aljaska i Havaji izostavljeni iz IR-US-PAC (karta bi bila uglavnom ocean). Obrisi US-AK / US-HI ostaju u obrisi_zemalja.
update public.ir_regije set dijelovi = array_remove(array_remove(dijelovi, 'US-AK'), 'US-HI'), stanovnika = 52 where sifra = 'IR-US-PAC';
