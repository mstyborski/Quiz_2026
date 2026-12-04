#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza PR maj 2022 (formuła 2015) → dopisywane do PR-2022-05S.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from fractions import Fraction as Fr
from wspolne import Blizniaki, luka

B = Blizniaki('PR-2022-05S', 'matura PR formuła 2015, maj 2022')
tw = B.tw

tw('1', 1, 'Liczba $\\log_5\\sqrt{125}+\\log_{125}\\sqrt5$ jest równa', typ='wybor',
   opcje={'A': '$\\frac53$', 'B': '$\\frac43$', 'C': '$1$', 'D': '$\\frac76$'}, poprawna='A',
   bledy={'B': 'Logarytmy się dodaje, nie odejmuje.', 'C': '$\\log_5\\sqrt{125}=\\frac32$, nie $\\frac56$.', 'D': '$\\log_{125}\\sqrt5=\\frac16$, a $\\log_5\\sqrt{125}=\\frac32$.'},
   hint=['$\\sqrt{125}=5^{3/2}$, $125=5^3$.', '$\\log_{125}\\sqrt5=\\frac{1/2}{3}$.'], rozwiazanie='$\\frac32+\\frac16=\\frac53$.')
tw('2', 1, 'Funkcja $f(x)=\\dfrac{x^3+27}{x+3}$ jest określona dla $x\\ne-3$. Wartość pochodnej tej funkcji dla $x=\\frac12$ jest równa', typ='wybor',
   opcje={'A': '$2$', 'B': '$-2$', 'C': '$-\\frac52$', 'D': '$\\frac{31}4$'}, poprawna='B',
   bledy={'A': 'Znak: $f\'(x)=2x-3$, więc $f\'\\left(\\frac12\\right)=-2$.', 'C': 'Pochodna funkcji $x^2-3x+9$ to $2x-3$.', 'D': 'To wartość funkcji $f\\left(\\frac12\\right)$, a nie pochodnej.'},
   hint=['$x^3+27=(x+3)(x^2-3x+9)$.', '$f\'(x)=2x-3$.'], rozwiazanie='$f(x)=x^2-3x+9$, $f\'\\left(\\frac12\\right)=1-3=-2$.')
tw('3', 1, 'Jeżeli $\\sin\\beta=-\\frac13$ i $\\beta\\in\\left(\\frac32\\pi,2\\pi\\right)$, to $\\cos\\left(\\beta+\\frac13\\pi\\right)$ jest równy', typ='wybor',
   opcje={'A': '$\\frac{2\\sqrt2+\\sqrt3}6$', 'B': '$\\frac{2\\sqrt2-\\sqrt3}6$', 'C': '$\\frac{-2\\sqrt2+\\sqrt3}6$', 'D': '$\\frac{\\sqrt6+1}6$'}, poprawna='A',
   bledy={'B': '$\\cos(\\beta+\\gamma)=\\cos\\beta\\cos\\gamma-\\sin\\beta\\sin\\gamma$, a $\\sin\\beta\\lt0$ – minus razy minus.', 'C': 'W IV ćwiartce cosinus jest dodatni: $\\cos\\beta=\\frac{2\\sqrt2}3$.', 'D': 'Zamieniono $\\sin\\frac\\pi3$ i $\\cos\\frac\\pi3$.'},
   hint=['$\\cos\\beta=\\frac{2\\sqrt2}3$ (IV ćwiartka).', '$\\cos\\left(\\beta+\\frac\\pi3\\right)=\\cos\\beta\\cdot\\frac12-\\sin\\beta\\cdot\\frac{\\sqrt3}2$.'],
   rozwiazanie='$\\frac{2\\sqrt2}3\\cdot\\frac12+\\frac13\\cdot\\frac{\\sqrt3}2=\\frac{2\\sqrt2+\\sqrt3}6$.')
