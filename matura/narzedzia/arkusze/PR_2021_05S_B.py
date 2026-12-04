#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza PR maj 2021 (formuła 2015) → dopisywane do PR-2021-05S.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from fractions import Fraction as Fr
from wspolne import Blizniaki, luka
from rysunki import Graph

B = Blizniaki('PR-2021-05S', 'matura PR formuła 2015, maj 2021')
tw = B.tw


def fig2():
    g = Graph(-10, 10, -1, 3, u=16, labels=False); f = lambda x: (abs(math.sin(x)) - 2) / (math.sin(x) - 2)
    g.fn(f, -10, 10, n=400)
    for k, lab in ((-3, '−3π'), (-2, '−2π'), (-1, '−π'), (1, 'π'), (2, '2π'), (3, '3π')):
        q = g.P(k * math.pi, 0); g.text((q[0], q[1] + 14), lab, italic=False, size=10)
    for y in (1, 2, 3):
        q = g.P(0, y); g.text((q[0] - 8, q[1] + 4), str(y), italic=False, size=10)
    return g.svg()


tw('1', 1, 'Różnica $\\cos^2105^\\circ-\\sin^2105^\\circ$ jest równa', typ='wybor',
   opcje={'A': '$-1$', 'B': '$-\\frac{\\sqrt3}2$', 'C': '$-\\frac12$', 'D': '$\\frac{\\sqrt3}2$'}, poprawna='B',
   bledy={'A': '$2\\cdot105^\\circ=210^\\circ$, a nie $180^\\circ$.', 'C': '$\\cos210^\\circ=-\\cos30^\\circ$.', 'D': 'W III ćwiartce cosinus jest ujemny.'},
   hint=['$\\cos^2\\alpha-\\sin^2\\alpha=\\cos2\\alpha$.', '$\\cos210^\\circ=-\\cos30^\\circ$.'], rozwiazanie='$\\cos210^\\circ=-\\frac{\\sqrt3}2$.')
tw('2', 1, 'Na rysunku przedstawiono fragment wykresu funkcji $f$ określonej dla każdej liczby rzeczywistej. Wskaż wzór funkcji $f$.', typ='wybor', rysunek=fig2(),
   opcje={'A': '$f(x)=\\dfrac{\\cos x+1}{|\\cos x|+1}$', 'B': '$f(x)=\\dfrac{\\sin x+1}{|\\sin x|+1}$', 'C': '$f(x)=\\dfrac{|\\cos x|-2}{\\cos x-2}$', 'D': '$f(x)=\\dfrac{|\\sin x|-2}{\\sin x-2}$'}, poprawna='D',
   bledy={'A': 'Ta funkcja przyjmuje wartość $0$ dla $\\cos x=-1$.', 'B': 'Ta funkcja przyjmuje wartość $0$ dla $\\sin x=-1$.', 'C': 'Ta funkcja jest stała wokół $x=0$; na wykresie stała jest na $[0,\\pi]$.'},
   hint=['Funkcja jest równa $1$ na przedziałach $[0,\\pi]$, $[2\\pi,3\\pi]$, … – tam $\\sin x\\ge0$.', 'Wartość w $x=-\\frac\\pi2$: na wykresie około $\\frac13$.'],
   rozwiazanie='Dla $\\sin x\\ge0$: $f(x)=1$; dla $\\sin x=-1$: $\\frac{1-2}{-3}=\\frac13$.')
tw('3', 1, 'Wielomian $W(x)=x^4+4$ jest podzielny przez', typ='wybor',
   opcje={'A': '$x-2$', 'B': '$x^2+2$', 'C': '$x^2-2x+2$', 'D': '$x^2+2x-2$'}, poprawna='C',
   bledy={'A': '$W(2)=20\\ne0$.', 'B': '$(x^2+2)^2=x^4+4x^2+4$.', 'D': 'Wyraz wolny czynnika musi być dodatni ($2\\cdot2=4$).'},
   hint=['$x^4+4=(x^2+2)^2-4x^2$.', 'Różnica kwadratów.'], rozwiazanie='$x^4+4=(x^2-2x+2)(x^2+2x+2)$.')
