#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do przykładowego arkusza CKE PR (formuła 2023) → dopisywane do PR-2023-P.json (sufiks -B).
Wyniki sprawdzone rachunkiem (asercje)."""
import math
from math import comb
from fractions import Fraction as Fr
from wspolne import Blizniaki

B = Blizniaki('PR-2023-P', 'przykładowy arkusz CKE PR, formuła 2023')
tw = B.tw
Z = 'Zapisz obliczenia.'

tw('1', 3, 'Dane są liczby $a=\\log_35$ oraz $b=\\log_52$.\n\n**Wyraź $\\log_94$ za pomocą liczb $a$ oraz $b$.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $\\log_94=ab$.'}, {'pkt': 2, 'kryterium': 'Postać $\\log_94=\\log_32$ i $\\log_32=\\log_35\\cdot\\log_52$.'}, {'pkt': 1, 'kryterium': 'Zamiana podstawy logarytmu.'}],
   odpowiedz='$\\log_94=ab$', hint=['$\\log_94=\\frac{\\log_34}{\\log_39}=\\log_32$.', '$\\log_32=\\log_35\\cdot\\log_52$ (zamiana podstawy).'],
   rozwiazanie='$\\log_94=\\frac{2\\log_32}{2}=\\log_32=\\log_35\\cdot\\log_52=ab$.')

tw('2', 3, 'Funkcja $f$ jest określona wzorem $f(x)=\\dfrac{x^2+5}{x-2}$ dla $x\\ne2$.\n\n**Wyznacz równanie stycznej do wykresu tej funkcji w punkcie $P=\\left(0,-\\frac52\\right)$.** ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawny wynik: $y=-\\frac54x-\\frac52$.'}, {'pkt': 2, 'kryterium': '$f\'(0)=-\\frac54$.'}, {'pkt': 1, 'kryterium': '$f\'(x)=\\frac{x^2-4x-5}{(x-2)^2}$.'}],
   odpowiedz='$y=-\\frac54x-\\frac52$', hint=['Pochodna ilorazu.', 'Styczna: $y=f\'(0)\\cdot x-\\frac52$.'],
   rozwiazanie='$f\'(0)=\\frac{-5}{4}$, styczna $y=-\\frac54x-\\frac52$.')

tw('3', 4, 'Suma trzech początkowych wyrazów nieskończonego ciągu geometrycznego $(a_n)$ jest równa $13$, a suma $S$ wszystkich jego wyrazów – $\\frac{27}2$.\n\n**Wyznacz wszystkie $n$, dla których** $\\left|\\frac{S-S_n}{S_n}\\right|\\lt0{,}001$. ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $n\\ge7$.'}, {'pkt': 3, 'kryterium': 'Postać $\\frac{q^n}{1-q^n}\\lt0{,}001$ z $q=\\frac13$.'}, {'pkt': 2, 'kryterium': '$q=\\frac13$.'}, {'pkt': 1, 'kryterium': 'Wzory na $S_n$ i $S$.'}],
   odpowiedz='$n\\ge7$', hint=['$1-q^3=\\frac{S_3}{S}=\\frac{26}{27}$.', '$\\frac{q^n}{1-q^n}=\\frac1{3^n-1}$.'],
   rozwiazanie='$q=\\frac13$, $a_1=9$; $3^n-1\\gt1000\\iff3^n\\gt1001\\iff n\\ge7$.')

tw('4', 5, 'Dane jest równanie $(x+4)\\cdot\\left[(m-1)x^2+2(m+1)x+m-3\\right]=0$ z parametrem $m\\in\\mathbb R$.\n\n**Wyznacz wszystkie wartości $m$, dla których równanie ma trzy różne rozwiązania tego samego znaku.** ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $m\\in(3,+\\infty)$.'}, {'pkt': 4, 'kryterium': 'Wszystkie warunki rozwiązane: $m\\ne1$, $\\Delta\\gt0$, $x_1x_2\\gt0$, $x_1+x_2\\lt0$, $m\\ne3$.'},
            {'pkt': 3, 'kryterium': '$\\Delta\\gt0\\iff m\\gt\\frac13$; $x_1x_2\\gt0\\iff m\\lt1\\vee m\\gt3$; $x_1+x_2\\lt0\\iff m\\lt-1\\vee m\\gt1$.'}, {'pkt': 2, 'kryterium': 'Wykluczenie $m=1$ i układ warunków.'},
            {'pkt': 1, 'kryterium': 'Trójmian musi mieć dwa różne pierwiastki ujemne, różne od $-4$.'}],
   odpowiedz='$m\\in(3,+\\infty)$', hint=['$-4\\lt0$, więc pozostałe dwa rozwiązania muszą być ujemne i różne od $-4$.', 'Wartość trójmianu w $-4$: $9m-27$.'],
   rozwiazanie='$\\frac\\Delta4=6m-2\\gt0$; $\\frac{m-3}{m-1}\\gt0$; $\\frac{-2(m+1)}{m-1}\\lt0$; $m\\ne3$. Część wspólna: $m\\gt3$.')

tw('5', 3, '**Udowodnij, że** suma sześcianów trzech kolejnych liczb całkowitych jest podzielna przez $9$.',
   schemat=[{'pkt': 3, 'kryterium': 'Pełny dowód.'}, {'pkt': 2, 'kryterium': 'Postać $3n(n^2+2)$.'}, {'pkt': 1, 'kryterium': 'Zapis $(n-1)^3+n^3+(n+1)^3$.'}],
   odpowiedz='dowód', hint=['$(n-1)^3+n^3+(n+1)^3=3n^3+6n$.', 'Wykaż, że $3\\mid n(n^2+2)$ – rozważ reszty z dzielenia $n$ przez $3$.'],
   rozwiazanie='Suma $=3n(n^2+2)$. Jeśli $3\\mid n$ – koniec; inaczej $n^2\\equiv1\\pmod3$, więc $3\\mid n^2+2$. Zatem $9$ dzieli sumę.')

W6 = 'Linię brzegową jeziora wymodelowano fragmentami wykresów funkcji $f(x)=x^2$ oraz $g(x)=-\\frac12\\left(x+\\frac12\\right)^2+4$ (między ich punktami przecięcia). Początek toru jest w punkcie $P=(1,1)$.'
tw('6.1', 2, 'Niech $R$ będzie punktem wykresu $g$. **Wykaż, że** $|PR|=\\sqrt{\\frac14x^4+\\frac12x^3-\\frac{13}8x^2-\\frac{39}8x+\\frac{593}{64}}$, gdzie $x$ – pierwsza współrzędna $R$.', wstep=W6,
   schemat=[{'pkt': 2, 'kryterium': 'Doprowadzenie do podanej postaci.'}, {'pkt': 1, 'kryterium': '$R=(x,g(x))$ i wzór na odległość.'}],
   odpowiedz='dowód', hint=['$|PR|^2=(x-1)^2+(g(x)-1)^2$.', '$g(x)-1=-\\frac12x^2-\\frac12x+\\frac{23}8$.'],
   rozwiazanie='$(x-1)^2+\\left(-\\frac12x^2-\\frac12x+\\frac{23}8\\right)^2$ po uporządkowaniu daje wzór.')
tw('6.2', 6, 'Koniec toru $K$ ma leżeć na linii brzegowej. **Oblicz współrzędne punktu $K$, dla którego tor jest najdłuższy, i długość tego toru.** ' + Z, wstep=W6,
   schemat=[{'pkt': 6, 'kryterium': 'Pełne uzasadnienie i wynik: $K=\\left(-\\frac32,\\frac72\\right)$, $|PK|=\\frac{5\\sqrt2}2$.'}, {'pkt': 5, 'kryterium': 'Uzasadnienie maksimum w $x=-\\frac32$.'},
            {'pkt': 4, 'kryterium': 'Miejsca zerowe pochodnej i dziedzina $\\left[\\frac{-1-\\sqrt{94}}6,\\frac{-1+\\sqrt{94}}6\\right]$.'}, {'pkt': 3, 'kryterium': 'Pochodna kwadratu odległości.'},
            {'pkt': 2, 'kryterium': 'Dziedzina (punkty wspólne wykresów).'}, {'pkt': 1, 'kryterium': 'Uzasadnienie, że $K$ leży na wykresie $g$.'}],
   odpowiedz='$K=\\left(-\\frac32,\\frac72\\right)$, $|PK|=\\frac{5\\sqrt2}2$', hint=['$h\'(x)=\\left(x+\\frac32\\right)\\left(x^2-\\frac{13}4\\right)$.', 'Pierwiastki $\\pm\\frac{\\sqrt{13}}2$ są poza dziedziną.'],
   rozwiazanie='Maksimum kwadratu odległości w $x=-\\frac32$: $K=\\left(-\\frac32,\\frac72\\right)$, $|PK|=\\frac{5\\sqrt2}2$.')

tw('7', 4, '**Rozwiąż równanie** $\\cos(3x)=-2\\cos x$ **w zbiorze** $[0,\\pi]$. ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac\\pi3,\\frac\\pi2,\\frac{2\\pi}3$.'}, {'pkt': 3, 'kryterium': 'Alternatywa i rozwiązanie dwóch równań.'}, {'pkt': 2, 'kryterium': '$\\cos x=0$ lub $4\\cos^2x-1=0$.'}, {'pkt': 1, 'kryterium': '$4\\cos^3x-3\\cos x=-2\\cos x$.'}],
   odpowiedz='$\\frac\\pi3,\\ \\frac\\pi2,\\ \\frac{2\\pi}3$', hint=['$\\cos3x=4\\cos^3x-3\\cos x$.', '$\\cos x(4\\cos^2x-1)=0$.'],
   rozwiazanie='$\\cos x=0$: $\\frac\\pi2$; $\\cos x=\\pm\\frac12$: $\\frac\\pi3$, $\\frac{2\\pi}3$.')

tw('8', 4, 'Trapez równoramienny $ABCD$ ($|AB|\\gt|CD|$) o obwodzie $l$ i wysokości $h$ jest opisany na okręgu i wpisany w okrąg.\n\n**Wykaż, że** promień okręgu opisanego na trapezie jest równy $R=\\frac{l\\sqrt{l^2+16h^2}}{32h}$.',
   schemat=[{'pkt': 4, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 3, 'kryterium': 'Twierdzenie sinusów $2R=\\frac{d}{\\sin\\alpha}$ z $\\sin\\alpha=\\frac{4h}l$.'}, {'pkt': 2, 'kryterium': 'Przekątna $d^2=h^2+\\frac{l^2}{16}$.'}, {'pkt': 1, 'kryterium': 'Ramię $c=\\frac l4$.'}],
   odpowiedz='dowód', hint=['$c=\\frac l4$, rzut przekątnej na dłuższą podstawę: $\\frac{a+b}2=\\frac l4$.', 'Okrąg opisany na trapezie jest opisany na trójkącie $ABC$.'],
   rozwiazanie='$d=\\sqrt{h^2+\\frac{l^2}{16}}$, $\\sin\\sphericalangle B=\\frac{4h}{l}$, $R=\\frac{d}{2\\sin B}=\\frac{l\\sqrt{16h^2+l^2}}{4\\cdot8h}$.')

tw('9', 6, 'Punkt $A=(12,9)$ jest wierzchołkiem trójkąta $ABC$. Prosta $y=2x$ zawiera dwusieczną kąta $ABC$, a okrąg $(x-4)^2+(y-8)^2=16$ jest wpisany w ten trójkąt.\n\n**Oblicz współrzędne punktu styczności prostej $BC$ z tym okręgiem.** ' + Z,
   schemat=[{'pkt': 6, 'kryterium': 'Prosta $BC$: $x=0$ i punkt styczności $(0,8)$.'}, {'pkt': 5, 'kryterium': 'Odrzucenie stycznej nieprzechodzącej przez $B$ i współrzędne $B$.'}, {'pkt': 4, 'kryterium': '$B=(0,0)$.'},
            {'pkt': 3, 'kryterium': 'Styczne przez $A$: $y=\\frac34x$ i $y=-\\frac5{12}x+14$.'}, {'pkt': 2, 'kryterium': 'Równanie z współczynnikiem kierunkowym stycznej.'}, {'pkt': 1, 'kryterium': 'Warunek styczności.'}],
   odpowiedz='$(0,8)$', hint=['Prosta $AB$ jest styczna przez $A$ i przecina $y=2x$ w $B$.', 'Prosta $BC$ to druga styczna z $B$.'],
   rozwiazanie='Styczne przez $A$: $y=\\frac34x$ (przez $(0,0)$) i $y=-\\frac{5}{12}x+14$. $B=(0,0)$; druga styczna z $B$: $x=0$, punkt styczności $(0,8)$.')

tw('10', 6, 'Ostrosłup prawidłowy czworokątny ma pole powierzchni bocznej $2\\sqrt2$, a kąt między wysokościami sąsiednich ścian bocznych poprowadzonymi z wierzchołka ma miarę $60^\\circ$.\n\n**Oblicz objętość tego ostrosłupa.** ' + Z,
   schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik: $\\frac{\\sqrt2}3$.'}, {'pkt': 5, 'kryterium': 'Wysokość $H=\\frac{\\sqrt2}2$.'}, {'pkt': 4, 'kryterium': '$a=\\sqrt2$ i $h=1$.'},
            {'pkt': 3, 'kryterium': '$a^2=\\sqrt2P\\sin30^\\circ$ albo $a$.'}, {'pkt': 2, 'kryterium': '$a=2\\sqrt2h\\sin30^\\circ$ i $P=2ah$.'}, {'pkt': 1, 'kryterium': 'Jeden z tych związków.'}],
   odpowiedz='$V=\\frac{\\sqrt2}{3}$', hint=['Spodki wysokości sąsiednich ścian dzieli $\\frac{a\\sqrt2}2$: $\\sin30^\\circ=\\frac{a\\sqrt2/4}{h}$.', '$P=2ah$.'],
   rozwiazanie='$a=\\sqrt2h$, $2\\sqrt2h^2=2\\sqrt2$: $h=1$, $a=\\sqrt2$, $H=\\sqrt{1-\\frac12}=\\frac{\\sqrt2}2$, $V=\\frac13\\cdot2\\cdot\\frac{\\sqrt2}2=\\frac{\\sqrt2}3$.')

tw('11', 4, 'Test składa się z $10$ pytań, w każdym są trzy odpowiedzi, z których jedna jest poprawna. Test zalicza się, odpowiadając poprawnie na co najmniej $8$ pytań. Uczeń zgaduje każdą odpowiedź.\n\n**Oblicz prawdopodobieństwo zaliczenia testu.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac{67}{19\\,683}$.'}, {'pkt': 3, 'kryterium': 'Wzór Bernoullego dla $k=8,9,10$ i suma.'}, {'pkt': 2, 'kryterium': 'Zaliczenie jako suma zdarzeń $S_{10}=k$.'}, {'pkt': 1, 'kryterium': '$p=\\frac13$, $q=\\frac23$.'}],
   odpowiedz='$\\frac{67}{19\\,683}\\approx0{,}0034$', hint=['$n=10$, $p=\\frac13$.', '$\\frac{\\binom{10}8\\cdot4+\\binom{10}9\\cdot2+1}{3^{10}}$.'],
   rozwiazanie='$\\frac{45\\cdot4+10\\cdot2+1}{59\\,049}=\\frac{201}{59\\,049}=\\frac{67}{19\\,683}$.')

# ---------- kontrola rachunków ----------
assert math.isclose(math.log(4, 9), math.log(5, 3) * math.log(2, 5))
f = lambda x: (x * x + 5) / (x - 2); assert f(0) == -2.5 and math.isclose((f(1e-6) - f(-1e-6)) / 2e-6, -1.25, rel_tol=1e-6)
q, a1 = Fr(1, 3), 9; assert a1 * (1 + q + q * q) == 13 and a1 / (1 - q) == Fr(27, 2) and min(n for n in range(1, 30) if 1 / (3 ** n - 1) < Fr(1, 1000)) == 7
def ok4(m):
    if m == 1: return False
    a, b, c = m - 1, 2 * (m + 1), m - 3; D = b * b - 4 * a * c
    if D <= 0: return False
    r = [(-b + s * math.sqrt(D)) / (2 * a) for s in (1, -1)]; return all(x < 0 and abs(x + 4) > 1e-9 for x in r)
assert all(ok4(m) == (m > 3) for m in [i / 7 + .001 for i in range(-80, 80)]) and not ok4(3)
assert all(((n - 1) ** 3 + n ** 3 + (n + 1) ** 3) % 9 == 0 for n in range(-50, 50))
g = lambda x: -.5 * (x + .5) ** 2 + 4; h = lambda x: (x - 1) ** 2 + (g(x) - 1) ** 2
for x in (-1, .3, 1.2): assert math.isclose(h(x), x ** 4 / 4 + x ** 3 / 2 - 13 * x * x / 8 - 39 * x / 8 + 593 / 64)
lo, hi = (-1 - math.sqrt(94)) / 6, (-1 + math.sqrt(94)) / 6; xs = [lo + (hi - lo) * i / 10000 for i in range(10001)]
assert abs(max(xs, key=h) + 1.5) < 1e-3 and math.isclose(math.sqrt(h(-1.5)), 5 * math.sqrt(2) / 2) and g(-1.5) == 3.5
assert all(abs(math.cos(3 * x) + 2 * math.cos(x)) < 1e-12 for x in (math.pi / 3, math.pi / 2, 2 * math.pi / 3))
a, b = 9.0, 1.0; c = (a + b) / 2; hh = math.sqrt(c * c - ((a - b) / 2) ** 2); d = math.hypot((a + b) / 2, hh); l = a + b + 2 * c
assert math.isclose(d / (2 * hh / c), l * math.sqrt(l * l + 16 * hh * hh) / (32 * hh))
for (m_, b_) in ((3 / 4, 0), (-5 / 12, 14)): assert math.isclose(abs(m_ * 4 - 8 + b_) / math.hypot(m_, 1), 4) and math.isclose(m_ * 12 + b_, 9)
assert 4 == abs(0 - 4)
hs, aa = 1, math.sqrt(2); assert math.isclose(2 * aa * hs, 2 * math.sqrt(2)) and math.isclose(math.sin(math.pi / 6), aa * math.sqrt(2) / 4 / hs) and math.isclose(aa * aa * math.sqrt(hs - aa * aa / 4) / 3, math.sqrt(2) / 3)
assert Fr(sum(comb(10, k) * 2 ** (10 - k) for k in range(8, 11)), 3 ** 10) == Fr(67, 19683)

B.zapisz()
