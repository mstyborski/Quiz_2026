#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do próbnego arkusza PR grudzień 2024 → dopisywane do PR-2024-12.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from fractions import Fraction as Fr
from wspolne import Blizniaki

B = Blizniaki('PR-2024-12', 'próbna CKE PR, grudzień 2024', dop='próbnej CKE PR, grudzień 2024')
tw = B.tw
Z = 'Zapisz obliczenia.'

tw('1', 2, 'Ładunek w kondensatorze opisuje zależność $Q(t)=Q_0\\cdot\\beta^{-t}$ dla $t\\ge0$ ($Q$ w milikulombach, $t$ w sekundach, $\\beta\\gt0$). W chwili $t=3$ s ładunek był równy $4$ mC, a w chwili $t=7$ s – $64$ mC.\n\n**Oblicz ładunek w chwili $t=5$ s.** ' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $16$ mC.'}, {'pkt': 1, 'kryterium': 'Obliczenie $\\beta^{-1}=2$ albo $Q_0=\\frac12$.'}],
   odpowiedz='$16$ mC', hint=['$\\frac{Q(7)}{Q(3)}=\\beta^{-4}=16$.', '$Q(5)=Q(3)\\cdot\\beta^{-2}$.'],
   rozwiazanie='$\\beta^{-4}=16$, $\\beta^{-2}=4$, $Q(5)=4\\cdot4=16$ mC.')

tw('2', 2, 'Okrąg $\\mathcal O$ jest styczny do boków $AC$ i $BC$ trójkąta $ABC$ oraz przecina bok $AB$ w punktach $M$ i $N$, przy czym $0\\lt|AM|\\lt|AN|\\lt|AB|$.\n\n**Wykaż, że** jeśli $|AC|=|BC|$, to $|AM|=|BN|$.',
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 1, 'kryterium': '$|CD|=|CE|$, więc $|AD|=|BE|$ ($D$, $E$ – punkty styczności).'}],
   odpowiedz='dowód', hint=['Odcinki stycznych z punktu $C$ są równe, więc $|AD|=|BE|$.', 'Potęga punktu: $|AM|\\cdot|AN|=|AD|^2$, $|BN|\\cdot|BM|=|BE|^2$; zapisz $|AN|=|AM|+|MN|$.'],
   rozwiazanie='$|AM|(|AM|+|MN|)=|AD|^2=|BE|^2=|BN|(|BN|+|MN|)$. Funkcja $t\\mapsto t(t+|MN|)$ jest rosnąca dla $t\\gt0$, więc $|AM|=|BN|$.')

tw('3', 3, 'Iloczyn długości średnicy podstawy walca i jego wysokości jest równy $8\\sqrt6$, a pole powierzchni całkowitej walca jest równe $8\\pi(2+\\sqrt6)$.\n\n**Oblicz objętość tego walca.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $16\\sqrt3\\,\\pi$.'}, {'pkt': 2, 'kryterium': '$r=2\\sqrt2$, $h=2\\sqrt3$.'}, {'pkt': 1, 'kryterium': 'Dwa równania z $r$ i $h$.'}],
   odpowiedz='$V=16\\sqrt3\\,\\pi$', hint=['$rh=4\\sqrt6$.', '$r^2+rh=16+4\\sqrt6$, więc $r^2=8$.'],
   rozwiazanie='$r=2\\sqrt2$, $h=\\frac{4\\sqrt6}{2\\sqrt2}=2\\sqrt3$, $V=8\\pi\\cdot2\\sqrt3=16\\sqrt3\\pi$.')