tw('4', 1, 'Liczba różnych pierwiastków równania $x^2-4|x|+3=0$ jest równa', typ='wybor',
   opcje={'A': '$0$', 'B': '$1$', 'C': '$2$', 'D': '$4$'}, poprawna='D',
   bledy={'A': 'Podstaw $t=|x|$: $t^2-4t+3=0$ ma pierwiastki $1$ i $3$.', 'B': 'Każde dodatnie $t$ daje dwie wartości $x=\\pm t$.', 'C': 'Pierwiastki $t=1$ i $t=3$ dają po dwa rozwiązania.'},
   hint=['$x^2=|x|^2$; podstaw $t=|x|\\ge0$.', '$t^2-4t+3=(t-1)(t-3)$.'], rozwiazanie='$|x|\\in\\{1,3\\}$, więc $x\\in\\{-3,-1,1,3\\}$.')
tw('5', 2, '**Oblicz granicę** $\\lim\\limits_{n\\to\\infty}\\dfrac{(3n-2)^2-(n+1)^2}{(4n+1)^2}$. Wpisz cyfrę jedności i dwie pierwsze cyfry po przecinku rozwinięcia dziesiętnego wyniku.', typ='krotka',
   luki=[luka('Trzy cyfry:', '050', '050', '0,50', '0,5')], schemat=[{'pkt': 2, 'kryterium': 'Poprawne cyfry: $0$, $5$, $0$ (granica $\\frac12$).'}],
   hint=['Porównaj współczynniki przy $n^2$.', 'Licznik: $9-1=8$, mianownik: $16$.'], rozwiazanie='$\\frac{8n^2+\\ldots}{16n^2+\\ldots}\\to\\frac12=0{,}50$.')
tw('6', 3, 'Niech $\\log_312=c$. **Wykaż, że** $\\log_29=\\dfrac4{c-1}$.',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': '$\\log_32=\\frac{c-1}2$.'}, {'pkt': 1, 'kryterium': 'Zamiana podstawy logarytmu.'}],
   odpowiedz='dowód', hint=['$\\log_312=1+2\\log_32$.', '$\\log_29=\\frac{2}{\\log_32}$.'], rozwiazanie='$\\log_32=\\frac{c-1}2$, $\\log_29=\\frac2{\\log_32}=\\frac4{c-1}$.')
tw('7', 3, '**Rozwiąż nierówność** $\\dfrac{2x-1}{2-x}\\le\\dfrac{x+4}{3x}$.',
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $x\\in(-\\infty,-1]\\cup\\left(0,\\frac87\\right]\\cup(2,+\\infty)$.'}, {'pkt': 2, 'kryterium': 'Postać $\\frac{(7x-8)(x+1)}{3x(2-x)}\\le0$.'}, {'pkt': 1, 'kryterium': 'Dziedzina i wspólny mianownik.'}],
   odpowiedz='$x\\in(-\\infty,-1]\\cup\\left(0,\\frac87\\right]\\cup(2,+\\infty)$', hint=['Wspólny mianownik $3x(2-x)$; nie mnóż przez wyrażenie o nieznanym znaku.', 'Licznik: $7x^2-x-8=(7x-8)(x+1)$.'],
   rozwiazanie='$\\frac{7x^2-x-8}{3x(2-x)}\\le0$; znak na przedziałach wyznaczonych przez $-1$, $0$, $\\frac87$, $2$.')
tw('8', 3, 'W trójkącie równobocznym $ABC$ na bokach $AB$ i $AC$ wybrano punkty $D$ i $E$ takie, że $|BD|=|AE|=\\frac14|AB|$. Odcinki $CD$ i $BE$ przecinają się w punkcie $P$.\n\n**Wykaż, że** pole trójkąta $DBP$ jest $52$ razy mniejsze od pola trójkąta $ABC$.',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Podobieństwo $DBP\\sim DCB$ ze skalą $\\frac1{\\sqrt{13}}$.'}, {'pkt': 1, 'kryterium': 'Przystawanie $ABE$ i $BCD$ albo $|CD|=\\sqrt{13}|BD|$.'}],
   odpowiedz='dowód', hint=['$ABE\\cong BCD$, więc $|\\sphericalangle DBP|=|\\sphericalangle DCB|$.', '$|CD|^2=a^2+16a^2-4a^2$ przy $|BD|=a$.'],
   rozwiazanie='Skala $\\frac1{\\sqrt{13}}$: $P_{DBP}=\\frac1{13}P_{DCB}=\\frac1{13}\\cdot\\frac14P_{ABC}=\\frac1{52}P_{ABC}$.')