tw('4', 1, 'W pierwszej urnie są dwie kule białe i pięć czarnych, w drugiej – pięć białych i dwie czarne. Rzucamy kostką: jeśli wypadnie szóstka, losujemy kulę z pierwszej urny, w przeciwnym razie – z drugiej. Prawdopodobieństwo wylosowania kuli białej jest równe', typ='wybor',
   opcje={'A': '$\\frac9{14}$', 'B': '$\\frac12$', 'C': '$\\frac{27}{49}$', 'D': '$\\frac5{14}$'}, poprawna='A',
   bledy={'B': 'Urny nie są wybierane z prawdopodobieństwem $\\frac12$, tylko $\\frac16$ i $\\frac56$.', 'C': 'Mianownik: $6\\cdot7=42$, a $\\frac{27}{42}=\\frac9{14}$.', 'D': 'To prawdopodobieństwo wylosowania kuli czarnej.'},
   hint=['$P(B)=\\frac16\\cdot\\frac27+\\frac56\\cdot\\frac57$.', 'Sprowadź do wspólnego mianownika $42$.'], rozwiazanie='$\\frac{2}{42}+\\frac{25}{42}=\\frac{27}{42}=\\frac9{14}$.')
tw('5', 2, 'Ciąg $a_n=\\dfrac{(3p+1)n^3+2pn-5}{(p+2)n^3+n+p}$, $p\\gt0$.\n\n**Oblicz $p$, dla którego granica ciągu jest równa $\\frac23$.** Wpisz trzy pierwsze cyfry po przecinku rozwinięcia dziesiętnego wyniku.', typ='krotka',
   luki=[luka('Trzy cyfry po przecinku:', '142', '142', '0,142')], schemat=[{'pkt': 2, 'kryterium': 'Poprawne cyfry: $1$, $4$, $2$ ($p=\\frac17$).'}],
   hint=['Granica: $\\frac{3p+1}{p+2}$.', '$3(3p+1)=2(p+2)$.'], rozwiazanie='$9p+3=2p+4$, $p=\\frac17=0{,}142857\\ldots$')
tw('6', 3, '**Wykaż, że** dla wszystkich liczb rzeczywistych $x$, $y$ takich, że $x\\gt2y$, prawdziwa jest nierówność $x^3+2x^2y\\ge4xy^2+8y^3$.',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie: $(x-2y)(x+2y)^2\\ge0$.'}, {'pkt': 2, 'kryterium': 'Postać $(x-2y)(x+2y)^2\\ge0$.'}, {'pkt': 1, 'kryterium': 'Grupowanie wyrazów.'}],
   odpowiedz='dowód', hint=['$x^2(x+2y)-4y^2(x+2y)$.', '$(x+2y)(x^2-4y^2)$.'], rozwiazanie='$x^3+2x^2y-4xy^2-8y^3=(x-2y)(x+2y)^2\\ge0$.')
tw('7', 3, '**Rozwiąż równanie** $|x+4|=3x-2$.',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $x=3$.'}, {'pkt': 2, 'kryterium': 'Rozwiązanie w jednym przypadku i zapis drugiego.'}, {'pkt': 1, 'kryterium': 'Dwa przypadki.'}],
   odpowiedz='$x=3$', hint=['Przypadki $x\\ge-4$ i $x\\lt-4$.', 'Sprawdź przynależność do przedziału.'],
   rozwiazanie='$x\\ge-4$: $x+4=3x-2$, $x=3$. $x\\lt-4$: $-x-4=3x-2$, $x=-\\frac12$ – poza przedziałem.')
tw('8', 3, 'Przekątne trapezu $ABCD$ przecinają się w punkcie $P$. Podstawa $CD$ jest o $4$ krótsza od podstawy $AB$, a promień okręgu opisanego na trójkącie ostrokątnym $CPD$ jest o $5$ mniejszy od promienia okręgu opisanego na trójkącie $APB$.\n\n**Wykaż, że** $|DP|^2+|CP|^2-|CD|^2=\\frac{2\\sqrt{21}}5\\cdot|DP|\\cdot|CP|$.',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': '$\\sin\\varphi=\\frac25$ i $\\cos\\varphi=\\frac{\\sqrt{21}}5$.'}, {'pkt': 1, 'kryterium': 'Twierdzenie sinusów dla obu trójkątów.'}],
   odpowiedz='dowód', hint=['$|AB|-|CD|=2(R-r)\\sin\\varphi$.', 'Twierdzenie cosinusów w trójkącie $CPD$.'],
   rozwiazanie='$4=10\\sin\\varphi$, $\\sin\\varphi=\\frac25$, $\\cos\\varphi=\\frac{\\sqrt{21}}5$; $|DP|^2+|CP|^2-|CD|^2=2|DP||CP|\\cos\\varphi$.')
