#!/usr/bin/env python3
"""Arkusz PP czerwiec 2026 (termin dodatkowy, formuła 2023) → matura/data/arkusze/PP-2026-06.json.
Treść i klucz: CKE (arkusz i zasady oceniania z projektu „Quiz”, folder Matura/Podstawa). Diagnozy błędów,
podpowiedzi i rozwiązania: Q Matura. Uruchomienie: python3 matura/narzedzia/arkusze/PP_2026_06.py"""
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from rysunki import Svg, Graph, bar_chart, inter, SHADE

ARK = 'PP-2026-06'
ZR = 'CKE, egzamin maturalny z matematyki, poziom podstawowy, czerwiec 2026 (termin dodatkowy), zad. '
WYB = 'Dokończ zdanie. Wybierz właściwą odpowiedź spośród podanych.'
PF = 'Oceń prawdziwość poniższych stwierdzeń. Wybierz P, jeśli stwierdzenie jest prawdziwe, albo F – jeśli jest fałszywe.'
UZ = 'Uzupełnij zdania. Wpisz odpowiednie liczby w wykropkowanych miejscach, aby zdania były prawdziwe.'
T = []


def task(nr, typ, pkt, og, sz, tresc, **kw):
    t = {'id': f'{ARK}-{nr}', 'zrodlo': ZR + nr, 'poziom': 'PP', 'wym_ogolne': og.split(), 'wym_szczegolowe': sz.split(),
         'latwosc_cke': None, 'arkusz': ARK, 'nr': nr, 'typ': typ, 'pkt': pkt, 'tresc': tresc}
    t.update(kw); T.append(t)


def luka(et, odp, *akc): return {'etykieta': et, 'odpowiedz': odp, 'akceptowane': list(akc) or [odp]}


# ---------- rysunki ----------
def fig12():
    g = Graph(-6, 6, -6, 6, u=22)
    g.seg((-5, -2), (-2, 2)); g.seg((-2, 0), (2, 3)); g.seg((2, 3), (4, -3))
    g.pt((-5, -2)); g.pt((-2, 2), True); g.pt((-2, 0)); g.pt((4, -3), True)
    g.text((g.P(2.2, 4.6)[0], g.P(2.2, 4.6)[1]), 'y = f(x)')
    return g.svg()


def fig18():
    s = Svg(300, 290); c, r = (150, 140), 110
    P = lambda deg: (c[0] + r * math.cos(math.radians(deg)), c[1] - r * math.sin(math.radians(deg)))
    B, D, A, C = P(100), P(280), P(316), P(214)
    s.circle(c, r); s.angle(C, B, A, r=22)
    s.poly([B, C, A]); s.line(B, D); s.dot(c, r=2.4)
    s.angle(B, A, D, r=40, fill='none', label='18°', lr=58)
    s.text((B[0] - 2, B[1] - 8), 'B'); s.text((D[0] + 2, D[1] + 18), 'D'); s.text((A[0] + 14, A[1] + 6), 'A'); s.text((C[0] - 12, C[1] + 16), 'C')
    s.text((c[0] - 12, c[1] + 4), 'S')
    return s.svg()


def fig19():
    s = Svg(340, 250); A = (24, 210); u = 26
    B, D = (A[0] + 6 * u, A[1]), (A[0] + 8 * u, A[1])
    up = (math.cos(math.radians(27)), -math.sin(math.radians(27))); dk = (0.17, -1)
    C = inter(A, up, B, dk); E = inter(A, up, D, dk)
    s.line(A, (A[0] + 330, A[1])); s.line(A, (A[0] + 300 * up[0], A[1] + 300 * up[1]))
    for P0 in (B, D): s.line((P0[0] - 0.17 * 22, P0[1] + 22), (P0[0] + 0.17 * 190, P0[1] - 190))
    s.text((A[0] - 12, A[1] + 4), 'A'); s.text((B[0] - 9, B[1] - 8), 'B'); s.text((D[0] - 9, D[1] - 8), 'D')
    s.text((C[0] - 12, C[1] - 6), 'C'); s.text((E[0] - 12, E[1] - 8), 'E')
    s.text(((A[0] + B[0]) / 2, A[1] + 18), '6', italic=False); s.text(((B[0] + D[0]) / 2, A[1] + 18), '2', italic=False)
    s.text(((B[0] + C[0]) / 2 + 12, (B[1] + C[1]) / 2 + 4), '4', italic=False)
    s.text((B[0] + 0.17 * 190 - 12, B[1] - 178), 'k'); s.text((D[0] + 0.17 * 190 + 4, D[1] - 178), 'l')
    return s.svg()


def fig20():
    s = Svg(300, 240); a, h = 80, 170; D = (110, 210); A = (D[0] - a, D[1]); C = (D[0], D[1] - h)
    db = math.hypot(a, h) / 2; B = (D[0] + db, D[1]); E = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    s.angle(A, B, C, r=22); s.angle(B, A, E, r=26)
    s.poly([A, B, C]); s.line(C, D, dash=True, w=1.1); s.line(B, E, dash=True, w=1.1); s.line(D, E, w=2.4)
    s.dot(D, r=2.2); s.dot(E, r=2.2)
    s.text((A[0] - 4, A[1] + 18), 'A'); s.text((B[0] + 4, B[1] + 18), 'B'); s.text((C[0], C[1] - 8), 'C')
    s.text((D[0], D[1] + 18), 'D'); s.text((E[0] - 14, E[1]), 'E')
    return s.svg()


def fig27():
    s = Svg(300, 230); cx, rx, ry, top, bot = 150, 120, 22, 40, 170
    A, B, D = (cx - rx + 26, bot + 16), (cx + rx - 32, bot - 14), (cx - rx + 26, top + 14)
    s.add(f'<polygon points="{D[0]},{D[1]} {A[0]},{A[1]} {B[0]},{B[1]}" fill="{SHADE}" stroke="#222" stroke-width="1.2"/>')
    s.ellipse((cx, top), rx, ry); s.ellipse((cx, bot), rx, ry, dash_back=True)
    s.line((cx - rx, top), (cx - rx, bot)); s.line((cx + rx, top), (cx + rx, bot))
    s.angle(B, D, A, r=34, fill='none', label='30°', lr=50)
    s.text((D[0] - 4, D[1] - 10), 'D'); s.text((A[0] - 4, A[1] + 18), 'A'); s.text((B[0] + 14, B[1] + 2), 'B')
    s.text(((D[0] + B[0]) / 2 + 14, (D[1] + B[1]) / 2 - 6), '4√3', italic=False)
    return s.svg()


