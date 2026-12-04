#!/usr/bin/env python3
"""Próbny egzamin maturalny z matematyki, arkusz II (poziom rozszerzony), styczeń 2003 → matura/data/arkusze/PR-2003-01X.json.
Treść i schemat punktowania: CKE. Wymagania przypisane do podstawy z 2024 r. Podpowiedzi i rozwiązania skrócone: Q Matura."""
import math
from math import comb
from fractions import Fraction as Fr
from wspolne import Arkusz

A = Arkusz('PR-2003-01X', 'Próbna matura PR (arkusz II), styczeń 2003', 'CKE, próbny egzamin maturalny z matematyki, arkusz II – poziom rozszerzony, styczeń 2003, zad. ', poziom='PR', pkt=60, kolejnosc=9.6)
t = A.task

t('11', 'otwarte', 4, 'II', 'V.10', '**Wyznacz najmniejszą i największą wartość funkcji $f:\\mathbb R\\to\\mathbb R$, określonej wzorem $f(x)=(x-1)(5-x)$, w przedziale $\\langle0;7\\rangle$.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna odpowiedź: największa $4$, najmniejsza $-12$.'}, {'pkt': 3, 'kryterium': 'Obliczenie $f(7)=-12$.'}, {'pkt': 2, 'kryterium': 'Obliczenie $f(0)=-5$.'}, {'pkt': 1, 'kryterium': 'Wierzchołek paraboli $W=(3,4)$.'}],
  odpowiedz='największa $4$, najmniejsza $-12$', hint=['Wierzchołek leży w środku między miejscami zerowymi $1$ i $5$.', 'Porównaj $f(3)$ z wartościami na końcach: $f(0)$ i $f(7)$.'],
  rozwiazanie='$f(3)=4$, $f(0)=-5$, $f(7)=-12$; $3\\in\\langle0;7\\rangle$, więc $f_{\\max}=4$, $f_{\\min}=-12$.')

t('12', 'otwarte', 4, 'III', 'III.R5', 'Dane jest równanie $a^2\\cdot x-1=x+a$, w którym niewiadomą jest $x$. **Zbadaj liczbę rozwiązań tego równania w zależności od parametru $a$.**',
  schemat=[{'pkt': 4, 'kryterium': 'Pełna dyskusja: $a=1$ – brak, $a=-1$ – nieskończenie wiele, $a\\ne\\pm1$ – jedno.'}, {'pkt': 3, 'kryterium': 'Dwa z trzech przypadków.'}, {'pkt': 2, 'kryterium': 'Jeden przypadek poprawnie.'}, {'pkt': 1, 'kryterium': 'Postać $x(a-1)(a+1)=a+1$.'}],
  odpowiedz='$a=1$: brak; $a=-1$: nieskończenie wiele; $a\\ne\\pm1$: jedno', hint=['Przenieś wyrazy z $x$ na jedną stronę: $(a^2-1)x=a+1$.', 'Osobno rozpatrz $a=1$ i $a=-1$.'],
  rozwiazanie='$(a-1)(a+1)x=a+1$. $a=1$: $0=2$; $a=-1$: $0=0$; w pozostałych przypadkach $x=\\frac1{a-1}$.')

t('13', 'otwarte', 4, 'III', 'XIII.R1', '**Wyznacz te wartości parametrów $a$ oraz $b$, przy których funkcja $g:\\mathbb R\\to\\mathbb R$, określona wzorem** $$g(x)=\\begin{cases}\\dfrac{x^2+a}{x-2} & \\text{dla } x\\ne2\\\\ b & \\text{dla } x=2\\end{cases}$$ **jest ciągła w punkcie $x=2$.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawna odpowiedź: $a=-4$, $b=4$.'}, {'pkt': 3, 'kryterium': 'Obliczenie granicy $\\lim\\limits_{x\\to2}\\frac{x^2-4}{x-2}=4$.'}, {'pkt': 2, 'kryterium': 'Uzasadnienie $a=-4$ (dwumian $x-2$ dzieli $x^2+a$).'}, {'pkt': 1, 'kryterium': 'Podanie $a=-4$ bez uzasadnienia.'}],
  uwagi=['Pojęcie ciągłości funkcji nie występuje w podstawie z 2024 r.; zadanie sprowadza się do granicy funkcji (XIII.R1).'],
  odpowiedz='$a=-4$, $b=4$', hint=['Granica w $x=2$ musi być skończona, więc licznik musi się tam zerować: $4+a=0$.', '$\\frac{x^2-4}{x-2}=x+2$ dla $x\\ne2$.'],
  rozwiazanie='$a=-4$, $\\lim\\limits_{x\\to2}(x+2)=4=g(2)=b$.')

