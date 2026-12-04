#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do testu diagnostycznego PR marzec 2021 (formuła 2015) → dopisywane do PR-2021-03S.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from math import comb
from fractions import Fraction as Fr
from wspolne import Blizniaki, luka
from rysunki import Graph

B = Blizniaki('PR-2021-03S', 'test diagnostyczny PR formuła 2015, marzec 2021')
tw = B.tw


def fig15():
    g = Graph(-4, 4, -2, 4, u=32); f = lambda x: 27 / x ** 4
    g.fn(f, 1.6, 4); g.fn(f, -4, -1.6); a = 2.4; A_, B_, C = (a, f(a)), (-a, f(a)), (0, -1)
    g.poly([g.P(*A_), g.P(*B_), g.P(*C)])
    for p, n_, dx, dy in ((A_, 'A', 8, -6), (B_, 'B', -8, -6), (C, 'C', 10, 10)):
        q = g.P(*p); g.text((q[0] + dx, q[1] + dy), n_)
    return g.svg()


tw('1', 1, 'Liczba $\\log_325$ jest równa',
   opcje={'A': '$\\frac1{\\log_59}$', 'B': '$\\log_59$', 'C': '$\\frac1{\\log_5\\sqrt3}$', 'D': '$\\log_5\\sqrt3$'}, poprawna='C',
   bledy={'A': '$\\frac1{\\log_59}=\\log_95=\\frac12\\log_35$, a $\\log_325=2\\log_35$.', 'B': '$\\log_ab=\\frac1{\\log_ba}$ – zamiana podstawy odwraca liczbę.', 'D': 'To odwrotność poprawnej odpowiedzi.'},
   hint=['$\\log_325=\\frac{\\log_525}{\\log_53}=\\frac2{\\log_53}$.', '$\\frac2{\\log_53}=\\frac1{\\frac12\\log_53}$.'], rozwiazanie='$\\log_325=\\frac2{\\log_53}=\\frac1{\\log_5\\sqrt3}$.')
tw('2', 1, 'W pierwszej urnie jest $10$ kul: $6$ białych i $4$ czarne, w drugiej – $8$ kul: $3$ białe i $5$ czarnych. Wylosowanie każdej z urn jest jednakowo prawdopodobne. Wylosowano urnę i wyciągnięto z niej kulę – okazała się czarna. Prawdopodobieństwo, że pochodziła z pierwszej urny, jest równe',
   opcje={'A': '$\\frac4{18}$', 'B': '$\\frac{25}{41}$', 'C': '$\\frac{16}{41}$', 'D': '$\\frac9{18}$'}, poprawna='C',
   bledy={'A': 'Urn nie można łączyć w jedną – mają różne liczby kul.', 'B': 'To prawdopodobieństwo, że kula pochodziła z drugiej urny.', 'D': 'Potrzebny jest wzór Bayesa.'},
   hint=['$P(C)=\\frac12\\cdot\\frac4{10}+\\frac12\\cdot\\frac58$.', '$P(U_1|C)=\\frac{\\frac12\\cdot\\frac4{10}}{P(C)}$.'], rozwiazanie='$P(C)=\\frac{16}{80}+\\frac{25}{80}=\\frac{41}{80}$, $P(U_1|C)=\\frac{16}{41}$.')
tw('3', 1, 'Prosta $y=-\\frac19x+2$ jest prostopadła do stycznej do wykresu funkcji $f(x)=x^3-3x^2+2$ w punkcie',
   opcje={'A': '$(0,2)$', 'B': '$(1,0)$', 'C': '$(2,-2)$', 'D': '$(3,2)$'}, poprawna='D',
   bledy={'A': '$f\'(0)=0$ – styczna pozioma.', 'B': '$f\'(1)=-3\\ne9$.', 'C': '$f\'(2)=0$ – styczna pozioma.'},
   hint=['Prostopadła do prostej o współczynniku $-\\frac19$ ma współczynnik $9$.', '$f\'(x)=3x^2-6x=9\\iff x^2-2x-3=0$.'], rozwiazanie='$x=3$ lub $x=-1$; wśród odpowiedzi jest $(3,f(3))=(3,2)$.')
