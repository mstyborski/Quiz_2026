#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza PR maj 2023 → dopisywane do PR-2023-05.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from fractions import Fraction as Fr
from wspolne import Blizniaki

B = Blizniaki('PR-2023-05', 'matura PR, maj 2023')
tw = B.tw
Z = 'Zapisz obliczenia.'

tw('1', 2, 'W chwili $t=0$ masa substancji jest równa $5$ gramom. Po każdej dobie ubywa $12\\%$ masy z końca doby poprzedniej. Funkcja $m(t)$ określa masę (w gramach) po $t$ pełnych dobach.\n\n**Wyznacz wzór funkcji $m(t)$. Oblicz, po ilu pełnych dobach masa będzie po raz pierwszy mniejsza od $2{,}5$ grama.** ' + Z,
   schemat=[{'pkt': 2, 'kryterium': '$m(t)=5\\cdot0{,}88^t$ i wynik: po $6$ dobach.'}, {'pkt': 1, 'kryterium': 'Wzór $m(t)=5\\cdot0{,}88^t$.'}],
   odpowiedz='$m(t)=5\\cdot0{,}88^t$; po $6$ dobach', hint=['Co dobę mnożymy przez $0{,}88$.', 'Szukaj najmniejszego $t$ z $0{,}88^t\\lt0{,}5$.'],
   rozwiazanie='$m(5)=5\\cdot0{,}5277\\approx2{,}64$, $m(6)=5\\cdot0{,}4644\\approx2{,}32\\lt2{,}5$: po $6$ dobach.')

tw('2', 3, 'Ania i Basia rozgrywają sześć partii warcabów. Prawdopodobieństwo wygrania pojedynczej partii przez Anię jest równe $\\frac13$.\n\n**Oblicz prawdopodobieństwo wygrania przez Anię co najmniej pięciu partii.** Wynik podaj w postaci ułamka nieskracalnego. ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $\\frac{13}{729}$.'}, {'pkt': 2, 'kryterium': '$\\binom65\\left(\\frac13\\right)^5\\cdot\\frac23+\\left(\\frac13\\right)^6$.'}, {'pkt': 1, 'kryterium': '$p=\\frac13$, $q=\\frac23$.'}],
   odpowiedz='$\\frac{13}{729}$', hint=['Schemat Bernoullego, $n=6$.', 'Pięć albo sześć sukcesów.'],
   rozwiazanie='$6\\cdot\\frac1{243}\\cdot\\frac23+\\frac1{729}=\\frac{12+1}{729}=\\frac{13}{729}$.')

tw('3', 3, 'Funkcja $f$ jest określona wzorem $f(x)=\\dfrac{x^2+3x}{x^2+x+2}$. Punkt $P=(x_0,1)$ należy do wykresu funkcji $f$.\n\n**Oblicz $x_0$ i wyznacz równanie stycznej do wykresu $f$ w punkcie $P$.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $x_0=1$, $y=\\frac12x+\\frac12$.'}, {'pkt': 2, 'kryterium': '$x_0=1$ i pochodna $f$.'}, {'pkt': 1, 'kryterium': '$x_0=1$.'}],
   odpowiedz='$x_0=1$, $y=\\frac12x+\\frac12$', hint=['$x^2+3x=x^2+x+2$.', '$f\'(1)=\\frac{5\\cdot4-4\\cdot3}{16}$.'],
   rozwiazanie='$x_0=1$, $f\'(1)=\\frac12$, styczna $y=\\frac12(x-1)+1$.')

tw('4', 3, 'Liczby rzeczywiste $x$, $y$ spełniają równanie $x+y=6$ i nierówność $x^3-x^2y\\le xy^2-y^3$.\n\n**Wykaż, że** $x=y=3$.',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Postać $6(x-y)^2\\le0$ lub równoważna.'}, {'pkt': 1, 'kryterium': 'Nierówność z jedną niewiadomą po podstawieniu $y=6-x$.'}],
   odpowiedz='dowód', hint=['Grupuj: $x^2(x-y)-y^2(x-y)$.', '$(x-y)^2(x+y)\\le0$, a $x+y=6$.'],
   rozwiazanie='$(x-y)^2(x+y)=6(x-y)^2\\le0$, więc $x=y=3$.')

tw('5', 3, 'W trójkącie prostokątnym $ABC$: $|\\sphericalangle ABC|=90^\\circ$, $|\\sphericalangle CAB|=60^\\circ$. Punkty $K\\in AB$, $L\\in BC$, $|BK|=|BL|=1$. Odcinek $KL$ przecina wysokość $BD$ w punkcie $N$, a $|AD|=3$.\n\n**Wykaż, że** $|ND|=2\\sqrt3+1$.',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': '$|BN|=\\sqrt3-1$.'}, {'pkt': 1, 'kryterium': 'Równanie z $x=|BN|$ (suma pól).'}],
   odpowiedz='dowód', hint=['$|AB|=6$, $|BD|=3\\sqrt3$.', 'Pole trójkąta $KBL$ podzielone odcinkiem $BN$.'],
   rozwiazanie='$|BN|=\\frac2{\\sqrt3+1}=\\sqrt3-1$, $|ND|=3\\sqrt3-\\sqrt3+1=2\\sqrt3+1$.')