def fig32():
    s = Svg(290, 280); k = 55; o = (40, 250)
    P = lambda x, y: (o[0] + x * k, o[1] - y * k)
    A, B, C, D = P(0, 0), P(4, 0), P(4, 4), P(0, 4); x = 1.5
    E, F = P(4 - 2 * x, 0), P(4, 4 - x)
    s.poly([D, E, F], fill=SHADE); s.poly([A, B, C, D], w=1.6)
    s.text((A[0] - 4, A[1] + 18), 'A'); s.text((B[0] + 4, B[1] + 18), 'B'); s.text((C[0] + 6, C[1] - 6), 'C'); s.text((D[0] - 6, D[1] - 6), 'D')
    s.text((E[0], E[1] + 18), 'E'); s.text((F[0] + 12, F[1] + 4), 'F')
    s.text((A[0] - 14, (A[1] + D[1]) / 2 + 4), '4', italic=False); s.text((C[0] + 12, (C[1] + F[1]) / 2 + 4), 'x')
    s.text(((E[0] + B[0]) / 2, B[1] + 18), '2x')
    return s.svg()


# ---------- zadania ----------
task('1', 'wybor', 1, 'I', 'I.3', WYB + '\n\nLiczba $\\dfrac{\\sqrt[3]{-64}+\\sqrt[3]{27}}{\\sqrt[5]{-32}}$ jest równa',
     opcje={'A': '$(-2)$', 'B': '$\\left(-\\tfrac12\\right)$', 'C': '$\\tfrac12$', 'D': '$2$'}, poprawna='C',
     bledy={'A': 'Odwrócony ułamek i błąd znaku: $\\tfrac{-2}{-1}$ to $2$, a nie $-2$.',
            'B': 'Błąd znaku: $\\sqrt[5]{-32}=-2$ (pierwiastek nieparzystego stopnia z liczby ujemnej jest ujemny), a nie $2$.',
            'D': 'Odwrócony ułamek: licznik to $-4+3=-1$, mianownik $-2$, więc wynik to $\\tfrac{-1}{-2}$.'},
     hint=['Pierwiastek stopnia nieparzystego z liczby ujemnej istnieje i jest ujemny.', '$\\sqrt[3]{-64}=-4$, $\\sqrt[3]{27}=3$, $\\sqrt[5]{-32}=-2$.'],
     rozwiazanie='Licznik: $-4+3=-1$, mianownik: $-2$, więc liczba jest równa $\\tfrac{-1}{-2}=\\tfrac12$.')

task('2', 'wybor', 1, 'III', 'I.4', WYB + '\n\nLiczba $\\dfrac{9^4}{3^{-20}}$ jest równa',
     opcje={'A': '$9^{-24}$', 'B': '$9^{-6}$', 'C': '$9^{14}$', 'D': '$9^{56}$'}, poprawna='C',
     bledy={'A': 'Wykładniki odjęte w odwrotnej kolejności i bez sprowadzenia do wspólnej podstawy.',
            'B': 'Przy dzieleniu potęg wykładniki się odejmuje: $9^{4}:9^{-10}=9^{4-(-10)}$, a nie $9^{4+(-10)}$.',
            'D': 'Zmiana podstawy w złą stronę: $3^{28}=(3^2)^{14}=9^{14}$, a nie $9^{56}$.'},
     hint=['Zapisz obie potęgi przy tej samej podstawie, np. $3$: $9^4=3^8$.', '$\\dfrac{3^8}{3^{-20}}=3^{8+20}=3^{28}$; teraz zapisz to jako potęgę liczby $9$.'],
     rozwiazanie='$\\dfrac{9^4}{3^{-20}}=\\dfrac{3^8}{3^{-20}}=3^{28}=(3^2)^{14}=9^{14}$.')

task('3', 'wybor', 1, 'III', 'I.1 I.9', WYB + '\n\nLiczba $\\log_5\\sqrt[3]{25}$ jest równa',
     opcje={'A': '$\\tfrac16$', 'B': '$\\tfrac23$', 'C': '$\\tfrac32$', 'D': '$6$'}, poprawna='B',
     bledy={'A': 'Pomylone $\\log_5 25=2$ z $\\tfrac12$.', 'C': 'Odwrócony wykładnik: $\\sqrt[3]{25}=25^{1/3}=5^{2/3}$, a nie $5^{3/2}$.',
            'D': 'Pomnożone $2\\cdot 3$ zamiast podzielenia przez stopień pierwiastka.'},
     hint=['Zapisz $\\sqrt[3]{25}$ jako potęgę liczby $5$.', '$\\sqrt[3]{25}=5^{2/3}$, a $\\log_5 5^{a}=a$.'],
     rozwiazanie='$\\sqrt[3]{25}=\\left(5^2\\right)^{1/3}=5^{2/3}$, więc $\\log_5\\sqrt[3]{25}=\\tfrac23$.')

task('4', 'wybor', 1, 'III', 'II.3 II.1', WYB + '\n\nDla każdej liczby rzeczywistej $x$ wartość wyrażenia $x^3-2x^2+x$ jest równa wartości wyrażenia',
     opcje={'A': '$x(x-1)^2$', 'B': '$x(x-1)(x+1)$', 'C': '$(x-1)(x^2+1)$', 'D': '$(x+1)(x-1)^2$'}, poprawna='A',
     bledy={'B': 'Pomylone $x^2-2x+1=(x-1)^2$ z $x^2-1=(x-1)(x+1)$.', 'C': 'Po wymnożeniu $(x-1)(x^2+1)=x^3-x^2+x-1$, a to nie jest dane wyrażenie.',
            'D': 'Wyrażenie nie ma wyrazu wolnego, więc musi mieć czynnik $x$; $(x+1)(x-1)^2$ daje wyraz wolny $1$.'},
     hint=['Wyłącz wspólny czynnik przed nawias.', '$x^3-2x^2+x=x(x^2-2x+1)$ – rozpoznaj wzór skróconego mnożenia.'],
     rozwiazanie='$x^3-2x^2+x=x(x^2-2x+1)=x(x-1)^2$.')

task('5', 'otwarte', 2, 'IV', 'I.2', '**Wykaż, że dla każdej liczby całkowitej $n\\ge 0$ liczba $7^n+7^{n+1}+7^{n+2}$ jest podzielna przez $19$.**',
     schemat=[{'pkt': 2, 'kryterium': 'Poprawne przekształcenia i pełne rozumowanie, np. zapis $57\\cdot7^n=19\\cdot3\\cdot7^n$ z wnioskiem.'},
              {'pkt': 1, 'kryterium': 'Przekształcenie do postaci $7^n(1+7+7^2)$ lub $7^n+7^n\\cdot7+7^n\\cdot7^2$.'}],
     hint=['Każdy składnik zawiera czynnik $7^n$.', 'Wyłącz $7^n$ przed nawias i oblicz $1+7+49$.'],
     rozwiazanie='$7^n+7^{n+1}+7^{n+2}=7^n(1+7+49)=57\\cdot7^n=19\\cdot3\\cdot7^n$. Ponieważ $3\\cdot7^n$ jest liczbą całkowitą, liczba jest podzielna przez $19$.')