tw('4', 1, 'Liczba $x$ jest sumą nieskończonego ciągu geometrycznego o pierwszym wyrazie $1$ i ilorazie $\\frac1{\\sqrt2}$, a $y$ – sumą nieskończonego ciągu geometrycznego o pierwszym wyrazie $1$ i ilorazie $\\left(-\\frac1{\\sqrt2}\\right)$. Liczba $x-y$ jest równa',
   opcje={'A': '$0$', 'B': '$2\\sqrt2$', 'C': '$\\frac{2}{\\sqrt2-1}$', 'D': '$2$'}, poprawna='B',
   bledy={'A': 'W drugim szeregu co drugi wyraz jest ujemny – sumy są różne.', 'C': 'Sprawdź odejmowanie: $x-y=\\sqrt2\\cdot\\frac{(\\sqrt2+1)-(\\sqrt2-1)}{1}$.', 'D': 'Zgubiony czynnik $\\sqrt2$.'},
   hint=['$x=\\frac{\\sqrt2}{\\sqrt2-1}$, $y=\\frac{\\sqrt2}{\\sqrt2+1}$.', 'Wspólny mianownik: $(\\sqrt2)^2-1=1$.'], rozwiazanie='$x-y=\\sqrt2\\cdot2=2\\sqrt2$.')
tw('5', 2, '**Oblicz, ile jest liczb dziewięciocyfrowych takich, że suma cyfr w każdej z nich jest równa $12$ i żadna cyfra nie jest zerem.** Wpisz kolejno cyfrę setek, dziesiątek i jedności wyniku.',
   luki=[luka('Cyfry setek, dziesiątek, jedności:', '165', '165')], schemat=[{'pkt': 2, 'kryterium': 'Poprawne cyfry: $1$, $6$, $5$.'}],
   hint=['Nadwyżka ponad dziewięć jedynek wynosi $3$.', 'Jedna czwórka ($9$), trójka i dwójka ($9\\cdot8$), trzy dwójki ($\\binom93$).'], rozwiazanie='$9+72+84=165$.')
tw('6', 3, '**Wykaż, że** dla każdej liczby rzeczywistej $x\\gt2$ i każdej liczby rzeczywistej $y$ prawdziwa jest nierówność $$2x^2-4xy+4y^2-x-2\\gt0 .$$',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie: $(2y-x)^2+(x-2)(x+1)\\gt0$ z uzasadnieniem.'}, {'pkt': 2, 'kryterium': 'Postać $(2y-x)^2+x^2-x-2$.'}, {'pkt': 1, 'kryterium': 'Wyodrębnienie kwadratu albo trójmian zmiennej $y$.'}],
   odpowiedz='dowód', hint=['$4y^2-4xy+x^2=(2y-x)^2$.', 'Reszta: $x^2-x-2=(x-2)(x+1)$.'], rozwiazanie='$2x^2-4xy+4y^2-x-2=(2y-x)^2+(x-2)(x+1)$; dla $x\\gt2$ drugi składnik jest dodatni.')
tw('7', 4, '**Rozwiąż równanie** $$\\sin\\left(x-\\frac\\pi6\\right)\\cdot\\cos\\left(x-\\frac\\pi6\\right)=\\frac{\\sqrt3}4 .$$',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x=\\frac\\pi3+k\\pi$ lub $x=\\frac\\pi2+k\\pi$, $k\\in\\mathbb Z$.'}, {'pkt': 3, 'kryterium': 'Postać $\\sin\\left(2x-\\frac\\pi3\\right)=\\frac{\\sqrt3}2$ i jedna seria rozwiązań.'},
            {'pkt': 2, 'kryterium': 'Postać $\\sin\\left(2x-\\frac\\pi3\\right)=\\frac{\\sqrt3}2$.'}, {'pkt': 1, 'kryterium': 'Zastosowanie wzoru na $\\sin2\\alpha$.'}],
   odpowiedz='$x=\\frac\\pi3+k\\pi$ lub $x=\\frac\\pi2+k\\pi$', hint=['$\\sin\\alpha\\cos\\alpha=\\frac12\\sin2\\alpha$.', '$\\sin t=\\frac{\\sqrt3}2\\iff t=\\frac\\pi3+2k\\pi$ lub $t=\\frac{2\\pi}3+2k\\pi$.'],
   rozwiazanie='$2x-\\frac\\pi3=\\frac\\pi3+2k\\pi$ lub $2x-\\frac\\pi3=\\frac{2\\pi}3+2k\\pi$.')