tw('6', 3, '**Rozwiąż równanie** $4\\sin(3x)\\cos(5x)=2\\sin(8x)+\\sqrt3$. ' + Z,
   schemat=[{'pkt': 3, 'kryterium': '$x=-\\frac\\pi6+k\\pi$ lub $x=\\frac{2\\pi}3+k\\pi$.'}, {'pkt': 2, 'kryterium': 'Postać $\\sin2x=-\\frac{\\sqrt3}2$.'}, {'pkt': 1, 'kryterium': '$2\\sin3x\\cos5x=\\sin8x-\\sin2x$.'}],
   odpowiedz='$x=-\\frac\\pi6+k\\pi\\ \\vee\\ x=\\frac{2\\pi}3+k\\pi$', hint=['$2\\sin\\alpha\\cos\\beta=\\sin(\\alpha+\\beta)+\\sin(\\alpha-\\beta)$.', 'Wyrazy z $\\sin8x$ się skracają.'],
   rozwiazanie='$-2\\sin2x=\\sqrt3$, $2x=-\\frac\\pi3+2k\\pi$ lub $2x=\\frac{4\\pi}3+2k\\pi$.')

tw('7', 4, 'Dany jest sześcian $ABCDEFGH$ o krawędzi $6$. Punkt $S$ jest punktem przecięcia przekątnych ściany $ADHE$.\n\n**Oblicz wysokość trójkąta $SBH$ poprowadzoną z wierzchołka $H$ na bok $SB$.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $2\\sqrt3$.'}, {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą (np. pole trójkąta na dwa sposoby).'}, {'pkt': 2, 'kryterium': 'Boki: $3\\sqrt2$, $6\\sqrt3$, $3\\sqrt6$.'}, {'pkt': 1, 'kryterium': 'Jeden z boków trójkąta $SBH$.'}],
   odpowiedz='$2\\sqrt3$', hint=['Policz boki trójkąta $SBH$ i jego pole (np. z $\\sin\\sphericalangle BHS$).', '$h_H=\\frac{2P}{|SB|}$.'],
   rozwiazanie='$P=\\frac12\\cdot6\\sqrt3\\cdot3\\sqrt2\\cdot\\frac1{\\sqrt3}=9\\sqrt2$, $h_H=\\frac{18\\sqrt2}{3\\sqrt6}=2\\sqrt3$.')

tw('8', 4, 'Czworokąt $ABCD$, w którym $|BC|=6$ i $|CD|=7$, jest opisany na okręgu. Przekątna $AC$ tworzy z bokiem $BC$ kąt $45^\\circ$, a z bokiem $AB$ kąt ostry o sinusie $\\frac13$.\n\n**Oblicz obwód czworokąta.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $18\\sqrt2+14$.'}, {'pkt': 3, 'kryterium': '$|AB|=9\\sqrt2$ i $Ob=2(|AB|+|CD|)$.'}, {'pkt': 2, 'kryterium': '$|AB|=9\\sqrt2$.'}, {'pkt': 1, 'kryterium': 'Twierdzenie sinusów dla trójkąta $ABC$.'}],
   odpowiedz='$18\\sqrt2+14$', hint=['$\\frac{|AB|}{\\sin45^\\circ}=\\frac{6}{1/3}$.', 'Warunek opisania na okręgu: $|AB|+|CD|=|BC|+|AD|$.'],
   rozwiazanie='$|AB|=18\\cdot\\frac{\\sqrt2}2=9\\sqrt2$, obwód $2(9\\sqrt2+7)$.')

tw('9', 4, '**Rozwiąż nierówność** $\\sqrt{x^2-2x+1}\\lt7-\\sqrt{x^2+6x+9}$. ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x\\in\\left(-\\frac92,\\frac52\\right)$.'}, {'pkt': 3, 'kryterium': 'Rozwiązanie w dwóch przedziałach.'}, {'pkt': 2, 'kryterium': 'Nierówność bez wartości bezwzględnej w przedziałach.'}, {'pkt': 1, 'kryterium': 'Postać $|x-1|\\lt7-|x+3|$.'}],
   odpowiedz='$x\\in\\left(-\\frac92,\\frac52\\right)$', hint=['$\\sqrt{(x-1)^2}=|x-1|$.', 'Punkty podziału: $-3$ i $1$.'],
   rozwiazanie='$|x-1|+|x+3|\\lt7$: $x\\lt-3$: $x\\gt-\\frac92$; środek: $4\\lt7$; $x\\ge1$: $x\\lt\\frac52$.')

