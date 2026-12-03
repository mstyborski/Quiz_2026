#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza PP czerwiec 2026 → dopisywane do matura/data/arkusze/PP-2026-06.json
(identyfikator z sufiksem -B, pole blizniak_od). Ta sama struktura i wymagania co oryginał, inne liczby lub kontekst.
Każdy wynik sprawdzony rachunkiem (asercje na końcu pliku). Skrypt jest idempotentny: usuwa stare bliźniaki i zapisuje nowe."""
import json, math, os
from fractions import Fraction as Fr
from wspolne import WYB, PF, UZ, UZP, SCH_LUKI, luka
from rysunki import Svg, Graph, bar_chart

ARK = 'PP-2026-06'
FP = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'arkusze', ARK + '.json')
doc = json.load(open(FP, encoding='utf-8'))
ORIG = {t['nr']: t for t in doc['tasks'] if not t.get('blizniak_od')}
B = []


def tw(nr, typ, pkt, tresc, **kw):
    o = ORIG[nr]
    t = {'id': f'{ARK}-{nr}-B', 'blizniak_od': o['id'], 'zrodlo': f'Q Matura – zadanie bliźniacze do zad. {nr} (matura PP, czerwiec 2026)',
         'poziom': 'PP', 'wym_ogolne': o['wym_ogolne'], 'wym_szczegolowe': o['wym_szczegolowe'], 'latwosc_cke': None,
         'arkusz': ARK, 'nr': nr, 'typ': typ, 'pkt': pkt, 'tresc': tresc}
    if typ in ('uzupelnij', 'krotka') and 'schemat' not in kw: kw['schemat'] = SCH_LUKI[pkt]
    t.update(kw); B.append(t)


Z = 'Zapisz obliczenia.'

# ---------- rysunki ----------
def g12():
    G = Graph(-6, 6, -4, 4, u=22)
    G.seg((-5, 2), (-2, -1)); G.seg((-2, -1), (2, 3)); G.seg((2, 3), (5, -3))
    G.pt((-5, 2)); G.pt((-2, -1), open_=False); G.pt((5, -3), open_=True)
    return G.svg()


def g18():
    s = Svg(260, 250); c, r = (130, 125), 95
    P = lambda deg: (c[0] + r * math.cos(math.radians(deg)), c[1] - r * math.sin(math.radians(deg)))
    A_, B_, C_, D_ = P(68), P(200), P(320), P(20)
    s.circle(c, r); s.line(B_, D_); s.line(B_, A_); s.line(C_, B_); s.line(C_, A_); s.dot(c, r=2.4)
    for p, n_, dx, dy in ((A_, 'A', 6, -6), (B_, 'B', -12, 6), (C_, 'C', 8, 14), (D_, 'D', 12, 0), (c, 'S', -4, 16)):
        s.text((p[0] + dx, p[1] + dy), n_)
    s.angle(B_, A_, D_, r=26, label='24°', lr=44)
    return s.svg()


def g19():
    s = Svg(320, 220); A_ = (25, 190); u1, u2 = (1, 0), (math.cos(math.radians(32)), -math.sin(math.radians(32)))
    k = 26; B_, D_ = (A_[0] + 4 * k * u1[0], A_[1]), (A_[0] + 10 * k * u1[0], A_[1])
    C_, E_ = (A_[0] + 4 * k * 1.1 * u2[0], A_[1] + 4 * k * 1.1 * u2[1]), (A_[0] + 10 * k * 1.1 * u2[0], A_[1] + 10 * k * 1.1 * u2[1])
    s.line(A_, (A_[0] + 11 * k, A_[1])); s.line(A_, (A_[0] + 11 * k * 1.1 * u2[0], A_[1] + 11 * k * 1.1 * u2[1]))
    s.line(B_, C_); s.line(D_, E_)
    for p, n_, dx, dy in ((A_, 'A', -10, 6), (B_, 'B', 0, 16), (D_, 'D', 0, 16), (C_, 'C', -8, -6), (E_, 'E', -8, -6)):
        s.text((p[0] + dx, p[1] + dy), n_)
    s.text(((B_[0] + C_[0]) / 2 + 12, (B_[1] + C_[1]) / 2), 'k'); s.text(((D_[0] + E_[0]) / 2 + 12, (D_[1] + E_[1]) / 2), 'l')
    return s.svg()


def g20():
    s = Svg(300, 230); k = 40; O = (150, 200)
    P = lambda x, y: (O[0] + x * k, O[1] - y * k)
    A_, B_, C_, D_, E_ = P(0, 4), P(-3, 0), P(2.5, 0), P(0, 0), P(-1.5, 2)
    s.poly([A_, B_, C_]); s.line(A_, D_, dash=True); s.line(C_, E_); s.line(D_, E_, w=1)
    s.add(f'<polyline points="{D_[0]},{D_[1]-9} {D_[0]+9},{D_[1]-9} {D_[0]+9},{D_[1]}" fill="none" stroke="#222" stroke-width="1"/>')
    for p, n_, dx, dy in ((A_, 'A', 0, -8), (B_, 'B', -10, 14), (C_, 'C', 10, 14), (D_, 'D', 0, 16), (E_, 'E', -12, -2)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


def g27():
    s = Svg(240, 260); cx, rx, ry, top, bot = 120, 70, 18, 45, 215
    s.ellipse((cx, top), rx, ry); s.ellipse((cx, bot), rx, ry, dash_back=True)
    s.line((cx - rx, top), (cx - rx, bot)); s.line((cx + rx, top), (cx + rx, bot))
    A_, B_, D_ = (cx - rx, bot), (cx + rx, bot), (cx - rx, top)
    s.line(A_, B_, dash=True); s.line(B_, D_, dash=True)
    s.angle(B_, A_, D_, r=30, label='60°', lr=46)
    for p, n_, dx, dy in ((A_, 'A', -12, 6), (B_, 'B', 12, 6), (D_, 'D', -12, -4)): s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


def g32():
    s = Svg(260, 260); o, a = (40, 225), 180
    P = lambda x, y: (o[0] + x / 6 * a, o[1] - y / 6 * a)
    A_, B_, C_, D_ = P(0, 0), P(6, 0), P(6, 6), P(0, 6); E_, F_ = P(3, 0), P(6, 5)
    s.poly([A_, B_, C_, D_]); s.poly([D_, E_, F_], fill='#e6e6e6')
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B_, 'B', 10, 14), (C_, 'C', 10, -4), (D_, 'D', -10, -4), (E_, 'E', 0, 16), (F_, 'F', 12, 4)):
        s.text((p[0] + dx, p[1] + dy), n_)
    s.text((P(6, 5.5)[0] + 12, P(6, 5.5)[1] + 4), 'x')
    return s.svg()


# ---------- zadania ----------
tw('1', 'wybor', 1, WYB + '\n\nLiczba $\\dfrac{\\sqrt[3]{-125}+\\sqrt[3]{8}}{\\sqrt[5]{-243}}$ jest równa',
   opcje={'A': '$(-1)$', 'B': '$1$', 'C': '$\\tfrac73$', 'D': '$\\left(-\\tfrac73\\right)$'}, poprawna='B',
   bledy={'A': 'Pierwiastek nieparzystego stopnia z liczby ujemnej jest ujemny: $\\sqrt[5]{-243}=-3$, więc dzielimy $-3$ przez $-3$.',
          'C': 'Zgubiony znak: $\\sqrt[3]{-125}=-5$, a nie $5$.', 'D': 'Licznik to $-5+2=-3$, a nie $-5-2$.'},
   hint=['Pierwiastek stopnia nieparzystego z liczby ujemnej istnieje i jest ujemny.', '$\\sqrt[3]{-125}=-5$, $\\sqrt[3]8=2$, $\\sqrt[5]{-243}=-3$.'],
   rozwiazanie='$\\dfrac{-5+2}{-3}=1$.')

tw('2', 'wybor', 1, WYB + '\n\nLiczba $\\dfrac{4^5}{2^{-6}}$ jest równa',
   opcje={'A': '$4^{-15}$', 'B': '$4^{2}$', 'C': '$4^{8}$', 'D': '$4^{11}$'}, poprawna='C',
   bledy={'A': 'Wykładniki się mnoży przy potęgowaniu potęgi, a przy dzieleniu – odejmuje.', 'B': '$2^{-6}=4^{-3}$, a dzielenie przez $4^{-3}$ to dodanie $3$ do wykładnika.',
          'D': 'Najpierw sprowadź do wspólnej podstawy: $2^{-6}=4^{-3}$.'},
   hint=['Zapisz obie potęgi przy tej samej podstawie: $4=2^2$.', '$2^{-6}=(2^2)^{-3}=4^{-3}$; przy dzieleniu odejmuj wykładniki.'],
   rozwiazanie='$\\dfrac{4^5}{4^{-3}}=4^{5-(-3)}=4^8$.')

tw('3', 'wybor', 1, WYB + '\n\nLiczba $\\log_3\\sqrt[4]{27}$ jest równa',
   opcje={'A': '$\\tfrac1{12}$', 'B': '$\\tfrac34$', 'C': '$\\tfrac43$', 'D': '$12$'}, poprawna='B',
   bledy={'A': '$\\sqrt[4]{27}=27^{1/4}=3^{3/4}$; wykładniki się mnoży: $3\\cdot\\frac14$.', 'C': 'Odwrócony ułamek: $\\sqrt[4]{3^3}=3^{3/4}$.', 'D': 'Pierwiastek to potęga o wykładniku $\\frac14$, a nie $4$.'},
   hint=['Zapisz $\\sqrt[4]{27}$ jako potęgę liczby $3$.', '$\\sqrt[4]{3^3}=3^{\\frac34}$, a $\\log_3 3^k=k$.'],
   rozwiazanie='$\\log_3 3^{3/4}=\\tfrac34$.')

tw('4', 'wybor', 1, WYB + '\n\nDla każdej liczby rzeczywistej $x$ wartość wyrażenia $x^3+4x^2+4x$ jest równa wartości wyrażenia',
   opcje={'A': '$x(x+2)^2$', 'B': '$x(x-2)(x+2)$', 'C': '$(x+2)(x^2+2)$', 'D': '$(x-2)(x+2)^2$'}, poprawna='A',
   bledy={'B': '$(x-2)(x+2)=x^2-4$, a w nawiasie po wyłączeniu $x$ jest $x^2+4x+4$.', 'C': 'Wymnóż: $(x+2)(x^2+2)=x^3+2x^2+2x+4$ – jest wyraz wolny.', 'D': 'Najpierw wyłącz $x$ przed nawias: wyrażenie nie ma wyrazu wolnego.'},
   hint=['Wyłącz $x$ przed nawias.', 'Czy $x^2+4x+4$ to kwadrat dwumianu?'],
   rozwiazanie='$x(x^2+4x+4)=x(x+2)^2$.')

tw('5', 'otwarte', 2, '**Wykaż, że dla każdej liczby całkowitej $n\\ge0$ liczba $5^n+5^{n+1}+5^{n+2}$ jest podzielna przez $31$.**',
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie: $5^n+5^{n+1}+5^{n+2}=31\\cdot5^n$ i wniosek o podzielności przez $31$.'},
            {'pkt': 1, 'kryterium': 'Wyłączenie $5^n$ przed nawias: $5^n(1+5+25)$.'}],
   odpowiedz='dowód', hint=['Wyłącz wspólny czynnik $5^n$ przed nawias.', '$5^{n+1}=5\\cdot5^n$, $5^{n+2}=25\\cdot5^n$.'],
   rozwiazanie='$5^n+5\\cdot5^n+25\\cdot5^n=31\\cdot5^n$, a $5^n$ jest liczbą całkowitą, więc liczba jest podzielna przez $31$.')

tw('6', 'wybor', 1, 'Dane są wielomiany $W$, $V$ oraz $H$ określone wzorami:\n\n$W(x)=x^4$\n\n$V(x)=x^3-2$\n\n$H(x)=x+3$\n\n' + WYB + '\n\nWielomian $W(x)-V(x)\\cdot H(x)$ jest określony wzorem',
   opcje={'A': '$-3x^3+2x+6$', 'B': '$-3x^3-2x-6$', 'C': '$x^4-x^3-x-1$', 'D': '$3x^3-2x-6$'}, poprawna='A',
   bledy={'B': 'Minus przed nawiasem zmienia znaki wszystkich wyrazów iloczynu: $-(x^4+3x^3-2x-6)$.', 'C': 'Odjęto $V$ i $H$ zamiast ich iloczynu.', 'D': 'Policzono $V\\cdot H-W$ – odwrotna kolejność odejmowania.'},
   hint=['Najpierw wymnóż $V(x)\\cdot H(x)=(x^3-2)(x+3)$.', '$V\\cdot H=x^4+3x^3-2x-6$; odejmij całość od $x^4$.'],
   rozwiazanie='$x^4-(x^4+3x^3-2x-6)=-3x^3+2x+6$.')

tw('7', 'wybor', 1, WYB + '\n\nZbiorem wszystkich rozwiązań nierówności\n$$-3(x+4)(x-1)>0$$\njest przedział',
   opcje={'A': '$[-4,1]$', 'B': '$(-4,1)$', 'C': '$[-1,4]$', 'D': '$(-1,4)$'}, poprawna='B',
   bledy={'A': 'Nierówność ostra – końce przedziału nie należą do zbioru rozwiązań.', 'C': 'Miejsca zerowe to $-4$ i $1$: z $(x+4)$ wynika $x=-4$.', 'D': 'Miejsca zerowe to $-4$ i $1$, a nie $-1$ i $4$.'},
   hint=['Miejsca zerowe odczytasz z postaci iloczynowej.', 'Współczynnik $-3<0$: ramiona paraboli w dół, wartości dodatnie między pierwiastkami.'],
   rozwiazanie='Pierwiastki $-4$ i $1$, ramiona w dół, więc $x\\in(-4,1)$.')

tw('8', 'otwarte', 3, 'Dane jest równanie\n$$\\frac{2x+3}{x+1}=\\frac{x-2}{2x},$$\ngdzie $x\\ne0$ i $x\\ne-1$.\n\n**Wyznacz wszystkie rozwiązania tego równania należące do przedziału $(-\\infty,-1)$.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $x=-2$.'},
            {'pkt': 2, 'kryterium': 'Rozwiązanie równania kwadratowego: $x=-2$, $x=-\\frac13$.'},
            {'pkt': 1, 'kryterium': 'Równanie kwadratowe, np. $3x^2+7x+2=0$.'}],
   odpowiedz='$x=-2$', hint=['Pomnóż „na krzyż”: $2x(2x+3)=(x-2)(x+1)$.', 'Otrzymasz $3x^2+7x+2=0$; sprawdź, który pierwiastek należy do $(-\\infty,-1)$.'],
   rozwiazanie='$4x^2+6x=x^2-x-2\\iff3x^2+7x+2=0$, $\\Delta=25$, $x=-2$ lub $x=-\\frac13$. Do przedziału $(-\\infty,-1)$ należy tylko $x=-2$.')

tw('9', 'wybor', 1, 'W szkolnej bibliotece są książki polskich autorów i książki autorów zagranicznych. Wszystkich książek łącznie jest $240$. Gdyby w tej bibliotece było o $12$ książek polskich autorów więcej niż teraz, to wtedy książek autorów zagranicznych byłoby $2$ razy więcej niż książek polskich autorów.\n\nPrzyjmijmy oznaczenia: $x$ – liczba książek polskich autorów, $y$ – liczba książek autorów zagranicznych.\n\n' + WYB + '\n\nUkładem równań, którego poprawne rozwiązanie prowadzi do obliczenia liczb $x$ oraz $y$, jest',
   opcje={'A': '$\\begin{cases}x+y=240\\\\ x+12=2y\\end{cases}$', 'B': '$\\begin{cases}x+y=240\\\\ 2x+12=y\\end{cases}$', 'C': '$\\begin{cases}x+y=240\\\\ \\frac12x+12=y\\end{cases}$', 'D': '$\\begin{cases}x+y=240\\\\ 2(x+12)=y\\end{cases}$'}, poprawna='D',
   bledy={'A': 'Odwrócona zależność: to zagranicznych ma być dwa razy więcej.', 'B': 'Podwajamy liczbę po zwiększeniu: $2(x+12)$, a nie $2x+12$.', 'C': 'Zagranicznych ma być więcej, więc mnożymy przez $2$, a nie przez $\\frac12$.'},
   hint=['Po zmianie książek polskich jest $x+12$.', '„Zagranicznych byłoby 2 razy więcej” znaczy $y=2\\cdot(\\text{liczba polskich})$.'],
   rozwiazanie='$x+y=240$ i $y=2(x+12)$; stąd $x=72$, $y=168$.')

tw('10', 'pf', 1, PF, wstep='Funkcja liniowa $f$ jest określona wzorem $f(x)=-2x+5$.',
   stwierdzenia=['Funkcja $f$ jest malejąca.', 'W kartezjańskim układzie współrzędnych $(x,y)$ wykres funkcji $f$ przecina oś $Oy$ w punkcie $(0,-5)$.'], poprawna='PF',
   bledy_pf={'1': 'Współczynnik kierunkowy $a=-2<0$, więc funkcja maleje.', '2': 'Wykres przecina oś $Oy$ w punkcie $(0,b)=(0,5)$.'},
   hint=['Znak współczynnika kierunkowego decyduje o monotoniczności.', 'Punkt przecięcia z osią $Oy$ to $(0,f(0))$.'],
   rozwiazanie='$a=-2<0$ – funkcja malejąca (P). $f(0)=5$, więc punkt $(0,5)$ (F).')

tw('11', 'wybor', 1, 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=3x^2-kx+12$, gdzie $k$ jest pewną liczbą rzeczywistą. Liczba $3$ jest miejscem zerowym funkcji $f$.\n\n' + WYB + '\n\nLiczba $k$ jest równa',
   opcje={'A': '$(-13)$', 'B': '$(-7)$', 'C': '$7$', 'D': '$13$'}, poprawna='D',
   bledy={'A': 'Znak: $27-3k+12=0$ daje $3k=39$, czyli $k=13$.', 'B': 'Pominięty współczynnik $3$ przy $x^2$ i błąd znaku.', 'C': 'Pominięty współczynnik $3$ przy $x^2$: $f(3)=3\\cdot9-3k+12$.'},
   hint=['Miejsce zerowe: $f(3)=0$.', '$3\\cdot3^2-3k+12=0$.'],
   rozwiazanie='$27-3k+12=0\\Rightarrow k=13$.')

F12 = 'Funkcja $f$ jest określona następująco:\n$$f(x)=\\begin{cases}-x-3 & \\text{dla } x\\in[-5,-2)\\\\ x+1 & \\text{dla } x\\in[-2,2]\\\\ -2x+7 & \\text{dla } x\\in(2,5)\\end{cases}$$\nWykres funkcji $y=f(x)$ przedstawiono na rysunku.'
tw('12.1', 'uzupelnij', 2, UZ, wstep=F12, rysunek=g12(),
   luki=[luka('1. Funkcja $f$ ma dokładnie … miejsca zerowe.', '3', '3', 'trzy'), luka('2. Funkcja $f$ osiąga największą wartość dla argumentu', '2')],
   bledy_luk={'1': {'2': 'Każdy z trzech kawałków przecina oś $Ox$: w $x=-3$, $x=-1$ i $x=\\frac72$.'}, '2': {'3': 'Pytanie dotyczy argumentu, a $3$ to największa wartość funkcji.', '-5': 'W $x=-5$ wartość to $2$, a w $x=2$ jest $3$.'}},
   hint=['Miejsce zerowe to punkt wspólny wykresu z osią $Ox$ – sprawdź każdy kawałek.', 'Najwyższy punkt wykresu: porównaj $f(-5)$ i $f(2)$.'],
   rozwiazanie='Miejsca zerowe: $-3$, $-1$, $\\frac72$ (trzy). Największa wartość $3$ dla $x=2$.')

tw('12.2', 'uzupelnij', 2, UZP, wstep=F12, rysunek=g12(),
   luki=[luka('1. Dziedziną funkcji $f$ jest przedział', '[-5,5)', '[-5,5)', '<-5,5)'), luka('2. Zbiorem wartości funkcji $f$ jest przedział', '(-3,3]', '(-3,3]', '(-3,3>')],
   bledy_luk={'1': {'[-5,5]': 'W $x=5$ jest puste kółko – ten argument nie należy do dziedziny.'}, '2': {'[-3,3]': 'Wartość $-3$ nie jest przyjmowana (puste kółko w $(5,-3)$).', '[-1,3]': 'Pominięte wartości trzeciego kawałka, który schodzi do $-3$.'}},
   hint=['Dziedzina: rzut wykresu na oś $Ox$ – uważaj na puste kółka.', 'Zbiór wartości: rzut wykresu na oś $Oy$; najniżej wykres zbliża się do $-3$.'],
   rozwiazanie='Dziedzina $[-5,5)$. Wartości: pierwszy kawałek $(-1,2]$, drugi $[-1,3]$, trzeci $(-3,3)$, razem $(-3,3]$.')

W13 = 'W kartezjańskim układzie współrzędnych $(x,y)$ wykresem funkcji kwadratowej $f$ jest parabola o wierzchołku w punkcie $W=(2,-5)$.'
tw('13.1', 'wybor', 1, 'Liczba $t$ spełnia warunki: $f(t)=f(-4)$ oraz $t\\ne-4$.\n\n' + WYB + '\n\nLiczba $t$ jest równa', wstep=W13,
   opcje={'A': '$4$', 'B': '$6$', 'C': '$8$', 'D': '$10$'}, poprawna='C',
   bledy={'A': 'Symetria względem osi $Oy$ zamiast osi paraboli $x=2$.', 'B': '$6$ to odległość punktu $-4$ od osi $x=2$; szukany punkt leży $6$ jednostek po drugiej stronie osi.'},
   hint=['Parabola jest symetryczna względem prostej $x=2$.', 'Punkty $-4$ i $t$ są równo oddalone od $2$: $\\frac{-4+t}{2}=2$.'],
   rozwiazanie='$\\frac{-4+t}2=2\\Rightarrow t=8$.')

tw('13.2', 'wybor', 1, 'Funkcja kwadratowa $g$ jest określona za pomocą funkcji $f$ wzorem $g(x)=f(x+4)$.\n\n' + WYB + '\n\nWierzchołek paraboli będącej wykresem funkcji $g$ ma współrzędne', wstep=W13,
   opcje={'A': '$(6,-5)$', 'B': '$(2,-1)$', 'C': '$(2,-9)$', 'D': '$(-2,-5)$'}, poprawna='D',
   bledy={'A': 'Wykres $f(x+4)$ przesuwa się o $4$ w lewo, nie w prawo.', 'B': 'Dodanie do argumentu przesuwa wykres poziomo, nie pionowo.', 'C': 'Dodanie do argumentu przesuwa wykres poziomo, nie pionowo.'},
   hint=['$g(x)=f(x+4)$ to przesunięcie wykresu wzdłuż osi $Ox$.', 'Przesunięcie o wektor $[-4,0]$.'],
   rozwiazanie='Wierzchołek $(2,-5)$ przesunięty o $4$ w lewo: $(-2,-5)$.')

W14 = 'Ciąg $(a_n)$ jest określony następująco:\n$$\\begin{cases}a_1=-3\\\\ a_{n+1}=a_n+4\\end{cases}\\quad\\text{dla każdej liczby naturalnej } n\\ge1.$$'
tw('14.1', 'wybor', 1, WYB + '\n\nPiąty wyraz ciągu $(a_n)$ jest równy', wstep=W14,
   opcje={'A': '$9$', 'B': '$13$', 'C': '$17$', 'D': '$(-19)$'}, poprawna='B',
   bledy={'A': 'To czwarty wyraz: od $a_1$ do $a_5$ dodajemy $4$ cztery razy.', 'C': 'Od $a_1$ do $a_5$ są cztery kroki, nie pięć.', 'D': 'Każdy kolejny wyraz powstaje przez dodanie $4$, a nie odjęcie.'},
   hint=['Wypisz kolejne wyrazy: $a_2=a_1+4$, …', '$a_5=a_1+4\\cdot4$.'],
   rozwiazanie='$-3,\\ 1,\\ 5,\\ 9,\\ 13$; $a_5=13$.')

tw('14.2', 'pf', 1, PF, wstep=W14,
   stwierdzenia=['Ciąg $(a_n)$ jest arytmetyczny.', 'Ciąg $(a_n)$ jest malejący.'], poprawna='PF',
   bledy_pf={'1': 'Różnica kolejnych wyrazów jest stała: $a_{n+1}-a_n=4$.', '2': 'Każdy kolejny wyraz jest o $4$ większy, więc ciąg rośnie.'},
   hint=['Policz różnicę $a_{n+1}-a_n$.', 'Stała różnica dodatnia: ciąg arytmetyczny rosnący.'],
   rozwiazanie='$a_{n+1}-a_n=4$ – ciąg arytmetyczny (P) i rosnący, więc nie malejący (F).')

tw('15', 'otwarte', 2, 'Czterowyrazowy ciąg $(4,\\ a_2,\\ a_3,\\ a_4)$ jest arytmetyczny. Suma wszystkich wyrazów tego ciągu jest równa $46$.\n\n**Oblicz drugi wyraz tego ciągu.** ' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $a_2=9$.'}, {'pkt': 1, 'kryterium': 'Równanie z jedną niewiadomą, np. $\\frac{4+a_4}{2}\\cdot4=46$ albo $2(8+3r)=46$.'}],
   odpowiedz='$a_2=9$', hint=['$S_4=\\frac{a_1+a_4}{2}\\cdot4$.', 'Z $S_4=46$ wyznacz $a_4=19$, potem $r$.'],
   rozwiazanie='$\\frac{4+a_4}2\\cdot4=46\\Rightarrow a_4=19$, $3r=15$, $r=5$, $a_2=9$.')

tw('16', 'wybor', 1, 'Pięciowyrazowy ciąg $(a_1,\\ a_2,\\ 3,\\ a_4,\\ a_5)$ jest geometryczny.\n\n' + WYB + '\n\nIloczyn $a_1\\cdot a_2\\cdot3\\cdot a_4\\cdot a_5$ jest równy',
   opcje={'A': '$3$', 'B': '$81$', 'C': '$243$', 'D': '$729$'}, poprawna='C',
   bledy={'B': 'W iloczynie jest pięć czynników: $a_1a_5=a_2a_4=9$ oraz środkowy wyraz $3$.', 'D': '$a_1a_5\\cdot a_2a_4\\cdot3=9\\cdot9\\cdot3$.', 'A': 'Iloczyny wyrazów symetrycznych to kwadrat środkowego wyrazu, a nie $1$.'},
   hint=['W ciągu geometrycznym $a_1a_5=a_2a_4=a_3^2$.', 'Iloczyn to $a_3^5$.'],
   rozwiazanie='$a_1a_5=a_2a_4=9$, iloczyn $=9\\cdot9\\cdot3=243=3^5$.')

tw('17', 'wybor', 1, 'Dany jest trójkąt prostokątny o takim kącie $\\alpha$, że $\\sin\\alpha=\\frac13$. Przeciwprostokątna tego trójkąta ma długość $9$.\n\n' + WYB + '\n\nKrótsza przyprostokątna tego trójkąta ma długość',
   opcje={'A': '$1$', 'B': '$3$', 'C': '$6$', 'D': '$6\\sqrt2$'}, poprawna='B',
   bledy={'A': '$\\sin\\alpha$ to stosunek przyprostokątnej do przeciwprostokątnej: mnożymy $9\\cdot\\frac13$.', 'D': 'To dłuższa przyprostokątna: $\\sqrt{81-9}=6\\sqrt2$.', 'C': 'Przyprostokątna przeciwległa do $\\alpha$: $9\\cdot\\frac13=3$.'},
   hint=['$\\sin\\alpha=\\frac{\\text{przyprostokątna naprzeciw }\\alpha}{\\text{przeciwprostokątna}}$.', 'Druga przyprostokątna: $\\sqrt{81-9}=6\\sqrt2>3$.'],
   rozwiazanie='Przyprostokątna naprzeciw $\\alpha$: $9\\cdot\\frac13=3$; druga: $6\\sqrt2$. Krótsza: $3$.')

tw('18', 'wybor', 1, 'Punkty $A$, $B$, $C$ oraz $D$ leżą na okręgu o środku w punkcie $S$. Odcinek $BD$ jest średnicą tego okręgu oraz $|\\sphericalangle ABD|=24^\\circ$. Punkt $D$ leży na krótszym łuku $CA$ (zobacz rysunek).\n\n' + WYB + '\n\nMiara kąta ostrego $BCA$ jest równa', rysunek=g18(),
   opcje={'A': '$24^\\circ$', 'B': '$48^\\circ$', 'C': '$66^\\circ$', 'D': '$114^\\circ$'}, poprawna='C',
   bledy={'A': 'Kąt $BCA$ jest oparty na łuku $AB$, a kąt $ABD$ – na łuku $AD$.', 'B': '$48^\\circ$ to kąt środkowy $ASD$ oparty na łuku $AD$.', 'D': 'Szukany kąt jest ostry; $114^\\circ=180^\\circ-66^\\circ$.'},
   hint=['Kąt wpisany oparty na średnicy jest prosty: $|\\sphericalangle BAD|=90^\\circ$.', 'Kąty $BCA$ i $BDA$ są wpisane i oparte na tym samym łuku $AB$.'],
   rozwiazanie='$|\\sphericalangle BDA|=180^\\circ-90^\\circ-24^\\circ=66^\\circ=|\\sphericalangle BCA|$.')

tw('19', 'wybor', 1, 'Ramiona kąta o wierzchołku w punkcie $A$ przecięto dwiema prostymi równoległymi $k$ oraz $l$. Prosta $k$ przecina ramiona tego kąta w punktach $B$ oraz $C$. Prosta $l$ przecina ramiona tego kąta w punktach $D$ oraz $E$. Punkty $B$ oraz $D$ leżą na jednym ramieniu tego kąta, a punkty $C$ oraz $E$ leżą na drugim ramieniu tego kąta. Ponadto $|AB|=4$, $|BC|=3$ oraz $|BD|=6$ (zobacz rysunek).\n\n' + WYB + '\n\nDługość odcinka $DE$ jest równa', rysunek=g19(),
   opcje={'A': '$\\tfrac92$', 'B': '$6$', 'C': '$\\tfrac{15}{2}$', 'D': '$\\tfrac{40}{3}$'}, poprawna='C',
   bledy={'A': 'W proporcji bierz całe ramię $|AD|=4+6=10$, a nie odcinek $|BD|$.', 'D': 'Odwrócona proporcja: $\\frac{|DE|}{|BC|}=\\frac{|AD|}{|AB|}$.', 'B': 'Twierdzenie Talesa: $|DE|=|BC|\\cdot\\frac{|AD|}{|AB|}$.'},
   hint=['Trójkąty $ABC$ i $ADE$ są podobne (proste równoległe).', '$\\frac{|DE|}{|BC|}=\\frac{|AD|}{|AB|}=\\frac{10}{4}$.'],
   rozwiazanie='$|DE|=3\\cdot\\frac{10}{4}=\\frac{15}2$.')

tw('20', 'otwarte', 2, 'W trójkącie ostrokątnym $ABC$ punkt $D$ leży na boku $BC$, a punkt $E$ leży na boku $AB$. Odcinek $CE$ jest środkową trójkąta $ABC$, a odcinek $AD$ jest wysokością tego trójkąta. Ponadto odcinki $DC$ oraz $DE$ mają równe długości (zobacz rysunek).\n\n**Wykaż, że $|\\sphericalangle ABC|=2\\cdot|\\sphericalangle BCE|$.**', rysunek=g20(),
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'},
            {'pkt': 1, 'kryterium': 'Zauważenie, że $|DE|=|EB|$ (środek przeciwprostokątnej trójkąta $ADB$), albo że $|\\sphericalangle EDB|=2\\cdot|\\sphericalangle DCE|$ (kąt zewnętrzny trójkąta $DCE$).'}],
   odpowiedz='dowód', hint=['Trójkąt $ADB$ jest prostokątny, a $E$ to środek jego przeciwprostokątnej $AB$.', 'Trójkąt $DCE$ jest równoramienny; kąt $EDB$ jest jego kątem zewnętrznym.'],
   rozwiazanie='$E$ jest środkiem przeciwprostokątnej trójkąta prostokątnego $ADB$, więc $|DE|=|EB|$ i $|\\sphericalangle EDB|=|\\sphericalangle ABC|$. Z $|DC|=|DE|$: $|\\sphericalangle DCE|=|\\sphericalangle DEC|=\\gamma$, a kąt zewnętrzny $EDB=2\\gamma$. Zatem $|\\sphericalangle ABC|=2|\\sphericalangle BCE|$.')

tw('21', 'wybor', 1, 'Kąt o mierze $\\alpha$ jest rozwarty oraz $\\sin\\alpha=\\frac{5}{13}$.\n\n' + WYB + '\n\nCosinus kąta o mierze $\\alpha$ jest równy',
   opcje={'A': '$\\left(-\\tfrac{12}{13}\\right)$', 'B': '$\\left(-\\tfrac{5}{12}\\right)$', 'C': '$\\tfrac{5}{12}$', 'D': '$\\tfrac{12}{13}$'}, poprawna='A',
   bledy={'B': '$-\\frac5{12}$ to tangens, a nie cosinus.', 'C': 'To tangens kąta ostrego; szukamy cosinusa kąta rozwartego.', 'D': 'Kąt rozwarty ma ujemny cosinus.'},
   hint=['$\\sin^2\\alpha+\\cos^2\\alpha=1$.', 'Dla kąta rozwartego $\\cos\\alpha<0$.'],
   rozwiazanie='$\\cos^2\\alpha=1-\\frac{25}{169}=\\frac{144}{169}$, $\\cos\\alpha=-\\frac{12}{13}$.')

tw('22', 'otwarte', 3, 'W kartezjańskim układzie współrzędnych $(x,y)$ dany jest równoległobok $ABCD$, w którym $D=(5,11)$. Bok $AB$ tego równoległoboku zawiera się w prostej o równaniu $y=x+2$, a bok $AD$ zawiera się w prostej o równaniu $y=3x-4$. Punkt $K=(6,8)$ jest środkiem odcinka $AB$. Przekątne równoległoboku $ABCD$ przecinają się w punkcie $S$.\n\n**Oblicz współrzędne punktu $S$.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $S=(7,11)$.'}, {'pkt': 2, 'kryterium': 'Obliczenie współrzędnych punktu $B=(9,11)$.'}, {'pkt': 1, 'kryterium': 'Obliczenie współrzędnych punktu $A=(3,5)$.'}],
   odpowiedz='$S=(7,11)$', hint=['$A$ to punkt wspólny prostych $AB$ i $AD$.', '$B=2K-A$, a $S$ jest środkiem przekątnej $BD$.'],
   rozwiazanie='$x+2=3x-4\\Rightarrow A=(3,5)$. $B=(2\\cdot6-3,\\ 2\\cdot8-5)=(9,11)$. $S=\\left(\\frac{9+5}2,\\frac{11+11}2\\right)=(7,11)$.')

tw('23', 'wybor', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ punkty $A=(-2,3)$ oraz $B=(4,-5)$ są kolejnymi wierzchołkami kwadratu $ABCD$.\n\n' + WYB + '\n\nObwód kwadratu $ABCD$ jest równy',
   opcje={'A': '$10$', 'B': '$20\\sqrt2$', 'C': '$40$', 'D': '$100$'}, poprawna='C',
   bledy={'A': '$10$ to długość boku, a nie obwód.', 'B': 'Odcinek $AB$ jest bokiem, a nie przekątną kwadratu.', 'D': '$100$ to pole kwadratu.'},
   hint=['Kolejne wierzchołki wyznaczają bok kwadratu.', '$|AB|=\\sqrt{6^2+8^2}$.'],
   rozwiazanie='$|AB|=\\sqrt{36+64}=10$, obwód $40$.')

tw('24', 'wybor', 1, 'W kartezjańskim układzie współrzędnych $(x,y)$ odcinek o końcach $A=(-1,2)$ oraz $B=(3,-4)$ jest średnicą okręgu $\\mathcal{O}$.\n\n' + WYB + '\n\nOkrąg $\\mathcal{O}$ jest określony równaniem',
   opcje={'A': '$(x+1)^2+(y-2)^2=52$', 'B': '$(x+1)^2+(y-1)^2=13$', 'C': '$(x-1)^2+(y+1)^2=13$', 'D': '$(x-1)^2+(y+1)^2=52$'}, poprawna='C',
   bledy={'A': 'Środkiem okręgu jest środek średnicy, a nie punkt $A$; po prawej stronie jest kwadrat promienia, nie średnicy.', 'B': 'Znaki: środek $(1,-1)$ daje $(x-1)^2+(y+1)^2$.', 'D': '$52=|AB|^2$ to kwadrat średnicy; $r^2=\\frac{52}{4}=13$.'},
   hint=['Środek okręgu to środek odcinka $AB$.', '$r=\\frac12|AB|$, a w równaniu jest $r^2$.'],
   rozwiazanie='$S=(1,-1)$, $|AB|^2=16+36=52$, $r^2=13$: $(x-1)^2+(y+1)^2=13$.')

tw('25', 'wybor', 1, 'W ostrosłupie prawidłowym czworokątnym krawędź podstawy ma długość $8$, a krawędź boczna ma długość $9$.\n\n' + WYB + '\n\nWysokość tego ostrosłupa jest równa',
   opcje={'A': '$\\sqrt{17}$', 'B': '$\\sqrt{65}$', 'C': '$7$', 'D': '$\\sqrt{113}$'}, poprawna='C',
   bledy={'A': 'Odjęto kwadrat krawędzi podstawy; potrzebna jest połowa przekątnej podstawy $4\\sqrt2$.', 'B': '$\\sqrt{81-16}$ to wysokość ściany bocznej, a nie ostrosłupa.', 'D': 'Wysokość jest przyprostokątną: kwadraty się odejmuje.'},
   hint=['Spodek wysokości to środek kwadratu; trójkąt: wysokość, połowa przekątnej, krawędź boczna.', 'Połowa przekątnej: $4\\sqrt2$.'],
   rozwiazanie='$H^2=9^2-(4\\sqrt2)^2=81-32=49$, $H=7$.')

tw('26', 'pf', 1, PF, wstep='Tworząca stożka o promieniu podstawy $2\\sqrt3$ ma długość $4$.',
   stwierdzenia=['Wysokość tego stożka jest równa $2$.', 'Kąt rozwarcia tego stożka ma miarę $60^\\circ$.'], poprawna='PF',
   bledy_pf={'1': '$H=\\sqrt{4^2-(2\\sqrt3)^2}=\\sqrt{16-12}=2$.', '2': 'Połowa kąta rozwarcia: $\\sin\\beta=\\frac{2\\sqrt3}{4}=\\frac{\\sqrt3}{2}$, czyli $\\beta=60^\\circ$; cały kąt ma $120^\\circ$.'},
   hint=['Promień, wysokość i tworząca tworzą trójkąt prostokątny.', 'Kąt rozwarcia to podwojony kąt między wysokością a tworzącą.'],
   rozwiazanie='$H=2$ (P). $\\sin\\beta=\\frac{\\sqrt3}2$, $\\beta=60^\\circ$, kąt rozwarcia $120^\\circ$ (F).')

tw('27', 'otwarte', 4, 'Odcinek $AD$ jest wysokością walca, a odcinek $AB$ jest średnicą podstawy walca. Odcinek $BD$ ma długość $8$. Miara kąta $ABD$ jest równa $60^\\circ$ (zobacz rysunek).\n\n**Oblicz objętość i pole powierzchni całkowitej tego walca.** ' + Z, rysunek=g27(),
   schemat=[{'pkt': 4, 'kryterium': 'Poprawne wyniki: $V=16\\sqrt3\\pi$ oraz $P_c=8\\pi+16\\sqrt3\\pi$.'},
            {'pkt': 3, 'kryterium': 'Obliczenie objętości albo pola powierzchni całkowitej.'},
            {'pkt': 2, 'kryterium': 'Obliczenie promienia $r=2$ oraz wysokości $H=4\\sqrt3$.'},
            {'pkt': 1, 'kryterium': 'Obliczenie $|AB|=4$ (lub $r=2$) albo $H=4\\sqrt3$.'}],
   odpowiedz='$V=16\\sqrt3\\pi$, $P_c=8\\pi+16\\sqrt3\\pi$', hint=['Trójkąt $ABD$ jest prostokątny (kąt przy $A$): $|AB|=8\\cos60^\\circ$, $|AD|=8\\sin60^\\circ$.', '$r=\\frac{|AB|}2$; $V=\\pi r^2H$, $P_c=2\\pi r^2+2\\pi rH$.'],
   rozwiazanie='$|AB|=4$, $r=2$, $H=4\\sqrt3$. $V=\\pi\\cdot4\\cdot4\\sqrt3=16\\sqrt3\\pi$, $P_c=8\\pi+2\\pi\\cdot2\\cdot4\\sqrt3=8\\pi+16\\sqrt3\\pi$.')

tw('28', 'wybor', 1, WYB + '\n\nWszystkich liczb naturalnych czterocyfrowych nieparzystych, w których zapisie dziesiętnym cyfry tysięcy i jedności są równe, jest',
   opcje={'A': '$450$', 'B': '$500$', 'C': '$900$', 'D': '$1000$'}, poprawna='B',
   bledy={'C': 'To liczba wszystkich takich liczb czterocyfrowych; nieparzystość ogranicza cyfrę jedności (i tysięcy) do $1,3,5,7,9$.', 'D': 'Cyfra jedności jest wyznaczona przez cyfrę tysięcy – nie wybieramy jej osobno.'},
   hint=['Cyfra jedności musi być nieparzysta, a cyfra tysięcy jest jej równa.', 'Cyfra tysięcy: $5$ możliwości, setek i dziesiątek: po $10$.'],
   rozwiazanie='$5\\cdot10\\cdot10\\cdot1=500$.')

tw('29', 'wybor', 1, 'W szkole są dwie klasy maturalne. W pierwszej z nich jest dwa razy więcej uczniów niż w drugiej. Średnia ocen z próbnej matury w pierwszej klasie jest równa $3$, a w drugiej klasie jest równa $4{,}5$.\n\n' + WYB + '\n\nŚrednia ocen z próbnej matury wszystkich uczniów obu klas jest równa',
   opcje={'A': '$3{,}25$', 'B': '$3{,}5$', 'C': '$3{,}75$', 'D': '$4$'}, poprawna='B',
   bledy={'C': 'Średnia średnich pomija liczebności klas.', 'D': 'Wagi odwrócone: liczniejsza jest klasa ze średnią $3$.'},
   hint=['To średnia ważona: wagi to liczby uczniów $2n$ i $n$.', '$\\frac{2n\\cdot3+n\\cdot4{,}5}{3n}$.'],
   rozwiazanie='$\\frac{6+4{,}5}{3}=3{,}5$.')

tw('30', 'wybor', 1, 'Na diagramie przedstawiono wyniki sprawdzianu z matematyki w pewnej klasie maturalnej. Na osi poziomej podano oceny, które uzyskali uczniowie tej klasy, a na osi pionowej podano liczbę uczniów, którzy otrzymali daną ocenę.\n\n' + WYB + '\n\nMediana ocen uzyskanych z tego sprawdzianu przez uczniów tej klasy jest równa',
   rysunek=bar_chart([1, 3, 7, 6, 4, 1], ['1', '2', '3', '4', '5', '6'], 8, xtitle='ocena', ytitle='liczba|uczniów'),
   opcje={'A': '$3$', 'B': '$3{,}5$', 'C': '$4$', 'D': '$6$'}, poprawna='B',
   bledy={'A': 'Uczniów jest $22$ – parzysta liczba; mediana to średnia $11.$ i $12.$ oceny: $3$ i $4$.', 'C': 'Uczniów jest $22$; mediana to średnia $11.$ i $12.$ wyniku po uporządkowaniu.', 'D': 'Mediana dotyczy ocen, a nie liczby uczniów na diagramie.'},
   hint=['Policz wszystkich uczniów i uporządkuj oceny rosnąco.', 'Przy $22$ wynikach mediana to średnia $11.$ i $12.$ wyniku.'],
   rozwiazanie='Uczniów: $22$. Narastająco: $1,4,11,17,21,22$. $11.$ ocena to $3$, $12.$ to $4$; mediana $3{,}5$.')

tw('31', 'otwarte', 2, 'Dany jest sześcioelementowy zbiór $K=\\{1,2,3,4,5,6\\}$. Ze zbioru $K$ losujemy bez zwracania kolejno dwa razy po jednej liczbie i zapisujemy je w kolejności losowania.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że liczba wylosowana za pierwszym razem będzie nieparzysta i jednocześnie iloczyn obu wylosowanych liczb będzie większy od $10$.** ' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $P(A)=\\frac15$.'}, {'pkt': 1, 'kryterium': 'Obliczenie $|\\Omega|=30$ albo wypisanie zdarzeń sprzyjających ($|A|=6$).'}],
   odpowiedz='$P(A)=\\frac15$', hint=['$|\\Omega|=6\\cdot5$ (bez zwracania, z kolejnością).', 'Sprawdź pierwsze liczby $1,3,5$ po kolei i wypisz pary z iloczynem $>10$.'],
   rozwiazanie='$|\\Omega|=30$. $A=\\{(3,4),(3,5),(3,6),(5,3),(5,4),(5,6)\\}$, $|A|=6$, $P(A)=\\frac6{30}=\\frac15$.')

tw('32', 'otwarte', 3, 'Dany jest kwadrat $ABCD$ o boku długości $6$. Rozważamy wszystkie trójkąty $DEF$ spełniające jednocześnie warunki: punkt $E$ leży na boku $AB$, punkt $F$ leży na boku $BC$ kwadratu $ABCD$ oraz $|CF|=\\frac13\\cdot|EB|=x$, gdzie $x\\in(0,2)$ (zobacz rysunek).\n\nNiech $P(x)$ oznacza pole trójkąta $DEF$ w zależności od długości $x$ odcinka $CF$.\n\n**Wyznacz wzór funkcji $P$ zmiennej $x$, gdzie $x\\in(0,2)$. Oblicz długość $x$ odcinka $CF$, dla której pole trójkąta $DEF$ jest najmniejsze, i oblicz to najmniejsze pole.** ' + Z, rysunek=g32(),
   schemat=[{'pkt': 3, 'kryterium': 'Poprawne wyniki: $x=1$ oraz najmniejsze pole $\\frac{33}{2}$.'},
            {'pkt': 2, 'kryterium': 'Wzór funkcji: $P(x)=\\frac32x^2-3x+18$.'},
            {'pkt': 1, 'kryterium': 'Zapisanie pól trójkątów $DAE$, $EBF$, $FCD$ w zależności od $x$.'}],
   odpowiedz='$P(x)=\\frac32x^2-3x+18$; $x=1$, $P_{\\min}=\\frac{33}{2}$', hint=['Pole $DEF$ = pole kwadratu minus pola trzech trójkątów prostokątnych.', '$|AE|=6-3x$, $|BF|=6-x$; potem wierzchołek paraboli.'],
   rozwiazanie='$P=36-\\frac12\\cdot6(6-3x)-\\frac12\\cdot3x(6-x)-\\frac12\\cdot6x=\\frac32x^2-3x+18$. Wierzchołek $x=1\\in(0,2)$, $P(1)=\\frac{33}2$.')

# ---------- kontrola rachunków ----------
assert (-5 + 2) / -3 == 1 and 2 ** 10 / 2 ** -6 == 4 ** 8 and math.isclose(math.log(27 ** .25, 3), .75)
assert all(x ** 3 + 4 * x * x + 4 * x == x * (x + 2) ** 2 for x in range(-5, 6)) and (5 ** 3 + 5 ** 4 + 5 ** 5) % 31 == 0
assert all(x ** 4 - (x ** 3 - 2) * (x + 3) == -3 * x ** 3 + 2 * x + 6 for x in range(-5, 6))
assert all((-3 * (x + 4) * (x - 1) > 0) == (-4 < x < 1) for x in [i / 2 for i in range(-12, 8)])
assert all(2 * x * (2 * x + 3) == (x - 2) * (x + 1) for x in (Fr(-2), Fr(-1, 3)))
assert 72 + 168 == 240 and 2 * (72 + 12) == 168 and 27 - 3 * 13 + 12 == 0 and -3 + 4 * 4 == 13
assert (4 + 19) / 2 * 4 == 46 and 4 + 5 == 9 and 3 ** 5 == 243 and math.isclose(math.sqrt(81 - 9), 6 * math.sqrt(2))
assert 180 - 90 - 24 == 66 and Fr(3) * Fr(10, 4) == Fr(15, 2) and math.isclose((1 - (5 / 13) ** 2) ** .5, 12 / 13)
assert (3, 5) == (3, 3 + 2) and 3 * 3 - 4 == 5 and (2 * 6 - 3, 2 * 8 - 5) == (9, 11) and 11 == 9 + 2 and 11 == 3 * 5 - 4
assert math.hypot(6, 8) == 10 and (16 + 36) / 4 == 13 and 81 - 32 == 49 and 16 - 12 == 4
assert math.isclose(8 * math.cos(math.pi / 3), 4) and 5 * 10 * 10 == 500 and (2 * 3 + 4.5) / 3 == 3.5
vals = [1] * 1 + [2] * 3 + [3] * 7 + [4] * 6 + [5] * 4 + [6] * 1; assert len(vals) == 22 and (vals[10] + vals[11]) / 2 == 3.5
pairs = [(a, b) for a in range(1, 7) for b in range(1, 7) if a != b]; assert len(pairs) == 30 and len([p for p in pairs if p[0] % 2 and p[0] * p[1] > 10]) == 6
Px = lambda x: 36 - 3 * (6 - 3 * x) - 1.5 * x * (6 - x) - 3 * x; assert all(math.isclose(Px(x), 1.5 * x * x - 3 * x + 18) for x in (0.3, 1, 1.7)) and Px(1) == 16.5
f12 = lambda x: -x - 3 if x < -2 else (x + 1 if x <= 2 else -2 * x + 7)
assert [f12(x) for x in (-3, -1, 3.5)] == [0, 0, 0] and max(f12(x / 100) for x in range(-500, 500)) == 3 == f12(2)

doc['tasks'] = [t for t in doc['tasks'] if not t.get('blizniak_od')] + B
json.dump(doc, open(FP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# indeks bazy (content.json): wiersze bliźniaków, jak dla wcześniejszych paczek
cp = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'content.json'); core = json.load(open(cp, encoding='utf-8'))
K = core['indeks']['kol']; W = [w for w in core['indeks']['wiersze'] if not (w[0].startswith(ARK + '-') and w[0].endswith('-B'))]
for t in B:
    r = [None] * len(K); r[K.index('id')] = t['id']; r[K.index('poziom')] = 'PP'; r[K.index('zrodlo')] = 'bliźniacze Q Matura (do matury PP, czerwiec 2026)'
    r[K.index('nr')] = t['nr']; r[K.index('pkt')] = t['pkt']; r[K.index('typ')] = 'o' if t['typ'] == 'otwarte' else 'z'; r[K.index('wym')] = t['wym_szczegolowe']
    r[K.index('w_aplikacji')] = 1; r[K.index('stara_numeracja')] = 0; W.append(r)
core['indeks']['wiersze'] = W; json.dump(core, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(ARK, '+', len(B), 'bliźniaków')