tw('8', 4, 'Na przeciwprostokątnej $AB$ trójkąta prostokątnego $ABC$ zbudowano kwadrat $ABDE$. Stosunek pola trójkąta do pola kwadratu jest równy $k$.\n\n**Wykaż, że** iloczyn sinusów kątów ostrych tego trójkąta jest równy $2k$.',
   schemat=[{'pkt': 4, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 3, 'kryterium': '$\\sin\\alpha\\sin\\beta=\\frac{ab}{c^2}$ i $k=\\frac{ab}{2c^2}$.'}, {'pkt': 2, 'kryterium': 'Zapis $k=\\frac{ab}{2c^2}$.'}, {'pkt': 1, 'kryterium': '$\\sin\\alpha=\\frac ac$, $\\sin\\beta=\\frac bc$.'}],
   odpowiedz='dowód', hint=['$\\sin\\alpha=\\frac ac$, $\\sin\\beta=\\frac bc$.', 'Pole trójkąta $\\frac{ab}2$, pole kwadratu $c^2$.'], rozwiazanie='$\\sin\\alpha\\sin\\beta=\\frac{ab}{c^2}=2\\cdot\\frac{ab}{2c^2}=2k$.')
tw('9', 4, 'Czworokąt $ABCD$ jest wpisany w okrąg o promieniu $R=4$. Przekątna $BD$ ma długość $4\\sqrt3$. Kąty wewnętrzne $BAD$ i $ADC$ są ostre, a iloczyn sinusów wszystkich kątów wewnętrznych czworokąta jest równy $\\frac38$.\n\n**Oblicz miary kątów wewnętrznych tego czworokąta.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $60^\\circ$, $135^\\circ$, $120^\\circ$, $45^\\circ$ (kolejno $A$, $B$, $C$, $D$).'}, {'pkt': 3, 'kryterium': '$\\sin^2\\delta=\\frac12$.'}, {'pkt': 2, 'kryterium': '$\\alpha=60^\\circ$, $\\gamma=120^\\circ$.'}, {'pkt': 1, 'kryterium': 'Twierdzenie sinusów: $\\sin\\alpha=\\frac{\\sqrt3}2$.'}],
   odpowiedz='$|\\sphericalangle A|=60^\\circ$, $|\\sphericalangle B|=135^\\circ$, $|\\sphericalangle C|=120^\\circ$, $|\\sphericalangle D|=45^\\circ$', hint=['$\\sin\\sphericalangle A=\\frac{4\\sqrt3}{2\\cdot4}$.', 'Kąty przeciwległe mają równe sinusy.'],
   rozwiazanie='$\\alpha=60^\\circ$, $\\gamma=120^\\circ$; $\\frac34\\sin^2\\delta=\\frac38$, $\\delta=45^\\circ$, $\\beta=135^\\circ$.')
tw('10', 4, 'Reszty z dzielenia wielomianu $W(x)=x^4+bx^3+cx^2$ przez dwumiany $(x-1)$ i $(x-2)$ są odpowiednio równe $(-2)$ oraz $(-4)$.\n\n**Oblicz resztę z dzielenia wielomianu $W$ przez dwumian $(x+1)$.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $2$.'}, {'pkt': 3, 'kryterium': '$b=-2$, $c=-1$.'}, {'pkt': 2, 'kryterium': 'Układ $b+c=-3$, $2b+c=-5$.'}, {'pkt': 1, 'kryterium': 'Twierdzenie o reszcie.'}],
   odpowiedz='$2$', hint=['$W(1)=-2$, $W(2)=-4$.', 'Reszta z dzielenia przez $(x+1)$ to $W(-1)$.'], rozwiazanie='$b=-2$, $c=-1$; $W(-1)=1+2-1=2$.')
tw('11', 4, 'Dany jest graniastosłup prawidłowy trójkątny $ABCDEF$ (krawędź $CF$ jest boczna). Krawędź podstawy ma długość $8$, a wysokość graniastosłupa jest równa $6$.\n\n**Oblicz sinus kąta $AFB$.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac{4\\sqrt{21}}{25}$.'}, {'pkt': 3, 'kryterium': '$\\cos\\sphericalangle AFB=\\frac{17}{25}$.'}, {'pkt': 2, 'kryterium': '$|AF|=|BF|=10$.'}, {'pkt': 1, 'kryterium': 'Trójkąt $ABF$ równoramienny.'}],
   odpowiedz='$\\frac{4\\sqrt{21}}{25}$', hint=['$|AF|=\\sqrt{8^2+6^2}=10$.', 'Twierdzenie cosinusów w trójkącie $ABF$.'], rozwiazanie='$\\cos=\\frac{100+100-64}{200}=\\frac{17}{25}$, $\\sin=\\frac{\\sqrt{336}}{25}=\\frac{4\\sqrt{21}}{25}$.')
