#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do matury PR (arkusz II) z maja 2002 → dopisywane do PR-2002-05X.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from fractions import Fraction as Fr
from wspolne import Blizniaki

B = Blizniaki('PR-2002-05X', 'matury PR (arkusz II), maj 2002')
tw = B.tw

tw('11', 4, '**Wyznacz wszystkie wartości parametru $m$, dla których równanie** $mx^2-4(m+1)x+m=0$ **nie ma rozwiązania w zbiorze liczb rzeczywistych.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawna odpowiedź: $m\\in\\left(-2,-\\frac23\\right)$.'}, {'pkt': 3, 'kryterium': 'Rozwiązanie $\\Delta\\lt0$.'}, {'pkt': 2, 'kryterium': 'Układ $m\\ne0$, $\\Delta\\lt0$.'}, {'pkt': 1, 'kryterium': 'Przypadek $m=0$.'}],
   odpowiedz='$m\\in\\left(-2,-\\frac23\\right)$', hint=['Dla $m=0$ równanie $-4x=0$ ma rozwiązanie.', '$\\Delta=16(m+1)^2-4m^2=4(m+2)(3m+2)$.'], rozwiazanie='$(m+2)(3m+2)\\lt0\\iff m\\in\\left(-2,-\\frac23\\right)$.')
tw('12', 4, '$A$ i $B$ są zdarzeniami losowymi i $P(B)\\gt0$. **Wykaż, że** $$P(A\\,|\\,B)\\ge1-\\frac{P(A\')}{P(B)} .$$',
   schemat=[{'pkt': 4, 'kryterium': 'Pełny dowód.'}, {'pkt': 3, 'kryterium': '$P(A\\cap B)\\ge P(B)-P(A\')$.'}, {'pkt': 2, 'kryterium': '$P(A\\cap B)\\ge P(A)+P(B)-1$.'}, {'pkt': 1, 'kryterium': '$P(A\\cup B)\\le1$.'}],
   odpowiedz='dowód', hint=['$P(A\\cap B)=P(A)+P(B)-P(A\\cup B)\\ge P(A)+P(B)-1$.', '$P(A)-1=-P(A\')$; podziel przez $P(B)\\gt0$.'], rozwiazanie='$P(A|B)=\\frac{P(A\\cap B)}{P(B)}\\ge\\frac{P(B)-P(A\')}{P(B)}=1-\\frac{P(A\')}{P(B)}$.')
tw('13', 5, '**Sprawdź, że przekształcenie $P((x,y))=(-x,\\ y+2)$ jest izometrią. Wyznacz równanie obrazu okręgu $x^2+y^2-4x=0$ w tym przekształceniu.**',
   schemat=[{'pkt': 5, 'kryterium': 'Dowód izometrii i obraz: $(x+2)^2+(y-2)^2=4$.'}, {'pkt': 4, 'kryterium': 'Dowód i środek obrazu $(-2,2)$.'}, {'pkt': 3, 'kryterium': '$|P(A)P(B)|=|AB|$.'}, {'pkt': 2, 'kryterium': 'Obrazy dwóch punktów.'}, {'pkt': 1, 'kryterium': 'Definicja izometrii.'}],
   uwagi=['Zagadnienie spoza podstawy programowej z 2024 r. (izometrie).'],
   odpowiedz='$(x+2)^2+(y-2)^2=4$', hint=['$|P(A)P(B)|^2=(x_1-x_2)^2+(y_1-y_2)^2$.', 'Okrąg: $(x-2)^2+y^2=4$; obraz środka to $(-2,2)$.'], rozwiazanie='Środek $(2,0)\\mapsto(-2,2)$, promień $2$.')
tw('14', 6, '**Zaznacz na płaszczyźnie zbiór** $F=\\left\\{(x,y):\\ \\log_{\\frac13}(|x|-2)\\ge-1\\wedge|y|\\gt0\\right\\}$ **i napisz równania osi symetrii figury $F$.**',
   schemat=[{'pkt': 6, 'kryterium': 'Szkic i osie $x=0$, $y=0$.'}, {'pkt': 5, 'kryterium': 'Szkic figury.'}, {'pkt': 4, 'kryterium': '$y\\ne0$.'}, {'pkt': 3, 'kryterium': '$x\\in[-5,-2)\\cup(2,5]$.'}, {'pkt': 2, 'kryterium': '$|x|-2\\le3$.'}, {'pkt': 1, 'kryterium': 'Dziedzina $|x|\\gt2$.'}],
   odpowiedz='$x\\in[-5,-2)\\cup(2,5]$, $y\\ne0$; osie $x=0$, $y=0$', hint=['$-1=\\log_{\\frac13}3$, a $\\log_{\\frac13}$ jest malejąca.', 'Dziedzina: $|x|\\gt2$.'], rozwiazanie='$2\\lt|x|\\le5$, $y\\ne0$.')
