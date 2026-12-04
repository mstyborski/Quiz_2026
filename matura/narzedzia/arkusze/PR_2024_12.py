#!/usr/bin/env python3
"""Arkusz próbny PR grudzień 2024 (CKE, formuła 2023) → matura/data/arkusze/PR-2024-12.json.
Treść i zasady oceniania: CKE (próbny egzamin maturalny, grudzień 2024). Podpowiedzi, rozwiązania skrócone i rysunki: Q Matura."""
import math
from wspolne import Arkusz
from rysunki import Svg, Graph

A = Arkusz('PR-2024-12', 'Próbna CKE PR, grudzień 2024', 'CKE, próbny egzamin maturalny z matematyki, poziom rozszerzony, grudzień 2024, zad. ', poziom='PR', kolejnosc=7.2)
t = A.task
Z = 'Zapisz obliczenia.'


def fig2():
    s = Svg(280, 230); A_, B, C = (20, 200), (260, 200), (150, 30)
    # okrąg styczny do AC i BC, środek na dwusiecznej kąta C, przecina AB
    I = (150, 150); r = 52
    s.poly([A_, B, C]); s.circle(I, r)
    dy = 200 - 150; dx = math.sqrt(r * r - dy * dy); M, N = (150 - dx, 200), (150 + dx, 200)
    for p, n_, dx_, dy_ in ((A_, 'A', -10, 14), (B, 'B', 10, 14), (C, 'C', 0, -8), (M, 'M', -4, 16), (N, 'N', 4, 16)):
        s.text((p[0] + dx_, p[1] + dy_), n_)
    return s.svg()


def fig12():
    a = math.radians(35); s = Svg(300, 200); k = 240
    A_, B = (30, 170), (30 + k, 170)
    # kąt przy A = 2α, przy B = α; C z twierdzenia sinusów
    AC = k * math.sin(a) / math.sin(math.pi - 3 * a); C = (A_[0] + AC * math.cos(2 * a), A_[1] - AC * math.sin(2 * a)); D = ((A_[0] + B[0]) / 2, 170)
    s.poly([A_, B, C]); s.line(C, D)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B, 'B', 10, 14), (C, 'C', 0, -8), (D, 'D', 0, 16)):
        s.text((p[0] + dx, p[1] + dy), n_)
    s.text((A_[0] + 34, A_[1] - 8), '2α', italic=True); s.text((B[0] - 30, B[1] - 6), 'α'); s.text((D[0] - 18, D[1] - 8), 'β')
    return s.svg()


def fig13():
    g = Graph(-1, 9, -1, 13, u=20); f = lambda x: (12 * x - 84) / (x - 8)
    g.fn(f, -1, 7.6); x0 = 4.5; C = (x0, f(x0))
    g.poly([g.P(0, 0), g.P(7, 0), g.P(*C), g.P(0, 10.5)], fill='#e6e6e6')
    for p, n_, dx, dy in (((0, 10.5), 'D', -12, 0), ((7, 0), 'B', 4, 14), (C, 'C', 10, -6), ((0, 0), 'O', -10, 14)):
        q = g.P(*p); g.text((q[0] + dx, q[1] + dy), n_)
    return g.svg()


t('1', 'otwarte', 2, 'II', 'V.14',
  'Ładunek elektryczny zgromadzony w kondensatorze można opisać zależnością $$Q(t)=Q_0\\cdot\\beta^{-t}\\quad\\text{dla } t\\ge0,$$ gdzie $Q_0$ – ładunek w chwili $t=0$ (w milikulombach), $Q(t)$ – ładunek w chwili $t$ (w milikulombach), $\\beta$ – stała dodatnia, $t$ – czas w sekundach. W chwili $t=4$ s w kondensatorze był ładunek $2$ milikulombów, a w chwili $t=6$ s – $18$ milikulombów.\n\n**Oblicz, ile milikulombów ładunku było zgromadzone w kondensatorze w chwili $t=5$ s.** ' + Z,
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $6$ mC.'}, {'pkt': 1, 'kryterium': 'Obliczenie $\\beta=\\frac13$ albo $Q_0=\\frac{2}{81}$.'}],
  odpowiedz='$6$ mC', hint=['Podziel stronami: $\\frac{Q(6)}{Q(4)}=\\beta^{-2}=9$.', 'Stąd $\\beta^{-1}=3$, a $Q(5)=Q(4)\\cdot\\beta^{-1}$.'],
  rozwiazanie='$\\beta^{-2}=9$, $\\beta=\\frac13$, $Q(5)=Q(4)\\cdot3=6$ mC.')