tw('10', 4, 'Kwadrat $K_1$ ma bok $a$, a każdy kolejny kwadrat $K_n$ ma wierzchołki na bokach kwadratu $K_{n-1}$, dzielące je w stosunku $1:2$. Obwody kwadratów tworzą nieskończony ciąg geometryczny.\n\n**Oblicz sumę wszystkich jego wyrazów.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $3(3+\\sqrt5)a$.'}, {'pkt': 3, 'kryterium': 'Zapis sumy z $q=\\frac{\\sqrt5}3$.'}, {'pkt': 2, 'kryterium': '$q=\\frac{\\sqrt5}3$.'}, {'pkt': 1, 'kryterium': 'Bok $K_2$: $\\frac{\\sqrt5}3a$.'}],
   odpowiedz='$3(3+\\sqrt5)a$', hint=['Bok $K_2$: przyprostokątne $\\frac a3$ i $\\frac{2a}3$.', '$L=\\frac{4a}{1-q}$.'],
   rozwiazanie='$q=\\frac{\\sqrt5}3$, $L=\\frac{4a}{1-\\frac{\\sqrt5}3}=\\frac{12a}{3-\\sqrt5}=3(3+\\sqrt5)a$.')

tw('11', 5, '**Wyznacz wszystkie wartości parametru $m\\ne1$, dla których równanie** $x^2+2x-\\frac{m-4}{m-1}=0$ **ma dwa różne rozwiązania spełniające warunek** $x_1^3+x_2^3\\gt-11$. ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in\\left(\\frac52,7\\right)$.'}, {'pkt': 4, 'kryterium': 'Oba warunki, błąd w części wspólnej.'}, {'pkt': 3, 'kryterium': 'Warunek z pierwiastkami: $m\\in(1,7)$.'},
            {'pkt': 2, 'kryterium': 'Nierówność $-8-\\frac{6(m-4)}{m-1}\\gt-11$.'}, {'pkt': 1, 'kryterium': '$\\Delta\\gt0\\iff m\\lt1\\vee m\\gt\\frac52$.'}],
   odpowiedz='$m\\in\\left(\\frac52,7\\right)$', hint=['$x_1+x_2=-2$, $x_1x_2=-\\frac{m-4}{m-1}$.', '$x_1^3+x_2^3=-8+6x_1x_2$.'],
   rozwiazanie='$\\Delta=\\frac{4(2m-5)}{m-1}\\gt0$; $\\frac{m-7}{m-1}\\lt0\\iff m\\in(1,7)$. Część wspólna: $\\left(\\frac52,7\\right)$.')

W12 = 'Funkcja $f$ jest określona wzorem $f(x)=16^{\\log_2x}+\\log_3\\sqrt8\\cdot\\log_29\\cdot x^2-10x$ dla $x\\gt0$.'
tw('12.1', 2, '**Wykaż, że** dla każdej liczby dodatniej $x$ wzór funkcji $f$ można zapisać w postaci $f(x)=x^4+3x^2-10x$.', wstep=W12,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawne przekształcenie.'}, {'pkt': 1, 'kryterium': '$16^{\\log_2x}=x^4$ albo $\\log_3\\sqrt8\\cdot\\log_29=3$.'}],
   odpowiedz='dowód', hint=['$16^{\\log_2x}=(2^{\\log_2x})^4$.', '$\\log_3\\sqrt8=\\frac32\\log_32$, $\\log_29=2\\log_23$.'],
   rozwiazanie='$x^4+\\frac32\\cdot2\\cdot\\log_32\\cdot\\log_23\\cdot x^2-10x=x^4+3x^2-10x$.')
tw('12.2', 4, '**Oblicz najmniejszą wartość funkcji $f$.** ' + Z + ' Przyjmij, że $f(x)=x^4+3x^2-10x$ dla $x\\gt0$.', wstep=W12,
   schemat=[{'pkt': 4, 'kryterium': 'Minimum dla $x=1$ i $f(1)=-6$.'}, {'pkt': 3, 'kryterium': 'Uzasadnienie minimum w $x=1$.'}, {'pkt': 2, 'kryterium': 'Rozwiązanie $4x^3+6x-10=0$: $x=1$.'}, {'pkt': 1, 'kryterium': '$f\'(x)=4x^3+6x-10$.'}],
   odpowiedz='$-6$', hint=['$f\'(x)=4x^3+6x-10$.', '$2x^3+3x-5=(x-1)(2x^2+2x+5)$.'],
   rozwiazanie='$f\'\\lt0$ na $(0,1)$, $f\'\\gt0$ dla $x\\gt1$; $f(1)=-6$.')

