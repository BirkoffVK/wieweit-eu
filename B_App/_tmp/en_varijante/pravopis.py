# Pravopis en-GB → en-US / en-CA (skripta, bez modela). en-AU = britanski pravopis → bez izmjena.
# Rječnik je složen iz svih riječi en-GB Vožnje i duela (10. 12. 2026, Claude) – samo riječi koje se stvarno pojavljuju.
# Mijenja se: riječ malim slovima uvijek; riječ s velikim početnim slovom samo na početku teksta / rečenice
# (vlastita imena usred teksta ostaju: Sydney Harbour, Globe Theatre, Labour Party, Earl Grey).
import re

OUR = '''flavour flavours flavoured flavouring colour colours coloured colouring harbour harbours armour armoured labour vapour
humour honour honours neighbour neighbours neighbouring parlour odour behaviour endeavour favour favours favoured favourite
favourites rumour tricolour watercolour multicoloured discoloured'''.split()
IZE = '''organisation organisations organise organised organises organising reorganised civilisation civilisations acclimatisation
colonisation colonise colonised sterilisation sterilises nationalisation nationalised specialise specialises caramelised moisturises
moisturising factorising popularised popularise fossilised fossilise industrialised industrialise synchronised motorised pasteurised
neutralises penalised galvanise galvanised galvanising pedestrianised atomises stabilised pulverise oxidises symbolises
revolutionised hypnotise prioritise apologises decentralised personalised criticised criticise computerised recognise recognised
texturising volumising pressurised'''.split()
TRE = '''centre centres theatre theatres amphitheatre amphitheatres metre metres kilometre kilometres centimetre centimetres millimetre
millimetres nanometre nanometres micrometre micrometres litre litres millilitre millilitres mitre spectre dioptre dioptres'''.split()
LL = '''travelling travelled traveller travellers cancelled cancelling jeweller jewellers jewelled signaller pedalling pedalled levelling
levelled modelling modelled labelled counselling rivalled bevelled panelling spiralling fuelled dialler swivelling yodelling
marshalling'''.split()
AE = {'paediatric': 'pediatric', 'paediatrician': 'pediatrician', 'anaesthetic': 'anesthetic', 'anaesthetist': 'anesthetist',
      'anaesthesia': 'anesthesia', 'diarrhoea': 'diarrhea', 'diarrhoeal': 'diarrheal', 'gynaecologist': 'gynecologist',
      'encyclopaedia': 'encyclopedia', 'palaeolithic': 'paleolithic', 'orthopaedic': 'orthopedic', 'orthopaedist': 'orthopedist',
      'haematite': 'hematite', 'caesium': 'cesium', 'synaesthesia': 'synesthesia'}
OSTALO_US = {'analysing': 'analyzing', 'practise': 'practice', 'practised': 'practiced', 'programme': 'program', 'programmes': 'programs',
             'gramme': 'gram', 'catalogue': 'catalog', 'catalogues': 'catalogs', 'analogue': 'analog', 'jewellery': 'jewelry',
             'licence': 'license', 'defence': 'defense', 'offence': 'offense', 'grey': 'gray', 'greys': 'grays', 'greyish': 'grayish',
             'tyre': 'tire', 'tyres': 'tires', 'aluminium': 'aluminum', 'sulphur': 'sulfur', 'sulphuric': 'sulfuric', 'mould': 'mold',
             'moulds': 'molds', 'mouldy': 'moldy', 'plough': 'plow', 'ploughs': 'plows', 'cheque': 'check', 'cheques': 'checks',
             'kerb': 'curb', 'kerbs': 'curbs', 'pyjamas': 'pajamas', 'moustache': 'mustache', 'moustaches': 'mustaches',
             'draught': 'draft', 'skilful': 'skillful', 'ageing': 'aging', 'yoghurt': 'yogurt', 'cosy': 'cozy', 'speciality': 'specialty',
             'aeroplane': 'airplane', 'aeroplanes': 'airplanes'}
# Kanada: britanski -our, -re, -ll, licence, grey, cheque ostaju; -ize, tire, aluminum, program, pajamas, medicinski -e- kao US
OSTALO_CA = {k: OSTALO_US[k] for k in ('analysing', 'programme', 'programmes', 'tyre', 'tyres', 'aluminium', 'pyjamas', 'kerb', 'kerbs',
                                       'yoghurt', 'aeroplane', 'aeroplanes')}


def _rjecnik(var):
    m = {}
    m.update({w: re.sub(r'is(e|ed|es|ing|ation|ations)$', r'iz\1', w) for w in IZE})
    m.update(AE)
    if var == 'en-US':
        m.update({w: w.replace('our', 'or') for w in OUR})
        m.update({w: re.sub(r're(s?)$', r'er\1', w) for w in TRE})
        m.update({w: w.replace('ll', 'l', 1) for w in LL})
        m.update(OSTALO_US)
    elif var == 'en-CA':
        m.update(OSTALO_CA)
    else:
        return {}
    return m


RJ = {v: _rjecnik(v) for v in ('en-US', 'en-CA', 'en-AU')}
# vlastita imena koja se ne mijenjaju ni na početku teksta; „Tyre“ s velikim slovom = grad u Libanonu (gume: tyre/tyres malim slovom)
ZASTITA = ['Centre Court', 'Analogue Pocket', 'Organisation of Islamic Cooperation', 'Organisation for Economic Co-operation']
NIKAD_VELIKO = {'tyre'}
_RIJEC = re.compile(r"[A-Za-z]+")


def uskladi(tekst, var):
    """Vrati tekst u pravopisu varijante (en-AU: nepromijenjen)."""
    rj = RJ.get(var)
    if not rj or not isinstance(tekst, str) or not tekst:
        return tekst
    zast = {}
    for i, z in enumerate(ZASTITA):
        if z in tekst:
            zast[f'\x00{i}\x00'] = z
            tekst = tekst.replace(z, f'\x00{i}\x00')

    def zamj(m):
        w = m.group(0)
        lw = w.lower()
        if lw not in rj:
            return w
        if w == lw:
            return rj[lw]
        if w[0].isupper() and w[1:] == lw[1:] and lw not in NIKAD_VELIKO:
            prije = tekst[:m.start()].rstrip()
            if prije == '' or prije[-1] in '.!?:(' or prije[-1] in '"„“':
                return rj[lw][0].upper() + rj[lw][1:]
        return w
    tekst = _RIJEC.sub(zamj, tekst)
    for k, z in zast.items():
        tekst = tekst.replace(k, z)
    return tekst


if __name__ == '__main__':
    for v in ('en-US', 'en-CA', 'en-AU'):
        print(v, len(RJ[v]), uskladi('Colour of the harbour: the Globe Theatre centre, organised travelling in grey tyres.', v))