task('6', 'wybor', 1, 'I', 'II.2', 'Dane są wielomiany $W$, $V$ oraz $H$ określone wzorami:\n\n$W(x)=x^4$\n\n$V(x)=x^3+1$\n\n$H(x)=x-2$\n\n' + WYB + '\n\nWielomian $W(x)-V(x)\\cdot H(x)$ jest określony wzorem',
     opcje={'A': '$2x^3-x+2$', 'B': '$2x^3+x-2$', 'C': '$x^4-x^3+x-2$', 'D': '$x^4-x^3-x+2$'}, poprawna='A',
     bledy={'B': 'Minus przed iloczynem zmienia znaki wszystkich jego wyrazów: $-(x^4-2x^3+x-2)=-x^4+2x^3-x+2$.',
            'C': 'Iloczyn $(x^3+1)(x-2)$ zawiera $x^4$, które redukuje się z $W(x)=x^4$.',
            'D': 'Iloczyn $(x^3+1)(x-2)$ zawiera $x^4$, które redukuje się z $W(x)=x^4$.'},
     hint=['Najpierw wymnóż $(x^3+1)(x-2)$, potem odejmij wynik w nawiasie.', '$(x^3+1)(x-2)=x^4-2x^3+x-2$.'],
     rozwiazanie='$x^4-(x^4-2x^3+x-2)=2x^3-x+2$.')

task('7', 'wybor', 1, 'III', 'III.4', WYB + '\n\nZbiorem wszystkich rozwiązań nierówności\n$$-2(x+3)(x-2)>0$$\njest przedział',
     opcje={'A': '$[-3,2]$', 'B': '$(-3,2)$', 'C': '$[-2,3]$', 'D': '$(-2,3)$'}, poprawna='B',
     bledy={'A': 'Nierówność jest ostra, więc końce $-3$ i $2$ nie należą do zbioru rozwiązań.',
            'C': 'Pomylone znaki miejsc zerowych ($x+3=0$ daje $x=-3$) i domknięte końce przy nierówności ostrej.',
            'D': 'Pomylone znaki miejsc zerowych: $x+3=0$ daje $x=-3$, a $x-2=0$ daje $x=2$.'},
     hint=['Miejsca zerowe odczytasz od razu z postaci iloczynowej.', 'Współczynnik przy $x^2$ jest ujemny ($-2$), więc parabola ma ramiona w dół – wartości dodatnie są między miejscami zerowymi.'],
     rozwiazanie='Miejsca zerowe: $-3$ i $2$. Parabola ma ramiona skierowane w dół, więc wartości dodatnie są dla $x\\in(-3,2)$.')

task('8', 'otwarte', 3, 'III', 'III.1 III.4 I.6', 'Dane jest równanie\n$$\\frac{3x+4}{x-1}=\\frac{x+3}{3x},$$\ngdzie $x\\ne 0$ i $x\\ne 1$.\n\n**Wyznacz wszystkie rozwiązania tego równania należące do przedziału $\\left(-\\infty,-\\frac23\\right)$. Zapisz obliczenia.**',
     schemat=[{'pkt': 3, 'kryterium': 'Rozwiązanie równania ($x=-\\tfrac34$ lub $x=-\\tfrac12$) i wybór rozwiązania z przedziału: $x=-\\tfrac34$.'},
              {'pkt': 2, 'kryterium': 'Doprowadzenie do równania kwadratowego $8x^2+10x+3=0$ i obliczenie jego pierwiastków (bez wyboru albo z błędnym wyborem).'},
              {'pkt': 1, 'kryterium': 'Przekształcenie do równania bez ułamków, np. $3x(3x+4)=(x+3)(x-1)$.'}],
     hint=['Pomnóż „na krzyż”: $3x(3x+4)=(x+3)(x-1)$.', 'Dostaniesz $8x^2+10x+3=0$; po obliczeniu pierwiastków sprawdź, który jest mniejszy od $-\\tfrac23$.'],
     rozwiazanie='$9x^2+12x=x^2+2x-3$, czyli $8x^2+10x+3=0$, $\\Delta=4$, $x=\\dfrac{-10\\pm2}{16}$, więc $x=-\\tfrac12$ lub $x=-\\tfrac34$. Do przedziału $\\left(-\\infty,-\\tfrac23\\right)$ należy tylko $x=-\\tfrac34$ (bo $-\\tfrac34<-\\tfrac23<-\\tfrac12$).')

task('9', 'wybor', 1, 'III', 'IV.2', 'W parku miejskim rosną drzewa iglaste i drzewa liściaste. Wszystkich drzew łącznie jest $198$. Gdyby w tym parku rosło o $18$ drzew iglastych więcej niż teraz, to wtedy drzew liściastych byłoby tam $3$ razy więcej niż drzew iglastych.\n\nPrzyjmijmy oznaczenia: $x$ – liczba drzew iglastych, $y$ – liczba drzew liściastych.\n\n' + WYB + '\n\nUkładem równań, którego poprawne rozwiązanie prowadzi do obliczenia liczby $x$ drzew iglastych oraz liczby $y$ drzew liściastych, jest',
     opcje={'A': '$\\begin{cases}x+y=198\\\\ x+18=3y\\end{cases}$', 'B': '$\\begin{cases}x+y=198\\\\ 3x+18=y\\end{cases}$',
            'C': '$\\begin{cases}x+y=198\\\\ \\frac13x+18=y\\end{cases}$', 'D': '$\\begin{cases}x+y=198\\\\ 3(x+18)=y\\end{cases}$'}, poprawna='D',
     bledy={'A': 'Odwrócona zależność: to liściastych ($y$) ma być trzy razy więcej niż iglastych.',
            'B': 'Brak nawiasu: trzy razy więcej niż $x+18$, czyli $3(x+18)$, a nie $3x+18$.',
            'C': 'Odwrócona i źle zapisana zależność: $y$ ma być trzy razy większe od $x+18$.'},
     hint=['Po zmianie drzew iglastych byłoby $x+18$.', 'Liściastych (bez zmiany: $y$) byłoby trzy razy więcej niż $x+18$.'],
     rozwiazanie='Łącznie $x+y=198$; po dosadzeniu iglastych jest ich $x+18$, a liściastych $y=3(x+18)$.')

task('10', 'pf', 1, 'III', 'V.5', PF, wstep='Funkcja liniowa $f$ jest określona wzorem $f(x)=3x-4$.',
     stwierdzenia=['Funkcja $f$ jest rosnąca.', 'W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $f$ przecina oś $Oy$ w punkcie $(0,4)$.'],
     poprawna='PF', bledy_pf={'2': 'Wyraz wolny to $-4$, więc wykres przecina oś $Oy$ w punkcie $(0,-4)$.'},
     hint=['O monotoniczności funkcji liniowej decyduje znak współczynnika kierunkowego.', 'Punkt przecięcia z osią $Oy$ to $(0,f(0))$.'],
     rozwiazanie='$a=3>0$, więc $f$ jest rosnąca (P). $f(0)=-4$, więc wykres przecina oś $Oy$ w punkcie $(0,-4)$ (F).')