tw('9', 4, 'Ze zbioru liczb naturalnych czterocyfrowych losujemy jedną liczbę.\n\n**Oblicz prawdopodobieństwo, że jest ona podzielna przez $12$, jeśli wiadomo, że jest podzielna przez $8$.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac13$.'}, {'pkt': 3, 'kryterium': '$|B|=1125$, $|A\\cap B|=375$.'}, {'pkt': 2, 'kryterium': '$A\\cap B$ – podzielne przez $24$, i jedna liczebność.'}, {'pkt': 1, 'kryterium': 'Wzór na prawdopodobieństwo warunkowe.'}],
   odpowiedz='$\\frac13$', hint=['$\\text{NWW}(8,12)=24$.', 'Wielokrotności $8$ od $1000$ do $9992$, wielokrotności $24$ od $1008$ do $9984$.'],
   rozwiazanie='$|B|=1125$, $|A\\cap B|=375$, $P=\\frac13$.')
tw('10', 4, 'Prosta przechodząca przez punkty $A=(4,-2)$ i $B=(1,7)$ jest styczna do okręgu o środku $O=(0,0)$.\n\n**Oblicz promień okręgu i współrzędne punktu styczności.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $r=\\sqrt{10}$, punkt $(3,1)$.'}, {'pkt': 3, 'kryterium': 'Promień i prosta prostopadła przez $O$: $y=\\frac13x$.'}, {'pkt': 2, 'kryterium': '$r=\\sqrt{10}$.'}, {'pkt': 1, 'kryterium': 'Prosta $AB$: $3x+y-10=0$.'}],
   odpowiedz='$r=\\sqrt{10}$, punkt $(3,1)$', hint=['$r=d(O,AB)$.', 'Punkt styczności to rzut $O$ na $AB$.'], rozwiazanie='$AB$: $y=-3x+10$, $r=\\frac{10}{\\sqrt{10}}=\\sqrt{10}$; $y=\\frac13x$ przecina $AB$ w $(3,1)$.')
tw('11', 5, '**Wyznacz wszystkie wartości $m$, dla których trójmian** $9x^2-3(m+2)x+2m$ **ma dwa różne pierwiastki $x_1\\ne0$, $x_2\\ne0$ spełniające warunek** $x_1+x_2\\le\\frac1{x_1}+\\frac1{x_2}$.',
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in(-\\infty,-2]\\cup(0,2)\\cup\\left(2,\\frac92\\right]$.'}, {'pkt': 4, 'kryterium': 'Warunki rozwiązane, błąd w części wspólnej.'},
            {'pkt': 3, 'kryterium': 'Nierówność $\\frac{(m+2)(2m-9)}{6m}\\le0$ rozwiązana.'}, {'pkt': 2, 'kryterium': '$m\\ne2$, $m\\ne0$ i nierówność z $m$.'}, {'pkt': 1, 'kryterium': '$\\Delta=9(m-2)^2\\gt0\\iff m\\ne2$.'}],
   odpowiedz='$m\\in(-\\infty,-2]\\cup(0,2)\\cup\\left(2,\\frac92\\right]$', hint=['$x_1+x_2=\\frac{m+2}3$, $x_1x_2=\\frac{2m}9$.', '$\\frac1{x_1}+\\frac1{x_2}=\\frac{x_1+x_2}{x_1x_2}$.'],
   rozwiazanie='$\\frac{m+2}3\\left(1-\\frac9{2m}\\right)\\le0\\iff\\frac{(m+2)(2m-9)}{6m}\\le0\\iff m\\in(-\\infty,-2]\\cup\\left(0,\\frac92\\right]$; bez $m=2$.')
tw('12', 5, '**Rozwiąż równanie** $\\cos2x=\\frac{\\sqrt2}2(\\cos x+\\sin x)$ **w przedziale** $\\langle0,\\pi\\rangle$.',
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $\\frac\\pi{12}$ oraz $\\frac{3\\pi}4$.'}, {'pkt': 4, 'kryterium': 'Rozwiązania w $\\mathbb R$ i jedno w przedziale.'}, {'pkt': 3, 'kryterium': 'Rozwiązanie w $\\mathbb R$.'},
            {'pkt': 2, 'kryterium': 'Postać $\\cos2x=\\cos\\left(x-\\frac\\pi4\\right)$.'}, {'pkt': 1, 'kryterium': 'Wzór na cosinus różnicy.'}],
   odpowiedz='$\\frac\\pi{12},\\ \\frac{3\\pi}4$', hint=['$\\frac{\\sqrt2}2(\\cos x+\\sin x)=\\cos\\left(x-\\frac\\pi4\\right)$.', '$\\cos\\alpha=\\cos\\beta\\iff\\alpha=\\pm\\beta+2k\\pi$.'],
   rozwiazanie='$x=-\\frac\\pi4+2k\\pi$ lub $x=\\frac\\pi{12}+\\frac{2k\\pi}3$; w przedziale: $\\frac\\pi{12}$, $\\frac{3\\pi}4$.')
