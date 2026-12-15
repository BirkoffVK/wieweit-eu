# Claudeove ručne ispravke vala 3c (et/lv/lt/ga/mt) → rucno.json ("šifra|jezik" → [naziv, aliasi…])
import json
R = {}
def s(k, **kw):
    for j, v in kw.items(): R[f'{k}|{j}'] = v if isinstance(v, list) else [v]
s('15.02.04_039', ga=['pár', 'pár craicinn'])
s('16.02.03_061', ga=['Duitse', 'For You', 'FYP'])
s('11.04.02_147', mt=['Żejt tas-siġra tat-te', 'Tea tree oil'])
s('21.01.02_108', et=['California punane nulg', 'punane nulg'])
s('09.03.08_170', et=['Bomboloni', 'Bombolone'], lv=['Bomboloni'])
s('21.02.01_021', et=['kipslill', 'kipsofiila'])
s('10.05.09_064', et=['Telefonialus'])
s('23.02.01_076', ga=['Swinging Sixties', 'Seascaidí Swinging'], mt=['Swinging Sixties', 'Sittinijiet Oxxillanti'])
s('03.02.07_112', mt=["Siegħa ta' ħafna nies", 'Rush hour'])
s('03.02.08_138', lv=['Dženova', 'Genuja'])
s('02.04.01_172', lv=['Džanutri', 'Giannutri'], lt=['Džanutris', 'Giannutri'])
s('03.02.08_241', lv=['Ģēra', 'Győr'])
s('04.05.04_230', lv=['Hortobāģi nacionālais parks', 'Hortobāģi'])
s('08.06.02_021', lv=['musli', 'müsli'], lt=['musli', 'miuslis'])
s('08.06.06_187', et=['seeneketšup', 'seenekaste'])
s('08.06.06_188', et=['pähkliketšup'])
json.dump(R, open('rucno.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(R))