tw('4', 3, '**Wykaż, że** $$\\frac{1}{\\log_3 10+1}+\\frac{1}{\\log_5 60-\\log_5 2}+\\frac{1}{\\log_2 5+\\log_2 3+1}=1 .$$',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Postać $\\log_{30}3+\\log_{30}5+\\log_{30}2$.'}, {'pkt': 1, 'kryterium': 'Postać $\\frac1{\\log_330}+\\frac1{\\log_530}+\\frac1{\\log_230}$.'}],
   odpowiedz='dowód', hint=['Każdy mianownik to logarytm liczby $30$.', '$\\frac1{\\log_ab}=\\log_ba$.'],
   rozwiazanie='$\\log_{30}3+\\log_{30}5+\\log_{30}2=\\log_{30}30=1$.')

tw('5', 3, 'W pewnej grupie $40\\%$ osób ma wyższe wykształcenie. Językiem angielskim dobrze włada $80\\%$ osób z wyższym wykształceniem i $30\\%$ pozostałych. Wybieramy losowo jedną osobę.\n\n**Oblicz prawdopodobieństwo, że ma ona wyższe wykształcenie, jeśli wiadomo, że dobrze włada angielskim.** Wynik podaj w postaci ułamka dziesiętnego. ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $0{,}64$.'}, {'pkt': 2, 'kryterium': 'Wzór Bayesa z poprawnymi danymi.'}, {'pkt': 1, 'kryterium': 'Prawdopodobieństwa $0{,}4$; $0{,}8$; $0{,}6$; $0{,}3$.'}],
   odpowiedz='$0{,}64$', hint=['$P(A)=0{,}4\\cdot0{,}8+0{,}6\\cdot0{,}3$.', '$P(B_1|A)=\\frac{0{,}32}{P(A)}$.'],
   rozwiazanie='$P(A)=0{,}32+0{,}18=0{,}5$, $P(B_1|A)=\\frac{0{,}32}{0{,}5}=0{,}64$.')

tw('6', 4, '**Rozwiąż równanie** $|3x+3|+|x-1|=|1-x|+|x-3|+2$. ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x=-4$ oraz $x=\\frac12$.'}, {'pkt': 3, 'kryterium': 'Rozwiązanie w dwóch przedziałach.'}, {'pkt': 2, 'kryterium': 'Równanie bez wartości bezwzględnej w każdym przedziale.'}, {'pkt': 1, 'kryterium': 'Postać $3|x+1|=|x-3|+2$.'}],
   odpowiedz='$x=-4$ lub $x=\\frac12$', hint=['$|x-1|=|1-x|$.', 'Punkty podziału: $-1$ i $3$.'],
   rozwiazanie='$3|x+1|=|x-3|+2$. $x\\ge3$: $3x+3=x-1$ – sprzeczne z przedziałem. $-1\\le x\\lt3$: $3x+3=5-x$, $x=\\frac12$. $x\\lt-1$: $-3x-3=5-x$, $x=-4$.')

tw('7', 4, 'Dane są okrąg o równaniu $x^2+y^2=10$ oraz punkty $A=(4,-1)$ i $B=(-4,3)$. Punkt $C$ leży na tym okręgu i $|AC|=|BC|$.\n\n**Oblicz współrzędne punktu $C$. Rozważ wszystkie przypadki.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $C=(1,3)$ lub $C=\\left(-\\frac95,-\\frac{13}5\\right)$.'}, {'pkt': 3, 'kryterium': 'Równanie $x^2+(2x+1)^2=10$.'}, {'pkt': 2, 'kryterium': 'Symetralna $AB$: $y=2x+1$.'}, {'pkt': 1, 'kryterium': 'Współczynnik kierunkowy prostej $AB$: $-\\frac12$.'}],
   odpowiedz='$C=(1,3)$ lub $C=\\left(-\\frac95,-\\frac{13}5\\right)$', hint=['$C$ leży na symetralnej odcinka $AB$.', 'Środek $AB$ to $(0,1)$, symetralna ma współczynnik $2$.'],
   rozwiazanie='$5x^2+4x-9=0$, $x=1$ lub $x=-\\frac95$; $y=2x+1$.')