t('2', 'otwarte', 2, 'IV', 'VIII.11',
  'Okrąg $\\mathcal O$ jest styczny do boków $AC$ i $BC$ trójkąta $ABC$ oraz przecina bok $AB$ w punktach $M$ i $N$, przy czym $0\\lt|AM|\\lt|AN|\\lt|AB|$.\n\n**Wykaż, że** jeśli $|AM|=|BN|$, to trójkąt $ABC$ jest równoramienny.',
  rysunek=fig2(),
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 1, 'kryterium': 'Uzasadnienie, że $|CD|=|CE|$ ($D$, $E$ – punkty styczności).'}],
  odpowiedz='dowód', hint=['Odcinki stycznych poprowadzonych z jednego punktu mają równe długości: $|CD|=|CE|$.', 'Potęga punktu: $|AD|^2=|AM|\\cdot|AN|$ oraz $|BE|^2=|BN|\\cdot|BM|$.'],
  rozwiazanie='Z $|AM|=|BN|$ wynika $|AN|=|BM|$, więc $|AD|^2=|AM||AN|=|BN||BM|=|BE|^2$. Stąd $|AC|=|AD|+|DC|=|BE|+|EC|=|BC|$.')

t('3', 'otwarte', 3, 'IV', 'X.5',
  'Iloczyn długości średnicy podstawy walca i wysokości walca jest równy $12\\sqrt3$. Pole powierzchni całkowitej tego walca jest równe $12\\pi(\\sqrt3+1)$.\n\n**Oblicz objętość tego walca.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $18\\sqrt2\\,\\pi$.'}, {'pkt': 2, 'kryterium': 'Obliczenie $r=\\sqrt6$ i $h=3\\sqrt2$.'},
           {'pkt': 1, 'kryterium': 'Dwa równania: $2rh=12\\sqrt3$ i $2\\pi r^2+2\\pi rh=12\\pi(\\sqrt3+1)$.'}],
  odpowiedz='$V=18\\sqrt2\\,\\pi$', hint=['$rh=6\\sqrt3$; podziel drugie równanie przez $2\\pi$: $r^2+rh=6\\sqrt3+6$.', 'Stąd od razu $r^2=6$.'],
  rozwiazanie='$r^2=6$, $r=\\sqrt6$, $h=\\frac{6\\sqrt3}{\\sqrt6}=3\\sqrt2$, $V=\\pi\\cdot6\\cdot3\\sqrt2=18\\sqrt2\\pi$.')

t('4', 'otwarte', 3, 'IV', 'I.R',
  '**Wykaż, że** $$\\frac{1}{\\log_2 35+1}+\\frac{1}{\\log_7 140-\\log_7 2}+\\frac{1}{\\log_5 7+\\log_5 2+1}=1 .$$',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Postać $\\log_{70}2+\\log_{70}7+\\log_{70}5$.'},
           {'pkt': 1, 'kryterium': 'Postać $\\frac1{\\log_270}+\\frac1{\\log_770}+\\frac1{\\log_570}$.'}],
  odpowiedz='dowód', hint=['Każdy mianownik to logarytm liczby $70$: np. $\\log_235+1=\\log_270$.', '$\\frac1{\\log_a b}=\\log_b a$.'],
  rozwiazanie='Mianowniki: $\\log_270$, $\\log_770$, $\\log_570$. Suma odwrotności: $\\log_{70}2+\\log_{70}7+\\log_{70}5=\\log_{70}70=1$.')

