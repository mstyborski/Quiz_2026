#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do testu diagnostycznego PR grudzień 2022 → dopisywane do PR-2022-12.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from math import comb
from wspolne import Blizniaki
from rysunki import Graph

B = Blizniaki('PR-2022-12', 'testu diagnostycznego PR, grudzień 2022')
tw = B.tw
Z = 'Zapisz obliczenia.'


def fig2():
    g = Graph(-1, 9, -1, 7, u=26); f = lambda x: abs(-x * x / 2 + 4 * x - 6)
    g.fn(f, -0.1, 8.4, n=300); g.text(g.P(4.6, 2.9), 'y = g(x)', italic=True)
    return g.svg()


tw('1', 2, '**Oblicz** $$\\frac{\\log_27\\cdot\\log_{49}8}{\\log_5\\sqrt[4]{25}} .$$ ' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $3$.'}, {'pkt': 1, 'kryterium': 'Zamiana podstawy logarytmu.'}],
   odpowiedz='$3$', hint=['$\\log_{49}8=\\frac{3\\log_72}{2}$.', '$\\sqrt[4]{25}=5^{\\frac12}$.'], rozwiazanie='Licznik $\\frac32$, mianownik $\\frac12$; wynik $3$.')
T2 = 'Funkcja $g$ jest określona wzorem $g(x)=\\left|-\\frac12x^2+4x-6\\right|$ dla każdego $x\\in\\mathbb R$. Fragment wykresu funkcji $g$ przedstawiono na rysunku.\n\n'
tw('2.1', 2, T2 + '**Wyznacz zbiór wszystkich wartości, jakie funkcja $g$ przyjmuje w przedziale $[5,7]$.** ' + Z, rysunek=fig2(),
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $\\left[0,\\frac52\\right]$.'}, {'pkt': 1, 'kryterium': 'Miejsce zerowe $6$ i jedna z wartości $g(5)=\\frac32$, $g(7)=\\frac52$.'}],
   odpowiedz='$\\left[0,\\frac52\\right]$', hint=['Miejsca zerowe: $x^2-8x+12=0$, czyli $2$ i $6$.', 'Oblicz $g(5)$ i $g(7)$.'], rozwiazanie='$g(6)=0$, $g(5)=\\frac32$, $g(7)=\\frac52$.')
tw('2.2', 2, T2 + '**Wyznacz zbiór wszystkich wartości parametru $m$, dla których równanie $g(x)=|m|$ ma dokładnie dwa rozwiązania dodatnie.**', rysunek=fig2(),
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $m\\in(-6,-2)\\cup\\{0\\}\\cup(2,6)$.'}, {'pkt': 1, 'kryterium': 'Warunek $|m|\\in\\{0\\}\\cup(2,6)$ albo jeden z przedziałów.'}],
   odpowiedz='$m\\in(-6,-2)\\cup\\{0\\}\\cup(2,6)$', hint=['$g(4)=2$ (wierzchołek), $g(0)=6$ – ale $0$ nie jest dodatnie.', 'Dla $c\\in(2,6)$ prosta $y=c$ przecina wykres w $(0,2)$ i za $x=6$.'],
   rozwiazanie='$c=0$: dwa; $c\\in(0,2)$: cztery; $c=2$: trzy; $c\\in(2,6)$: dwa; $c\\ge6$: jedno.')
tw('3', 3, '**Wykaż, że** dla wszystkich liczb rzeczywistych $x$, $y$ spełniających warunek $x+y\\ge2$ prawdziwa jest nierówność $$x^3+4xy+y^3\\ge2x^2+xy(x+y)+2y^2 .$$',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie: $(x-y)^2(x+y-2)\\ge0$.'}, {'pkt': 2, 'kryterium': 'Postać $(x+y)(x-y)^2-2(x-y)^2\\ge0$.'}, {'pkt': 1, 'kryterium': '$x^3+y^3-xy(x+y)=(x+y)(x-y)^2$.'}],
   odpowiedz='dowód', hint=['$x^3+y^3-x^2y-xy^2=(x+y)(x-y)^2$.', '$4xy-2x^2-2y^2=-2(x-y)^2$.'], rozwiazanie='Różnica stron: $(x-y)^2(x+y-2)\\ge0$.')