tw('13', 6, 'Prosta $l$: $x-y-1=0$ przecina parabolę $y=2x^2-5x+3$ w punktach $A$ i $B$ ($A$ ma mniejszą pierwszą współrzędną). Odcinek $AB$ jest średnicą okręgu $\\mathcal O$. Punkt $C$ leży na okręgu $\\mathcal O$ nad prostą $l$, a kąt $BAC$ jest ostry i ma miarę $\\alpha$, $\\operatorname{tg}\\alpha=\\frac12$.\n\n**Oblicz współrzędne punktu $C$.** ' + Z,
   schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik: $C=\\left(\\frac75,\\frac65\\right)$.'}, {'pkt': 5, 'kryterium': 'Układ: prosta $AC$ i okrąg.'}, {'pkt': 4, 'kryterium': 'Prosta $AC$: $y=3(x-1)$ albo okrąg $\\left(x-\\frac32\\right)^2+\\left(y-\\frac12\\right)^2=\\frac12$.'},
            {'pkt': 3, 'kryterium': 'Nachylenie prostej $AC$: $3$, i punkty $A$, $B$.'}, {'pkt': 2, 'kryterium': '$A=(1,0)$, $B=(2,1)$.'}, {'pkt': 1, 'kryterium': 'Równanie $2x^2-6x+4=0$.'}],
   odpowiedz='$C=\\left(\\frac75,\\frac65\\right)$', hint=['$A=(1,0)$, $B=(2,1)$; prosta $AB$ jest nachylona pod kątem $45^\\circ$.', 'Nachylenie $AC$: $\\frac{1+\\frac12}{1-\\frac12}=3$.'],
   rozwiazanie='$AC$: $y=3x-3$; z okręgiem: $5x^2-12x+7=0$, $x=\\frac75$ (bo $x=1$ to $A$). $C=\\left(\\frac75,\\frac65\\right)$.')

# ---------- kontrola rachunków ----------
assert 5 * .88 ** 5 >= 2.5 > 5 * .88 ** 6
p = Fr(1, 3); assert 6 * p ** 5 * (1 - p) + p ** 6 == Fr(13, 729)
f = lambda x: (x * x + 3 * x) / (x * x + x + 2); assert f(1) == 1 and math.isclose((f(1 + 1e-6) - f(1 - 1e-6)) / 2e-6, .5, rel_tol=1e-6)
assert all((x ** 3 - x * x * (6 - x) <= x * (6 - x) ** 2 - (6 - x) ** 3) == (x == 3) for x in (0, 1, 2, 3, 4))
x = math.sqrt(3) - 1; assert math.isclose(3 * math.sqrt(3) - x, 2 * math.sqrt(3) + 1)
g = lambda x: 4 * math.sin(3 * x) * math.cos(5 * x) - 2 * math.sin(8 * x) - math.sqrt(3); assert all(abs(g(x)) < 1e-9 for x in (-math.pi / 6, 2 * math.pi / 3))
S, Bc, H = (0, 3, 3), (6, 0, 0), (0, 6, 6); cr = lambda u, v: (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]); sub = lambda u, v: tuple(a - b for a, b in zip(u, v))
assert math.isclose(math.hypot(*cr(sub(S, Bc), sub(H, Bc))) / math.hypot(*sub(S, Bc)), 2 * math.sqrt(3))
assert math.isclose(18 * math.sqrt(2) / 2, 9 * math.sqrt(2))
s = lambda x: abs(x - 1) < 7 - abs(x + 3); assert all(s(x) == (-4.5 < x < 2.5) for x in [i / 7 + .01 for i in range(-50, 40)])
q = math.sqrt(5) / 3; assert math.isclose(4 / (1 - q), 3 * (3 + math.sqrt(5)))
ok = lambda m: m != 1 and 4 + 4 * (m - 4) / (m - 1) > 0 and -8 - 6 * (m - 4) / (m - 1) > -11
assert all(ok(m) == (2.5 < m < 7) for m in [i / 7 + .003 for i in range(-50, 80)])
assert math.isclose(16 ** math.log2(1.7), 1.7 ** 4) and math.isclose(math.log(8 ** .5, 3) * math.log2(9), 3)
f12 = lambda x: x ** 4 + 3 * x * x - 10 * x; assert f12(1) == -6 and min(f12(i / 1000) for i in range(1, 3000)) >= -6
C = (1.4, 1.2); assert math.isclose((C[0] - 1.5) ** 2 + (C[1] - .5) ** 2, .5) and C[1] > C[0] - 1 and math.isclose(math.atan(3) - math.atan(1), math.atan(.5))
assert 2 * 1 - 5 + 3 == 0 and 2 * 4 - 10 + 3 == 1

B.zapisz()