t('5', 'otwarte', 3, 'III', 'XII.R1',
  'W pewnej społeczności $35\\%$ osób ma wyższe wykształcenie. Językiem niemieckim dobrze włada $70\\%$ osób z wyższym wykształceniem i $40\\%$ osób bez wyższego wykształcenia. Wybieramy losowo jedną osobę z tej społeczności.\n\n**Oblicz prawdopodobieństwo, że wybierzemy osobę z wyższym wykształceniem, jeżeli wiadomo, że ta osoba dobrze włada językiem niemieckim.** Wynik zaokrąglij do części setnych. ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $0{,}49$.'}, {'pkt': 2, 'kryterium': 'Wzór Bayesa: $\\frac{0{,}35\\cdot0{,}7}{0{,}35\\cdot0{,}7+0{,}65\\cdot0{,}4}$.'},
           {'pkt': 1, 'kryterium': 'Prawdopodobieństwa $P(B_1)=0{,}35$, $P(A|B_1)=0{,}7$, $P(B_2)=0{,}65$, $P(A|B_2)=0{,}4$.'}],
  odpowiedz='$\\approx0{,}49$', hint=['$P(A)$ – dobrze włada niemieckim – policz z prawdopodobieństwa całkowitego.', '$P(B_1|A)=\\frac{P(B_1)P(A|B_1)}{P(A)}$.'],
  rozwiazanie='$P(A)=0{,}245+0{,}26=0{,}505$, $P(B_1|A)=\\frac{0{,}245}{0{,}505}\\approx0{,}49$.')

t('6', 'otwarte', 4, 'III', 'III.R4',
  '**Rozwiąż równanie**\n$$|4x-8|+|x-2|=|2-x|+|x+2|+4 .$$\n' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x=\\frac25$ oraz $x=\\frac{14}3$.'}, {'pkt': 3, 'kryterium': 'Rozwiązanie równania w dwóch przedziałach (przypadkach).'},
           {'pkt': 2, 'kryterium': 'Zapis równania bez wartości bezwzględnej w każdym przedziale.'}, {'pkt': 1, 'kryterium': 'Postać $4|x-2|=|x+2|+4$.'}],
  odpowiedz='$x=\\frac25$ lub $x=\\frac{14}3$', hint=['$|x-2|=|2-x|$ – skróć je, a $|4x-8|=4|x-2|$.', 'Rozważ przedziały wyznaczone przez $-2$ i $2$.'],
  rozwiazanie='$4|x-2|=|x+2|+4$. $x\\ge2$: $4x-8=x+6$, $x=\\frac{14}3$. $-2\\le x\\lt2$: $8-4x=x+6$, $x=\\frac25$. $x\\lt-2$: $8-4x=2-x$, $x=2$ – poza przedziałem.')

t('7', 'otwarte', 4, 'IV', 'IX.R1 IX.R4',
  'W kartezjańskim układzie współrzędnych dane są okrąg o równaniu $(x+1)^2+(y-3)^2=50$ i punkty $A=(6,4)$ oraz $B=(-6,8)$. Punkt $C$ leży na tym okręgu i $|AC|=|BC|$.\n\n**Oblicz współrzędne punktu $C$. Rozważ wszystkie przypadki.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $C=(\\sqrt5-1,\\,3\\sqrt5+3)$ lub $C=(-\\sqrt5-1,\\,-3\\sqrt5+3)$.'},
           {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą, np. $(x+1)^2+(3x+3)^2=50$.'}, {'pkt': 2, 'kryterium': 'Równanie symetralnej odcinka $AB$: $y=3x+6$.'},
           {'pkt': 1, 'kryterium': 'Współczynnik kierunkowy prostej $AB$: $-\\frac13$.'}],
  odpowiedz='$C=(\\sqrt5-1,\\ 3\\sqrt5+3)$ lub $C=(-\\sqrt5-1,\\ 3-3\\sqrt5)$', hint=['Punkty równo odległe od $A$ i $B$ leżą na symetralnej odcinka $AB$.', 'Symetralna: przez środek $(0,6)$, prostopadła do $AB$ ($a=-\\frac13$), więc $y=3x+6$.'],
  rozwiazanie='$(x+1)^2+(3x+3)^2=50\\iff10(x+1)^2=50\\iff x=-1\\pm\\sqrt5$; $y=3x+6=3\\pm3\\sqrt5$.')