tw('9', 4, 'Reszta z dzielenia wielomianu $W(x)=2x^3-3x^2-(2m+1)x+m+1$ przez dwumian $x+1$ jest równa $12$.\n\n**Oblicz $m$ i rozwiąż nierówność** $W(x)\\ge0$.',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $m=5$, $x\\in\\left[-2,\\frac12\\right]\\cup[3,+\\infty)$.'}, {'pkt': 3, 'kryterium': 'Rozkład $W(x)=(x-3)(2x-1)(x+2)$.'}, {'pkt': 2, 'kryterium': '$m=5$ i jeden pierwiastek.'}, {'pkt': 1, 'kryterium': 'Równanie $W(-1)=12$.'}],
   odpowiedz='$m=5$; $x\\in\\left[-2,\\frac12\\right]\\cup[3,+\\infty)$', hint=['$W(-1)=3m-3$.', 'Dla $m=5$ sprawdź $x=3$.'],
   rozwiazanie='$3m-3=12$, $m=5$; $W(x)=2x^3-3x^2-11x+6=(x-3)(2x-1)(x+2)\\ge0$.')
tw('10', 4, 'Ciąg geometryczny $(a_n)$ o wyrazach dodatnich spełnia $a_1=900$ i $a_{22}=a_{23}+\\frac14a_{21}$. Ciąg arytmetyczny $(b_n)$ spełnia: suma dwudziestu pięciu początkowych wyrazów jest równa sumie wszystkich wyrazów ciągu $(a_n)$ oraz $a_3=b_4$.\n\n**Oblicz $b_1$.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $b_1=276$.'}, {'pkt': 3, 'kryterium': '$S=1800$, $a_3=225$ i układ $b_1+3r=225$, $b_1+12r=72$.'}, {'pkt': 2, 'kryterium': '$q=\\frac12$.'}, {'pkt': 1, 'kryterium': 'Równanie $q=q^2+\\frac14$.'}],
   odpowiedz='$b_1=276$', hint=['Podziel przez $a_{21}$: $q=q^2+\\frac14$.', '$S_{25}=25(b_1+12r)$.'],
   rozwiazanie='$q=\\frac12$, $S=1800$, $a_3=225$; $b_1+12r=72$, $b_1+3r=225$: $r=-17$, $b_1=276$.')
tw('11', 4, '**Rozwiąż równanie** $\\cos x+\\cos2x+\\cos3x=0$ **w przedziale** $\\langle0,\\pi\\rangle$.',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac\\pi4,\\frac{2\\pi}3,\\frac{3\\pi}4$.'}, {'pkt': 3, 'kryterium': 'Alternatywa i rozwiązanie jednego równania.'}, {'pkt': 2, 'kryterium': '$\\cos2x(2\\cos x+1)=0$.'}, {'pkt': 1, 'kryterium': '$\\cos x+\\cos3x=2\\cos2x\\cos x$.'}],
   odpowiedz='$\\frac\\pi4,\\ \\frac{2\\pi}3,\\ \\frac{3\\pi}4$', hint=['Zamień $\\cos x+\\cos3x$ na iloczyn.', 'Wyłącz $\\cos2x$.'],
   rozwiazanie='$\\cos2x(2\\cos x+1)=0$: $\\cos2x=0$ ($\\frac\\pi4$, $\\frac{3\\pi}4$) lub $\\cos x=-\\frac12$ ($\\frac{2\\pi}3$).')