tw('12', 5, 'Czterowyrazowy ciąg $(a,b,c,d)$ jest rosnący i arytmetyczny. Kwadrat największego wyrazu jest równy podwojonej sumie kwadratów pozostałych wyrazów. Ponadto ciąg $(a+50,b,c)$ jest geometryczny.\n\n**Oblicz wyrazy ciągu $(a,b,c,d)$.**',
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $(-18,72,162,252)$ z odrzuceniem $b=0$.'}, {'pkt': 4, 'kryterium': '$r=90$.'}, {'pkt': 3, 'kryterium': 'Równanie $\\left(\\frac45r\\right)^2=\\left(50-\\frac r5\\right)\\frac95r$.'}, {'pkt': 2, 'kryterium': '$a=-\\frac r5$ lub $a=-r$.'}, {'pkt': 1, 'kryterium': 'Równanie $(a+3r)^2=2(a^2+(a+r)^2+(a+2r)^2)$.'}],
   odpowiedz='$(-18,\\ 72,\\ 162,\\ 252)$', hint=['$5a^2+6ar+r^2=0$, czyli $(5a+r)(a+r)=0$.', 'Przypadek $b=0$ odpada – ciąg geometryczny nie ma wyrazu zerowego w środku.'],
   rozwiazanie='$a=-\\frac r5$: $\\frac{16}{25}r^2=\\left(50-\\frac r5\\right)\\frac95r\\Rightarrow r=90$; $(32,72,162)$ ma iloraz $\\frac94$.')
tw('13', 5, 'Dany jest równoległobok, którego boki zawierają się w prostych $y=x+b$, $y=x+3b$, $y=b$, $y=3$, gdzie $b\\ne0$ i $b\\ne3$.\n\n**Wyznacz wszystkie wartości parametru $b$, dla których pole tego równoległoboku jest równe $4$.**',
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $b\\in\\left\\{1,\\ 2,\\ \\frac{3-\\sqrt{17}}2,\\ \\frac{3+\\sqrt{17}}2\\right\\}$.'}, {'pkt': 4, 'kryterium': 'Równanie $2|b|\\,|3-b|=4$ i jeden przypadek.'}, {'pkt': 3, 'kryterium': '$P=2|b|\\,|3-b|$.'}, {'pkt': 2, 'kryterium': 'Bok poziomy $2|b|$ i wysokość $|3-b|$.'}, {'pkt': 1, 'kryterium': 'Jeden wierzchołek.'}],
   odpowiedz='$b\\in\\left\\{1,\\ 2,\\ \\frac{3\\pm\\sqrt{17}}2\\right\\}$', hint=['Na prostej $y=3$ wierzchołki mają $x=3-b$ i $x=3-3b$.', 'Wysokość to odległość prostych $y=b$ i $y=3$.'],
   rozwiazanie='$|b(3-b)|=2$: $b^2-3b+2=0$ ($b=1,2$) lub $b^2-3b-2=0$ ($b=\\frac{3\\pm\\sqrt{17}}2$).')
tw('14', 5, '**Wyznacz wszystkie wartości parametru $a$, dla których równanie** $x^2-2ax+a^3-6a=0$ **ma dwa różne rozwiązania dodatnie.**',
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $a\\in(\\sqrt6,3)$.'}, {'pkt': 4, 'kryterium': 'Trzy warunki rozwiązane, błąd w części wspólnej.'}, {'pkt': 3, 'kryterium': '$\\Delta\\gt0\\iff a\\in(-\\infty,-2)\\cup(0,3)$ i jeden warunek Viète’a.'}, {'pkt': 2, 'kryterium': 'Rozwiązanie $\\Delta\\gt0$.'}, {'pkt': 1, 'kryterium': 'Zapis trzech warunków.'}],
   odpowiedz='$a\\in(\\sqrt6,3)$', hint=['$\\frac\\Delta4=a^2-a^3+6a=-a(a-3)(a+2)$.', '$x_1x_2=a(a^2-6)\\gt0$, $x_1+x_2=2a\\gt0$.'], rozwiazanie='$(0,3)\\cap(\\sqrt6,\\infty)=(\\sqrt6,3)$.')