task('11', 'wybor', 1, 'III', 'V.2', 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=2x^2-kx+6$, gdzie $k$ jest pewną liczbą rzeczywistą. Liczba $2$ jest miejscem zerowym funkcji $f$.\n\n' + WYB + '\n\nLiczba $k$ jest równa',
     opcje={'A': '$(-11)$', 'B': '$(-7)$', 'C': '$7$', 'D': '$11$'}, poprawna='C',
     bledy={'A': 'Policzone $2x^2$ jako $(2x)^2$ i błąd znaku.', 'B': 'Błąd znaku: $8-2k+6=0$ daje $2k=14$, czyli $k=7$.',
            'D': 'Policzone $2\\cdot2^2$ jako $(2\\cdot2)^2=16$.'},
     hint=['Miejsce zerowe spełnia $f(2)=0$.', '$2\\cdot4-2k+6=0$.'],
     rozwiazanie='$f(2)=8-2k+6=14-2k=0$, więc $k=7$.')

W12 = 'Funkcja $f$ jest określona następująco:\n$$f(x)=\\begin{cases}\\frac43x+\\frac{14}{3} & \\text{dla } x\\in[-5,-2)\\\\ \\frac34x+\\frac32 & \\text{dla } x\\in[-2,2]\\\\ -3x+9 & \\text{dla } x\\in(2,4)\\end{cases}$$\nWykres funkcji $y=f(x)$ przedstawiono na rysunku.'
F12 = fig12()
task('12.1', 'uzupelnij', 2, 'II', 'V.4', UZ, wstep=W12, rysunek=F12,
     luki=[luka('1. Funkcja $f$ ma dokładnie … miejsca zerowe.', '3'), luka('2. Funkcja $f$ osiąga największą wartość dla argumentu', '2')],
     bledy_luk={'1': {'2': 'Pominięte $x=-2$: punkt $(-2,0)$ jest zamalowany, więc $f(-2)=0$.'}, '2': {'3': 'Pytanie dotyczy argumentu, a $3$ to największa wartość funkcji.'}},
     schemat=[{'pkt': 2, 'kryterium': 'Poprawne uzupełnienie dwóch zdań.'}, {'pkt': 1, 'kryterium': 'Poprawne uzupełnienie jednego zdania.'}],
     hint=['Miejsca zerowe to punkty wspólne wykresu z osią $Ox$ – zwróć uwagę na kółka puste i zamalowane.', 'Najwyższy punkt wykresu to $(2,3)$; pytamy o jego pierwszą współrzędną.'],
     rozwiazanie='Miejsca zerowe: $-\\tfrac72$, $-2$ (zamalowany punkt $(-2,0)$) i $3$, czyli trzy. Największa wartość $3$ jest osiągana dla argumentu $2$.')

task('12.2', 'uzupelnij', 2, 'II', 'V.3 V.4 I.6', 'Uzupełnij zdania. Wpisz odpowiednie przedziały w wykropkowanych miejscach, aby zdania były prawdziwe.', wstep=W12, rysunek=F12,
     luki=[luka('1. Dziedziną funkcji $f$ jest przedział', '[-5,4)', '[-5,4)', '<-5,4)'),
           luka('2. Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości nieujemne, jest przedział', '[-7/2,3]', '[-7/2,3]', '<-7/2,3>', '[-3,5;3]', '<-3,5;3>', '[-3,5,3]')],
     bledy_luk={'1': {'[-5,4]': 'W $x=4$ jest puste kółko – ten argument nie należy do dziedziny.'},
                '2': {'[-2,3]': 'Wartości nieujemne są też dla $x\\in\\left[-\\tfrac72,-2\\right)$: pierwszy odcinek przecina oś $Ox$ w $x=-\\tfrac72$.', '(-7/2,3)': 'Wartości nieujemne obejmują zero, więc miejsca zerowe należą do przedziału.'}},
     schemat=[{'pkt': 2, 'kryterium': 'Poprawne uzupełnienie dwóch zdań.'}, {'pkt': 1, 'kryterium': 'Poprawne uzupełnienie jednego zdania.'}],
     hint=['Dziedzina to rzut wykresu na oś $Ox$ – sprawdź, czy końce są zamalowane.', 'Miejsce zerowe pierwszego odcinka: $\\tfrac43x+\\tfrac{14}{3}=0$, czyli $x=-\\tfrac72$.'],
     rozwiazanie='Dziedzina: $[-5,4)$. Wartości nieujemne: od miejsca zerowego $-\\tfrac72$ do miejsca zerowego $3$, czyli $\\left[-\\tfrac72,3\\right]$ (wartość w $x=-2$ wynosi $0$, więc nie ma przerwy).')

W13 = 'W kartezjańskim układzie współrzędnych $(x,y)$ wykresem funkcji kwadratowej $f$ jest parabola o wierzchołku w punkcie $W=(-3,7)$.'
task('13.1', 'wybor', 1, 'III', 'V.11', 'Liczba $t$ spełnia warunki: $f(t)=f(-9)$ oraz $t\\ne-9$.\n\n' + WYB + '\n\nLiczba $t$ jest równa', wstep=W13,
     opcje={'A': '$3$', 'B': '$9$', 'C': '$15$', 'D': '$21$'}, poprawna='A',
     bledy={'B': 'Odbicie względem osi $Oy$ zamiast względem osi symetrii paraboli $x=-3$.', 'C': 'Odległość od osi symetrii to $6$, a nie $18$.', 'D': 'Pomylona oś symetrii.'},
     hint=['Parabola jest symetryczna względem prostej $x=-3$.', 'Liczby $t$ i $-9$ leżą w tej samej odległości od $-3$.'],
     rozwiazanie='$-9$ jest o $6$ na lewo od $-3$, więc $t$ jest o $6$ na prawo: $t=-3+6=3$.')

task('13.2', 'wybor', 1, 'III', 'V.12', 'Funkcja kwadratowa $g$ jest określona za pomocą funkcji $f$ wzorem $g(x)=f(x-5)$.\n\n' + WYB + '\n\nWierzchołek paraboli będącej wykresem funkcji $g$ ma współrzędne', wstep=W13,
     opcje={'A': '$(-8,7)$', 'B': '$(-3,2)$', 'C': '$(-3,12)$', 'D': '$(2,7)$'}, poprawna='D',
     bledy={'A': '$f(x-5)$ przesuwa wykres o $5$ w prawo, nie w lewo.', 'B': 'Przesunięcie dotyczy osi $Ox$, a nie $Oy$.', 'C': 'Przesunięcie dotyczy osi $Ox$, a nie $Oy$.'},
     hint=['$g(x)=f(x-5)$ to przesunięcie wykresu wzdłuż osi $Ox$.', 'Odejmowanie w argumencie przesuwa wykres w prawo.'],
     rozwiazanie='Wykres $g$ to wykres $f$ przesunięty o $5$ w prawo, więc $W_g=(-3+5,7)=(2,7)$.')