tw('8', 4, '**Oblicz granicę** $$\\lim_{n\\to+\\infty}\\frac{1+3+5+\\ldots+(2n+1)}{\\binom{2n}{2}}.$$ ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac12$.'}, {'pkt': 3, 'kryterium': 'Suma $(n+1)^2$ i $\\binom{2n}2=n(2n-1)$.'}, {'pkt': 2, 'kryterium': 'Liczba składników $n+1$ i $\\binom{2n}2=n(2n-1)$.'}, {'pkt': 1, 'kryterium': 'Liczba składników: $n+1$.'}],
   odpowiedz='$\\frac12$', hint=['Suma $n+1$ kolejnych liczb nieparzystych to $(n+1)^2$.', '$\\binom{2n}2=\\frac{2n(2n-1)}2$.'],
   rozwiazanie='$\\lim\\frac{(n+1)^2}{n(2n-1)}=\\frac12$.')

tw('9', 4, '**Rozwiąż równanie** $\\sin^4x=1+\\sin x\\cdot\\cos x-\\cos^4x$ **w przedziale** $[0,\\pi]$. ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $0,\\frac\\pi2,\\frac{3\\pi}4,\\pi$.'}, {'pkt': 3, 'kryterium': 'Rozwiązania $\\sin2x=0$ i $\\sin2x=-1$ w $\\mathbb R$.'}, {'pkt': 2, 'kryterium': 'Alternatywa: $\\sin2x=0$ lub $\\sin2x=-1$.'}, {'pkt': 1, 'kryterium': 'Postać $1-\\frac12\\sin^22x=1+\\frac12\\sin2x$.'}],
   odpowiedz='$0,\\ \\frac\\pi2,\\ \\frac{3\\pi}4,\\ \\pi$', hint=['$\\sin^4x+\\cos^4x=1-\\frac12\\sin^22x$.', '$\\sin^22x+\\sin2x=0$.'],
   rozwiazanie='$\\sin2x(\\sin2x+1)=0$: $x=\\frac{k\\pi}2$ lub $x=-\\frac\\pi4+k\\pi$; w $[0,\\pi]$: $0,\\frac\\pi2,\\frac{3\\pi}4,\\pi$.')

tw('10', 5, 'Malejący ciąg arytmetyczny $(a_n)$ spełnia warunek $a_3+a_5=12$. Ciąg $\\left(a_1+2,\\ a_4-2,\\ -\\frac12a_7\\right)$ jest geometryczny.\n\n**Oblicz wyrazy tego ciągu geometrycznego.** ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $(16,4,1)$.'}, {'pkt': 4, 'kryterium': '$r=-\\frac83$ oraz $r=\\frac{10}3$.'}, {'pkt': 3, 'kryterium': 'Równanie z $r$: $16=-\\frac12(8-3r)(6+3r)$.'}, {'pkt': 2, 'kryterium': 'Układ równań z $a_1$ i $r$.'}, {'pkt': 1, 'kryterium': 'Warunek geometryczny.'}],
   odpowiedz='$(16,\\ 4,\\ 1)$', hint=['$a_4=6$, $a_1=6-3r$, $a_7=6+3r$.', 'Ciąg malejący: $r\\lt0$.'],
   rozwiazanie='$(8-3r)(6+3r)=-32\\iff9r^2-6r-80=0$, $r=-\\frac83$; $a_1=14$, $a_7=-2$: $(16,4,1)$.')

