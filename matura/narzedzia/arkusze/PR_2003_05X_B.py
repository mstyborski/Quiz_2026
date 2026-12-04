#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do matury PR (arkusz II) z maja 2003 → dopisywane do PR-2003-05X.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from math import comb
from fractions import Fraction as Fr
from wspolne import Blizniaki
from rysunki import Graph

B = Blizniaki('PR-2003-05X', 'matury PR (arkusz II), maj 2003')
tw = B.tw


def fig18():
    g = Graph(-4, 3, -8, 12, u=14); d = lambda x: x * x * (x + 2) / 4
    g.fn(d, -4, 3, n=200); g.pt((-4, d(-4)), open_=True); g.pt((3, d(3)), open_=True)
    g.text(g.P(-2.4, 6), "y = f′(x)", italic=True)
    return g.svg()


tw('12', 5, '**Sprawdź, czy funkcja** $f(x)=\\begin{cases}\\dfrac{x(x+1)(x-3)}{x^2-2x-3} & x\\ne-1,\\ x\\ne3\\\\ -1 & x=-1\\\\ 2 & x=3\\end{cases}$ **jest ciągła w punktach $x=-1$ i $x=3$.**',
   schemat=[{'pkt': 5, 'kryterium': 'Ciągła w $-1$, nieciągła w $3$.'}, {'pkt': 3, 'kryterium': 'Granice $-1$ i $3$.'}, {'pkt': 2, 'kryterium': 'Jedna granica.'}, {'pkt': 1, 'kryterium': 'Uproszczenie do $f(x)=x$.'}],
   uwagi=['Ciągłość funkcji jest poza podstawą z 2024 r. (granica – XIII.R1).'],
   odpowiedz='ciągła w $x=-1$, nieciągła w $x=3$', hint=['$x^2-2x-3=(x+1)(x-3)$.', 'Porównaj granicę z wartością funkcji.'], rozwiazanie='$\\lim\\limits_{x\\to-1}f=-1=f(-1)$; $\\lim\\limits_{x\\to3}f=3\\ne2$.')
tw('13', 3, '**Oblicz $P(A\\cap B)$, wiedząc, że $P(A\\cup B)=\\frac34$, $P(A)=\\frac25$, $P(B\')=\\frac12$. Sprawdź, czy zdarzenia $A$ i $B$ są niezależne.**',
   schemat=[{'pkt': 3, 'kryterium': '$P(A\\cap B)=\\frac3{20}$ i stwierdzenie, że są zależne ($\\frac3{20}\\ne\\frac15$).'}, {'pkt': 2, 'kryterium': '$P(A\\cap B)=\\frac3{20}$.'}, {'pkt': 1, 'kryterium': '$P(B)=\\frac12$.'}],
   odpowiedz='$P(A\\cap B)=\\frac3{20}$; zdarzenia zależne', hint=['$P(B)=1-P(B\')$.', 'Porównaj $P(A\\cap B)$ z $P(A)P(B)$.'], rozwiazanie='$\\frac25+\\frac12-\\frac34=\\frac3{20}\\ne\\frac15$.')
tw('14', 4, 'Odcinek $CD$ jest obrazem odcinka $AB$ w jednokładności o skali $k\\lt0$; $A=(-1,1)$, $B=(1,-1)$, $C=(5,3)$, $D=(11,-3)$. **Wyznacz** a) prostą przez $A$ i jej obraz, b) prostą przez $B$ i jej obraz, c) środek jednokładności.',
   schemat=[{'pkt': 4, 'kryterium': 'Środek $(2,0)$.'}, {'pkt': 3, 'kryterium': 'Prosta $BC$: $y=x-2$.'}, {'pkt': 2, 'kryterium': 'Prosta $AD$: $y=-\\frac13x+\\frac23$.'}, {'pkt': 1, 'kryterium': 'Obrazem $A$ jest $D$, obrazem $B$ jest $C$.'}],
   uwagi=['Jednokładność jest poza podstawą z 2024 r.'],
   odpowiedz='a) $y=-\\frac13x+\\frac23$, b) $y=x-2$, c) $(2,0)$', hint=['$\\overrightarrow{DC}=[-6,6]=-3\\overrightarrow{AB}$.', 'Środek to przecięcie prostych $AD$ i $BC$.'], rozwiazanie='$x-2=-\\frac13x+\\frac23\\Rightarrow x=2$, $y=0$.')