t('14', 'otwarte', 5, 'V', 'VI.1 VI.4', 'Suma $n$ początkowych wyrazów ciągu $(a_n)$ jest obliczana według wzoru $S_n=n^2+3n$ ($n\\in\\mathbb N_+$). **Wyznacz $a_n$. Wykaż, że ciąg $(a_n)$ jest ciągiem arytmetycznym.**',
  schemat=[{'pkt': 5, 'kryterium': 'Obliczenie różnicy $r=2$ i stwierdzenie, że ciąg jest arytmetyczny.'}, {'pkt': 4, 'kryterium': 'Zapis $r=a_{n+1}-a_n$.'}, {'pkt': 3, 'kryterium': '$a_n=2n+2$.'}, {'pkt': 2, 'kryterium': '$a_{n+1}=S_{n+1}-S_n=2n+4$.'}, {'pkt': 1, 'kryterium': 'Zapis $a_{n+1}=S_{n+1}-S_n$.'}],
  odpowiedz='$a_n=2n+2$; $r=2$', hint=['$a_{n+1}=S_{n+1}-S_n$; sprawdź też $a_1=S_1$.', 'Oblicz $a_{n+1}-a_n$ – jeśli nie zależy od $n$, ciąg jest arytmetyczny.'],
  rozwiazanie='$S_{n+1}-S_n=2n+4$, więc $a_n=2n+2$ (również $a_1=S_1=4$); $a_{n+1}-a_n=2$.')

t('15', 'otwarte', 5, 'III', 'VI.6 VI.7', 'Dziesiąty wyraz pewnego ciągu geometrycznego równa się $10$. **Oblicz iloczyn dziewiętnastu początkowych wyrazów tego ciągu.**',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $10^{19}$.'}, {'pkt': 4, 'kryterium': 'Postać $(a_1q^9)^{19}$.'}, {'pkt': 3, 'kryterium': 'Postać $a_1^{19}q^{19\\cdot9}$.'}, {'pkt': 2, 'kryterium': 'Postać $a_1^{19}q^{1+2+\\ldots+18}$.'}, {'pkt': 1, 'kryterium': 'Zapis $a_1q^9=10$.'}],
  odpowiedz='$10^{19}$', hint=['$a_1a_2\\ldots a_{19}=a_1^{19}q^{0+1+\\ldots+18}$.', '$0+1+\\ldots+18=171=19\\cdot9$.'],
  rozwiazanie='$a_1^{19}q^{171}=(a_1q^9)^{19}=a_{10}^{19}=10^{19}$.')

t('16', 'otwarte', 4, 'III', 'XII.R2', 'Rzucamy pięć razy symetryczną kostką sześcienną. **Oblicz prawdopodobieństwo zdarzenia polegającego na tym, że „jedynka” wypadnie co najmniej cztery razy.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\frac{13}{3888}\\approx0{,}00334$.'}, {'pkt': 3, 'kryterium': 'Zapis $\\binom54\\left(\\frac16\\right)^4\\frac56+\\left(\\frac16\\right)^5$.'}, {'pkt': 2, 'kryterium': 'Zapis $P_5(k\\ge4)=P_5(4)+P_5(5)$.'}, {'pkt': 1, 'kryterium': 'Schemat Bernoullego: $p=\\frac16$, $n=5$, $k\\ge4$.'}],
  odpowiedz='$\\frac{13}{3888}$', hint=['Schemat Bernoullego: $n=5$, $p=\\frac16$, $k\\in\\{4,5\\}$.', '$\\binom54\\cdot\\frac5{6^5}+\\frac1{6^5}$.'],
  rozwiazanie='$\\frac{25+1}{7776}=\\frac{13}{3888}$.')

t('17', 'otwarte', 5, 'III', 'IX.R3 IX.3', 'W układzie współrzędnych dane są punkty $A=(-9,-2)$ oraz $B=(4,2)$. **Wyznacz współrzędne punktu $C$ leżącego na osi $Oy$, tak że kąt $ACB$ jest kątem prostym.**',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $C=(0,2\\sqrt{10})$ lub $C=(0,-2\\sqrt{10})$.'}, {'pkt': 4, 'kryterium': 'Iloczyn skalarny $-36-(2-y)(2+y)$.'}, {'pkt': 3, 'kryterium': 'Współrzędne obu wektorów $\\overrightarrow{CA}$, $\\overrightarrow{CB}$.'}, {'pkt': 2, 'kryterium': 'Współrzędne jednego wektora.'}, {'pkt': 1, 'kryterium': 'Warunek $\\overrightarrow{CA}\\circ\\overrightarrow{CB}=0$, $C=(0,y)$.'}],
  uwagi=['Iloczynu skalarnego nie ma w podstawie z 2024 r.; równoważnie można użyć twierdzenia Pitagorasa: $|CA|^2+|CB|^2=|AB|^2$.'],
  odpowiedz='$C=(0,2\\sqrt{10})$ lub $C=(0,-2\\sqrt{10})$', hint=['$C=(0,y)$; kąt prosty przy $C$: $|CA|^2+|CB|^2=|AB|^2$.', '$81+(y+2)^2+16+(y-2)^2=169+16$.'],
  rozwiazanie='$2y^2+105=185\\iff y^2=40$, $y=\\pm2\\sqrt{10}$.')