tw('4', 3, 'Prawdopodobieństwo, że żarówka z pewnej partii jest wadliwa, jest równe $0{,}05$. Do kontroli wybrano losowo $20$ żarówek.\n\n**Oblicz prawdopodobieństwo, że wśród nich będzie co najwyżej jedna wadliwa.** ' + Z + ' Wynik zaokrąglij do drugiego miejsca po przecinku.',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $\\approx0{,}74$.'}, {'pkt': 2, 'kryterium': 'Zapis $0{,}95^{20}+20\\cdot0{,}05\\cdot0{,}95^{19}$.'}, {'pkt': 1, 'kryterium': 'Schemat Bernoullego dla $k=0$ lub $k=1$.'}],
   odpowiedz='$\\approx0{,}74$', hint=['$n=20$, $p=0{,}05$, $k\\in\\{0,1\\}$.', '$P=0{,}95^{19}(0{,}95+1)$.'], rozwiazanie='$1{,}95\\cdot0{,}95^{19}\\approx0{,}74$.')
tw('5', 4, '**Rozwiąż równanie** $$2\\sin x-2\\cos x-\\sqrt2\\operatorname{tg}x+\\sqrt2=0 .$$ ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x=\\frac\\pi4+k\\pi$ lub $x=-\\frac\\pi4+2k\\pi$, $k\\in\\mathbb Z$.'}, {'pkt': 3, 'kryterium': 'Rozwiązanie jednego z równań $\\operatorname{tg}x=1$, $\\cos x=\\frac{\\sqrt2}2$.'},
            {'pkt': 2, 'kryterium': 'Postać $(2\\cos x-\\sqrt2)(\\operatorname{tg}x-1)=0$ z dziedziną.'}, {'pkt': 1, 'kryterium': 'Dziedzina i grupowanie.'}],
   odpowiedz='$x=\\frac\\pi4+k\\pi$ lub $x=-\\frac\\pi4+2k\\pi$', hint=['$2\\sin x=2\\cos x\\cdot\\operatorname{tg}x$.', '$(2\\cos x-\\sqrt2)(\\operatorname{tg}x-1)=0$.'],
   rozwiazanie='$\\operatorname{tg}x=1$: $\\frac\\pi4+k\\pi$; $\\cos x=\\frac{\\sqrt2}2$: $\\pm\\frac\\pi4+2k\\pi$ – nowe są tylko $-\\frac\\pi4+2k\\pi$.')
tw('6', 4, 'W trójkącie $ABC$ dwusieczne kątów $A$ i $B$ przecinają boki $BC$ i $AC$ w punktach $K$ i $L$, a same przecinają się w punkcie $P$. Na czworokącie $CLPK$ można opisać okrąg.\n\n**Udowodnij, że** $|\\sphericalangle ACB|=60^\\circ$.',
   schemat=[{'pkt': 4, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 3, 'kryterium': 'Równanie $90^\\circ+\\frac\\gamma2+\\gamma=180^\\circ$.'}, {'pkt': 2, 'kryterium': '$|\\sphericalangle LPK|=90^\\circ+\\frac\\gamma2$.'}, {'pkt': 1, 'kryterium': 'Warunek $|\\sphericalangle LPK|+\\gamma=180^\\circ$.'}],
   odpowiedz='dowód', hint=['Kąty przeciwległe czworokąta wpisanego sumują się do $180^\\circ$.', '$|\\sphericalangle LPK|=|\\sphericalangle APB|=180^\\circ-\\frac{\\alpha+\\beta}2$.'], rozwiazanie='$90^\\circ+\\frac\\gamma2=180^\\circ-\\gamma\\Rightarrow\\gamma=60^\\circ$.')