t('8', 'otwarte', 4, 'IV', 'VI.R1',
  '**Oblicz granicę**\n$$\\lim_{n\\to+\\infty}\\frac{1+3+5+7+\\ldots+(2n+1)}{\\binom n2},$$\ngdzie $1+3+5+\\ldots+(2n+1)$ jest sumą kolejnych liczb naturalnych nieparzystych. ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $2$.'}, {'pkt': 3, 'kryterium': 'Suma $(n+1)^2$ oraz $\\binom n2=\\frac{n(n-1)}2$.'},
           {'pkt': 2, 'kryterium': 'Liczba składników sumy $n+1$ oraz $\\binom n2=\\frac{n(n-1)}2$.'}, {'pkt': 1, 'kryterium': 'Liczba składników sumy: $n+1$.'}],
  uwagi=['Przyjęcie $n$ składników zamiast $n+1$: co najwyżej 2 pkt.'],
  odpowiedz='$2$', hint=['Liczba składników to $n+1$, a suma ciągu arytmetycznego: $\\frac{1+(2n+1)}2\\cdot(n+1)=(n+1)^2$.', '$\\binom n2=\\frac{n(n-1)}{2}$; podziel licznik i mianownik przez $n^2$.'],
  rozwiazanie='$\\lim\\frac{2(n+1)^2}{n(n-1)}=2$.')

t('9', 'otwarte', 4, 'IV', 'VII.R6',
  '**Rozwiąż równanie**\n$$\\sin^4x=\\sin x\\cdot\\cos x-\\cos^4x$$\nw zbiorze $[-\\pi,2\\pi]$. ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $-\\frac{3\\pi}4,\\frac\\pi4,\\frac{5\\pi}4$ (i zapis, że $\\sin2x=-2$ nie ma rozwiązań).'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie $\\sin2x=1$ w $\\mathbb R$: $x=\\frac\\pi4+k\\pi$.'}, {'pkt': 2, 'kryterium': 'Alternatywa: $\\sin2x=-2$ lub $\\sin2x=1$.'},
           {'pkt': 1, 'kryterium': 'Postać $(\\sin^2x+\\cos^2x)^2-2\\sin^2x\\cos^2x=\\sin x\\cos x$.'}],
  odpowiedz='$-\\frac{3\\pi}4,\\ \\frac\\pi4,\\ \\frac{5\\pi}4$', hint=['$\\sin^4x+\\cos^4x=1-2\\sin^2x\\cos^2x=1-\\frac12\\sin^22x$.', 'Podstaw $t=\\sin2x$: $t^2+t-2=0$.'],
  rozwiazanie='$1-\\frac12\\sin^22x=\\frac12\\sin2x\\iff\\sin^22x+\\sin2x-2=0\\iff\\sin2x=1$ ($\\sin2x=-2$ odpada). $x=\\frac\\pi4+k\\pi$: $-\\frac{3\\pi}4,\\frac\\pi4,\\frac{5\\pi}4$.')

t('10', 'otwarte', 5, 'III', 'VI.7',
  'Trzeci i piąty wyraz malejącego ciągu arytmetycznego $(a_n)$, określonego dla $n\\ge1$, spełniają warunek $a_3+a_5=10$. Trzywyrazowy ciąg $\\left(2a_1+4,\\ a_4-1,\\ -\\frac18a_7\\right)$ jest geometryczny.\n\n**Oblicz wyrazy tego ciągu geometrycznego.** ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Odrzucenie $r=\\frac{11}3$ i wynik: $\\left(32,4,\\frac12\\right)$.'}, {'pkt': 4, 'kryterium': 'Rozwiązanie równania: $r=-3$ oraz $r=\\frac{11}3$.'},
           {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą, np. $4^2=-\\frac18(5+3r)(14-6r)$.'}, {'pkt': 2, 'kryterium': 'Układ dwóch równań z niewiadomymi $a_1$ i $r$.'},
           {'pkt': 1, 'kryterium': 'Związek dla ciągu geometrycznego: $(a_4-1)^2=(2a_1+4)\\cdot\\left(-\\frac18a_7\\right)$.'}],
  odpowiedz='$\\left(32,\\ 4,\\ \\frac12\\right)$', hint=['$a_3+a_5=2a_4$, więc $a_4=5$; wyraź $a_1=5-3r$, $a_7=5+3r$.', 'Warunek geometryczny daje równanie kwadratowe z $r$; ciąg jest malejący, więc $r\\lt0$.'],
  rozwiazanie='$16=-\\frac18(14-6r)(5+3r)\\iff3r^2-2r-33=0$, $r=-3$ (bo $r=\\frac{11}3\\gt0$). $a_1=14$, $a_7=-4$: ciąg $(32,4,\\frac12)$.')