t('18', 'otwarte', 4, 'III', 'X.3 VII.3', '**Wybierz dwie dowolne przekątne sześcianu i oblicz cosinus kąta między nimi. Sporządź odpowiedni rysunek i zaznacz na nim kąt, którego cosinus obliczasz.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $\\cos\\alpha=\\frac13$ dla kąta ostrego (albo $-\\frac13$ dla rozwartego).'}, {'pkt': 3, 'kryterium': 'Równanie z twierdzenia cosinusów: $a^2=\\frac34a^2+\\frac34a^2-2\\cdot\\frac34a^2\\cos\\alpha$.'}, {'pkt': 1, 'kryterium': 'Rysunek z zaznaczonym kątem.'}],
  odpowiedz='$\\frac13$ (kąt ostry)', hint=['Przekątne sześcianu przecinają się w środku i dzielą na połowy długości $\\frac{a\\sqrt3}2$.', 'Rozpatrz trójkąt o bokach $\\frac{a\\sqrt3}2$, $\\frac{a\\sqrt3}2$ i krawędzi $a$.'],
  rozwiazanie='$a^2=2\\cdot\\frac34a^2(1-\\cos\\alpha)\\Rightarrow\\cos\\alpha=\\frac13$.')

t('19', 'otwarte', 5, 'III', 'VIII.R1 VIII.12', 'Trapez równoramienny o obwodzie $20$ cm jest opisany na okręgu. Przekątna trapezu ma długość $\\sqrt{41}$ cm. **Oblicz pole tego trapezu.**',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $20\\ \\text{cm}^2$.'}, {'pkt': 4, 'kryterium': 'Wysokość $h=4$ cm.'}, {'pkt': 3, 'kryterium': 'Spodek wysokości dzieli dłuższą podstawę na odcinki $\\frac{a+b}2$ i $\\frac{a-b}2$.'}, {'pkt': 2, 'kryterium': 'Suma podstaw $a+b=10$ cm.'}],
  odpowiedz='$20\\ \\text{cm}^2$', hint=['W czworokącie opisanym na okręgu sumy przeciwległych boków są równe: $a+b=2c=10$.', 'Przekątna jest przeciwprostokątną trójkąta o przyprostokątnych $h$ i $\\frac{a+b}2$.'],
  rozwiazanie='$h^2+5^2=41\\Rightarrow h=4$; $P=\\frac{a+b}2\\cdot h=5\\cdot4=20$.')

t('20', 'otwarte', 10, 'III', 'I.9 V.14 III.R5', 'Funkcja $h$ jest określona wzorem $h(x)=\\log_2(x^2-4)-\\log_2(x-5)$. **Wyznacz wszystkie wartości parametru $k$, dla których równanie $h(x)-\\log_2k=0$ ma dwa różne pierwiastki.**',
  schemat=[{'pkt': 10, 'kryterium': 'Poprawny wynik: $k\\in(10+2\\sqrt{21},+\\infty)$.'}, {'pkt': 8, 'kryterium': 'Rozwiązanie warunków $\\Delta\\gt0$ i $x_w\\gt5$ oraz sprawdzenie $f(5)\\gt0$.'},
           {'pkt': 6, 'kryterium': 'Rozwiązanie nierówności $\\Delta\\gt0$: $k\\in(-\\infty,10-2\\sqrt{21})\\cup(10+2\\sqrt{21},+\\infty)$.'}, {'pkt': 5, 'kryterium': 'Układ warunków: $\\Delta\\gt0$, $x_w\\gt5$, $f(5)\\gt0$ dla $f(x)=x^2-kx+5k-4$.'},
           {'pkt': 4, 'kryterium': 'Postać $x^2-kx+5k-4=0$.'}, {'pkt': 3, 'kryterium': 'Postać $\\frac{x^2-4}{x-5}=k$.'}, {'pkt': 2, 'kryterium': 'Dziedzina: $x\\gt5$, $k\\gt0$.'}],
  odpowiedz='$k\\in(10+2\\sqrt{21},+\\infty)$', hint=['Dziedzina: $x^2-4\\gt0$ i $x-5\\gt0$, czyli $x\\gt5$; oraz $k\\gt0$.', 'Równanie $x^2-kx+5k-4=0$ musi mieć dwa różne pierwiastki większe od $5$: $\\Delta\\gt0$, $\\frac k2\\gt5$, $f(5)\\gt0$.'],
  rozwiazanie='$\\Delta=k^2-20k+16$, $f(5)=21\\gt0$ zawsze, $k\\gt10$. Część wspólna: $k\\gt10+2\\sqrt{21}$.')

