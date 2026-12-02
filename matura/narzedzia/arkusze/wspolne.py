"""Wspólne narzędzia skryptów arkuszy: budowanie zadań w formacie Q Matury i zapis pliku data/arkusze/<ID>.json."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

WYB = 'Dokończ zdanie. Wybierz właściwą odpowiedź spośród podanych.'
PF = 'Oceń prawdziwość poniższych stwierdzeń. Wybierz P, jeśli stwierdzenie jest prawdziwe, albo F – jeśli jest fałszywe.'
UZ = 'Uzupełnij zdania. Wpisz odpowiednie liczby w wykropkowanych miejscach, aby zdania były prawdziwe.'
UZP = 'Uzupełnij zdania. Wpisz odpowiednie przedziały w wykropkowanych miejscach, aby zdania były prawdziwe.'
SCH_LUKI = {2: [{'pkt': 2, 'kryterium': 'Poprawne uzupełnienie dwóch zdań.'}, {'pkt': 1, 'kryterium': 'Poprawne uzupełnienie jednego zdania.'}],
            3: [{'pkt': 3, 'kryterium': 'Poprawne uzupełnienie trzech zdań.'}, {'pkt': 2, 'kryterium': 'Poprawne uzupełnienie dwóch zdań.'},
                {'pkt': 1, 'kryterium': 'Poprawne uzupełnienie jednego zdania.'}]}


def luka(et, odp, *akc): return {'etykieta': et, 'odpowiedz': odp, 'akceptowane': list(akc) or [odp]}


class Arkusz:
    def __init__(self, ark, nazwa, zrodlo, poziom='PP', pkt=50, kolejnosc=99):
        self.meta = {'id': ark, 'nazwa': nazwa, 'poziom': poziom, 'pkt': pkt, 'kolejnosc': kolejnosc}
        self.zr, self.T = zrodlo, []

    def task(self, nr, typ, pkt, og, sz, tresc, **kw):
        a = self.meta['id']
        t = {'id': f'{a}-{nr}', 'zrodlo': self.zr + nr, 'poziom': self.meta['poziom'], 'wym_ogolne': og.split(), 'wym_szczegolowe': sz.split(),
             'latwosc_cke': None, 'arkusz': a, 'nr': nr, 'typ': typ, 'pkt': pkt, 'tresc': tresc}
        if typ in ('uzupelnij', 'krotka') and 'schemat' not in kw and pkt in SCH_LUKI: kw['schemat'] = SCH_LUKI[pkt]
        t.update(kw); self.T.append(t); return t

    def zapisz(self):
        out = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'arkusze', self.meta['id'] + '.json')
        json.dump({'arkusz': self.meta, 'tasks': self.T}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(self.meta['id'], len(self.T), 'pozycji,', sum(t['pkt'] for t in self.T if not t.get('blizniak_od')), 'pkt')