t('11', 'otwarte', 5, 'III', 'III.R3 III.R5',
  'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=x^2-3x-m^2+m+3$.\n\n**Wyznacz wszystkie wartości parametru $m$, dla których funkcja $f$ ma dwa różne miejsca zerowe $x_1$, $x_2$ spełniające warunek** $\\left|x_1^2-x_2^2\\right|\\le12$. ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in\\left[\\frac{1-2\\sqrt5}2,-\\frac12\\right)\\cup\\left(\\frac32,\\frac{1+2\\sqrt5}2\\right]$.'},
           {'pkt': 4, 'kryterium': 'Oba warunki rozwiązane poprawnie, błąd w części wspólnej.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie nierówności $3^2-4(-m^2+m+3)\\le16$: $m\\in\\left[\\frac{1-2\\sqrt5}2,\\frac{1+2\\sqrt5}2\\right]$ (z warunkiem $\\Delta\\gt0$: 4 pkt).'},
           {'pkt': 2, 'kryterium': 'Nierówność z jedną niewiadomą $m$ równoważna warunkowi $|x_1^2-x_2^2|\\le12$.'},
           {'pkt': 1, 'kryterium': 'Rozwiązanie $\\Delta\\gt0$: $m\\in\\left(-\\infty,-\\frac12\\right)\\cup\\left(\\frac32,+\\infty\\right)$.'}],
  uwagi=['Schemat CKE: $\\Delta\\gt0$ (1 pkt), warunek z pierwiastkami (3 pkt), część wspólna (1 pkt). Warunek $\\Delta\\ge0$: 0 pkt za I etap.'],
  odpowiedz='$m\\in\\left[\\frac{1-2\\sqrt5}2,-\\frac12\\right)\\cup\\left(\\frac32,\\frac{1+2\\sqrt5}2\\right]$', hint=['$|x_1^2-x_2^2|=|x_1+x_2|\\cdot|x_1-x_2|=3\\sqrt\\Delta$.', 'Warunek to $\\Delta\\le16$; $\\Delta=4m^2-4m-3$.'],
  rozwiazanie='$\\Delta=4m^2-4m-3\\gt0\\iff m\\lt-\\frac12\\vee m\\gt\\frac32$. $3\\sqrt\\Delta\\le12\\iff4m^2-4m-19\\le0\\iff m\\in\\left[\\frac{1-2\\sqrt5}2,\\frac{1+2\\sqrt5}2\\right]$. Część wspólna jak w odpowiedzi.')