tw('15', 5, 'Dane są funkcje $f(x)=3^x$, $g(x)=-x$, $h(x)=x+1$. a) Naszkicuj wykres $f$. b) Wyznacz wzór i naszkicuj wykres $f\\circ g$. c) Wyznacz wzór i naszkicuj wykres $h\\circ f\\circ g$.',
   schemat=[{'pkt': 5, 'kryterium': 'Wykres $y=3^{-x}+1$.'}, {'pkt': 4, 'kryterium': 'Wzór $3^{-x}+1$.'}, {'pkt': 3, 'kryterium': 'Wykres $y=3^{-x}$.'}, {'pkt': 2, 'kryterium': 'Wzór $3^{-x}$.'}, {'pkt': 1, 'kryterium': 'Wykres $y=3^x$.'}],
   uwagi=['Złożenie funkcji jest poza podstawą z 2024 r.'],
   odpowiedz='$(f\\circ g)(x)=3^{-x}$, $(h\\circ f\\circ g)(x)=3^{-x}+1$', hint=['$f(g(x))=3^{-x}$ – symetria względem $Oy$.', 'Dodanie $1$ – przesunięcie w górę, asymptota $y=1$.'], rozwiazanie='$y=\\left(\\frac13\\right)^x+1$.')
tw('16', 5, 'W grze zakreślamy $5$ spośród $35$ liczb. **Oblicz prawdopodobieństwo trafienia co najmniej $4$ z $5$ wylosowanych liczb.** Wynik zaokrąglij do $0{,}00001$.',
   schemat=[{'pkt': 5, 'kryterium': '$\\frac{151}{324\\,632}\\approx0{,}00047$.'}, {'pkt': 4, 'kryterium': '$151$ zdarzeń sprzyjających.'}, {'pkt': 3, 'kryterium': '$\\binom54\\binom{30}1+1$.'}, {'pkt': 2, 'kryterium': '$|\\Omega|=324\\,632$.'}, {'pkt': 1, 'kryterium': '$|\\Omega|=\\binom{35}5$.'}],
   odpowiedz='$\\approx0{,}00047$', hint=['$|\\Omega|=\\binom{35}5$.', '$\\binom54\\cdot30+1$.'], rozwiazanie='$\\frac{151}{324\\,632}\\approx0{,}000465$.')
tw('17', 5, '**Rozwiąż równanie** $2\\sin^2x+3\\cos x-3=0$.',
   schemat=[{'pkt': 5, 'kryterium': '$x=2k\\pi$ lub $x=\\pm\\frac\\pi3+2k\\pi$.'}, {'pkt': 4, 'kryterium': 'Jedna seria.'}, {'pkt': 3, 'kryterium': '$t=1$, $t=\\frac12$.'}, {'pkt': 2, 'kryterium': '$2t^2-3t+1=0$, $t=\\cos x$.'}, {'pkt': 1, 'kryterium': '$\\sin^2x=1-\\cos^2x$.'}],
   odpowiedz='$x=2k\\pi$ lub $x=\\pm\\frac\\pi3+2k\\pi$', hint=['$\\sin^2x=1-\\cos^2x$.', '$2t^2-3t+1=(2t-1)(t-1)$.'], rozwiazanie='$\\cos x=1$ lub $\\cos x=\\frac12$.')
tw('18', 5, 'W tabeli podane są wartości funkcji $f:(-4,3)\\to\\mathbb R$.\n\n| $x$ | $-2$ | $0$ | $2$ |\n|---|---|---|---|\n| $f(x)$ | $\\frac23$ | $1$ | $\\frac{10}3$ |\n\nRysunek przedstawia wykres pochodnej funkcji $f$. a) **Wyznacz** równanie stycznej do wykresu $f$ w punkcie o odciętej $0$. b) **Wyznacz** ekstremum funkcji $f$. c) **Podaj** najmniejszą wartość funkcji $f$.', rysunek=fig18(),
   schemat=[{'pkt': 5, 'kryterium': 'Najmniejsza wartość $\\frac23$.'}, {'pkt': 4, 'kryterium': 'Minimum $f(-2)=\\frac23$.'}, {'pkt': 3, 'kryterium': 'Minimum dla $x=-2$.'}, {'pkt': 2, 'kryterium': 'Styczna $y=1$.'}, {'pkt': 1, 'kryterium': '$f\'(0)=0$.'}],
   odpowiedz='a) $y=1$; b) minimum $\\frac23$ dla $x=-2$; c) $\\frac23$', hint=['Odczytaj $f\'(0)$ z wykresu.', 'Pochodna zmienia znak tylko w $x=-2$.'], rozwiazanie='$f\'\\lt0$ na $(-4,-2)$, $f\'\\ge0$ na $(-2,3)$: minimum $f(-2)=\\frac23$.')
tw('19', 4, 'Funkcja $f$ jest funkcją wykładniczą. **Określ liczbę rozwiązań równania $f(x)+1=m$ w zależności od parametru $m$. Uzasadnij.**',
   schemat=[{'pkt': 4, 'kryterium': '$m\\le1$: brak; $m\\gt1$: jedno – z uzasadnieniem.'}, {'pkt': 3, 'kryterium': 'Odpowiedź i jeden element uzasadnienia.'}, {'pkt': 2, 'kryterium': 'Oba przypadki.'}, {'pkt': 1, 'kryterium': 'Jeden przypadek.'}],
   odpowiedz='$m\\le1$: brak; $m\\gt1$: jedno', hint=['Zbiór wartości $a^x+1$ to $(1,+\\infty)$.', 'Funkcja wykładnicza jest różnowartościowa.'], rozwiazanie='$a^x=m-1$ ma jedno rozwiązanie dla $m-1\\gt0$.')