tw('11', 5, 'Funkcja $f(x)=x^2+4x+m^2-2m-1$.\n\n**Wyznacz wszystkie wartości parametru $m$, dla których $f$ ma dwa różne miejsca zerowe spełniające warunek** $|x_1^2-x_2^2|\\le16$. ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in(1-\\sqrt6,1-\\sqrt2]\\cup[1+\\sqrt2,1+\\sqrt6)$.'}, {'pkt': 4, 'kryterium': 'Oba warunki, błąd w części wspólnej.'}, {'pkt': 3, 'kryterium': '$\\Delta\\le16\\iff m\\le1-\\sqrt2\\vee m\\ge1+\\sqrt2$.'},
            {'pkt': 2, 'kryterium': 'Nierówność z $m$ równoważna warunkowi.'}, {'pkt': 1, 'kryterium': '$\\Delta\\gt0\\iff m\\in(1-\\sqrt6,1+\\sqrt6)$.'}],
   odpowiedz='$m\\in(1-\\sqrt6,\\,1-\\sqrt2]\\cup[1+\\sqrt2,\\,1+\\sqrt6)$', hint=['$|x_1^2-x_2^2|=4\\sqrt\\Delta$.', '$\\Delta=-4m^2+8m+20$.'],
   rozwiazanie='$\\Delta\\gt0\\iff m^2-2m-5\\lt0$; $\\Delta\\le16\\iff m^2-2m-1\\ge0$. Część wspólna jak w odpowiedzi.')

tw('12', 5, 'W trójkącie ostrokątnym $ABC$ miara kąta $BAC$ jest dwa razy większa od miary $\\alpha$ kąta $ABC$, przy czym $\\sin\\alpha=\\frac35$. Punkt $D$ jest środkiem boku $AB$, a $\\beta$ – miarą kąta $ADC$.\n\n**Oblicz** $\\operatorname{tg}\\beta$. ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $\\frac{48}{25}$.'}, {'pkt': 4, 'kryterium': 'Wykazanie $|ED|=\\frac12|AC|$ ($E$ – spodek wysokości z $C$) i $\\operatorname{tg}\\beta=2\\sin2\\alpha$.'},
            {'pkt': 3, 'kryterium': '$|AB|=|AC|(3-4\\sin^2\\alpha)$ i $|AE|=|AC|\\cos2\\alpha$.'}, {'pkt': 2, 'kryterium': 'Twierdzenie sinusów dla trójkąta $ABC$.'}, {'pkt': 1, 'kryterium': '$\\sin2\\alpha=\\frac{24}{25}$ albo $\\cos2\\alpha=\\frac7{25}$.'}],
   odpowiedz='$\\operatorname{tg}\\beta=\\frac{48}{25}$', hint=['$\\operatorname{tg}\\beta=\\frac{|CE|}{|ED|}$, $|CE|=|AC|\\sin2\\alpha$.', '$|ED|=\\frac{|AB|}2-|AE|$; wyjdzie $\\frac{|AC|}2$.'],
   rozwiazanie='$|ED|=\\frac b2$, więc $\\operatorname{tg}\\beta=2\\sin2\\alpha=2\\cdot2\\cdot\\frac35\\cdot\\frac45=\\frac{48}{25}$.')

W13 = 'Funkcja $f$ jest określona wzorem $f(x)=\\dfrac{6x-30}{x-6}$ dla $x\\in(-\\infty,6)$. Rozważamy czworokąty $OBCD$, w których $O=(0,0)$, $B$ i $D$ są punktami przecięcia wykresu $f$ z osiami $Ox$ i $Oy$, a $C$ – punktem wykresu o obu współrzędnych dodatnich.'
tw('13.1', 2, '**Wykaż, że** pole czworokąta $OBCD$ w zależności od pierwszej współrzędnej $x$ punktu $C$ jest równe $P(x)=\\frac52\\cdot\\frac{x^2-30}{x-6}$.', wstep=W13,
   schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 1, 'kryterium': '$B=(5,0)$, $D=(0,5)$ i $y_C=f(x)$.'}],
   odpowiedz='dowód', hint=['Podziel czworokąt odcinkiem $OC$.', '$P=\\frac12\\cdot5\\cdot y_C+\\frac12\\cdot5\\cdot x$.'],
   rozwiazanie='$P=\\frac52\\left(\\frac{6x-30}{x-6}+x\\right)=\\frac52\\cdot\\frac{x^2-30}{x-6}$.')