W14 = 'Ciąg $(a_n)$ jest określony następująco:\n$$\\begin{cases}a_1=2\\\\ a_{n+1}=a_n-6\\end{cases}\\quad\\text{dla każdej liczby naturalnej } n\\ge1.$$'
task('14.1', 'wybor', 1, 'III', 'VI.2', WYB + '\n\nPiąty wyraz ciągu $(a_n)$ jest równy', wstep=W14,
     opcje={'A': '$(-4)$', 'B': '$(-16)$', 'C': '$(-22)$', 'D': '$(-28)$'}, poprawna='C',
     bledy={'A': 'To drugi wyraz ciągu.', 'B': 'To czwarty wyraz ciągu.', 'D': 'To szósty wyraz: $a_5=a_1+4\\cdot(-6)$.'},
     hint=['Każdy kolejny wyraz jest o $6$ mniejszy od poprzedniego.', '$a_5=a_1+4r$, gdzie $r=-6$.'],
     rozwiazanie='$a_5=2+4\\cdot(-6)=-22$.')

task('14.2', 'pf', 1, 'III', 'VI.4 VI.3', PF, wstep=W14, stwierdzenia=['Ciąg $(a_n)$ jest arytmetyczny.', 'Ciąg $(a_n)$ jest malejący.'], poprawna='PP',
     bledy_pf={'1': 'Różnica $a_{n+1}-a_n=-6$ jest stała, więc ciąg jest arytmetyczny.', '2': 'Każdy wyraz jest o $6$ mniejszy od poprzedniego, więc ciąg maleje.'},
     hint=['Oblicz $a_{n+1}-a_n$.', 'Stała różnica oznacza ciąg arytmetyczny; jej znak mówi o monotoniczności.'],
     rozwiazanie='$a_{n+1}-a_n=-6$ dla każdego $n$: ciąg jest arytmetyczny (P) o różnicy ujemnej, więc malejący (P).')

task('15', 'otwarte', 2, 'IV', 'VI.5', 'Czterowyrazowy ciąg $(7,\\ a_2,\\ a_3,\\ a_4)$ jest arytmetyczny. Suma wszystkich wyrazów tego ciągu jest równa $54$.\n\n**Oblicz drugi wyraz tego ciągu. Zapisz obliczenia.**',
     schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik $a_2=\\tfrac{34}{3}$.'},
              {'pkt': 1, 'kryterium': 'Równanie z jedną niewiadomą, np. $7+(7+r)+(7+2r)+(7+3r)=54$ albo $\\tfrac{7+a_4}{2}\\cdot4=54$.'}],
     hint=['Zapisz wyrazy przez $a_1=7$ i różnicę $r$.', '$4\\cdot7+6r=54$.'],
     rozwiazanie='$7+(7+r)+(7+2r)+(7+3r)=28+6r=54$, więc $r=\\tfrac{13}{3}$ i $a_2=7+\\tfrac{13}{3}=\\tfrac{34}{3}$.')

task('16', 'wybor', 1, 'IV', 'VI.6', 'Pięciowyrazowy ciąg $(a_1,\\ a_2,\\ 2,\\ a_4,\\ a_5)$ jest geometryczny.\n\n' + WYB + '\n\nIloczyn $a_1\\cdot a_2\\cdot 2\\cdot a_4\\cdot a_5$ jest równy',
     opcje={'A': '$2$', 'B': '$16$', 'C': '$32$', 'D': '$64$'}, poprawna='C',
     bledy={'A': 'Iloczyn wyrazów symetrycznych $a_1a_5=a_2a_4=a_3^2=4$, a nie $1$.', 'B': 'Pominięty środkowy wyraz $2$: $4\\cdot4\\cdot2=32$.', 'D': 'Policzone $a_1a_5=a_2a_4=8$; tymczasem $a_3^2=4$.'},
     hint=['W ciągu geometrycznym $a_1\\cdot a_5=a_2\\cdot a_4=a_3^2$.', '$a_3=2$, więc $a_1a_5=a_2a_4=4$.'],
     rozwiazanie='$a_1a_5=a_2a_4=a_3^2=4$, więc iloczyn wynosi $4\\cdot4\\cdot2=32=2^5$.')

task('17', 'wybor', 1, 'III', 'VIII.12', 'Dany jest trójkąt prostokątny o takim kącie $\\alpha$, że $\\sin\\alpha=\\frac14$. Przeciwprostokątna tego trójkąta ma długość $8$.\n\n' + WYB + '\n\nKrótsza przyprostokątna tego trójkąta ma długość',
     opcje={'A': '$1$', 'B': '$2$', 'C': '$4$', 'D': '$2\\sqrt{15}$'}, poprawna='B',
     bledy={'A': 'Przyprostokątna to $8\\cdot\\tfrac14=2$.', 'C': 'Użyte $\\tfrac12$ zamiast $\\tfrac14$.', 'D': 'To dłuższa przyprostokątna: $\\sqrt{64-4}=2\\sqrt{15}\\approx7{,}7$.'},
     hint=['$\\sin\\alpha=\\dfrac{\\text{przyprostokątna naprzeciw }\\alpha}{\\text{przeciwprostokątna}}$.', 'Przyprostokątna naprzeciw $\\alpha$ ma długość $8\\cdot\\tfrac14$; porównaj ją z drugą.'],
     rozwiazanie='Przyprostokątna naprzeciw $\\alpha$: $8\\cdot\\tfrac14=2$; druga: $\\sqrt{64-4}=2\\sqrt{15}>2$. Krótsza ma długość $2$.')

task('18', 'wybor', 1, 'IV', 'VIII.5', 'Punkty $A$, $B$, $C$ oraz $D$ leżą na okręgu o środku w punkcie $S$. Odcinek $BD$ jest średnicą tego okręgu oraz $|\\sphericalangle ABD|=18^\\circ$. Punkt $D$ leży na krótszym łuku $CA$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta ostrego $BCA$ jest równa', rysunek=fig18(),
     opcje={'A': '$36^\\circ$', 'B': '$60^\\circ$', 'C': '$72^\\circ$', 'D': '$81^\\circ$'}, poprawna='C',
     bledy={'A': 'To kąt środkowy oparty na łuku $AD$ ($2\\cdot18^\\circ$), a nie szukany kąt.', 'B': 'Kąt nie wynika z danych; trzeba użyć kąta opartego na średnicy.', 'D': 'Kąt $BAD$ (oparty na średnicy) ma $90^\\circ$, więc $|\\sphericalangle ADB|=90^\\circ-18^\\circ$.'},
     hint=['Kąt $BAD$ jest oparty na średnicy $BD$ – ile ma stopni?', 'Kąty $BCA$ i $BDA$ są oparte na tym samym łuku $AB$.'],
     rozwiazanie='$|\\sphericalangle BAD|=90^\\circ$ (oparty na średnicy), więc $|\\sphericalangle ADB|=180^\\circ-90^\\circ-18^\\circ=72^\\circ$. Kąt $BCA$ jest oparty na tym samym łuku $AB$, więc też ma $72^\\circ$.')