tw('13', 4, 'W trójkącie prostokątnym promień okręgu wpisanego jest sześć razy krótszy od przeciwprostokątnej.\n\n**Oblicz sinus większego z kątów ostrych.**',
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac{4+\\sqrt2}6$.'}, {'pkt': 3, 'kryterium': 'Przyprostokątne $\\frac{4\\pm\\sqrt2}6c$.'}, {'pkt': 2, 'kryterium': 'Układ $a+b=\\frac43c$, $a^2+b^2=c^2$.'}, {'pkt': 1, 'kryterium': '$r=\\frac{a+b-c}2=\\frac c6$.'}],
   odpowiedz='$\\frac{4+\\sqrt2}6$', hint=['$r=\\frac{a+b-c}2$.', '$ab=\\frac{(a+b)^2-c^2}2=\\frac7{18}c^2$.'],
   rozwiazanie='$a,b$ – pierwiastki $t^2-\\frac43ct+\\frac7{18}c^2=0$: $t=\\frac{4\\pm\\sqrt2}6c$. $\\sin=\\frac{4+\\sqrt2}6$.')
tw('14', 6, 'Dane są parabola $y=x^2$ i punkty $A=(0,3)$, $B=(1,4)$. Wierzchołek $C$ trójkąta $ABC$ leży na paraboli; $m$ – jego pierwsza współrzędna.\n\na) **Wyznacz pole trójkąta $ABC$ jako funkcję $m$.**\n\nb) **Wyznacz wszystkie $m$, dla których trójkąt $ABC$ jest ostrokątny.**',
   schemat=[{'pkt': 6, 'kryterium': 'a) $P(m)=\\frac12|m^2-m-3|$, $m\\ne\\frac{1\\pm\\sqrt{13}}2$; b) $m\\in\\left(\\frac{-1-\\sqrt{21}}2,\\frac{-1-\\sqrt{13}}2\\right)\\cup\\left(\\frac{-1+\\sqrt{13}}2,\\frac{-1+\\sqrt{21}}2\\right)$.'},
            {'pkt': 5, 'kryterium': 'Część a) i trzy warunki, błąd w części wspólnej.'}, {'pkt': 4, 'kryterium': 'Część a) i dwa warunki.'}, {'pkt': 3, 'kryterium': 'Część a) i jeden warunek.'}, {'pkt': 2, 'kryterium': 'Część a).'}, {'pkt': 1, 'kryterium': 'Wysokość albo $|AB|$.'}],
   odpowiedz='a) $P(m)=\\frac12|m^2-m-3|$; b) $m\\in\\left(\\frac{-1-\\sqrt{21}}2,\\frac{-1-\\sqrt{13}}2\\right)\\cup\\left(\\frac{-1+\\sqrt{13}}2,\\frac{-1+\\sqrt{21}}2\\right)$', hint=['Prosta $AB$: $y=x+3$.', 'Iloczyny skalarne w wierzchołkach muszą być dodatnie; przy $C$ wychodzi $m^4-6m^2-m+12\\gt0$ – zawsze.'],
   rozwiazanie='Przy $A$: $m^2+m-3\\gt0$; przy $B$: $m^2+m-5\\lt0$; przy $C$: zawsze. Część wspólna jak w odpowiedzi.')
