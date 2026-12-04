#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza PR czerwiec 2025 → dopisywane do matura/data/arkusze/PR-2025-06.json
(sufiks -B). Ta sama struktura i wymagania co oryginał, inne liczby. Wyniki sprawdzone rachunkiem (asercje)."""
import itertools, math
from fractions import Fraction as Fr
from wspolne import Blizniaki
from rysunki import Svg

B = Blizniaki('PR-2025-06', 'matura PR, czerwiec 2025')
tw = B.tw
Z = 'Zapisz obliczenia.'


def fig4(k=3):
    a = 1.0; m = .8 / k; bk = m / k ** 2
    P = (lambda x, y: (25 + x * 230 / k, 25 + 230 / k - y * 230 / k))
    A_, B_, C, D = P(0, 0), P(k, 0), P(k, a), P(0, a)
    M, N, K, L = P(m, a), P(0, a - k * m), P(k - bk, 0), P(k, k * bk)
    s = Svg(280, int(50 + 230 / k)); s.poly([A_, B_, C, D]); s.poly([K, L, M, N], fill='#e6e6e6')
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B_, 'B', 10, 14), (C, 'C', 10, -4), (D, 'D', -10, -4), (M, 'M', 0, -8), (N, 'N', -12, 4), (K, 'K', 0, 16), (L, 'L', 12, 4)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


tw('1', 3, 'Prawdopodobieństwo, że przesyłka wysłana przez pewną firmę kurierską dotrze z opóźnieniem, jest równe $0{,}03$.\n\n**Oblicz prawdopodobieństwo, że spośród $8$ przesyłek co najwyżej jedna dotrze z opóźnieniem.** Wynik zaokrąglij do części tysięcznych. ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $0{,}978$.'}, {'pkt': 2, 'kryterium': 'Zapis $0{,}97^8+8\\cdot0{,}03\\cdot0{,}97^7$.'}, {'pkt': 1, 'kryterium': '$p=0{,}03$, $q=0{,}97$.'}],
   odpowiedz='$\\approx0{,}978$', hint=['Schemat Bernoullego: $n=8$, $p=0{,}03$.', '$P(S_8\\le1)=P(S_8=0)+P(S_8=1)$.'],
   rozwiazanie='$0{,}97^8+8\\cdot0{,}03\\cdot0{,}97^7=0{,}97^7\\cdot1{,}21\\approx0{,}978$.')

tw('2', 3, '**Wykaż, że** jeżeli $a=\\log_2 10$ oraz $b=\\log_{\\sqrt2}3$, to $$\\log_5 24=\\frac{b+6}{2a-2}.$$',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Postać, z której jednym wzorem wynika teza, np. $\\frac{3+\\log_23}{\\log_25}$.'}, {'pkt': 1, 'kryterium': 'Zamiana podstawy logarytmu lub logarytm iloczynu.'}],
   odpowiedz='dowód', hint=['$b=2\\log_23$, $a=1+\\log_25$.', '$\\log_224=3+\\log_23$.'],
   rozwiazanie='$\\frac{b+6}{2a-2}=\\frac{2\\log_23+6}{2\\log_25}=\\frac{\\log_224}{\\log_25}=\\log_524$.')

tw('3', 3, 'Rozważamy wszystkie liczby naturalne pięciocyfrowe, w których zapisie dziesiętnym iloczyn cyfr jest liczbą parzystą mniejszą od $7$.\n\n**Oblicz, ile jest wszystkich takich liczb.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $30\\,996$.'}, {'pkt': 2, 'kryterium': 'Liczby o iloczynie $2$, $4$ i $6$ ($5$, $15$, $25$) oraz zapis liczby o iloczynie $0$: $90\\,000-9^5$.'},
            {'pkt': 1, 'kryterium': 'Jedna z grup policzona poprawnie.'}],
   odpowiedz='$30\\,996$', hint=['Iloczyn parzysty mniejszy od $7$: $0$, $2$, $4$, $6$.', 'Iloczyn $6$: jedna szóstka albo dwójka i trójka; reszta jedynki.'],
   rozwiazanie='$0$: $90\\,000-59\\,049=30\\,951$; $2$: $5$; $4$: $5+\\binom52=15$; $6$: $5+5\\cdot4=25$. Razem $30\\,996$.')

tw('4', 3, 'Dany jest prostokąt $ABCD$, w którym $|AB|=3\\cdot|AD|$. Na bokach $AB$, $BC$, $CD$, $DA$ obrano punkty $K$, $L$, $M$, $N$. Czworokąt $KLMN$ jest trapezem prostokątnym, a jego wysokość $LM$ jest równoległa do przekątnej $BD$.\n\n**Wykaż, że** stosunek pola trójkąta $MDN$ do pola trójkąta $KBL$ jest równy $81$.', rysunek=fig4(3),
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': '$|BL|$ w zależności od $|DM|$ i podobieństwo trójkątów.'}, {'pkt': 1, 'kryterium': 'Podobieństwo trójkątów $MDN$ i $KBL$.'}],
   odpowiedz='dowód', hint=['$MN\\perp BD$, więc $|DN|=3|DM|$; podobnie $|BL|=3|BK|$.', 'Z $LM\\parallel BD$: $|CL|=\\frac13|CM|$.'],
   rozwiazanie='$|DM|=m$, $|AD|=a$: $|CL|=\\frac{3a-m}{3}$, $|BL|=\\frac m3$, $|BK|=\\frac m9$. Stosunek pól $=\\frac{m\\cdot3m}{\\frac m9\\cdot\\frac m3}=81$.')

tw('5', 4, '**Wyznacz wszystkie wartości parametru $m$, dla których równanie** $x^2+mx+m-1=0$ **ma dwa różne rozwiązania rzeczywiste spełniające warunek** $m\\left(x_1^2+x_2^2\\right)=2m\\cdot x_1x_2+3$. ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $m=3$.'}, {'pkt': 3, 'kryterium': '$\\Delta\\gt0$: $m\\ne2$ i równanie $m(m^2-2m+2)=2m(m-1)+3$.'},
            {'pkt': 2, 'kryterium': '$\\Delta\\gt0$ i postać do wzorów Viète’a.'}, {'pkt': 1, 'kryterium': '$\\Delta\\gt0\\iff m\\ne2$.'}],
   odpowiedz='$m=3$', hint=['$\\Delta=(m-2)^2$.', 'Po podstawieniu: $m^3-4m^2+4m-3=0$.'],
   rozwiazanie='$m^3-4m^2+4m-3=(m-3)(m^2-m+1)=0$, więc $m=3$ (i $3\\ne2$).')

tw('6', 4, '**Rozwiąż równanie** $\\cos x+2\\cos^2(2x)+\\cos(3x)=0$ **w przedziale** $[0,\\pi]$. ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac\\pi4,\\frac\\pi3,\\frac{3\\pi}4,\\pi$.'}, {'pkt': 3, 'kryterium': 'Rozwiązanie w $\\mathbb R$.'},
            {'pkt': 2, 'kryterium': 'Alternatywa: $\\cos2x=0$ lub $\\cos x+\\cos2x=0$.'}, {'pkt': 1, 'kryterium': 'Postać $2\\cos2x\\cos x+2\\cos^22x=0$.'}],
   odpowiedz='$\\frac\\pi4,\\ \\frac\\pi3,\\ \\frac{3\\pi}4,\\ \\pi$', hint=['$\\cos x+\\cos3x=2\\cos2x\\cos x$.', '$\\cos x+\\cos2x=2\\cos\\frac{3x}2\\cos\\frac x2$.'],
   rozwiazanie='$2\\cos2x(\\cos x+\\cos2x)=4\\cos2x\\cos\\frac{3x}2\\cos\\frac x2=0$: $x=\\frac\\pi4,\\frac{3\\pi}4$; $x=\\frac\\pi3,\\pi$; $x=\\pi$.')

tw('7', 4, 'Na czworokącie wypukłym $ABCD$ o bokach $|AB|=3$, $|BC|=3$, $|CD|=4$, $|DA|=7$ opisano okrąg.\n\n**Oblicz promień tego okręgu.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $R=\\frac{\\sqrt{111}}3$.'}, {'pkt': 3, 'kryterium': 'Przekątna $|BD|=\\sqrt{37}$.'},
            {'pkt': 2, 'kryterium': 'Dwa równania z twierdzenia cosinusów z $\\cos C=-\\cos A$.'}, {'pkt': 1, 'kryterium': 'Jedno równanie i warunek $A+C=180^\\circ$.'}],
   odpowiedz='$R=\\frac{\\sqrt{111}}3$', hint=['$\\cos C=-\\cos A$.', '$|BD|^2=58-42\\cos A=25+24\\cos A$.'],
   rozwiazanie='$\\cos A=\\frac12$, $|BD|=\\sqrt{37}$, $R=\\frac{\\sqrt{37}}{\\sqrt3}=\\frac{\\sqrt{111}}3$.')

tw('8', 4, 'Wielomian $f(x)=x^3+ax^2+bx+c$ ma miejsce zerowe $1$. Styczna do wykresu $f$ w punkcie $A$ o pierwszej współrzędnej $1$ przecina wykres w punkcie $P=(-2,-12)$.\n\n**Wyznacz wzór wielomianu $f$.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $f(x)=x^3+x-2$.'}, {'pkt': 3, 'kryterium': 'Równanie z jedną niewiadomą.'}, {'pkt': 2, 'kryterium': '$b$ i $c$ w zależności od $a$.'}, {'pkt': 1, 'kryterium': 'Współczynnik kierunkowy stycznej: $4$.'}],
   odpowiedz='$f(x)=x^3+x-2$', hint=['Styczna przechodzi przez $(1,0)$ i $(-2,-12)$: nachylenie $4=f\'(1)$.', 'Warunki: $f(1)=0$, $f(-2)=-12$, $f\'(1)=4$.'],
   rozwiazanie='$3+2a+b=4$, $1+a+b+c=0$, $-8+4a-2b+c=-12$ $\\Rightarrow a=0$, $b=1$, $c=-2$.')

tw('9', 5, 'Ciąg arytmetyczny $(a_n)$ jest rosnący, $a_6=13$ oraz $a_{15}=a_3\\cdot(a_8-9)$. Ciąg geometryczny $(b_n)$ spełnia $b_1=a_{11}$ i $b_2=a_6$.\n\n**Oblicz sumę wszystkich wyrazów ciągu $(b_n)$.** ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $\\frac{784}{15}$.'}, {'pkt': 4, 'kryterium': '$b_1=28$, $q=\\frac{13}{28}$.'}, {'pkt': 3, 'kryterium': '$r=3$ i odrzucenie $r=-\\frac{13}6$.'},
            {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą: $13+9r=(13-3r)(4+2r)$.'}, {'pkt': 1, 'kryterium': 'Układ równań z $a_1$ i $r$.'}],
   odpowiedz='$\\frac{784}{15}$', hint=['$a_n=13+(n-6)r$.', 'Ciąg jest rosnący, więc $r\\gt0$.'],
   rozwiazanie='$6r^2-5r-39=0$, $r=3$; $a_{11}=28$, $q=\\frac{13}{28}$, $S=\\frac{28}{15/28}=\\frac{784}{15}$.')

tw('10', 5, 'Dany jest ostrosłup prawidłowy trójkątny $ABCD$ o podstawie $ABC$. Płaszczyzna zawierająca krawędź $AB$ i prostopadła do krawędzi $CD$ przecina ją w punkcie $E$, przy czym $\\frac{|CE|}{|DE|}=\\frac{6}{13}$.\n\n**Oblicz stosunek pola powierzchni całkowitej ostrosłupa do pola podstawy.** ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $5$.'}, {'pkt': 4, 'kryterium': 'Cztery wielkości w zależności od $x$.'}, {'pkt': 3, 'kryterium': 'Trzy wielkości.'}, {'pkt': 2, 'kryterium': 'Dwie wielkości.'}, {'pkt': 1, 'kryterium': 'Jedna wielkość, np. $a^2=228x^2$.'}],
   odpowiedz='$5$', hint=['$|CE|=6x$, $|DE|=13x$, krawędź boczna $19x$.', '$a^2-36x^2=361x^2-169x^2$.'],
   rozwiazanie='$a^2=228x^2$, $h=\\sqrt{361x^2-57x^2}=4\\sqrt{19}x$, $\\frac{P_c}{P_p}=1+\\frac{6h}{\\sqrt3a}=1+\\frac{24\\sqrt{19}}{6\\sqrt{19}}=5$.')

tw('11', 6, 'Dany jest równoległobok $ABCD$ o wierzchołkach $A=(-6,-2)$ i $D=(-10,6)$ oraz środku symetrii $M=(-2,-1)$. Okrąg $\\mathcal O$ przechodzi przez początek układu współrzędnych i jest styczny do prostych $AB$ i $BC$. Pierwsza współrzędna środka okręgu $\\mathcal O$ jest ujemna.\n\n**Wyznacz równanie okręgu $\\mathcal O$.** ' + Z,
   schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik: $(x+4)^2+(y-2)^2=20$.'}, {'pkt': 5, 'kryterium': 'Równanie z jedną niewiadomą dla środka.'}, {'pkt': 4, 'kryterium': 'Dwusieczna kąta $ABC$: $y=-x-2$.'},
            {'pkt': 3, 'kryterium': 'Krok do dwusiecznej (np. punkt na $BC$ w odległości $|AB|$ od $B$).'}, {'pkt': 2, 'kryterium': 'Prosta $BC$: $y=-2x+4$ i $|AB|$.'}, {'pkt': 1, 'kryterium': '$B=(6,-8)$.'}],
   odpowiedz='$(x+4)^2+(y-2)^2=20$', hint=['$B=2M-D$, $C=2M-A$.', 'Środek leży na dwusiecznej kąta $ABC$ i jest równo oddalony od prostej $AB$ i od $O$.'],
   rozwiazanie='$B=(6,-8)$, $C=(2,0)$, $AB$: $x+2y+10=0$, dwusieczna $y=-x-2$. $S=(s,-s-2)$: $(6-s)^2=5(2s^2+4s+4)\\iff9s^2+32s-16=0$, $s=-4$ ($s=\\frac49\\gt0$ odpada). $S=(-4,2)$, $r^2=20$.')

W12 = 'Rozważamy wszystkie graniastosłupy prawidłowe trójkątne o polu powierzchni całkowitej równym $54\\sqrt3$.'
tw('12.1', 2, '**Wykaż, że** objętość graniastosłupa w zależności od krawędzi podstawy $a$ wyraża się wzorem $V(a)=\\frac{27}2a-\\frac18a^3$.', wstep=W12,
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 1, 'kryterium': '$H=\\frac{\\sqrt3(108-a^2)}{6a}$.'}],
   odpowiedz='dowód', hint=['$2\\cdot\\frac{a^2\\sqrt3}4+3aH=54\\sqrt3$.', '$V=\\frac{a^2\\sqrt3}4H$.'],
   rozwiazanie='$H=\\frac{\\sqrt3(108-a^2)}{6a}$, $V=\\frac{a(108-a^2)}8=\\frac{27}2a-\\frac18a^3$.')
tw('12.2', 4, 'Objętość graniastosłupa wyraża się wzorem $V(a)=\\frac{27}2a-\\frac18a^3$ dla $a\\in(0,6\\sqrt3)$.\n\n**Wyznacz krawędź podstawy graniastosłupa o największej objętości i oblicz tę objętość.** ' + Z, wstep=W12,
   schemat=[{'pkt': 4, 'kryterium': 'Maksimum dla $a=6$ z uzasadnieniem i $V(6)=54$.'}, {'pkt': 3, 'kryterium': 'Uzasadnienie maksimum w $a=6$.'}, {'pkt': 2, 'kryterium': 'Miejsce zerowe pochodnej $a=6$.'}, {'pkt': 1, 'kryterium': '$V\'(a)=\\frac{27}2-\\frac38a^2$.'}],
   odpowiedz='$a=6$, $V=54$', hint=['$V\'(a)=\\frac{27}2-\\frac38a^2$.', 'Znak pochodnej po obu stronach $a=6$.'],
   rozwiazanie='$V\'(a)=0\\iff a=6$; $V$ rośnie na $(0,6]$, maleje na $[6,6\\sqrt3)$; $V(6)=81-27=54$.')

# ---------- kontrola rachunków ----------
assert round(.97 ** 8 + 8 * .03 * .97 ** 7, 3) == .978
assert math.isclose(math.log(24, 5), (2 * math.log2(3) + 6) / (2 * math.log2(10) - 2))
assert 90000 - 9 ** 5 + sum(1 for d in itertools.product(range(1, 10), repeat=5) if math.prod(d) in (2, 4, 6)) == 30996
m, k = .8 / 3, 3; bk = m / 9; L, M = (k, k * bk), (m, 1); assert math.isclose((L[0] - M[0]) * 1 + (L[1] - M[1]) * 3, 0) and math.isclose(m * 3 * m / (bk * 3 * bk), 81)
assert 27 - 36 + 12 - 3 == 0 and all((x ** 3 - 4 * x * x + 4 * x - 3 == 0) == (x == 3) for x in range(-10, 10))
f6 = lambda x: math.cos(x) + 2 * math.cos(2 * x) ** 2 + math.cos(3 * x); assert all(abs(f6(x)) < 1e-9 for x in (math.pi / 4, math.pi / 3, 3 * math.pi / 4, math.pi))
assert 58 - 21 == 37 == 25 + 12 and math.isclose(math.sqrt(37) / math.sqrt(3), math.sqrt(111) / 3)
f = lambda x: x ** 3 + x - 2; assert f(1) == 0 and f(-2) == -12 and (f(1) - f(-2)) / 3 == 4 == 3 + 1
an = lambda n: 13 + (n - 6) * 3; assert an(15) == an(3) * (an(8) - 9) and Fr(28) / (1 - Fr(13, 28)) == Fr(784, 15)
x = 1; a2 = 36 + 361 - 169; h = math.sqrt(361 - a2 / 4); assert a2 == 228 and math.isclose(1 + 6 * h / (math.sqrt(3) * math.sqrt(a2)), 5)
A_, D_, M_ = (-6, -2), (-10, 6), (-2, -1); B_ = (2 * M_[0] - D_[0], 2 * M_[1] - D_[1]); C_ = (2 * M_[0] - A_[0], 2 * M_[1] - A_[1]); assert B_ == (6, -8) and C_ == (2, 0)
S = (-4, 2); assert abs(S[0] + 2 * S[1] + 10) ** 2 / 5 == 20 == abs(2 * S[0] + S[1] - 4) ** 2 / 5 == S[0] ** 2 + S[1] ** 2 and 9 * 16 - 128 - 16 == 0
V = lambda a: 13.5 * a - a ** 3 / 8; assert V(6) == 54 and max(V(i / 100) for i in range(1, 1039)) <= 54

B.zapisz()