task('19', 'wybor', 1, 'IV', 'VIII.8', 'Ramiona kąta o wierzchołku w punkcie $A$ przecięto dwiema prostymi równoległymi $k$ oraz $l$. Prosta $k$ przecina ramiona tego kąta w punktach $B$ oraz $C$. Prosta $l$ przecina ramiona tego kąta w punktach $D$ oraz $E$. Punkty $B$ oraz $D$ leżą na jednym ramieniu tego kąta, a punkty $C$ oraz $E$ leżą na drugim ramieniu tego kąta. Ponadto $|AB|=6$, $|BC|=4$ oraz $|BD|=2$ (zobacz rysunek).\n\n' + WYB + '\n\nOdcinek $DE$ ma długość', rysunek=fig19(),
     opcje={'A': '$\\tfrac83$', 'B': '$\\tfrac{16}{3}$', 'C': '$6$', 'D': '$8$'}, poprawna='B',
     bledy={'A': 'Proporcja z odcinkiem $BD$ zamiast $AD$: $\\tfrac{DE}{BC}=\\tfrac{AD}{AB}=\\tfrac86$.', 'C': 'Do $BC$ dodano $|BD|$ – odcinki na prostych równoległych zmieniają się proporcjonalnie, nie o stałą.', 'D': 'Pomnożono $|BC|$ przez $|BD|$.'},
     hint=['Trójkąty $ABC$ i $ADE$ są podobne (twierdzenie Talesa).', '$\\dfrac{DE}{BC}=\\dfrac{AD}{AB}=\\dfrac{8}{6}$.'],
     rozwiazanie='$|AD|=6+2=8$. Z podobieństwa trójkątów $ABC$ i $ADE$: $\\dfrac{|DE|}{4}=\\dfrac86$, więc $|DE|=\\tfrac{16}{3}$.')

task('20', 'otwarte', 2, 'IV', 'VIII.11', 'W trójkącie ostrokątnym $ABC$ punkt $D$ leży na boku $AB$, a punkt $E$ leży na boku $AC$. Odcinek $BE$ jest środkową trójkąta $ABC$, a odcinek $CD$ jest wysokością tego trójkąta. Ponadto odcinki $DB$ oraz $DE$ mają równe długości (zobacz rysunek).\n\n**Wykaż, że $|\\sphericalangle CAB|=2\\cdot|\\sphericalangle ABE|$.**', rysunek=fig20(),
     schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie (np. $|AE|=|DE|$, równe kąty w trójkątach równoramiennych $ADE$ i $DBE$, kąt zewnętrzny).'},
              {'pkt': 1, 'kryterium': 'Zapisanie, że $|AE|=|DE|$ (środkowa w trójkącie prostokątnym $ADC$) albo że $|\\sphericalangle EAD|=|\\sphericalangle ADE|$.'}],
     hint=['W trójkącie prostokątnym $ADC$ odcinek $DE$ łączy wierzchołek kąta prostego ze środkiem przeciwprostokątnej.', 'Stąd $|AE|=|DE|=|DB|$: masz dwa trójkąty równoramienne $ADE$ i $DBE$.'],
     rozwiazanie='$E$ jest środkiem przeciwprostokątnej $AC$ trójkąta prostokątnego $ADC$, więc $|DE|=|AE|$. Trójkąt $ADE$ jest równoramienny: $|\\sphericalangle ADE|=|\\sphericalangle EAD|=\\alpha$. Trójkąt $DBE$ też ($|DB|=|DE|$): $|\\sphericalangle DEB|=|\\sphericalangle DBE|=\\beta$. Kąt $ADE$ jest kątem zewnętrznym trójkąta $DBE$, więc $\\alpha=2\\beta$, czyli $|\\sphericalangle CAB|=2|\\sphericalangle ABE|$.')

task('21', 'wybor', 1, 'III', 'VII.2', 'Kąt o mierze $\\alpha$ jest rozwarty oraz $\\sin\\alpha=\\frac35$.\n\n' + WYB + '\n\nCosinus kąta o mierze $\\alpha$ jest równy',
     opcje={'A': '$\\left(-\\tfrac45\\right)$', 'B': '$\\left(-\\tfrac34\\right)$', 'C': '$\\tfrac34$', 'D': '$\\tfrac45$'}, poprawna='A',
     bledy={'B': 'To tangens kąta $\\alpha$, a nie cosinus.', 'C': 'To tangens kąta ostrego o tym samym sinusie.', 'D': 'Kąt rozwarty ma ujemny cosinus.'},
     hint=['Skorzystaj z jedynki trygonometrycznej $\\sin^2\\alpha+\\cos^2\\alpha=1$.', 'Dla kąta rozwartego cosinus jest ujemny.'],
     rozwiazanie='$\\cos^2\\alpha=1-\\tfrac{9}{25}=\\tfrac{16}{25}$, a kąt jest rozwarty, więc $\\cos\\alpha=-\\tfrac45$.')

task('22', 'otwarte', 3, 'IV', 'IX.1 SP-X.4', 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest równoległobok $ABCD$, w którym $D=(6,19)$. Bok $AB$ tego równoległoboku zawiera się w prostej o równaniu $y=\\frac12x+9$, a bok $AD$ zawiera się w prostej o równaniu $y=4x-5$. Punkt $K=(10,14)$ jest środkiem odcinka $AB$. Przekątne równoległoboku $ABCD$ przecinają się w punkcie $S$.\n\n**Oblicz współrzędne punktu $S$. Zapisz obliczenia.**',
     schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik $S=(11,18)$.'},
              {'pkt': 2, 'kryterium': 'Obliczenie $B=(16,17)$ albo środka boku $DC$: $(12,22)$.'},
              {'pkt': 1, 'kryterium': 'Obliczenie $A=(4,11)$ albo równanie z jedną niewiadomą, np. $\\tfrac12x+9=4x-5$.'}],
     hint=['Wierzchołek $A$ to punkt wspólny prostych $AB$ i $AD$.', 'Mając $A$ i środek $K$ boku $AB$, wyznacz $B$; punkt $S$ jest środkiem przekątnej $BD$.'],
     rozwiazanie='$\\tfrac12x+9=4x-5\\Rightarrow x=4$, $A=(4,11)$. $K$ jest środkiem $AB$, więc $B=(2\\cdot10-4,\\ 2\\cdot14-11)=(16,17)$. Przekątne dzielą się na połowy: $S$ jest środkiem $BD$, $S=\\left(\\tfrac{16+6}{2},\\tfrac{17+19}{2}\\right)=(11,18)$.')

task('23', 'wybor', 1, 'III', 'IX.3', 'W kartezjańskim układzie współrzędnych $(x,y)$ punkty $A=(-3,1)$ oraz $B=(1,-3)$ są kolejnymi wierzchołkami kwadratu $ABCD$.\n\n' + WYB + '\n\nObwód kwadratu $ABCD$ jest równy',
     opcje={'A': '$4\\sqrt2$', 'B': '$16\\sqrt2$', 'C': '$16$', 'D': '$32$'}, poprawna='B',
     bledy={'A': 'To długość boku, a nie obwód.', 'C': 'Bok to $\\sqrt{16+16}=4\\sqrt2$, a nie $4$.', 'D': 'Do obwodu użyto kwadratu długości boku ($|AB|^2=32$).'},
     hint=['$A$ i $B$ są kolejnymi wierzchołkami, więc $|AB|$ to bok kwadratu.', '$|AB|=\\sqrt{(1+3)^2+(-3-1)^2}$.'],
     rozwiazanie='$|AB|=\\sqrt{16+16}=4\\sqrt2$, więc obwód wynosi $4\\cdot4\\sqrt2=16\\sqrt2$.')

