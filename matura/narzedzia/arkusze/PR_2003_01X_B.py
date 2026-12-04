#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do próbnej matury PR (arkusz II) ze stycznia 2003 → dopisywane do PR-2003-01X.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from math import comb
from fractions import Fraction as Fr
from wspolne import Blizniaki

B = Blizniaki('PR-2003-01X', 'próbnej matury PR (arkusz II), styczeń 2003')
tw = B.tw

tw('11', 4, '**Wyznacz najmniejszą i największą wartość funkcji** $f(x)=(x+2)(4-x)$ **w przedziale $\\langle-3;5\\rangle$.**',
   schemat=[{'pkt': 4, 'kryterium': 'Największa $9$, najmniejsza $-7$.'}, {'pkt': 3, 'kryterium': '$f(5)=-7$.'}, {'pkt': 2, 'kryterium': '$f(-3)=-7$.'}, {'pkt': 1, 'kryterium': 'Wierzchołek $(1,9)$.'}],
   odpowiedz='największa $9$, najmniejsza $-7$', hint=['Wierzchołek w środku między $-2$ i $4$.', 'Porównaj $f(1)$, $f(-3)$, $f(5)$.'], rozwiazanie='$f(1)=9$, $f(-3)=f(5)=-7$.')
tw('12', 4, 'Dane jest równanie $a^2x+2=4x+a$ z niewiadomą $x$. **Zbadaj liczbę rozwiązań w zależności od parametru $a$.**',
   schemat=[{'pkt': 4, 'kryterium': '$a=2$: nieskończenie wiele; $a=-2$: brak; $a\\ne\\pm2$: jedno.'}, {'pkt': 3, 'kryterium': 'Dwa przypadki.'}, {'pkt': 2, 'kryterium': 'Jeden przypadek.'}, {'pkt': 1, 'kryterium': '$(a-2)(a+2)x=a-2$.'}],
   odpowiedz='$a=2$: nieskończenie wiele; $a=-2$: brak; $a\\ne\\pm2$: jedno', hint=['$(a^2-4)x=a-2$.', 'Osobno $a=2$ i $a=-2$.'], rozwiazanie='$a=2$: $0=0$; $a=-2$: $0=-4$; inaczej $x=\\frac1{a+2}$.')
tw('13', 4, '**Wyznacz $a$ i $b$, przy których funkcja** $g(x)=\\begin{cases}\\dfrac{x^2+a}{x+3} & x\\ne-3\\\\ b & x=-3\\end{cases}$ **jest ciągła w punkcie $x=-3$.**',
   schemat=[{'pkt': 4, 'kryterium': '$a=-9$, $b=-6$.'}, {'pkt': 3, 'kryterium': 'Granica $-6$.'}, {'pkt': 2, 'kryterium': 'Uzasadnienie $a=-9$.'}, {'pkt': 1, 'kryterium': '$a=-9$ bez uzasadnienia.'}],
   uwagi=['Pojęcie ciągłości nie występuje w podstawie z 2024 r. (granica funkcji – XIII.R1).'],
   odpowiedz='$a=-9$, $b=-6$', hint=['Licznik musi się zerować w $-3$: $9+a=0$.', '$\\frac{x^2-9}{x+3}=x-3$.'], rozwiazanie='$\\lim\\limits_{x\\to-3}(x-3)=-6=b$.')
tw('14', 5, 'Suma $n$ początkowych wyrazów ciągu $(a_n)$ wyraża się wzorem $S_n=2n^2-n$. **Wyznacz $a_n$ i wykaż, że ciąg jest arytmetyczny.**',
   schemat=[{'pkt': 5, 'kryterium': '$r=4$ i wniosek.'}, {'pkt': 4, 'kryterium': '$r=a_{n+1}-a_n$.'}, {'pkt': 3, 'kryterium': '$a_n=4n-3$.'}, {'pkt': 2, 'kryterium': '$a_{n+1}=4n+1$.'}, {'pkt': 1, 'kryterium': '$a_{n+1}=S_{n+1}-S_n$.'}],
   odpowiedz='$a_n=4n-3$, $r=4$', hint=['$a_{n+1}=S_{n+1}-S_n$.', 'Sprawdź $a_1=S_1$.'], rozwiazanie='$S_{n+1}-S_n=4n+1$, $a_n=4n-3$, $a_{n+1}-a_n=4$.')