tw('7', 4, 'Zakład produkuje dziennie od $400$ do $440$ kg wyrobu. Przy produkcji $(400+x)$ kg przeciętny koszt (w złotych) wytworzenia $1$ kg jest równy $$K(x)=\\frac{20x^2-300x+42\\,000}{400+x},\\quad x\\in[0,40].$$ **Oblicz, ile kilogramów należy produkować dziennie, aby przeciętny koszt był najmniejszy, i oblicz ten koszt.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $410$ kg, $100$ zł.'}, {'pkt': 3, 'kryterium': 'Uzasadnienie minimum w $x=10$.'}, {'pkt': 2, 'kryterium': 'Miejsce zerowe pochodnej $x=10$.'}, {'pkt': 1, 'kryterium': 'Pochodna $K\'(x)=\\frac{20(x^2+800x-8100)}{(400+x)^2}$.'}],
   odpowiedz='$410$ kg; $100$ zł', hint=['Licznik pochodnej: $20x^2+16\\,000x-162\\,000$.', '$x^2+800x-8100=(x-10)(x+810)$.'], rozwiazanie='$K(10)=\\frac{41\\,000}{410}=100$.')
tw('8', 5, '**Rozwiąż nierówność** $$\\frac{x+1}{x^2-9}-\\frac1{3-x}+\\frac2{3+x}\\ge2 .$$ ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $x\\in(-3,-2]\\cup(3,4]$.'}, {'pkt': 4, 'kryterium': 'Nierówność $-2(x-4)(x+2)(x-3)(x+3)\\ge0$ z jednym błędem.'}, {'pkt': 3, 'kryterium': 'Postać $\\frac{-2x^2+4x+16}{x^2-9}\\ge0$.'}, {'pkt': 2, 'kryterium': 'Wspólny mianownik.'}, {'pkt': 1, 'kryterium': 'Dziedzina $x\\ne\\pm3$.'}],
   odpowiedz='$x\\in(-3,-2]\\cup(3,4]$', hint=['$-\\frac1{3-x}=\\frac1{x-3}$; wspólny mianownik $x^2-9$.', 'Licznik: $-2x^2+4x+16=-2(x-4)(x+2)$.'], rozwiazanie='$\\frac{(x-4)(x+2)}{(x-3)(x+3)}\\le0$.')
tw('9', 5, '**Wyznacz wszystkie wartości parametru $m$, dla których równanie** $$x^2-(m-2)x+m^2-5m+6=0$$ **ma dwa różne rozwiązania rzeczywiste $x_1$, $x_2$ spełniające warunek** $x_1^3+x_2^3\\lt5x_1^2x_2+5x_1x_2^2$. ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in\\left(\\frac{22}7,\\frac{10}3\\right)$.'}, {'pkt': 4, 'kryterium': '$\\Delta\\gt0$ i rozwiązanie nierówności z warunku.'}, {'pkt': 3, 'kryterium': 'Nierówność $s(s^2-8p)\\lt0$ przez $m$.'}, {'pkt': 2, 'kryterium': 'Warunek przez $x_1+x_2$ i $x_1x_2$.'}, {'pkt': 1, 'kryterium': '$\\Delta\\gt0$: $m\\in\\left(2,\\frac{10}3\\right)$.'}],
   odpowiedz='$m\\in\\left(\\frac{22}7,\\frac{10}3\\right)$', hint=['$\\Delta=(m-2)(10-3m)$, $x_1x_2=(m-2)(m-3)$.', 'Warunek: $s(s^2-8p)\\lt0$; tu $s=m-2\\gt0$.'], rozwiazanie='$s^2-8p=(m-2)(22-7m)\\lt0\\iff m\\gt\\frac{22}7$.')