task('24', 'wybor', 1, 'IV', 'IX.4', 'W kartezjańskim układzie współrzędnych $(x,y)$ odcinek o końcach $A=(1,1)$ oraz $B=(3,-1)$ jest średnicą okręgu $\\mathcal{O}$.\n\n' + WYB + '\n\nOkrąg $\\mathcal{O}$ jest określony równaniem',
     opcje={'A': '$(x-1)^2+(y-1)^2=8$', 'B': '$x^2+(y-2)^2=2$', 'C': '$(x-2)^2+y^2=2$', 'D': '$(x-2)^2+y^2=8$'}, poprawna='C',
     bledy={'A': 'Środek okręgu to środek średnicy $(2,0)$, a nie punkt $A$; po prawej stronie jest $r^2$, a nie $|AB|^2$.',
            'B': 'Zamienione współrzędne środka: $(2,0)$, a nie $(0,2)$.', 'D': 'Po prawej stronie jest kwadrat promienia ($r^2=2$), a nie kwadrat średnicy ($8$).'},
     hint=['Środek okręgu to środek średnicy $AB$.', 'Promień to połowa $|AB|=\\sqrt8$, więc $r^2=\\tfrac84$.'],
     rozwiazanie='Środek: $\\left(\\tfrac{1+3}{2},\\tfrac{1-1}{2}\\right)=(2,0)$. $|AB|=\\sqrt{4+4}=2\\sqrt2$, więc $r=\\sqrt2$ i $(x-2)^2+y^2=2$.')

task('25', 'wybor', 1, 'IV', 'VII.4', 'Każda z krawędzi ostrosłupa prawidłowego czworokątnego ma długość $12$.\n\n' + WYB + '\n\nWysokość tego ostrosłupa jest równa',
     opcje={'A': '$2\\sqrt3$', 'B': '$3\\sqrt2$', 'C': '$2\\sqrt6$', 'D': '$6\\sqrt2$'}, poprawna='D',
     bledy={'A': 'Spodek wysokości jest w środku kwadratu, w odległości połowy przekątnej $6\\sqrt2$ od wierzchołka.', 'B': 'Użyta ćwiartka przekątnej zamiast połowy.', 'C': 'Błąd w twierdzeniu Pitagorasa: $h^2=144-72=72$.'},
     hint=['Spodek wysokości to środek kwadratu podstawy; jego odległość od wierzchołka to połowa przekątnej.', '$h^2=12^2-(6\\sqrt2)^2$.'],
     rozwiazanie='Połowa przekątnej podstawy: $\\tfrac{12\\sqrt2}{2}=6\\sqrt2$. $h=\\sqrt{144-72}=\\sqrt{72}=6\\sqrt2$.')

task('26', 'pf', 1, 'III', 'X.5 X.4', PF, wstep='Tworząca stożka o promieniu podstawy $3$ ma długość $6$.',
     stwierdzenia=['Pole powierzchni bocznej tego stożka jest dwukrotnie większe od pola jego podstawy.', 'Kąt rozwarcia tego stożka ma miarę $60^\\circ$.'], poprawna='PP',
     bledy_pf={'1': '$P_b=\\pi rl=18\\pi$, a $P_p=\\pi r^2=9\\pi$ – rzeczywiście dwa razy więcej.', '2': 'Połowa kąta rozwarcia ma $\\sin=\\tfrac36=\\tfrac12$, czyli $30^\\circ$, więc kąt rozwarcia ma $60^\\circ$.'},
     hint=['$P_b=\\pi rl$, $P_p=\\pi r^2$.', 'Przekrój osiowy to trójkąt o bokach $6,6,6$.'],
     rozwiazanie='$P_b=\\pi\\cdot3\\cdot6=18\\pi=2\\cdot9\\pi$ (P). Przekrój osiowy ma boki $6$, $6$ i $2r=6$, jest równoboczny, więc kąt rozwarcia ma $60^\\circ$ (P).')

task('27', 'otwarte', 4, 'IV', 'X.4 X.5', 'Odcinek $AD$ jest wysokością walca, a odcinek $AB$ jest średnicą podstawy walca. Odcinek $BD$ ma długość $4\\sqrt3$. Miara kąta $ABD$ jest równa $30^\\circ$ (zobacz rysunek).\n\n**Oblicz objętość i pole powierzchni całkowitej tego walca. Zapisz obliczenia.**', rysunek=fig27(),
     schemat=[{'pkt': 4, 'kryterium': 'Poprawne wyniki: $V=18\\sqrt3\\,\\pi$ oraz $P_c=18\\pi+12\\sqrt3\\,\\pi$.'},
              {'pkt': 3, 'kryterium': 'Obliczenie objętości albo pola powierzchni całkowitej.'},
              {'pkt': 2, 'kryterium': 'Obliczenie promienia $r=3$ (lub średnicy $6$) oraz wysokości $H=2\\sqrt3$.'},
              {'pkt': 1, 'kryterium': 'Obliczenie promienia (lub średnicy) albo wysokości walca.'}],
     hint=['Trójkąt $ABD$ jest prostokątny (kąt przy $A$) i ma kąty $30^\\circ$, $60^\\circ$, $90^\\circ$.', '$|AD|=\\tfrac12|BD|$, $|AB|=\\tfrac{\\sqrt3}{2}|BD|$.'],
     rozwiazanie='$H=|AD|=4\\sqrt3\\cdot\\sin30^\\circ=2\\sqrt3$, $|AB|=4\\sqrt3\\cdot\\cos30^\\circ=6$, więc $r=3$. $V=\\pi r^2H=\\pi\\cdot9\\cdot2\\sqrt3=18\\sqrt3\\,\\pi$. $P_c=2\\pi r^2+2\\pi rH=18\\pi+12\\sqrt3\\,\\pi$.')

task('28', 'wybor', 1, 'III', 'XI.2', WYB + '\n\nWszystkich liczb naturalnych czterocyfrowych parzystych, w których zapisie dziesiętnym cyfry tysięcy i jedności są równe, jest',
     opcje={'A': '$400$', 'B': '$500$', 'C': '$900$', 'D': '$1600$'}, poprawna='A',
     bledy={'B': 'Cyfra tysięcy nie może być zerem, więc do wyboru są tylko $2,4,6,8$.', 'C': 'Pominięty warunek parzystości (cyfra jedności = cyfra tysięcy musi być parzysta).', 'D': 'Pierwsza i ostatnia cyfra są równe – wybiera się je raz, a nie dwa razy.'},
     hint=['Liczba parzysta kończy się cyfrą parzystą, a ta sama cyfra stoi na początku.', 'Cyfra tysięcy $\\in\\{2,4,6,8\\}$, dwie środkowe cyfry dowolne.'],
     rozwiazanie='Pierwsza (i zarazem ostatnia) cyfra: $4$ możliwości, cyfry setek i dziesiątek: po $10$. Razem $4\\cdot10\\cdot10=400$.')