tw('15', 5, 'Ósmy wyraz pewnego ciągu geometrycznego jest równy $3$. **Oblicz iloczyn piętnastu początkowych wyrazów tego ciągu.**',
   schemat=[{'pkt': 5, 'kryterium': '$3^{15}$.'}, {'pkt': 4, 'kryterium': '$(a_1q^7)^{15}$.'}, {'pkt': 3, 'kryterium': '$a_1^{15}q^{105}$.'}, {'pkt': 2, 'kryterium': '$a_1^{15}q^{1+\\ldots+14}$.'}, {'pkt': 1, 'kryterium': '$a_1q^7=3$.'}],
   odpowiedz='$3^{15}$', hint=['$0+1+\\ldots+14=105=15\\cdot7$.', '$a_1q^7=a_8$.'], rozwiazanie='$(a_1q^7)^{15}=3^{15}$.')
tw('16', 4, 'Rzucamy sześć razy symetryczną kostką. **Oblicz prawdopodobieństwo, że „szóstka” wypadnie co najmniej pięć razy.**',
   schemat=[{'pkt': 4, 'kryterium': '$\\frac{31}{46\\,656}$.'}, {'pkt': 3, 'kryterium': 'Zapis ze wzoru Bernoullego.'}, {'pkt': 2, 'kryterium': '$P(5)+P(6)$.'}, {'pkt': 1, 'kryterium': 'Schemat Bernoullego.'}],
   odpowiedz='$\\frac{31}{46\\,656}$', hint=['$n=6$, $p=\\frac16$, $k\\in\\{5,6\\}$.', '$\\binom65\\cdot\\frac5{6^6}+\\frac1{6^6}$.'], rozwiazanie='$\\frac{30+1}{6^6}=\\frac{31}{46\\,656}$.')
tw('17', 5, 'Dane są punkty $A=(-6,-1)$ i $B=(2,3)$. **Wyznacz współrzędne punktu $C$ na osi $Oy$, dla którego kąt $ACB$ jest prosty.**',
   schemat=[{'pkt': 5, 'kryterium': '$C=(0,5)$ lub $C=(0,-3)$.'}, {'pkt': 4, 'kryterium': 'Równanie $y^2-2y-15=0$.'}, {'pkt': 3, 'kryterium': 'Warunek prostopadłości (iloczyn skalarny albo Pitagoras).'}, {'pkt': 1, 'kryterium': '$C=(0,y)$.'}],
   odpowiedz='$C=(0,5)$ lub $C=(0,-3)$', hint=['$|CA|^2+|CB|^2=|AB|^2$.', '$36+(y+1)^2+4+(y-3)^2=64+16$.'], rozwiazanie='$2y^2-4y+50=80\\iff y^2-2y-15=0$.')
tw('18', 4, '**Oblicz cosinus kąta między przekątną sześcianu a przekątną ściany wychodzącą z tego samego wierzchołka.** Sporządź rysunek i zaznacz ten kąt.',
   schemat=[{'pkt': 4, 'kryterium': '$\\frac{\\sqrt6}3$.'}, {'pkt': 3, 'kryterium': 'Trójkąt prostokątny o bokach $a$, $a\\sqrt2$, $a\\sqrt3$.'}, {'pkt': 1, 'kryterium': 'Rysunek z kątem.'}],
   odpowiedz='$\\frac{\\sqrt6}3$', hint=['Krawędź, przekątna ściany i przekątna sześcianu tworzą trójkąt prostokątny.', 'Kąt prosty leży przy końcu przekątnej ściany.'], rozwiazanie='$\\cos\\alpha=\\frac{a\\sqrt2}{a\\sqrt3}=\\frac{\\sqrt6}3$.')
tw('19', 5, 'Trapez równoramienny o obwodzie $40$ cm jest opisany na okręgu, a jego przekątna ma długość $\\sqrt{181}$ cm. **Oblicz pole trapezu.**',
   schemat=[{'pkt': 5, 'kryterium': '$90\\ \\text{cm}^2$.'}, {'pkt': 4, 'kryterium': '$h=9$.'}, {'pkt': 3, 'kryterium': 'Podział podstawy na $\\frac{a+b}2$ i $\\frac{a-b}2$.'}, {'pkt': 2, 'kryterium': '$a+b=20$.'}],
   odpowiedz='$90\\ \\text{cm}^2$', hint=['$a+b=2c$, a $a+b+2c=40$.', '$h^2+\\left(\\frac{a+b}2\\right)^2=181$.'], rozwiazanie='$h^2=181-100=81$, $P=10\\cdot9=90$.')