t('12', 'otwarte', 5, 'IV', 'VII.1 VII.R5 VII.R7',
  'W trójkącie ostrokątnym $ABC$ miara kąta $BAC$ jest dwa razy większa od miary kąta $ABC$. Punkt $D$ jest środkiem boku $AB$. Niech $\\alpha$ oznacza miarę kąta $ABC$, a $\\beta$ – miarę kąta $ADC$.\n\n**Oblicz** $\\dfrac{\\operatorname{tg}\\beta}{\\sin(2\\alpha)}$. ' + Z,
  rysunek=fig12(),
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $2$.'}, {'pkt': 4, 'kryterium': 'Związki $\\frac{\\operatorname{tg}\\beta}{\\sin2\\alpha}=\\frac{|AC|}{|ED|}$, $|ED|=\\frac12|CF|$ i uzasadnienie $|CF|=|AC|$ (lub równoważny tok rachunkowy z twierdzenia sinusów).'},
           {'pkt': 3, 'kryterium': 'Równość $\\frac{\\operatorname{tg}\\beta}{\\sin2\\alpha}=\\frac{|AC|}{|ED|}$ i uzasadnienie $|CF|=|AC|$.'}, {'pkt': 2, 'kryterium': 'Uzasadnienie, że $|CF|=|AC|$.'},
           {'pkt': 1, 'kryterium': 'Konstrukcja punktu pomocniczego (np. obrazu $C$ w symetrii) albo zapis boków przez $\\alpha$ z twierdzenia sinusów.'}],
  odpowiedz='$2$', hint=['Niech $E$ będzie spodkiem wysokości z $C$. Wtedy $\\operatorname{tg}\\beta=\\frac{|CE|}{|ED|}$ i $|CE|=|AC|\\sin2\\alpha$.', 'Wyraź $|ED|=|DB|-|EB|$ przez boki; z twierdzenia sinusów $|AB|=|AC|\\cdot\\frac{\\sin3\\alpha}{\\sin\\alpha}$.'],
  rozwiazanie='$|CE|=b\\sin2\\alpha$, $|AE|=b\\cos2\\alpha$, $|AB|=\\frac{b\\sin3\\alpha}{\\sin\\alpha}=b(3-4\\sin^2\\alpha)$. $|ED|=\\frac{|AB|}2-|AE|=\\frac b2(3-4\\sin^2\\alpha-2+4\\sin^2\\alpha)=\\frac b2$. $\\operatorname{tg}\\beta=\\frac{b\\sin2\\alpha}{b/2}$, więc $\\frac{\\operatorname{tg}\\beta}{\\sin2\\alpha}=2$.')

W13 = 'Funkcja $f$ jest określona wzorem $f(x)=\\dfrac{12x-84}{x-8}$ dla $x\\in(-\\infty,8)$. Rozważamy wszystkie czworokąty $OBCD$, w których $O=(0,0)$, wierzchołki $B$ i $D$ są punktami przecięcia wykresu $f$ z osią – odpowiednio – $Ox$ i $Oy$, a wierzchołek $C$ ma obie współrzędne dodatnie i leży na wykresie funkcji $f$.'

t('13.1', 'otwarte', 2, 'IV', 'V.3',
  '**Wykaż, że** pole $P$ czworokąta $OBCD$ w zależności od pierwszej współrzędnej $x$ punktu $C$ jest określone wzorem $$P(x)=\\frac{21}4\\cdot\\frac{x^2-56}{x-8}.$$',
  wstep=W13, rysunek=fig13(),
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 1, 'kryterium': 'Obliczenie $B=(7,0)$, $D=\\left(0,\\frac{21}2\\right)$ i zapis $y_C=\\frac{12x-84}{x-8}$.'}],
  odpowiedz='dowód', hint=['Podziel czworokąt przekątną $OC$ na trójkąty $OBC$ i $OCD$.', '$P_{OBC}=\\frac12\\cdot7\\cdot y_C$, $P_{OCD}=\\frac12\\cdot\\frac{21}2\\cdot x$.'],
  rozwiazanie='$P=\\frac72\\cdot\\frac{12x-84}{x-8}+\\frac{21}4x=\\frac{21}{4}\\cdot\\frac{8(x-7)+x(x-8)}{x-8}=\\frac{21}4\\cdot\\frac{x^2-56}{x-8}$.')

t('13.2', 'otwarte', 4, 'IV', 'XIII.R4 XIII.R5 XIII.R6',
  'Pole czworokąta $OBCD$ jest określone wzorem $P(x)=\\dfrac{21}4\\cdot\\dfrac{x^2-56}{x-8}$ dla $x\\in(0,7)$.\n\n**Oblicz współrzędne wierzchołka $C$, dla których pole czworokąta $OBCD$ jest największe.** ' + Z,
  wstep=W13,
  schemat=[{'pkt': 4, 'kryterium': 'Uzasadnienie maksimum dla $x=8-2\\sqrt2$ i $C=(8-2\\sqrt2,\\ 12-3\\sqrt2)$.'}, {'pkt': 3, 'kryterium': 'Uzasadnienie, że maksimum jest dla $x=8-2\\sqrt2$.'},
           {'pkt': 2, 'kryterium': 'Miejsce zerowe pochodnej w $(0,7)$: $x=8-2\\sqrt2$.'}, {'pkt': 1, 'kryterium': 'Pochodna: $P\'(x)=\\frac{21}4\\cdot\\frac{2x(x-8)-(x^2-56)}{(x-8)^2}$.'}],
  uwagi=['Pochodna ilorazu jako iloraz pochodnych: 0 pkt.'],
  odpowiedz='$C=(8-2\\sqrt2,\\ 12-3\\sqrt2)$', hint=['Licznik pochodnej: $x^2-16x+56$.', 'Pierwiastki: $8\\pm2\\sqrt2$; tylko $8-2\\sqrt2$ leży w $(0,7)$.'],
  rozwiazanie='$P\'(x)=\\frac{21}4\\cdot\\frac{x^2-16x+56}{(x-8)^2}$: dodatnia na $(0,8-2\\sqrt2)$, ujemna na $(8-2\\sqrt2,7)$. $y_C=12+\\frac{12}{x-8}=12-\\frac{12}{2\\sqrt2}=12-3\\sqrt2$.')