tw('15', 6, 'Objętość walca jest równa $128\\pi\\ \\text{cm}^3$. **Przedstaw pole powierzchni całkowitej walca jako funkcję promienia podstawy, podaj dziedzinę i wyznacz promień walca o najmniejszym polu powierzchni całkowitej.**',
   schemat=[{'pkt': 6, 'kryterium': '$r=4$ cm z uzasadnieniem minimum.'}, {'pkt': 5, 'kryterium': '$P\'(r)=0\\iff r=4$.'}, {'pkt': 4, 'kryterium': 'Pochodna.'}, {'pkt': 3, 'kryterium': 'Dziedzina $r\\gt0$.'}, {'pkt': 2, 'kryterium': '$P(r)=2\\pi r^2+\\frac{256\\pi}r$.'}, {'pkt': 1, 'kryterium': '$h=\\frac{128}{r^2}$.'}],
   odpowiedz='$P(r)=2\\pi r^2+\\frac{256\\pi}r$, $r\\gt0$; $r=4$ cm', hint=['$h=\\frac{128}{r^2}$.', '$P\'(r)=4\\pi r-\\frac{256\\pi}{r^2}$.'], rozwiazanie='$r^3=64$, $r=4$; $P\'\\lt0$ na $(0,4)$, $P\'\\gt0$ dla $r\\gt4$.')
tw('16', 7, '**Naszkicuj w jednym układzie współrzędnych wykresy funkcji $f(x)=2^{x-1}$ oraz $g(x)=\\left|\\frac{x-1}x\\right|$. Na podstawie rysunku określ liczbę ujemnych i liczbę dodatnich rozwiązań równania $f(x)=g(x)$.**',
   schemat=[{'pkt': 7, 'kryterium': 'Wykresy i odpowiedź: $0$ ujemnych, $1$ dodatnie.'}, {'pkt': 6, 'kryterium': 'Wykres $g$.'}, {'pkt': 5, 'kryterium': 'Wykres $y=1-\\frac1x$.'}, {'pkt': 4, 'kryterium': 'Wykres $y=-\\frac1x$.'}, {'pkt': 3, 'kryterium': 'Postać $1-\\frac1x$.'}, {'pkt': 2, 'kryterium': 'Wykres $f$.'}, {'pkt': 1, 'kryterium': 'Wykres $y=2^x$.'}],
   odpowiedz='$0$ ujemnych, $1$ dodatnie', hint=['$g(x)=\\left|1-\\frac1x\\right|$; dla $x\\lt0$ jest $g(x)\\gt1$, a $f(x)\\lt\\frac12$.', 'Dla $x\\ge1$: $f(x)\\ge1\\gt g(x)$; na $(0,1)$ $g$ maleje od $\\infty$ do $0$.'], rozwiazanie='Jedyne przecięcie leży w przedziale $(0,1)$.')
tw('17', 8, '**Rozwiąż równanie** $2\\sin2x+\\operatorname{tg}x=4\\sin x$ **dla $x\\in\\langle0,2\\pi\\rangle$. Ze zbioru rozwiązań losujemy bez zwracania dwie liczby. Oblicz prawdopodobieństwo, że co najmniej jedna z nich jest wielokrotnością liczby $\\pi$.**',
   schemat=[{'pkt': 8, 'kryterium': 'Poprawny wynik: $\\frac9{10}$.'}, {'pkt': 7, 'kryterium': '$|\\Omega|=10$, $|A|=9$.'}, {'pkt': 6, 'kryterium': '$|\\Omega|=10$.'}, {'pkt': 5, 'kryterium': 'Rozwiązania $\\frac\\pi3$, $\\frac{5\\pi}3$.'}, {'pkt': 4, 'kryterium': 'Rozwiązania $0$, $\\pi$, $2\\pi$.'}, {'pkt': 3, 'kryterium': 'Postać $\\sin x\\,(2\\cos x-1)^2=0$ (przy $\\cos x\\ne0$).'}, {'pkt': 2, 'kryterium': 'Wzór na $\\sin2x$ i $\\operatorname{tg}x$.'}, {'pkt': 1, 'kryterium': 'Dziedzina $\\cos x\\ne0$.'}],
   odpowiedz='$x\\in\\left\\{0,\\frac\\pi3,\\pi,\\frac{5\\pi}3,2\\pi\\right\\}$; $P=\\frac9{10}$', hint=['Wyłącz $\\sin x$: $\\sin x\\left(4\\cos x+\\frac1{\\cos x}-4\\right)=0$.', '$4\\cos^2x-4\\cos x+1=(2\\cos x-1)^2$.'], rozwiazanie='Pięć rozwiązań; zdarzenie przeciwne: $\\left\\{\\frac\\pi3,\\frac{5\\pi}3\\right\\}$, $P=1-\\frac1{10}$.')