tw('12', 5, '**Wyznacz wszystkie wartości $m$, dla których równanie** $x^2-(m+2)x+2m=0$ **ma dwa różne rozwiązania $x_1\\ne0$, $x_2\\ne0$ spełniające warunek** $\\frac1{x_1}+\\frac1{x_2}+\\frac74=\\frac1{x_1^2}+\\frac1{x_2^2}$.',
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m=-1$ lub $m=\\frac12$.'}, {'pkt': 4, 'kryterium': 'Rozwiązanie $2m^2+m-1=0$ bez sprawdzenia warunków.'}, {'pkt': 3, 'kryterium': 'Równanie z $m$.'},
            {'pkt': 2, 'kryterium': 'Warunki $m\\ne2$, $m\\ne0$ i zapis warunku.'}, {'pkt': 1, 'kryterium': 'Jeden z warunków.'}],
   odpowiedz='$m=-1$ lub $m=\\frac12$', hint=['Pierwiastki: $2$ i $m$.', '$\\frac12+\\frac1m+\\frac74=\\frac14+\\frac1{m^2}$.'],
   rozwiazanie='$2+\\frac1m-\\frac1{m^2}=0\\iff2m^2+m-1=0\\iff m\\in\\left\\{-1,\\frac12\\right\\}$ (oba różne od $0$ i $2$).')
tw('13', 5, 'W graniastosłupie prostym o podstawie prostokątnej $ABCD$ przekątne $AH$ i $AF$ ścian bocznych tworzą kąt ostry $\\alpha$, $\\sin\\alpha=\\frac45$. Pole trójkąta $AFH$ jest równe $20$.\n\n**Oblicz wysokość $h$ graniastosłupa.**',
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $h=\\sqrt{30}$.'}, {'pkt': 4, 'kryterium': 'Równanie $2h^2=2\\cdot50\\cdot\\frac35$.'}, {'pkt': 3, 'kryterium': 'Twierdzenie cosinusów z $|AF||AH|=50$.'}, {'pkt': 2, 'kryterium': '$|AF||AH|=50$, $\\cos\\alpha=\\frac35$.'}, {'pkt': 1, 'kryterium': 'Wzór na pole trójkąta.'}],
   odpowiedz='$h=\\sqrt{30}$', hint=['$|AF||AH|=\\frac{40}{4/5}$.', 'Twierdzenie cosinusów: $|FH|^2=a^2+b^2$.'],
   rozwiazanie='$|AF||AH|=50$, $2h^2=2\\cdot50\\cdot\\frac35=60$, $h=\\sqrt{30}$.')
tw('14', 6, 'Punkt $A=(1,-4)$ jest wierzchołkiem trójkąta równoramiennego $ABC$ ($|AC|=|BC|$) o polu $15$. Bok $BC$ zawiera się w prostej $y=-x+3$.\n\n**Oblicz współrzędne wierzchołków $B$ i $C$.**',
   schemat=[{'pkt': 6, 'kryterium': '$C=(0,3)$, $B\\in\\{(5,-2),(-5,8)\\}$; $C=(8,-5)$, $B\\in\\{(13,-10),(3,0)\\}$.'}, {'pkt': 5, 'kryterium': 'Obie możliwości dla $C$ i jedna para $(B,C)$.'}, {'pkt': 4, 'kryterium': 'Oba punkty $C$.'},
            {'pkt': 3, 'kryterium': 'Równanie $(t-1)^2+(7-t)^2=50$.'}, {'pkt': 2, 'kryterium': '$|BC|=5\\sqrt2$.'}, {'pkt': 1, 'kryterium': 'Odległość $A$ od prostej: $3\\sqrt2$.'}],
   odpowiedz='$C=(0,3)$, $B\\in\\{(5,-2),(-5,8)\\}$ albo $C=(8,-5)$, $B\\in\\{(13,-10),(3,0)\\}$', hint=['Odległość $A$ od prostej $x+y-3=0$ to wysokość.', '$C=(t,3-t)$, $|AC|=5\\sqrt2$.'],
   rozwiazanie='$h=3\\sqrt2$, $|BC|=5\\sqrt2$; $2t^2-16t=0$, $t\\in\\{0,8\\}$; $B=C\\pm(5,-5)$.')