# ---------- kontrola rachunków ----------
Q0 = 2 / 81; assert math.isclose(Q0 * 3 ** 4, 2) and math.isclose(Q0 * 3 ** 6, 18) and math.isclose(Q0 * 3 ** 5, 6)
r, h = math.sqrt(6), 3 * math.sqrt(2); assert math.isclose(2 * r * h, 12 * math.sqrt(3)) and math.isclose(2 * math.pi * r * r + 2 * math.pi * r * h, 12 * math.pi * (math.sqrt(3) + 1))
assert math.isclose(1 / (math.log2(35) + 1) + 1 / (math.log(140, 7) - math.log(2, 7)) + 1 / (math.log(7, 5) + math.log(2, 5) + 1), 1)
assert round(.245 / .505, 2) == .49
g6 = lambda x: abs(4 * x - 8) + abs(x - 2) - abs(2 - x) - abs(x + 2) - 4; assert abs(g6(.4)) < 1e-12 and abs(g6(14 / 3)) < 1e-12
for s in (1, -1):
    C = (-1 + s * math.sqrt(5), 3 + 3 * s * math.sqrt(5)); assert math.isclose((C[0] + 1) ** 2 + (C[1] - 3) ** 2, 50) and math.isclose(math.dist(C, (6, 4)), math.dist(C, (-6, 8)))
n = 10 ** 6; assert abs(sum(range(1, 2 * n + 2, 2)) / (n * (n - 1) / 2) - 2) < 1e-5
f9 = lambda x: math.sin(x) ** 4 - math.sin(x) * math.cos(x) + math.cos(x) ** 4; assert all(abs(f9(x)) < 1e-9 for x in (-3 * math.pi / 4, math.pi / 4, 5 * math.pi / 4))
rr = -3; a1 = 5 - 3 * rr; a7 = 5 + 3 * rr; assert (2 * a1 + 4, 5 - 1, -a7 / 8) == (32, 4, .5) and 3 * 9 + 6 - 33 == 0
ok = lambda m: 4 * m * m - 4 * m - 3 > 0 and 3 * math.sqrt(4 * m * m - 4 * m - 3) <= 12 + 1e-12
lo, hi = (1 - 2 * math.sqrt(5)) / 2, (1 + 2 * math.sqrt(5)) / 2; assert all(ok(m) == (lo <= m < -.5 or 1.5 < m <= hi) for m in [i / 50 for i in range(-200, 200)])
for al in (math.radians(32), math.radians(40)):
    Bs = math.sin(al); b = 1; AB = b * math.sin(3 * al) / Bs; E = b * math.cos(2 * al); ED = AB / 2 - E; tgb = b * math.sin(2 * al) / ED
    assert math.isclose(tgb / math.sin(2 * al), 2)
P = lambda x: 21 / 4 * (x * x - 56) / (x - 8); x0 = 8 - 2 * math.sqrt(2); assert max(P(i / 1000) for i in range(1, 7000)) <= P(x0) + 1e-9
assert math.isclose((12 * x0 - 84) / (x0 - 8), 12 - 3 * math.sqrt(2)) and math.isclose(P(1), 3.5 * 72 / 7 + 21 / 4)

A.zapisz()