task('29', 'wybor', 1, 'II', 'XII.2', 'W pewnej miejscowości zlokalizowane są dwie szkoły. W pierwszej z nich jest trzy razy więcej uczniów niż w drugiej. Średni wiek uczniów w pierwszej szkole to $9$ lat, a średni wiek uczniów w drugiej szkole to $13$ lat.\n\n' + WYB + '\n\nŚredni wiek wszystkich uczniów obu szkół, wyrażony w latach, jest równy',
     opcje={'A': '$10$', 'B': '$10{,}5$', 'C': '$11$', 'D': '$11{,}5$'}, poprawna='A',
     bledy={'C': 'Zwykła średnia $\\tfrac{9+13}{2}$ pomija liczebności – w pierwszej szkole jest trzy razy więcej uczniów.', 'B': 'Średnią trzeba ważyć liczbą uczniów: $\\tfrac{3\\cdot9+1\\cdot13}{4}$.', 'D': 'Odwrócone wagi.'},
     hint=['To średnia ważona: wagi to liczby uczniów.', 'Przyjmij, że w drugiej szkole jest $n$ uczniów, a w pierwszej $3n$.'],
     rozwiazanie='$\\dfrac{3n\\cdot9+n\\cdot13}{4n}=\\dfrac{40}{4}=10$.')

task('30', 'wybor', 1, 'II', 'XII.2', 'Na diagramie przedstawiono wyniki sprawdzianu z matematyki w pewnej klasie maturalnej. Na osi poziomej podano oceny, które uzyskali uczniowie tej klasy, a na osi pionowej podano liczbę uczniów, którzy otrzymali daną ocenę.\n\n' + WYB + '\n\nMediana ocen uzyskanych z tego sprawdzianu przez uczniów tej klasy jest równa',
     rysunek=bar_chart([2, 1, 6, 5, 7, 5], ['1', '2', '3', '4', '5', '6'], 8, 'ocena', 'liczba|uczniów'),
     opcje={'A': '$3$', 'B': '$3{,}5$', 'C': '$4$', 'D': '$5$'}, poprawna='C',
     bledy={'B': 'To mediana samych możliwych ocen $1$–$6$, bez uwzględnienia liczby uczniów.', 'D': 'To dominanta (najczęstsza ocena), a nie mediana.', 'A': 'Błąd w liczeniu pozycji: uczniów jest $26$, mediana to średnia $13$. i $14$. wyniku.'},
     hint=['Policz uczniów: $2+1+6+5+7+5$.', 'Przy $26$ wynikach mediana to średnia $13$. i $14$. wyniku po uporządkowaniu.'],
     rozwiazanie='Uczniów jest $26$. Po uporządkowaniu: oceny $1$ zajmują miejsca $1$–$2$, $2$ – miejsce $3$, $3$ – miejsca $4$–$9$, $4$ – miejsca $10$–$14$. Wyniki $13$. i $14$. to $4$, więc mediana wynosi $4$.')

task('31', 'otwarte', 2, 'III', 'XII.1', 'Dany jest sześcioelementowy zbiór $K=\\{2,3,4,5,6,7\\}$. Ze zbioru $K$ losujemy bez zwracania kolejno dwa razy po jednej liczbie i zapisujemy je w kolejności losowania.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że liczba wylosowana za pierwszym razem będzie parzysta i jednocześnie iloczyn obu wylosowanych liczb będzie większy od $16$. Zapisz obliczenia.**',
     schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik $P(A)=\\tfrac{7}{30}$.'},
              {'pkt': 1, 'kryterium': 'Obliczenie $|\\Omega|=6\\cdot5=30$ albo wypisanie wszystkich zdarzeń sprzyjających (lub ich liczba $7$).'}],
     hint=['Losowanie bez zwracania, kolejność ważna: $|\\Omega|=6\\cdot5$.', 'Pierwsza liczba to $2$, $4$ albo $6$; dla każdej wypisz, jakie drugie liczby dają iloczyn większy od $16$.'],
     rozwiazanie='$|\\Omega|=30$. Pierwsza $2$: brak (najwyżej $14$). Pierwsza $4$: druga $5,6,7$ – $3$ zdarzenia. Pierwsza $6$: druga $3,4,5,7$ – $4$ zdarzenia. $|A|=7$, więc $P(A)=\\tfrac{7}{30}$.')

task('32', 'otwarte', 3, 'III', 'XIII', 'Dany jest kwadrat $ABCD$ o boku długości $4$. Rozważamy wszystkie trójkąty $DEF$ spełniające jednocześnie warunki: punkt $E$ leży na boku $AB$, punkt $F$ leży na boku $BC$ kwadratu $ABCD$ oraz $|CF|=\\frac12\\cdot|EB|=x$, gdzie $x\\in(0,2)$ (zobacz rysunek).\n\nNiech $P(x)$ oznacza pole trójkąta $DEF$ w zależności od długości $x$ odcinka $CF$.\n\n**Wyznacz wzór funkcji $P$ zmiennej $x$, gdzie $x\\in(0,2)$. Oblicz długość $x$ odcinka $CF$, dla której pole trójkąta $DEF$ jest najmniejsze. Zapisz obliczenia.**', rysunek=fig32(),
     schemat=[{'pkt': 3, 'kryterium': 'Poprawne wyniki: $P(x)=x^2-2x+8$ oraz $x=1$.'},
              {'pkt': 2, 'kryterium': 'Poprawny wzór $P(x)=x^2-2x+8$ (lub równoważny).'},
              {'pkt': 1, 'kryterium': 'Zapis $P_{DEF}=16-P_{EBF}-P_{FCD}-P_{DAE}$ albo pola co najmniej dwóch z tych trójkątów w zależności od $x$.'}],
     hint=['Pole trójkąta $DEF$ = pole kwadratu minus pola trzech trójkątów prostokątnych w rogach.', '$|EB|=2x$, $|BF|=4-x$, $|AE|=4-2x$; wierzchołek paraboli $x^2-2x+8$ jest w $x=1$.'],
     rozwiazanie='$P_{EBF}=\\tfrac12\\cdot2x(4-x)=4x-x^2$, $P_{FCD}=\\tfrac12\\cdot4x=2x$, $P_{DAE}=\\tfrac12\\cdot4(4-2x)=8-4x$. $P(x)=16-(4x-x^2)-2x-(8-4x)=x^2-2x+8$. Parabola ma ramiona w górę, wierzchołek w $x=\\tfrac{2}{2}=1\\in(0,2)$, więc pole jest najmniejsze dla $x=1$ (wynosi $7$).')

doc = {'arkusz': {'id': ARK, 'nazwa': 'Matura PP, czerwiec 2026', 'poziom': 'PP', 'pkt': 50, 'kolejnosc': 1.1}, 'tasks': T}
out = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'arkusze', ARK + '.json')
json.dump(doc, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(ARK, len(T), 'pozycji,', sum(t['pkt'] for t in T), 'pkt')
