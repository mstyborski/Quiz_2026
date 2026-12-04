#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza PR maj 2025 → dopisywane do matura/data/arkusze/PR-2025-05.json
(sufiks -B, pole blizniak_od). Ta sama struktura i wymagania co oryginał, inne liczby lub konfiguracja.
Wyniki sprawdzone rachunkiem (asercje na końcu pliku). Skrypt jest idempotentny."""
import itertools, math
from fractions import Fraction as Fr
from wspolne import Blizniaki

B = Blizniaki('PR-2025-05', 'matura PR, maj 2025')
tw = B.tw
Z = 'Zapisz obliczenia.'

tw('1', 2, 'Liczebność $N$ populacji pewnego gatunku drożdży zmienia się w czasie zgodnie z zależnością wykładniczą $N(t)=N_0\\cdot k^t$ dla $t\\ge0$, gdzie $N_0$ – liczebność w chwili $t=0$, $k$ – stała dodatnia, $t$ – czas w godzinach. Na początku obserwacji liczebność była równa $8000$, a po trzech godzinach – $13\\,824$.\n\n**Oblicz, o ile procent wzrastała liczebność populacji w ciągu każdej godziny.** ' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $20\\%$.'}, {'pkt': 1, 'kryterium': 'Równanie $13\\,824=8000\\cdot k^3$.'}],
   odpowiedz='o $20\\%$', hint=['$N(3)=8000\\cdot k^3$.', '$\\frac{13\\,824}{8000}=1{,}728=1{,}2^3$.'],
   rozwiazanie='$k^3=1{,}728$, $k=1{,}2$: co godzinę liczebność rośnie o $20\\%$.')

tw('2', 3, '**Wykaż, że** dla każdej dodatniej liczby rzeczywistej $a$ i dla każdej dodatniej liczby rzeczywistej $b$ takich, że $b\\ne\\frac13a$, prawdziwa jest nierówność\n$$(a+3b)^3\\gt12a^2b+36ab^2 .$$',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie: $(a-3b)^2(a+3b)\\gt0$ z uzasadnieniem znaków czynników.'}, {'pkt': 2, 'kryterium': 'Postać $(a-3b)^2(a+3b)\\gt0$.'},
            {'pkt': 1, 'kryterium': 'Wzór na sześcian sumy i postać $a^2(a-3b)-9b^2(a-3b)\\gt0$.'}],
   odpowiedz='dowód', hint=['Po rozpisaniu: $a^3-3a^2b-9ab^2+27b^3\\gt0$.', 'Grupuj: $a^2(a-3b)-9b^2(a-3b)$.'],
   rozwiazanie='$a^3-3a^2b-9ab^2+27b^3=(a-3b)(a^2-9b^2)=(a-3b)^2(a+3b)\\gt0$, bo $a+3b\\gt0$ i $a\\ne3b$.')

tw('3', 3, 'W trójkącie równobocznym $ABC$ punkt $D$ leży na boku $BC$. Stosunek pola trójkąta $ABD$ do pola trójkąta $ADC$ jest równy $\\sqrt3+1$.\n\n**Oblicz miarę kąta $DAC$.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $15^\\circ$.'}, {'pkt': 2, 'kryterium': 'Równanie z jedną funkcją kąta $\\alpha$, np. $\\frac{\\sqrt3}2\\operatorname{ctg}\\alpha-\\frac12=\\sqrt3+1$.'},
            {'pkt': 1, 'kryterium': 'Równanie $\\frac{\\sin(60^\\circ-\\alpha)}{\\sin\\alpha}=\\sqrt3+1$.'}],
   odpowiedz='$15^\\circ$', hint=['$\\frac{P_{ABD}}{P_{ADC}}=\\frac{\\sin(60^\\circ-\\alpha)}{\\sin\\alpha}$.', 'Wyznacz $\\operatorname{ctg}\\alpha$ i rozpoznaj kąt: $\\operatorname{ctg}15^\\circ=2+\\sqrt3$.'],
   rozwiazanie='$\\frac{\\sqrt3}2\\operatorname{ctg}\\alpha=\\sqrt3+\\frac32$, $\\operatorname{ctg}\\alpha=2+\\sqrt3$, $\\alpha=15^\\circ$.')

tw('4', 3, 'Doświadczenie losowe polega na pięciokrotnym rzucie symetryczną sześcienną kostką do gry.\n\n**Oblicz prawdopodobieństwo zdarzenia polegającego na tym, że otrzymamy co najmniej jeden raz sześć oczek, pod warunkiem że otrzymamy dokładnie dwa razy pięć oczek.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $\\frac{61}{125}$.'}, {'pkt': 2, 'kryterium': '$|B|=\\binom52\\cdot5^3$ i $|A\\cap B|=\\binom52(5^3-4^3)$.'}, {'pkt': 1, 'kryterium': 'Moc zdarzenia $B$ albo $A\\cap B$.'}],
   odpowiedz='$\\frac{61}{125}$', hint=['$|B|$: miejsca dwóch piątek i dowolne (nie-piątki) na pozostałych trzech miejscach.', 'Od $|B|$ odejmij wyniki bez szóstki.'],
   rozwiazanie='$|B|=10\\cdot125=1250$, $|A\\cap B|=10(125-64)=610$, $P=\\frac{610}{1250}=\\frac{61}{125}$.')

tw('5', 4, '**Rozwiąż nierówność**\n$$|x-1|-3\\cdot|x+2|\\lt-4 .$$\n' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x\\in\\left(-\\infty,-\\frac{11}2\\right)\\cup\\left(-\\frac14,+\\infty\\right)$.'}, {'pkt': 3, 'kryterium': 'Trzy przedziały i rozwiązanie w dwóch z nich.'},
            {'pkt': 2, 'kryterium': 'Trzy przedziały i rozwiązanie w jednym z nich.'}, {'pkt': 1, 'kryterium': 'Przedziały i nierówność bez wartości bezwzględnej w jednym z nich.'}],
   odpowiedz='$x\\in\\left(-\\infty,-\\frac{11}2\\right)\\cup\\left(-\\frac14,+\\infty\\right)$', hint=['Punkty podziału: $-2$ i $1$.', 'W każdym przedziale weź część wspólną rozwiązania z przedziałem.'],
   rozwiazanie='$x\\lt-2$: $2x+7\\lt-4$, $x\\lt-\\frac{11}2$. $-2\\le x\\lt1$: $-4x-5\\lt-4$, $x\\gt-\\frac14$. $x\\ge1$: $-2x-7\\lt-4$, $x\\gt-\\frac32$ – cały przedział.')

tw('6', 4, 'Ciąg $(a_n)$, określony dla $n\\ge1$, jest geometryczny i zbieżny. W tym ciągu $a_1+a_3=10$ i $a_1^2+a_3^2=82$.\n\n**Oblicz sumę wszystkich wyrazów tego ciągu. Rozważ wszystkie przypadki.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac{27}2$ lub $\\frac{27}4$.'}, {'pkt': 3, 'kryterium': 'Wszystkie pary $(a_1,q)$: $(9,\\pm\\frac13)$, $(1,\\pm3)$.'},
            {'pkt': 2, 'kryterium': 'Obliczenie $a_1=1$ oraz $a_1=9$.'}, {'pkt': 1, 'kryterium': 'Równanie $a_1^2+(10-a_1)^2=82$.'}],
   odpowiedz='$\\frac{27}2$ lub $\\frac{27}4$', hint=['Podstaw $a_3=10-a_1$.', 'Odrzuć przypadki z $|q|\\ge1$.'],
   rozwiazanie='$a_1^2-10a_1+9=0$, $a_1\\in\\{1,9\\}$. Dla $a_1=1$: $q=\\pm3$ – ciąg rozbieżny. Dla $a_1=9$: $q=\\pm\\frac13$, $S=\\frac{9}{2/3}=\\frac{27}2$ lub $S=\\frac9{4/3}=\\frac{27}4$.')

tw('7', 4, 'W trapezie $ABCD$ o podstawach $AB$ i $CD$ punkty $E$ i $F$ są środkami ramion $AD$ i $BC$. Stosunek pola trapezu $EFCD$ do pola trapezu $ABFE$ jest równy $\\frac35$.\n\n**Wykaż, że** $\\dfrac{|CD|}{|AB|}=\\dfrac13$.',
   schemat=[{'pkt': 4, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 3, 'kryterium': 'Związek między podstawami, np. $\\frac{a+3b}{3a+b}=\\frac35$.'},
            {'pkt': 2, 'kryterium': 'Równanie z polami trapezów oraz $|EF|=\\frac{a+b}2$.'}, {'pkt': 1, 'kryterium': 'Jedno z równań z polami.'}],
   odpowiedz='dowód', hint=['$|EF|=\\frac{a+b}{2}$, oba trapezy mają wysokość $\\frac h2$.', '$\\frac{d+b}{a+d}=\\frac35$ – podstaw $d$ i uprość.'],
   rozwiazanie='$\\frac{\\frac{a+b}2+b}{a+\\frac{a+b}2}=\\frac{a+3b}{3a+b}=\\frac35\\Rightarrow5a+15b=9a+3b\\Rightarrow a=3b$.')

tw('8', 5, 'W kartezjańskim układzie współrzędnych dane są okręgi\n$$\\mathcal O_1:\\ (x-2)^2+(y-1)^2=10,\\qquad\\mathcal O_2:\\ (x+1)^2+(y-2)^2=20 .$$\nTe okręgi przecinają się w punktach $A$ oraz $B$, przy czym punkt $A$ ma drugą współrzędną dodatnią. Punkt $M$ spełnia warunek $\\overrightarrow{AM}=3\\cdot\\overrightarrow{BM}$.\n\n**Oblicz współrzędne punktów $A$, $B$ oraz $M$.** ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $A=(3,4)$, $B=(1,-2)$, $M=(0,-5)$.'}, {'pkt': 4, 'kryterium': 'Równanie wektorowe dla $M$ z poprawnymi $A$, $B$.'},
            {'pkt': 3, 'kryterium': 'Współrzędne $A$ i $B$.'}, {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą dla punktów wspólnych.'}, {'pkt': 1, 'kryterium': 'Prosta $AB$: $y=3x-5$.'}],
   odpowiedz='$A=(3,4)$, $B=(1,-2)$, $M=(0,-5)$', hint=['Odejmij równania okręgów: prosta $AB$ ma równanie $y=3x-5$.', '$M-A=3(M-B)$, więc $M=\\frac{3B-A}{2}$.'],
   rozwiazanie='$y=3x-5$ w $\\mathcal O_1$: $(x-2)^2+(3x-6)^2=10\\Rightarrow(x-2)^2=1$, $x=3$ lub $x=1$. $A=(3,4)$, $B=(1,-2)$, $M=\\frac{3B-A}2=(0,-5)$.')

tw('9', 5, '**Rozwiąż równanie**\n$$\\cos^2x-\\sqrt3\\sin(2x)-\\sin^2x=0$$\nw przedziale $[-\\pi,\\pi]$. ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $-\\frac{11\\pi}{12},-\\frac{5\\pi}{12},\\frac{\\pi}{12},\\frac{7\\pi}{12}$.'}, {'pkt': 4, 'kryterium': 'Rozwiązania w przedziale z jednym błędem.'},
            {'pkt': 3, 'kryterium': 'Rozwiązanie w $\\mathbb R$: $x=\\frac\\pi{12}+\\frac{k\\pi}2$.'}, {'pkt': 2, 'kryterium': 'Równanie $\\operatorname{tg}2x=\\frac{\\sqrt3}3$ (z uzasadnieniem $\\cos2x\\ne0$).'},
            {'pkt': 1, 'kryterium': 'Postać $\\cos2x-\\sqrt3\\sin2x=0$.'}],
   odpowiedz='$-\\frac{11\\pi}{12},\\ -\\frac{5\\pi}{12},\\ \\frac{\\pi}{12},\\ \\frac{7\\pi}{12}$', hint=['$\\cos^2x-\\sin^2x=\\cos2x$.', 'Gdy $\\cos2x=0$, to $\\sin2x=\\pm1$ i równość nie zachodzi – można dzielić.'],
   rozwiazanie='$\\cos2x=\\sqrt3\\sin2x\\Rightarrow\\operatorname{tg}2x=\\frac{\\sqrt3}3$, $2x=\\frac\\pi6+k\\pi$, $x=\\frac\\pi{12}+\\frac{k\\pi}2$; w $[-\\pi,\\pi]$: $k=-2,-1,0,1$.')

tw('10', 5, 'Podstawą ostrosłupa $ABCDS$ jest kwadrat $ABCD$ o boku $5$. Krawędź boczna $SA$ jest wysokością ostrosłupa. Cosinus kąta $\\beta$ między ścianami bocznymi $CDS$ i $BCS$ jest równy $\\left(-\\frac{25}{169}\\right)$.\n\n**Oblicz pole powierzchni bocznej tego ostrosłupa.** ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $125$.'}, {'pkt': 4, 'kryterium': 'Obliczenie $|SB|=13$ i $|SA|=12$.'},
            {'pkt': 3, 'kryterium': 'Obliczenie $|BE|$ i $|CE|$ ($E$ – spodek wysokości z $B$ w trójkącie $BCS$).'}, {'pkt': 2, 'kryterium': 'Obliczenie $|BE|=\\frac{65}{\\sqrt{194}}$ albo zależności $\\cos\\beta=-\\frac{a^2}{h^2+a^2}$.'},
            {'pkt': 1, 'kryterium': 'Twierdzenie cosinusów w trójkącie $BED$ z kątem $\\beta$.'}],
   odpowiedz='$125$', hint=['Kąt między ścianami to kąt $BED$, $BE\\perp SC$, $DE\\perp SC$.', 'Wykaż, że $\\cos\\beta=-\\frac{a^2}{|SB|^2}$: z tego $|SB|=13$, a $|SA|=\\sqrt{169-25}$.'],
   rozwiazanie='$|BE|=\\frac{a\\cdot|SB|}{|SC|}$, $\\cos\\beta=1-\\frac{a^2}{|BE|^2}=1-\\frac{|SC|^2}{|SB|^2}=-\\frac{a^2}{|SB|^2}$, więc $|SB|=13$, $|SA|=12$. $P_b=2\\cdot\\frac12\\cdot5\\cdot12+2\\cdot\\frac12\\cdot5\\cdot13=125$.')

tw('11', 6, 'Funkcja $f$ jest określona wzorem\n$$f(x)=-(m+4)x^2-2(2m+3)x+m-6$$\ndla każdej liczby rzeczywistej $x$, gdzie $m\\ne-4$.\n\n**Wyznacz wszystkie wartości parametru $m$, dla których funkcja $f$ ma dokładnie dwa miejsca zerowe $x_1$, $x_2$ tego samego znaku, spełniające warunek** $(x_1-x_2)^2\\le180$. ' + Z,
   schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik: $m\\in\\left[-\\frac72,-3\\right)\\cup(1,6)$.'}, {'pkt': 5, 'kryterium': 'Trzy warunki rozwiązane, błąd w części wspólnej.'},
            {'pkt': 4, 'kryterium': 'Nierówność $(x_1-x_2)^2\\le180$: $m\\le-\\frac{21}4\\vee m\\ge-\\frac72$ i jeden z pozostałych warunków.'}, {'pkt': 3, 'kryterium': '$\\Delta\\gt0$, $x_1x_2\\gt0$ i nierówność z $m$ dla warunku trzeciego.'},
            {'pkt': 2, 'kryterium': '$\\Delta\\gt0$: $m\\in(-\\infty,-3)\\cup(1,\\infty)$ oraz $x_1x_2\\gt0$: $m\\in(-4,6)$.'}, {'pkt': 1, 'kryterium': 'Jeden z warunków $\\Delta\\gt0$, $x_1x_2\\gt0$.'}],
   odpowiedz='$m\\in\\left[-\\frac72,-3\\right)\\cup(1,6)$', hint=['$\\Delta=20(m+3)(m-1)$, $x_1x_2=\\frac{m-6}{-(m+4)}$.', '$(x_1-x_2)^2=\\frac{\\Delta}{(m+4)^2}$.'],
   rozwiazanie='$\\Delta\\gt0\\iff m\\lt-3\\vee m\\gt1$; $\\frac{6-m}{m+4}\\gt0\\iff m\\in(-4,6)$; $(m+3)(m-1)\\le9(m+4)^2\\iff8m^2+70m+147\\ge0\\iff m\\le-\\frac{21}4\\vee m\\ge-\\frac72$. Część wspólna: $\\left[-\\frac72,-3\\right)\\cup(1,6)$.')

W12 = 'Rozważamy wszystkie stożki, których wysokość jest większa od $6$, a odległość środka podstawy od tworzącej jest równa $6$.'
tw('12.1', 2, '**Wykaż, że** objętość $V$ stożka jako funkcja wysokości $h$ wyraża się wzorem $V(h)=\\dfrac\\pi3\\cdot\\dfrac{36h^3}{h^2-36}$.', wstep=W12,
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 1, 'kryterium': 'Związek $rh=6\\sqrt{r^2+h^2}$.'}],
   odpowiedz='dowód', hint=['Odległość $6$ to wysokość trójkąta prostokątnego o przyprostokątnych $r$ i $h$.', 'Pole liczone dwoma sposobami: $rh=6\\sqrt{r^2+h^2}$.'],
   rozwiazanie='$r^2h^2=36(r^2+h^2)\\Rightarrow r^2=\\frac{36h^2}{h^2-36}$, $V=\\frac13\\pi r^2h$.')

tw('12.2', 4, 'Objętość stożka wyraża się wzorem $V(h)=\\dfrac\\pi3\\cdot\\dfrac{36h^3}{h^2-36}$ dla $h\\in(6,+\\infty)$.\n\n**Wyznacz wysokość stożka o najmniejszej objętości i oblicz tę objętość.** ' + Z, wstep=W12,
   schemat=[{'pkt': 4, 'kryterium': 'Minimum dla $h=6\\sqrt3$ z uzasadnieniem i $V=108\\sqrt3\\,\\pi$.'}, {'pkt': 3, 'kryterium': 'Uzasadnienie minimum w $h=6\\sqrt3$.'},
            {'pkt': 2, 'kryterium': 'Miejsce zerowe pochodnej: $h=6\\sqrt3$.'}, {'pkt': 1, 'kryterium': 'Pochodna funkcji $V$.'}],
   uwagi=['Pochodna ilorazu jako iloraz pochodnych: 0 pkt.'],
   odpowiedz='$h=6\\sqrt3$, $V=108\\sqrt3\\,\\pi$', hint=['Licznik pochodnej: $36h^2(h^2-108)$.', 'Znak pochodnej zmienia się w $h=6\\sqrt3$ z ujemnego na dodatni.'],
   rozwiazanie='$V\'(h)=\\frac\\pi3\\cdot\\frac{36h^2(h^2-108)}{(h^2-36)^2}$; minimum $V(6\\sqrt3)=\\frac\\pi3\\cdot\\frac{36\\cdot648\\sqrt3}{72}=108\\sqrt3\\pi$.')

# ---------- kontrola rachunków ----------
assert 8000 * Fr(6, 5) ** 3 == 13824
assert all(((a + 3 * b) ** 3 > 12 * a * a * b + 36 * a * b * b) == (a != 3 * b) for a in (1, 3, 6) for b in (1, 2, Fr(1, 2)))
al = math.radians(15); assert math.isclose(math.sin(math.radians(60) - al) / math.sin(al), math.sqrt(3) + 1)
R = [r for r in itertools.product(range(1, 7), repeat=5) if r.count(5) == 2]; assert Fr(sum(6 in r for r in R), len(R)) == Fr(61, 125)
s5 = lambda x: abs(x - 1) - 3 * abs(x + 2) < -4; assert all(s5(x) == (x < -5.5 or x > -.25) for x in [i / 9 for i in range(-90, 50)])
assert 9 + 1 == 10 and 81 + 1 == 82 and Fr(9) / (1 - Fr(1, 3)) == Fr(27, 2) and Fr(9) / (1 + Fr(1, 3)) == Fr(27, 4)
a, b = 3, 1; d = Fr(a + b, 2); assert (d + b) / (a + d) == Fr(3, 5)
for p in ((3, 4), (1, -2)): assert (p[0] - 2) ** 2 + (p[1] - 1) ** 2 == 10 and (p[0] + 1) ** 2 + (p[1] - 2) ** 2 == 20
M = (0, -5); assert all(M[i] - (3, 4)[i] == 3 * (M[i] - (1, -2)[i]) for i in (0, 1))
f9 = lambda x: math.cos(x) ** 2 - math.sqrt(3) * math.sin(2 * x) - math.sin(x) ** 2
assert all(abs(f9(k * math.pi / 12)) < 1e-9 for k in (-11, -5, 1, 7)) and sum(abs(f9(x / 1000)) < 1e-3 for x in range(-3141, 3142)) <= 8
a, h = 5, 12; SB, SC = math.hypot(a, h), math.sqrt(h * h + 2 * a * a); BE = a * SB / SC
assert math.isclose((2 * BE ** 2 - 2 * a * a) / (2 * BE ** 2), -25 / 169) and a * h + a * SB == 125
ok = lambda m: m != -4 and 20 * (m + 3) * (m - 1) > 0 and (m - 6) / (-(m + 4)) > 0 and 20 * (m + 3) * (m - 1) / (m + 4) ** 2 <= 180
assert all(ok(m) == (-3.5 <= m < -3 or 1 < m < 6) for m in [Fr(i, 8) for i in range(-80, 80)])
V = lambda h: math.pi / 3 * 36 * h ** 3 / (h * h - 36); assert math.isclose(V(6 * math.sqrt(3)), 108 * math.sqrt(3) * math.pi)
assert min(V(6.01 + i / 100) for i in range(3000)) >= V(6 * math.sqrt(3)) - 1e-6

B.zapisz()