tw('15', 7, 'Zbiornik prostopadłościenny otwarty od góry ma pojemność $162\\ \\text{m}^3$ i kwadratowe dno; żaden wymiar nie może przekraczać $9$ m. Koszt: $150$ zł za $1\\ \\text{m}^2$ dna, $100$ zł za $1\\ \\text{m}^2$ ściany.\n\n**Oblicz wymiary zbiornika o najmniejszym koszcie.**',
   schemat=[{'pkt': 7, 'kryterium': 'Funkcja kosztu z dziedziną $[3\\sqrt2,9]$, uzasadnienie minimum, wymiary $6\\times6\\times4{,}5$ m.'}, {'pkt': 6, 'kryterium': 'Jak wyżej z drobnym błędem.'}, {'pkt': 5, 'kryterium': '$x=6$ z uzasadnieniem.'},
            {'pkt': 4, 'kryterium': 'Pochodna i dziedzina.'}, {'pkt': 3, 'kryterium': '$f(x)=150x^2+\\frac{64\\,800}x$ z dziedziną.'}, {'pkt': 2, 'kryterium': 'Funkcja kosztu.'}, {'pkt': 1, 'kryterium': '$h=\\frac{162}{x^2}$.'}],
   odpowiedz='$6$ m $\\times$ $6$ m $\\times$ $4{,}5$ m', hint=['$f(x)=150x^2+100\\cdot4x\\cdot\\frac{162}{x^2}$.', 'Dziedzina: $h\\le9\\Rightarrow x\\ge3\\sqrt2$.'],
   rozwiazanie='$f\'(x)=300x-\\frac{64\\,800}{x^2}=0\\iff x^3=216$, $x=6$; $h=4{,}5$.')

# ---------- kontrola rachunków ----------
assert math.isclose(math.cos(math.radians(210)), -math.sqrt(3) / 2)
f2 = lambda x: (abs(math.sin(x)) - 2) / (math.sin(x) - 2); assert f2(1) == 1 and math.isclose(f2(-math.pi / 2), 1 / 3)
assert all(abs((x * x - 2 * x + 2) * (x * x + 2 * x + 2) - (x ** 4 + 4)) < 1e-9 for x in (-1, .5, 3))
assert sorted(x for x in range(-6, 7) if x * x - 4 * abs(x) + 3 == 0) == [-3, -1, 1, 3]
n = 10 ** 6; assert abs(((3 * n - 2) ** 2 - (n + 1) ** 2) / (4 * n + 1) ** 2 - .5) < 1e-5
c = math.log(12, 3); assert math.isclose(math.log2(9), 4 / (c - 1))
s7 = lambda x: (2 * x - 1) / (2 - x) <= (x + 4) / (3 * x); assert all(s7(x) == (x <= -1 or 0 < x <= 8 / 7 or x > 2) for x in [i / 13 + .001 for i in range(-50, 60)])
assert math.isclose(1 + 16 - 4, 13)
assert sum(1 for k in range(1000, 10000) if k % 8 == 0) == 1125 and sum(1 for k in range(1000, 10000) if k % 24 == 0) == 375
assert 3 * 4 - 2 - 10 == 0 and 3 * 1 + 7 - 10 == 0 and 3 * 3 + 1 - 10 == 0 and math.isclose(math.hypot(3, 1), 10 ** .5)
ok = lambda m: m not in (0, 2) and (m + 2) / 3 <= (m + 2) / 3 / (2 * m / 9); assert all(ok(m) == ((m <= -2 or 0 < m <= 4.5) and m != 2) for m in [i / 7 + .001 for i in range(-50, 50)])
f12 = lambda x: math.cos(2 * x) - 2 ** .5 / 2 * (math.cos(x) + math.sin(x)); assert all(abs(f12(x)) < 1e-12 for x in (math.pi / 12, 3 * math.pi / 4))
cc = 1.0; a, b = (4 + 2 ** .5) / 6, (4 - 2 ** .5) / 6; assert math.isclose(a * a + b * b, 1) and math.isclose((a + b - 1) / 2, 1 / 6)
def acute(m):
    A_, B_, C = (0, 3), (1, 4), (m, m * m); d = lambda p, q, r: (q[0] - p[0]) * (r[0] - p[0]) + (q[1] - p[1]) * (r[1] - p[1])
    return d(A_, B_, C) > 0 and d(B_, A_, C) > 0 and d(C, A_, B_) > 0
s13, s21 = 13 ** .5, 21 ** .5; assert all(acute(m) == ((-1 - s21) / 2 < m < (-1 - s13) / 2 or (-1 + s13) / 2 < m < (-1 + s21) / 2) for m in [i / 50 + .003 for i in range(-200, 200)])
f15 = lambda x: 150 * x * x + 64800 / x; assert min(f15(3 * 2 ** .5 + i / 1000) for i in range(4700)) >= f15(6) - 1e-9 and 162 / 36 == 4.5

B.zapisz()