tw('10', 5, 'Dany jest ostrosłup prawidłowy czworokątny $ABCDS$ o krawędzi podstawy $a$. Ściana boczna jest nachylona do podstawy pod kątem $\\alpha$ takim, że $\\cos\\alpha=\\frac{\\sqrt5}5$. Przez krawędź $BC$ poprowadzono płaszczyznę prostopadłą do ściany $SAD$.\n\n**Nazwij figurę, która jest przekrojem, i oblicz jej pole.** ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: trapez równoramienny, $P=\\frac{8\\sqrt5}{25}a^2$.'}, {'pkt': 4, 'kryterium': '$|EF|=\\frac35a$ i wysokość $\\frac{2\\sqrt5}5a$.'}, {'pkt': 3, 'kryterium': 'Jedna z tych długości.'}, {'pkt': 2, 'kryterium': 'Poprawny opis przekroju.'}, {'pkt': 1, 'kryterium': 'Kąt $\\alpha$ w przekroju osiowym.'}],
   odpowiedz='trapez równoramienny, $P=\\frac{8\\sqrt5}{25}a^2$', hint=['Wysokość trapezu: $a\\sin\\alpha$.', '$\\frac{|SQ|}{|SG|}=1-\\frac{a\\cos\\alpha}{\\frac{a}{2\\cos\\alpha}}=1-2\\cos^2\\alpha$.'],
   rozwiazanie='$1-2\\cdot\\frac15=\\frac35$; $P=\\frac{a+\\frac35a}2\\cdot\\frac{2a}{\\sqrt5}=\\frac{8\\sqrt5}{25}a^2$.')
tw('11', 5, 'Dany jest trapez $ABCD$ o podstawach $AB$ i $CD$, $|AB|\\gt|CD|$, z ramieniem $|BC|=8$, wpisany w okrąg o promieniu $5$. Kąt $BAC$ jest ostry, a $\\frac{\\sin|\\sphericalangle BAC|}{\\sin|\\sphericalangle ABC|}=\\frac56$.\n\n**Oblicz pole i obwód trapezu.** ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $P=\\frac{27\\,648}{625}$, $L=\\frac{688}{25}$.'}, {'pkt': 4, 'kryterium': '$|AB|=8$, $|CD|=\\frac{88}{25}$.'}, {'pkt': 3, 'kryterium': '$|AB|$ z twierdzenia sinusów.'}, {'pkt': 2, 'kryterium': '$\\sin|\\sphericalangle ABC|=\\frac{24}{25}$, $\\cos=\\frac7{25}$.'}, {'pkt': 1, 'kryterium': '$\\sin|\\sphericalangle BAC|=\\frac45$.'}],
   odpowiedz='$P=\\frac{27\\,648}{625}$, $L=\\frac{688}{25}$', hint=['$\\sin|\\sphericalangle BAC|=\\frac{8}{10}$.', '$|AB|=2R\\sin(\\alpha+\\beta)$, $h=8\\sin\\beta$.'], rozwiazanie='$|AB|=10\\left(\\frac45\\cdot\\frac7{25}+\\frac35\\cdot\\frac{24}{25}\\right)=8$, $h=\\frac{192}{25}$, $|CD|=8-\\frac{112}{25}=\\frac{88}{25}$.')
tw('12', 6, 'Prosta $k$: $x+y-5=0$ przecina parabolę $y=\\frac12x^2-3x-1$ w punktach $A$ (o dodatniej pierwszej współrzędnej) i $B$. Prosta $l$ równoległa do $k$ jest styczna do paraboli w punkcie $C$.\n\n**Oblicz odległość punktu $C$ od prostej $k$ oraz pole trójkąta $ABC$.** ' + Z,
   schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik: $4\\sqrt2$ i $32$.'}, {'pkt': 5, 'kryterium': 'Odległość i $|AB|=8\\sqrt2$.'}, {'pkt': 4, 'kryterium': '$C=(2,-5)$ i jeden wynik.'}, {'pkt': 3, 'kryterium': '$C=(2,-5)$.'}, {'pkt': 2, 'kryterium': '$A=(6,-1)$, $B=(-2,7)$.'}, {'pkt': 1, 'kryterium': 'Równanie $x^2-4x-12=0$.'}],
   odpowiedz='$d=4\\sqrt2$, $P=32$', hint=['$\\frac12x^2-3x-1=5-x\\iff x^2-4x-12=0$.', 'Styczna o współczynniku $-1$: $x-3=-1$.'], rozwiazanie='$d=\\frac{|2-5-5|}{\\sqrt2}=4\\sqrt2$, $P=\\frac12\\cdot8\\sqrt2\\cdot4\\sqrt2=32$.')