tw('18', 10, '**Rozwiąż nierówność** $\\frac1{3^x}+\\frac1{9^x}+\\frac1{27^x}+\\ldots\\gt3^x-0{,}(9)$, gdzie lewa strona jest sumą nieskończonego ciągu geometrycznego.',
   schemat=[{'pkt': 10, 'kryterium': 'Poprawny wynik: $x\\in(0,\\log_32)$.'}, {'pkt': 8, 'kryterium': 'Rozwiązanie nierówności po podstawieniu.'}, {'pkt': 6, 'kryterium': 'Nierówność $\\frac1{3^x-1}\\gt3^x-1$.'}, {'pkt': 4, 'kryterium': 'Suma i $0{,}(9)=1$.'}, {'pkt': 2, 'kryterium': 'Warunek zbieżności $x\\gt0$.'}, {'pkt': 1, 'kryterium': '$a_1=q=3^{-x}$.'}],
   odpowiedz='$x\\in(0,\\log_32)$', hint=['Zbieżność: $3^{-x}\\lt1$, czyli $x\\gt0$. $0{,}(9)=1$.', 'Suma: $\\frac1{3^x-1}$; podstaw $u=3^x-1\\gt0$.'], rozwiazanie='$\\frac1u\\gt u\\iff u\\lt1\\iff3^x\\lt2$.')
tw('19', 10, 'W trójkącie jeden z kątów ma miarę $120^\\circ$, a długości boków są kolejnymi wyrazami ciągu arytmetycznego o sumie $45$. **Wyznacz stosunek pola koła opisanego na tym trójkącie do pola koła wpisanego w ten trójkąt.**',
   schemat=[{'pkt': 10, 'kryterium': 'Poprawny wynik: $\\frac{196}9$.'}, {'pkt': 8, 'kryterium': '$R=7\\sqrt3$ i $r=\\frac{3\\sqrt3}2$.'}, {'pkt': 6, 'kryterium': 'Boki $9$, $15$, $21$.'}, {'pkt': 4, 'kryterium': 'Twierdzenie cosinusów.'}, {'pkt': 2, 'kryterium': 'Środkowy bok $15$.'}, {'pkt': 1, 'kryterium': 'Oznaczenia boków.'}],
   odpowiedz='$\\frac{196}9$', hint=['Boki $15-d$, $15$, $15+d$; kąt $120^\\circ$ naprzeciw najdłuższego.', 'Stosunek pól kół to $\\left(\\frac Rr\\right)^2$.'], rozwiazanie='$d=6$; $R=\\frac{21}{\\sqrt3}=7\\sqrt3$, $P=\\frac{135\\sqrt3}4$, $r=\\frac{3\\sqrt3}2$; $\\left(\\frac{14}3\\right)^2=\\frac{196}9$.')

# ---------- kontrola ----------
ns = lambda m: m != 0 and 16 * (m + 1) ** 2 - 4 * m * m < 0; assert all(ns(m) == (-2 < m < -2 / 3) for m in [i / 23 + .001 for i in range(-100, 40)])
for pa, pb, pab in ((.5, .6, .2), (.7, .4, .3), (.9, .5, .45)): assert pab / pb >= 1 - (1 - pa) / pb - 1e-12
assert all(abs((-(x) + 2) ** 2 + ((y + 2) - 2) ** 2 - 4) < 1e-9 for x, y in ((0, 0), (4, 0), (2, 2)))
inF = lambda x: abs(x) > 2 and math.log(abs(x) - 2, 1 / 3) >= -1 - 1e-12; assert all(inF(x) == (2 < abs(x) <= 5) for x in [i / 7 + .001 for i in range(-50, 50)])
P = lambda r: 2 * math.pi * r * r + 256 * math.pi / r; assert min(P(.5 + i / 1000) for i in range(15000)) >= P(4) - 1e-9
f, g = lambda x: 2 ** (x - 1), lambda x: abs((x - 1) / x); xs = [-30 + i / 1000 for i in range(60001)]
assert sum(1 for a, b in zip(xs, xs[1:]) if b < 0 and (f(a) - g(a)) * (f(b) - g(b)) < 0) == 0 and sum(1 for a, b in zip(xs, xs[1:]) if a > 0 and (f(a) - g(a)) * (f(b) - g(b)) <= 0) == 1
e = lambda x: 2 * math.sin(2 * x) + math.tan(x) - 4 * math.sin(x); assert all(abs(e(x)) < 1e-9 for x in (0, math.pi / 3, math.pi, 5 * math.pi / 3, 2 * math.pi)) and Fr(9, 10) == 1 - Fr(1, 10)
n18 = lambda x: x > 0 and 1 / (3 ** x - 1) > 3 ** x - 1; L = math.log(2, 3); assert all(n18(x) == (0 < x < L) for x in [i / 19 + .003 for i in range(-40, 60)])
assert 21 ** 2 == 81 + 225 + 135 and math.isclose((21 / 3 ** .5 / (135 * 3 ** .5 / 4 / 22.5)) ** 2, 196 / 9)

B.zapisz()