t('21', 'otwarte', 10, 'III', 'X.5 XIII.R5 XIII.R6', 'Na kuli o promieniu $R=4$ cm opisujemy stożki o promieniu $r$ i wysokości $H$. **Spośród wszystkich takich stożków wyznacz ten, który ma najmniejszą objętość. Oblicz tę objętość oraz promień i wysokość znalezionego stożka.**',
  schemat=[{'pkt': 10, 'kryterium': 'Pełne rozwiązanie: $H=16$ cm, $r=4\\sqrt2$ cm, $V=\\frac{512\\pi}3\\ \\text{cm}^3$, z uzasadnieniem, że minimum lokalne jest najmniejszą wartością.'},
           {'pkt': 8, 'kryterium': 'Minimum lokalne $V(16)=\\frac{512\\pi}3$ ze znakiem pochodnej.'}, {'pkt': 6, 'kryterium': 'Miejsce zerowe pochodnej $H=16$.'}, {'pkt': 5, 'kryterium': 'Pochodna $V\'(H)=\\frac{16\\pi}3\\cdot\\frac{H(H-16)}{(H-8)^2}$.'},
           {'pkt': 4, 'kryterium': 'Dziedzina $H\\in(8,+\\infty)$.'}, {'pkt': 3, 'kryterium': '$V(H)=\\frac\\pi3\\cdot\\frac{16H^2}{H-8}$.'}, {'pkt': 2, 'kryterium': '$r^2=\\frac{16H}{H-8}$.'}, {'pkt': 1, 'kryterium': 'Zależność $\\frac R{H-R}=\\frac r{\\sqrt{H^2+r^2}}$ (podobieństwo trójkątów).'}],
  uwagi=['Kula i stożek opisany na kuli wychodzą poza zakres brył w podstawie z 2024 r. (przekrój osiowy sprowadza zadanie do trójkąta z okręgiem wpisanym).'],
  odpowiedz='$H=16$ cm, $r=4\\sqrt2$ cm, $V=\\frac{512\\pi}3\\ \\text{cm}^3$', hint=['Przekrój osiowy: trójkąt równoramienny z okręgiem wpisanym o promieniu $4$; z podobieństwa $r^2=\\frac{16H}{H-8}$.', '$V(H)=\\frac{16\\pi}3\\cdot\\frac{H^2}{H-8}$ dla $H\\gt8$; zbadaj znak pochodnej.'],
  rozwiazanie='$V\'\\lt0$ na $(8,16)$, $V\'\\gt0$ na $(16,\\infty)$; $V(16)=\\frac{16\\pi}3\\cdot32=\\frac{512\\pi}3$, $r^2=32$.')

# ---------- kontrola ----------
f = lambda x: (x - 1) * (5 - x); vals = [f(i / 100) for i in range(701)]; assert max(vals) == 4 and min(vals) == -12
for a in (2, -3, .5): x = 1 / (a - 1); assert math.isclose(a * a * x - 1, x + a)
assert all(abs((x * x - 4) / (x - 2) - 4) < 1e-3 for x in (2.0001, 1.9999))
S = lambda n: n * n + 3 * n; assert all(S(n) - S(n - 1) == 2 * n + 2 for n in range(1, 30))
q = 1.3; a1 = 10 / q ** 9; assert math.isclose(math.prod(a1 * q ** k for k in range(19)), 1e19, rel_tol=1e-9)
assert Fr(comb(5, 4) * 5 + 1, 6 ** 5) == Fr(13, 3888)
for y in (40 ** .5, -40 ** .5): assert abs(-9 * 4 + (-2 - y) * (2 - y)) < 1e-9
d = (3 ** .5 / 2) ** 2; assert math.isclose((2 * d - 1) / (2 * d), 1 / 3)
assert 4 ** 2 + 5 ** 2 == 41 and 5 * 4 == 20
def two(k):
    D = k * k - 20 * k + 16
    if k <= 0 or D <= 0: return False
    return ((k - D ** .5) / 2) > 5
assert all(two(k) == (k > 10 + 2 * 21 ** .5) for k in [i / 7 + .001 for i in range(-20, 300)])
V = lambda H: 16 * math.pi / 3 * H * H / (H - 8); assert min(V(8.01 + i / 100) for i in range(4000)) >= V(16) - 1e-9 and math.isclose(V(16), 512 * math.pi / 3) and 16 * 16 / 8 == 32

A.zapisz()