# ---------- kontrola ----------
assert math.isclose(math.log2(7) * math.log(8, 49) / math.log(25 ** .25, 5), 3)
g = lambda x: abs(-x * x / 2 + 4 * x - 6); assert g(6) == 0 and g(5) == 1.5 and g(7) == 2.5 and max(g(5 + i / 100) for i in range(201)) == 2.5
def npos(c):
    xs = [i / 1000 + 1e-4 for i in range(0, 20000)]; return sum(1 for a, b in zip(xs, xs[1:]) if (g(a) - c) * (g(b) - c) < 0)
assert npos(4) == 2 and npos(1) == 4 and npos(7) == 1
assert all(abs(x ** 3 + 4 * x * y + y ** 3 - 2 * x * x - x * y * (x + y) - 2 * y * y - (x - y) ** 2 * (x + y - 2)) < 1e-9 for x in (-1, 2, 3.5) for y in (0, 1.5, -2))
assert round(sum(comb(20, k) * .05 ** k * .95 ** (20 - k) for k in range(2)), 2) == .74
f5 = lambda x: 2 * math.sin(x) - 2 * math.cos(x) - 2 ** .5 * math.tan(x) + 2 ** .5; assert all(abs(f5(x)) < 1e-9 for x in (math.pi / 4, 5 * math.pi / 4, -math.pi / 4))
K = lambda x: (20 * x * x - 300 * x + 42000) / (400 + x); assert math.isclose(K(10), 100) and min(K(i / 100) for i in range(4001)) >= 100 - 1e-9
n8 = lambda x: (x + 1) / (x * x - 9) - 1 / (3 - x) + 2 / (3 + x) >= 2; assert all(n8(x) == (-3 < x <= -2 or 3 < x <= 4) for x in [i / 13 + .003 for i in range(-130, 130)])
def ok9(m):
    D = (m - 2) ** 2 - 4 * (m * m - 5 * m + 6)
    if D <= 0: return False
    r = D ** .5; x1, x2 = ((m - 2) - r) / 2, ((m - 2) + r) / 2; return x1 ** 3 + x2 ** 3 < 5 * x1 * x1 * x2 + 5 * x1 * x2 * x2
assert all(ok9(m) == (22 / 7 < m < 10 / 3) for m in [i / 97 + .001 for i in range(0, 500)])
ca = 5 ** .5 / 5; sa = (1 - ca * ca) ** .5; EF = 1 - 2 * ca * ca; assert math.isclose(EF, .6) and math.isclose((1 + EF) / 2 * sa, 8 * 5 ** .5 / 25)
AB = 10 * (.8 * 7 / 25 + .6 * 24 / 25); h = 8 * 24 / 25; CD = AB - 16 * 7 / 25
assert math.isclose(AB, 8) and math.isclose(CD, 88 / 25) and math.isclose((AB + CD) / 2 * h, 27648 / 625) and math.isclose(AB + CD + 16, 688 / 25) and math.isclose(.8 / (24 / 25), 5 / 6)
par = lambda x: x * x / 2 - 3 * x - 1; assert par(6) == -1 and par(-2) == 7 and par(2) == -5 and math.isclose(.5 * 8 * 2 ** .5 * 4 * 2 ** .5, 32)

B.zapisz()