tw('15', 6, 'Rozpatrujemy wszystkie trójkąty $ABC$, których wierzchołki $A$ i $B$ leżą na wykresie funkcji $f(x)=\\dfrac{27}{x^4}$ ($x\\ne0$), są położone symetrycznie względem osi $Oy$, a $C=(0,-1)$.\n\n**Oblicz współrzędne wierzchołków $A$ i $B$, dla których pole trójkąta $ABC$ jest najmniejsze. Oblicz to najmniejsze pole.**', rysunek=fig15(),
   schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik: $A=\\left(3,\\frac13\\right)$, $B=\\left(-3,\\frac13\\right)$, $P_{\\min}=4$.'}, {'pkt': 5, 'kryterium': 'Uzasadnienie minimum dla $a=3$.'}, {'pkt': 4, 'kryterium': 'Miejsce zerowe pochodnej i znak.'}, {'pkt': 3, 'kryterium': '$P\'(a)=\\frac{a^4-81}{a^4}$.'}, {'pkt': 2, 'kryterium': '$P(a)=\\frac{27}{a^3}+a$, $a\\gt0$.'}, {'pkt': 1, 'kryterium': 'Podstawa $2a$, wysokość $\\frac{27}{a^4}+1$.'}],
   odpowiedz='$A=\\left(3,\\frac13\\right)$, $B=\\left(-3,\\frac13\\right)$, $P_{\\min}=4$', hint=['$P(a)=\\frac12\\cdot2a\\left(\\frac{27}{a^4}+1\\right)$.', '$P\'(a)=1-\\frac{81}{a^4}$.'], rozwiazanie='$P$ maleje na $(0,3]$, rośnie na $[3,\\infty)$; $P(3)=1+3=4$.')

# ---------- kontrola ----------
assert math.isclose(math.log(25, 3), 1 / math.log(3 ** .5, 5))
assert Fr(1, 2) * Fr(4, 10) / (Fr(1, 2) * Fr(4, 10) + Fr(1, 2) * Fr(5, 8)) == Fr(16, 41)
fp = lambda x: 3 * x * x - 6 * x; f = lambda x: x ** 3 - 3 * x * x + 2
assert fp(3) == 9 and f(3) == 2 and fp(0) != 9 and fp(1) != 9 and fp(2) != 9 and f(0) == 2 and f(1) == 0 and f(2) == -2
x, y = 1 / (1 - 2 ** -.5), 1 / (1 + 2 ** -.5); assert math.isclose(x - y, 2 * 2 ** .5)
assert 9 + 72 + comb(9, 3) == 165
assert sum(1 for t in __import__('itertools').product(range(1, 5), repeat=9) if sum(t) == 12) == 165
g6 = lambda x, y: 2 * x * x - 4 * x * y + 4 * y * y - x - 2; assert all(g6(x, y) > 0 for x in [2 + i / 10 for i in range(1, 40)] for y in [j / 5 for j in range(-40, 40)])
f7 = lambda x: math.sin(x - math.pi / 6) * math.cos(x - math.pi / 6) - 3 ** .5 / 4; assert all(abs(f7(x)) < 1e-12 for x in (math.pi / 3, math.pi / 2, 4 * math.pi / 3))
a, b = 3.0, 5.0; c = math.hypot(a, b); assert math.isclose((a / c) * (b / c), 2 * (a * b / 2 / c ** 2))
assert math.isclose(4 * 3 ** .5 / 8, math.sin(math.radians(60))) and math.isclose(math.sin(math.radians(60)) ** 2 * math.sin(math.radians(45)) ** 2, 3 / 8)
W = lambda x: x ** 4 - 2 * x ** 3 - x * x; assert W(1) == -2 and W(2) == -4 and W(-1) == 2
cs = (200 - 64) / 200; assert math.isclose(cs, 17 / 25) and math.isclose(math.sqrt(1 - cs * cs), 4 * 21 ** .5 / 25)
s = (-18, 72, 162, 252); assert all(s[i + 1] - s[i] == 90 for i in range(3)) and s[3] ** 2 == 2 * sum(v * v for v in s[:3]) and 72 ** 2 == (s[0] + 50) * 162
for bb in (1, 2, (3 - 17 ** .5) / 2, (3 + 17 ** .5) / 2): assert math.isclose(2 * abs(bb) * abs(3 - bb), 4)
ok = lambda a: a * a - (a ** 3 - 6 * a) > 0 and a > 0 and a ** 3 - 6 * a > 0; assert all(ok(a) == (6 ** .5 < a < 3) for a in [i / 50 + .001 for i in range(-200, 250)])
P = lambda a: 27 / a ** 3 + a; assert math.isclose(P(3), 4) and min(P(.5 + i / 1000) for i in range(6000)) >= 4 - 1e-9 and 27 / 81 == 1 / 3

B.zapisz()