tw('20', 6, '**Udowodnij indukcyjnie, że** dla każdego $n\\ge1$: $1+5+9+\\ldots+(4n-3)=2n^2-n$.',
   schemat=[{'pkt': 6, 'kryterium': 'Pełny dowód z wnioskiem.'}, {'pkt': 5, 'kryterium': 'Krok indukcyjny.'}, {'pkt': 3, 'kryterium': 'Teza.'}, {'pkt': 2, 'kryterium': 'Założenie.'}, {'pkt': 1, 'kryterium': 'Sprawdzenie dla $n=1$.'}],
   uwagi=['Indukcja matematyczna jest poza podstawą z 2024 r.'],
   odpowiedz='dowód', hint=['$n=1$: $1=2-1$.', '$2k^2-k+(4k+1)=2(k+1)^2-(k+1)$.'], rozwiazanie='$2k^2+3k+1=2(k+1)^2-(k+1)$.')
tw('21', 8, 'W trójkącie $ABC$: $|AC|=6$, $|BC|=2$, $|\\sphericalangle ACB|=60^\\circ$. **Oblicz objętość i pole powierzchni całkowitej bryły powstałej po obrocie trójkąta dookoła boku $BC$.**',
   schemat=[{'pkt': 8, 'kryterium': '$V=18\\pi$, $P=(18\\sqrt3+6\\sqrt{21})\\pi$.'}, {'pkt': 6, 'kryterium': '$V=18\\pi$.'}, {'pkt': 5, 'kryterium': '$|CD|=3$.'}, {'pkt': 4, 'kryterium': '$|AD|=3\\sqrt3$.'}, {'pkt': 3, 'kryterium': '$|AB|=2\\sqrt7$.'}, {'pkt': 2, 'kryterium': 'Opis bryły.'}, {'pkt': 1, 'kryterium': 'Rysunek.'}],
   odpowiedz='$V=18\\pi$, $P=(18\\sqrt3+6\\sqrt{21})\\pi$', hint=['$|CD|=6\\cos60^\\circ=3\\gt2$ – spodek wysokości leży za $B$.', 'Stożek o wysokości $3$ bez stożka o wysokości $1$.'], rozwiazanie='$V=\\frac13\\pi\\cdot27\\cdot2=18\\pi$; $P=\\pi\\cdot3\\sqrt3\\cdot6+\\pi\\cdot3\\sqrt3\\cdot2\\sqrt7$.')
tw('22', 10, '**Rozwiąż równanie** $\\log_2(\\log_4x)=\\log_4(\\log_2x)$.',
   schemat=[{'pkt': 10, 'kryterium': '$x=16$ z dziedziną.'}, {'pkt': 9, 'kryterium': '$x=1$ lub $x=16$ bez dziedziny.'}, {'pkt': 6, 'kryterium': '$(\\log_4x)^2-2\\log_4x=0$.'}, {'pkt': 2, 'kryterium': 'Dziedzina $x\\gt1$.'}, {'pkt': 1, 'kryterium': 'Warunki.'}],
   odpowiedz='$x=16$', hint=['$u=\\log_2x$, $\\log_4x=\\frac u2$; dziedzina $x\\gt1$.', '$\\frac u2=\\sqrt u$.'], rozwiazanie='$u=4$, $x=16$.')

# ---------- kontrola ----------
assert Fr(2, 5) + Fr(1, 2) - Fr(3, 4) == Fr(3, 20) != Fr(2, 5) * Fr(1, 2)
S, k = (2, 0), -3; assert (S[0] + k * (-1 - S[0]), S[1] + k * (1 - S[1])) == (11, -3) and (S[0] + k * (1 - S[0]), S[1] + k * (-1 - S[1])) == (5, 3)
assert comb(35, 5) == 324632 and 5 * 30 + 1 == 151 and round(151 / 324632, 5) == .00047
e = lambda x: 2 * math.sin(x) ** 2 + 3 * math.cos(x) - 3; assert all(abs(e(x)) < 1e-12 for x in (0, math.pi / 3, -math.pi / 3))
F = lambda x: x ** 4 / 16 + x ** 3 / 6 + 1; d = lambda x: x * x * (x + 2) / 4
assert F(0) == 1 and math.isclose(F(-2), 2 / 3) and math.isclose(F(2), 10 / 3) and min(F(-3.99 + i / 100) for i in range(698)) >= F(-2) - 1e-9 and d(-3) < 0 and d(-1) > 0 and d(1) > 0
assert all(sum(4 * i - 3 for i in range(1, n + 1)) == 2 * n * n - n for n in range(1, 40))
AB = math.sqrt(36 + 4 - 12); r = 3 * 3 ** .5; assert math.isclose(AB, 2 * 7 ** .5) and math.isclose(math.pi / 3 * r * r * 2, 18 * math.pi)
x = 16; assert math.isclose(math.log(math.log(x, 4), 2), math.log(math.log(x, 2), 4))

B.zapisz()