tw('15', 7, 'Rozpatrujemy trójkąty równoramienne o obwodzie $12$.\n\na) **Wykaż, że** pole jako funkcja ramienia $b$ wyraża się wzorem $P(b)=\\frac{(12-2b)\\sqrt{12b-36}}{2}$.\n\nb) **Wyznacz dziedzinę funkcji $P$.**\n\nc) **Oblicz długości boków trójkąta o największym polu.**',
   schemat=[{'pkt': 7, 'kryterium': 'Wzór, dziedzina $(3,6)$, uzasadnienie maksimum i boki $4,4,4$.'}, {'pkt': 6, 'kryterium': 'Jak wyżej z drobnym błędem w części c).'}, {'pkt': 5, 'kryterium': 'Wzór, dziedzina i $b=4$.'},
            {'pkt': 4, 'kryterium': 'Wzór, dziedzina i pochodna.'}, {'pkt': 3, 'kryterium': 'Wzór i dziedzina.'}, {'pkt': 2, 'kryterium': 'Wzór.'}, {'pkt': 1, 'kryterium': 'Wysokość albo dziedzina.'}],
   odpowiedz='b) $(3,6)$; c) $4$, $4$, $4$', hint=['Wysokość: $\\sqrt{b^2-(6-b)^2}=\\sqrt{12b-36}$.', 'Maksymalizuj $(6-b)^2(12b-36)$.'],
   rozwiazanie='$[(6-b)^2(12b-36)]\'=-36(6-b)(b-4)$; maksimum w $b=4$: trójkąt równoboczny o boku $4$.')

# ---------- kontrola rachunków ----------
assert math.isclose(math.log(125 ** .5, 5) + math.log(5 ** .5, 125), 5 / 3)
assert 2 * .5 - 3 == -2
be = 2 * math.pi - math.asin(1 / 3); assert math.isclose(math.sin(be), -1 / 3) and math.isclose(math.cos(be + math.pi / 3), (2 * math.sqrt(2) + math.sqrt(3)) / 6)
assert Fr(1, 6) * Fr(2, 7) + Fr(5, 6) * Fr(5, 7) == Fr(9, 14)
p = Fr(1, 7); assert (3 * p + 1) / (p + 2) == Fr(2, 3)
assert all(x ** 3 + 2 * x * x * y >= 4 * x * y * y + 8 * y ** 3 for x in range(-8, 9) for y in range(-8, 8) if x > 2 * y)
assert abs(3 + 4) == 3 * 3 - 2 and abs(-.5 + 4) != 3 * -.5 - 2
assert math.isclose(2 * math.cos(math.asin(.4)), 2 * math.sqrt(21) / 5)
W = lambda x: 2 * x ** 3 - 3 * x * x - 11 * x + 6; assert W(-1) == 12 and all((W(x) >= 0) == (-2 <= x <= .5 or x >= 3) for x in [i / 8 for i in range(-40, 40)])
q = Fr(1, 2); assert q == q * q + Fr(1, 4) and 900 / (1 - q) == 1800 and 900 * q * q == 225 and 276 + 3 * -17 == 225 and 25 * (276 + 12 * -17) == 1800
assert all(abs(math.cos(x) + math.cos(2 * x) + math.cos(3 * x)) < 1e-12 for x in (math.pi / 4, 2 * math.pi / 3, 3 * math.pi / 4))
for m in (Fr(-1), Fr(1, 2)): assert Fr(1, 2) + 1 / m + Fr(7, 4) == Fr(1, 4) + 1 / (m * m)
assert math.isclose(2 * 20 / .8, 50) and math.isclose(50 * .6, 30)
A_ = (1, -4)
for C in ((0, 3), (8, -5)):
    for s in (1, -1):
        B_ = (C[0] + 5 * s, C[1] - 5 * s); area = abs((B_[0] - A_[0]) * (C[1] - A_[1]) - (C[0] - A_[0]) * (B_[1] - A_[1])) / 2
        assert B_[1] == 3 - B_[0] and C[1] == 3 - C[0] and math.isclose(math.dist(A_, C), math.dist(B_, C)) and area == 15
P = lambda b: (12 - 2 * b) * math.sqrt(12 * b - 36) / 2; assert max(P(3 + i / 1000) for i in range(1, 3000)) <= P(4) + 1e-9

B.zapisz()