tw('13.2', 4, 'Pole czworokąta wyraża się wzorem $P(x)=\\frac52\\cdot\\frac{x^2-30}{x-6}$ dla $x\\in(0,5)$.\n\n**Oblicz współrzędne punktu $C$, dla których pole jest największe.** ' + Z, wstep=W13,
   schemat=[{'pkt': 4, 'kryterium': 'Maksimum dla $x=6-\\sqrt6$ i $C=(6-\\sqrt6,\\,6-\\sqrt6)$.'}, {'pkt': 3, 'kryterium': 'Uzasadnienie maksimum.'}, {'pkt': 2, 'kryterium': 'Miejsce zerowe pochodnej $x=6-\\sqrt6$.'}, {'pkt': 1, 'kryterium': 'Pochodna funkcji $P$.'}],
   odpowiedz='$C=(6-\\sqrt6,\\ 6-\\sqrt6)$', hint=['Licznik pochodnej: $x^2-12x+30$.', 'W $(0,5)$ leży tylko $6-\\sqrt6$.'],
   rozwiazanie='$P\'(x)=\\frac52\\cdot\\frac{x^2-12x+30}{(x-6)^2}$; maksimum w $x=6-\\sqrt6$, $y_C=6+\\frac{6}{x-6}=6-\\sqrt6$.')

# ---------- kontrola rachunków ----------
assert 4 * 2 ** 2 == 16 and 4 * 2 ** 4 == 64
r, h = 2 * math.sqrt(2), 2 * math.sqrt(3); assert math.isclose(2 * r * h, 8 * math.sqrt(6)) and math.isclose(2 * math.pi * (r * r + r * h), 8 * math.pi * (2 + math.sqrt(6)))
assert math.isclose(1 / (math.log(10, 3) + 1) + 1 / (math.log(60, 5) - math.log(2, 5)) + 1 / (math.log2(5) + math.log2(3) + 1), 1)
assert math.isclose(.32 / .5, .64)
g = lambda x: abs(3 * x + 3) + abs(x - 1) - abs(1 - x) - abs(x - 3) - 2; assert g(-4) == 0 and g(.5) == 0
for C in ((1, 3), (-1.8, -2.6)): assert math.isclose(C[0] ** 2 + C[1] ** 2, 10) and math.isclose(math.dist(C, (4, -1)), math.dist(C, (-4, 3)))
n = 10 ** 6; assert abs((n + 1) ** 2 / (n * (2 * n - 1)) - .5) < 1e-5
f9 = lambda x: math.sin(x) ** 4 - 1 - math.sin(x) * math.cos(x) + math.cos(x) ** 4; assert all(abs(f9(x)) < 1e-9 for x in (0, math.pi / 2, 3 * math.pi / 4, math.pi))
rr = Fr(-8, 3); a1, a7 = 6 - 3 * rr, 6 + 3 * rr; assert (a1 + 2, 6 - 2, -a7 / 2) == (16, 4, 1)
ok = lambda m: -4 * m * m + 8 * m + 20 > 0 and 4 * math.sqrt(-4 * m * m + 8 * m + 20) <= 16 + 1e-12
assert all(ok(m) == (1 - 6 ** .5 < m <= 1 - 2 ** .5 or 1 + 2 ** .5 <= m < 1 + 6 ** .5) for m in [i / 40 for i in range(-80, 160)])
al = math.asin(.6); b = 1; AB = math.sin(3 * al) / math.sin(al); ED = AB / 2 - math.cos(2 * al); assert math.isclose(math.sin(2 * al) / ED, 48 / 25) and 3 * al > math.pi / 2
P = lambda x: 2.5 * (x * x - 30) / (x - 6); x0 = 6 - math.sqrt(6); assert max(P(i / 1000) for i in range(1, 5000)) <= P(x0) + 1e-9 and math.isclose((6 * x0 - 30) / (x0 - 6), x0)

B.zapisz()