tw('20', 10, 'Funkcja $h$ jest określona wzorem $h(x)=\\log_3(x^2-1)-\\log_3(x-3)$. **Wyznacz wszystkie wartości parametru $k$, dla których równanie $h(x)=\\log_3k$ ma dwa różne pierwiastki.**',
   schemat=[{'pkt': 10, 'kryterium': '$k\\in(6+4\\sqrt2,+\\infty)$.'}, {'pkt': 8, 'kryterium': 'Warunki $\\Delta\\gt0$, $x_w\\gt3$, $f(3)\\gt0$ rozwiązane.'}, {'pkt': 6, 'kryterium': '$\\Delta\\gt0$: $k\\in(-\\infty,6-4\\sqrt2)\\cup(6+4\\sqrt2,+\\infty)$.'}, {'pkt': 4, 'kryterium': '$x^2-kx+3k-1=0$.'}, {'pkt': 2, 'kryterium': 'Dziedzina $x\\gt3$, $k\\gt0$.'}],
   odpowiedz='$k\\in(6+4\\sqrt2,+\\infty)$', hint=['Dziedzina: $x\\gt3$.', '$x^2-kx+3k-1=0$ ma mieć dwa pierwiastki większe od $3$.'], rozwiazanie='$\\Delta=k^2-12k+4$, $f(3)=8\\gt0$, $\\frac k2\\gt3$.')
tw('21', 10, 'Na kuli o promieniu $R=3$ cm opisujemy stożki. **Wyznacz stożek o najmniejszej objętości; podaj tę objętość, jego promień i wysokość.**',
   schemat=[{'pkt': 10, 'kryterium': '$H=12$, $r=3\\sqrt2$, $V=72\\pi$.'}, {'pkt': 8, 'kryterium': 'Minimum $V(12)$ ze znakiem pochodnej.'}, {'pkt': 6, 'kryterium': '$H=12$.'}, {'pkt': 4, 'kryterium': 'Dziedzina $H\\gt6$.'}, {'pkt': 3, 'kryterium': '$V(H)=\\frac{3\\pi H^2}{H-6}$.'}, {'pkt': 2, 'kryterium': '$r^2=\\frac{9H}{H-6}$.'}],
   uwagi=['Kula wychodzi poza podstawę z 2024 r.; przekrój osiowy to trójkąt z okręgiem wpisanym.'],
   odpowiedz='$H=12$ cm, $r=3\\sqrt2$ cm, $V=72\\pi\\ \\text{cm}^3$', hint=['$r^2=\\frac{R^2H}{H-2R}$.', '$V\'(H)=0\\iff H=4R$.'], rozwiazanie='$V(12)=\\frac{3\\pi\\cdot144}6=72\\pi$, $r^2=18$.')

# ---------- kontrola ----------
f = lambda x: (x + 2) * (4 - x); v = [f(-3 + i / 100) for i in range(801)]; assert max(v) == 9 and min(v) == -7
for a in (1, 3, -1): x = 1 / (a + 2); assert math.isclose(a * a * x + 2, 4 * x + a)
assert abs((((-3.0001) ** 2 - 9) / (-3.0001 + 3)) + 6) < 1e-3
S = lambda n: 2 * n * n - n; assert all(S(n) - S(n - 1) == 4 * n - 3 for n in range(1, 30))
q = .8; a1 = 3 / q ** 7; assert math.isclose(math.prod(a1 * q ** k for k in range(15)), 3 ** 15, rel_tol=1e-9)
assert Fr(comb(6, 5) * 5 + 1, 6 ** 6) == Fr(31, 46656)
for y in (5, -3): assert (-6) * 2 + (-1 - y) * (3 - y) == 0
assert math.isclose(2 ** .5 / 3 ** .5, 6 ** .5 / 3)
assert 9 ** 2 + 10 ** 2 == 181 and 10 * 9 == 90 and 10 > 9
def two(k):
    D = k * k - 12 * k + 4
    return k > 0 and D > 0 and (k - D ** .5) / 2 > 3
assert all(two(k) == (k > 6 + 4 * 2 ** .5) for k in [i / 7 + .001 for i in range(-20, 200)])
V = lambda H: 3 * math.pi * H * H / (H - 6); assert min(V(6.01 + i / 100) for i in range(3000)) >= V(12) - 1e-9 and math.isclose(V(12), 72 * math.pi)

B.zapisz()
