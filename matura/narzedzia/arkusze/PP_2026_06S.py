#!/usr/bin/env python3
"""Arkusz PP czerwiec 2026 (termin dodatkowy), formuła 2015 → matura/data/arkusze/PP-2026-06S.json.
Treść i klucz: CKE. Wymagania przypisane do podstawy z 2023 r. (najbliższe odpowiedniki).
Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura."""
import math
from wspolne import Arkusz
from rysunki import Svg, Graph, bar_chart

A = Arkusz('PP-2026-06S', 'Matura PP formuła 2015, czerwiec 2026', 'CKE, egzamin maturalny z matematyki (formuła 2015), poziom podstawowy, czerwiec 2026 (termin dodatkowy), zad. ', kolejnosc=2.6)
t = A.task


def fig7():
    g = Graph(-5, 5, -5, 5, u=22)
    g.seg((-5, -2), (-2, 2)); g.seg((-2, 0), (2, 3)); g.seg((2, 3), (4, -3))
    g.pt((-5, -2)); g.pt((-2, 2), True); g.pt((-2, 0)); g.pt((4, -3), True)
    g.text(g.P(2.6, 4.3), 'y = f(x)')
    return g.svg()


def fig16():
    s = Svg(280, 280); c, r = (140, 140), 110
    P = lambda deg: (c[0] + r * math.cos(math.radians(deg)), c[1] - r * math.sin(math.radians(deg)))
    B, D, A_, C = P(103), P(283), P(319), P(208)
    s.circle(c, r); s.angle(C, B, A_, r=24)
    s.line(B, D); s.line(B, A_); s.line(B, C); s.line(C, A_)
    s.angle(B, D, A_, r=40, fill='none', label='18°', lr=54); s.dot(c, r=2.4)
    s.text((B[0] - 2, B[1] - 8), 'B'); s.text((D[0] + 2, D[1] + 18), 'D'); s.text((A_[0] + 11, A_[1] + 6), 'A'); s.text((C[0] - 11, C[1] + 8), 'C'); s.text((c[0] - 12, c[1] + 4), 'S')
    return s.svg()


def fig18():
    s = Svg(360, 236); u, th = 28, math.radians(25); A_ = (24, 214)
    P = lambda x, y: (A_[0] + x * u, A_[1] - y * u)
    L = (12 * math.cos(th) + math.sqrt((12 * math.cos(th)) ** 2 - 80)) / 2; E_l = L * 8 / 6
    B, D = P(6, 0), P(8, 0); C, E = P(L * math.cos(th), L * math.sin(th)), P(E_l * math.cos(th), E_l * math.sin(th))
    s.line(A_, P(11.6, 0)); s.line(A_, P(13.2 * math.cos(th), 13.2 * math.sin(th)))
    for p, q in ((B, C), (D, E)):
        d = (q[0] - p[0], q[1] - p[1]); s.line((p[0] - 0.25 * d[0], p[1] - 0.25 * d[1]), (q[0] + 0.3 * d[0], q[1] + 0.3 * d[1]))
    for p, n_, dx, dy in ((A_, 'A', -6, 16), (B, 'B', -10, -6), (D, 'D', 10, -6), (C, 'C', -12, -4), (E, 'E', -12, -6)):
        s.text((p[0] + dx, p[1] + dy), n_)
    s.text(((A_[0] + B[0]) / 2, A_[1] + 18), '6', italic=False); s.text(((B[0] + D[0]) / 2 + 4, A_[1] + 18), '2', italic=False)
    s.text(((B[0] + C[0]) / 2 + 9, (B[1] + C[1]) / 2 + 4), '4', italic=False)
    s.text((C[0] + (C[0] - B[0]) * 0.3 + 8, C[1] + (C[1] - B[1]) * 0.3 + 6), 'k'); s.text((E[0] + (E[0] - D[0]) * 0.3 + 8, E[1] + (E[1] - D[1]) * 0.3 + 6), 'l')
    return s.svg()


def fig30():
    s = Svg(300, 220); A_, B, C = (40, 195), (260, 195), (160, 35); D, E = (160, 195), (100, 115)
    s.angle(A_, B, C, r=26); s.angle(B, A_, E, r=30)
    s.poly([A_, B, C]); s.line(C, D, dash=True, w=1); s.line(E, D, w=2.4); s.line(E, B, dash=True, w=1)
    s.add('<path d="M160 183 h12 v12" fill="none" stroke="#222" stroke-width="0.9"/>')
    for p, n_, dx, dy in ((A_, 'A', -8, 16), (B, 'B', 8, 16), (C, 'C', 0, -8), (D, 'D', 0, 18), (E, 'E', -12, -2)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


def fig33():
    s = Svg(300, 220); c1, c2, rx, ry = (150, 40), (150, 172), 100, 20
    A_, B = (52, 176), (248, 168); D = (A_[0], A_[1] - 132)
    s.add(f'<polygon points="{D[0]},{D[1]} {A_[0]},{A_[1]} {B[0]},{B[1]}" fill="#e6e6e6" stroke="none"/>')
    s.ellipse(c1, rx, ry); s.ellipse(c2, rx, ry, dash_back=True)
    s.line((c1[0] - rx, c1[1]), (c2[0] - rx, c2[1])); s.line((c1[0] + rx, c1[1]), (c2[0] + rx, c2[1]))
    s.line(D, A_, w=1.6); s.line(A_, B, w=1.6); s.line(D, B, w=1.6)
    s.angle(B, D, A_, r=34, fill='none', label='30°', lr=52)
    s.text((D[0] + 10, D[1] - 2), 'D'); s.text((A_[0] - 2, A_[1] + 18), 'A'); s.text((B[0] + 14, B[1] + 2), 'B'); s.text((170, 92), '4√3', italic=False)
    return s.svg()


t('1', 'wybor', 1, 'I', 'I.3', 'Liczba $\\dfrac{\\sqrt[3]{-64}+\\sqrt[3]{27}}{\\sqrt[5]{-32}}$ jest równa',
  opcje={'A': '$(-2)$', 'B': '$\\left(-\\tfrac12\\right)$', 'C': '$\\tfrac12$', 'D': '$2$'}, poprawna='C',
  bledy={'B': 'Mianownik jest ujemny: $\\sqrt[5]{-32}=-2$, a licznik $-1$ – iloraz dodatni.', 'A': 'Odwrócony iloraz: $\\tfrac{-1}{-2}$.', 'D': 'Odwrócony iloraz: licznik $-4+3=-1$, mianownik $-2$.'},
  hint=['Pierwiastek nieparzystego stopnia z liczby ujemnej jest ujemny.', '$\\sqrt[3]{-64}=-4$, $\\sqrt[3]{27}=3$, $\\sqrt[5]{-32}=-2$.'],
  rozwiazanie='$\\dfrac{-4+3}{-2}=\\dfrac{-1}{-2}=\\dfrac12$.')

t('2', 'wybor', 1, 'I', 'I.4', 'Liczba $\\dfrac{9^4}{3^{-20}}$ jest równa',
  opcje={'A': '$9^{-24}$', 'B': '$9^{-6}$', 'C': '$9^{14}$', 'D': '$9^{56}$'}, poprawna='C',
  bledy={'A': 'Dzielenie przez potęgę o ujemnym wykładniku to mnożenie: $\\tfrac{1}{3^{-20}}=3^{20}$.', 'B': '$3^{-20}=9^{-10}$, a $9^4:9^{-10}=9^{14}$.', 'D': 'Wykładniki się odejmuje (nie mnoży), a $3^{20}=9^{10}$.'},
  hint=['Sprowadź do jednej podstawy: $9=3^2$.', '$\\dfrac{3^8}{3^{-20}}=3^{28}$; zapisz jako potęgę $9$.'],
  rozwiazanie='$\\dfrac{3^8}{3^{-20}}=3^{28}=9^{14}$.')

t('3', 'wybor', 1, 'I', 'I.9 I.4', 'Liczba $\\log_5\\sqrt[3]{25}$ jest równa',
  opcje={'A': '$\\tfrac16$', 'B': '$\\tfrac23$', 'C': '$\\tfrac32$', 'D': '$6$'}, poprawna='B',
  bledy={'C': 'Odwrócony wykładnik: $\\sqrt[3]{25}=25^{\\frac13}=5^{\\frac23}$.', 'A': '$25=5^2$, więc wykładnik to $\\tfrac23$, nie $\\tfrac16$.', 'D': 'Pierwiastek to potęga o wykładniku ułamkowym: $5^{\\frac23}$.'},
  hint=['Zapisz $\\sqrt[3]{25}$ jako potęgę liczby $5$.', '$\\sqrt[3]{25}=5^{\\frac23}$, a $\\log_5 5^x=x$.'],
  rozwiazanie='$\\sqrt[3]{25}=5^{\\frac23}$, więc $\\log_5\\sqrt[3]{25}=\\tfrac23$.')

t('4', 'wybor', 1, 'I', 'II.3 II.1', 'Dla każdej liczby rzeczywistej $x$ wartość wyrażenia $x^3-2x^2+x$ jest równa wartości wyrażenia',
  opcje={'A': '$x(x-1)^2$', 'B': '$x(x-1)(x+1)$', 'C': '$(x-1)(x^2+1)$', 'D': '$(x+1)(x-1)^2$'}, poprawna='A',
  bledy={'B': '$(x-1)(x+1)=x^2-1$, a w nawiasie jest $x^2-2x+1=(x-1)^2$.', 'C': 'Wymnóż: $(x-1)(x^2+1)=x^3-x^2+x-1$.', 'D': 'Wyrażenie nie ma wyrazu wolnego – musi mieć czynnik $x$.'},
  hint=['Wyłącz $x$ przed nawias.', '$x^2-2x+1$ to kwadrat różnicy.'],
  rozwiazanie='$x^3-2x^2+x=x(x^2-2x+1)=x(x-1)^2$.')

t('5', 'wybor', 1, 'I', 'III.4', 'Zbiorem wszystkich rozwiązań nierówności\n$$-2(x+3)(x-2)>0$$\njest przedział',
  opcje={'A': '$\\langle-3,2\\rangle$', 'B': '$(-3,2)$', 'C': '$\\langle-2,3\\rangle$', 'D': '$(-2,3)$'}, poprawna='B',
  bledy={'A': 'Nierówność jest ostra – końce nie należą do zbioru.', 'C': 'Pierwiastki to $-3$ i $2$ (z $x+3=0$ i $x-2=0$), a nierówność jest ostra.', 'D': 'Błąd znaków pierwiastków: $x+3=0\\Rightarrow x=-3$.'},
  hint=['Pierwiastki: $x=-3$ i $x=2$; współczynnik przy $x^2$ to $-2$ (ramiona w dół).', 'Trójmian jest dodatni między pierwiastkami.'],
  rozwiazanie='Pierwiastki $-3$ i $2$, ramiona w dół, więc wartości dodatnie dla $x\\in(-3,2)$.')

t('6', 'wybor', 1, 'II', 'IV.2', 'W parku miejskim rosną drzewa iglaste i drzewa liściaste. Wszystkich drzew łącznie jest $198$. Gdyby w tym parku rosło o $18$ drzew iglastych więcej niż teraz, to wtedy drzew liściastych byłoby tam $3$ razy więcej niż drzew iglastych.\n\nPrzyjmijmy oznaczenia: $x$ – liczba drzew iglastych, $y$ – liczba drzew liściastych.\n\nUkładem równań, którego poprawne rozwiązanie prowadzi do obliczenia liczb $x$ i $y$, jest',
  opcje={'A': '$\\begin{cases}x+y=198\\\\ x+18=3y\\end{cases}$', 'B': '$\\begin{cases}x+y=198\\\\ 3x+18=y\\end{cases}$', 'C': '$\\begin{cases}x+y=198\\\\ \\tfrac13x+18=y\\end{cases}$', 'D': '$\\begin{cases}x+y=198\\\\ 3(x+18)=y\\end{cases}$'}, poprawna='D',
  bledy={'A': 'Odwrócona zależność: to liściastych ma być $3$ razy więcej, więc $y=3(x+18)$.', 'B': 'Trzeba potroić całą powiększoną liczbę iglastych: $3(x+18)$.', 'C': 'Liściastych ma być więcej – mnożymy przez $3$, nie dzielimy.'},
  hint=['Po dosadzeniu iglastych będzie $x+18$.', '„Liściastych $3$ razy więcej niż iglastych” – $y=3\\cdot(\\text{iglaste})$.'],
  rozwiazanie='Iglastych byłoby $x+18$, a liściastych $3$ razy więcej: $y=3(x+18)$; ponadto $x+y=198$.')

W7 = 'Na rysunku, w układzie współrzędnych $(x,y)$, przedstawiono wykres funkcji $f$.'
F7 = fig7()
t('7', 'wybor', 1, 'III', 'V.3', 'Funkcja $f$ ma dokładnie', wstep=W7, rysunek=F7,
  opcje={'A': 'jedno miejsce zerowe.', 'B': 'dwa miejsca zerowe.', 'C': 'trzy miejsca zerowe.', 'D': 'cztery miejsca zerowe.'}, poprawna='C',
  bledy={'B': 'Punkt $(-2,0)$ jest zamalowany – też jest miejscem zerowym.', 'D': 'Policz punkty wspólne wykresu z osią $Ox$: $-3{,}5$, $-2$ i $3$.', 'A': 'Wykres przecina oś $Ox$ w trzech miejscach.'},
  hint=['Miejsce zerowe – punkt wspólny wykresu z osią $Ox$.', 'Sprawdź każdy odcinek osobno i zwróć uwagę na kółka.'],
  rozwiazanie='Wykres przecina oś $Ox$ w $x=-3{,}5$ (pierwszy odcinek), w $x=-2$ (zamalowany punkt $(-2,0)$) i w $x=3$ – trzy miejsca zerowe.')

t('8', 'wybor', 1, 'III', 'V.4', 'Funkcja $f$ osiąga największą wartość dla argumentu', wstep=W7, rysunek=F7,
  opcje={'A': '$(-2)$', 'B': '$2$', 'C': '$3$', 'D': '$4$'}, poprawna='B',
  bledy={'C': 'To największa wartość, a pytanie dotyczy argumentu.', 'A': 'Punkt $(-2,2)$ jest niezamalowany, a i tak $f(2)=3>2$.', 'D': 'Dla $x=4$ funkcja nie jest określona (puste kółko).'},
  hint=['Znajdź najwyżej położony punkt wykresu.', 'Odczytaj jego pierwszą współrzędną.'],
  rozwiazanie='Najwyższy punkt wykresu to $(2,3)$, więc największa wartość $3$ jest dla argumentu $2$.')

t('9', 'wybor', 1, 'III', 'V.4 I.6', 'Dziedziną funkcji $f$ jest przedział', wstep=W7, rysunek=F7,
  opcje={'A': '$\\langle-5,4)$', 'B': '$(-5,4\\rangle$', 'C': '$(-3,3\\rangle$', 'D': '$(-3,3)$'}, poprawna='A',
  bledy={'B': 'Odwrócone końce: $(-5,-2)$ zamalowany, $(4,-3)$ pusty.', 'C': 'To prawie zbiór wartości (odczyt z osi $Oy$), a dziedzina to odczyt z osi $Ox$.', 'D': 'Dziedzinę odczytuje się z osi $Ox$.'},
  hint=['Dziedzina – rzut wykresu na oś $Ox$.', 'Lewy koniec $x=-5$ (zamalowany), prawy $x=4$ (pusty).'],
  rozwiazanie='Argumenty od $-5$ (należy) do $4$ (nie należy): $\\langle-5,4)$.')

t('10', 'wybor', 1, 'II', 'V.5', 'Funkcja liniowa $f$ jest określona wzorem $f(x)=3x-4$.\n\nWskaż zdanie prawdziwe.', szerokie=True,
  opcje={'A': 'Funkcja $f$ jest malejąca i jej wykres przecina oś $Oy$ w punkcie $(0,-4)$.', 'B': 'Funkcja $f$ jest rosnąca i jej wykres przecina oś $Oy$ w punkcie $(0,-4)$.', 'C': 'Funkcja $f$ jest malejąca i jej wykres przecina oś $Oy$ w punkcie $(0,4)$.', 'D': 'Funkcja $f$ jest rosnąca i jej wykres przecina oś $Oy$ w punkcie $(0,4)$.'}, poprawna='B',
  bledy={'A': 'Współczynnik $a=3>0$ – funkcja rośnie.', 'C': '$a=3>0$ (rosnąca) i $f(0)=-4$.', 'D': '$f(0)=-4$, nie $4$.'},
  hint=['Monotoniczność: znak współczynnika przy $x$.', 'Punkt przecięcia z osią $Oy$: $(0,f(0))$.'],
  rozwiazanie='$a=3>0$ – funkcja rosnąca; $f(0)=-4$ – wykres przecina oś $Oy$ w $(0,-4)$.')

t('11', 'wybor', 1, 'I', 'V.2', 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=2x^2-kx+6$, gdzie $k$ jest pewną liczbą rzeczywistą. Liczba $2$ jest miejscem zerowym funkcji $f$.\n\nLiczba $k$ jest równa',
  opcje={'A': '$(-11)$', 'B': '$(-7)$', 'C': '$7$', 'D': '$11$'}, poprawna='C',
  bledy={'B': 'Błąd znaku: $8-2k+6=0\\Rightarrow k=7$.', 'D': 'Policz $2\\cdot2^2=8$, nie $16$.', 'A': 'Podstaw $x=2$ dokładnie: $8-2k+6=0$.'},
  hint=['Miejsce zerowe: $f(2)=0$.', '$2\\cdot4-2k+6=0$.'],
  rozwiazanie='$f(2)=8-2k+6=0\\Rightarrow k=7$.')

t('12', 'wybor', 1, 'I', 'VI.5', 'Ciąg arytmetyczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. W tym ciągu $a_1=2$ oraz $a_3-a_2=-6$.\n\nPiąty wyraz ciągu $(a_n)$ jest równy',
  opcje={'A': '$(-4)$', 'B': '$(-16)$', 'C': '$(-22)$', 'D': '$(-28)$'}, poprawna='C',
  bledy={'A': '$a_3-a_2=r=-6$; $a_5=a_1+4r$.', 'B': '$a_5=a_1+4r$, a nie $a_1+3r$.', 'D': '$a_5=a_1+4r$, a nie $a_1+5r$.'},
  hint=['Różnica kolejnych wyrazów to $r$: $r=-6$.', '$a_5=a_1+4r$.'],
  rozwiazanie='$r=-6$, $a_5=2+4\\cdot(-6)=-22$.')

t('13', 'wybor', 1, 'IV', 'VI.6', 'Pięciowyrazowy ciąg $(a_1,a_2,2,a_4,a_5)$ jest geometryczny.\n\nIloczyn $a_1\\cdot a_2\\cdot2\\cdot a_4\\cdot a_5$ jest równy',
  opcje={'A': '$2$', 'B': '$16$', 'C': '$32$', 'D': '$64$'}, poprawna='C',
  bledy={'B': '$a_1a_5=a_2a_4=a_3^2=4$, więc iloczyn to $4\\cdot4\\cdot2$.', 'A': 'Wyrazy symetryczne względem środka mają iloczyn $a_3^2=4$.', 'D': 'Środkowy wyraz występuje raz: $4\\cdot4\\cdot2=32$.'},
  hint=['Zapisz wyrazy przez $a_3=2$ i $q$: $\\tfrac{2}{q^2},\\tfrac2q,2,2q,2q^2$.', 'Iloraz $q$ się skraca.'],
  rozwiazanie='$\\tfrac{2}{q^2}\\cdot\\tfrac2q\\cdot2\\cdot2q\\cdot2q^2=2^5=32$.')

t('14', 'wybor', 1, 'I', 'VII.4', 'Dany jest trójkąt prostokątny o takim kącie $\\alpha$, że $\\sin\\alpha=\\frac14$. Przeciwprostokątna tego trójkąta ma długość $8$.\n\nKrótsza przyprostokątna tego trójkąta ma długość',
  opcje={'A': '$1$', 'B': '$2$', 'C': '$4$', 'D': '$2\\sqrt{15}$'}, poprawna='B',
  bledy={'D': 'To dłuższa przyprostokątna.', 'C': 'Przyprostokątna naprzeciw $\\alpha$: $8\\cdot\\tfrac14=2$.', 'A': '$8\\cdot\\tfrac14=2$.'},
  hint=['$\\sin\\alpha=\\tfrac{\\text{przyprostokątna naprzeciw}}{\\text{przeciwprostokątna}}$.', 'Druga przyprostokątna: $\\sqrt{64-4}=2\\sqrt{15}$ – porównaj.'],
  rozwiazanie='Przyprostokątna naprzeciw $\\alpha$: $8\\cdot\\tfrac14=2$, druga: $\\sqrt{64-4}=2\\sqrt{15}>2$. Krótsza ma długość $2$.')

t('15', 'wybor', 1, 'I', 'VII.2', 'Kąt $\\alpha$ jest ostry oraz $\\sin\\alpha=\\frac35$.\n\nTangens kąta $\\alpha$ jest równy',
  opcje={'A': '$\\tfrac34$', 'B': '$\\tfrac43$', 'C': '$\\tfrac45$', 'D': '$\\tfrac54$'}, poprawna='A',
  bledy={'B': 'To $\\operatorname{ctg}\\alpha$; $\\operatorname{tg}\\alpha=\\tfrac{\\sin\\alpha}{\\cos\\alpha}$.', 'C': 'To $\\cos\\alpha$.', 'D': 'To $\\tfrac{1}{\\cos\\alpha}$.'},
  hint=['$\\cos\\alpha=\\sqrt{1-\\sin^2\\alpha}$ (kąt ostry).', '$\\cos\\alpha=\\tfrac45$; $\\operatorname{tg}\\alpha=\\tfrac{\\sin\\alpha}{\\cos\\alpha}$.'],
  rozwiazanie='$\\cos\\alpha=\\tfrac45$, $\\operatorname{tg}\\alpha=\\tfrac{3/5}{4/5}=\\tfrac34$.')

t('16', 'wybor', 1, 'IV', 'VIII.5', 'Punkty $A$, $B$, $C$ oraz $D$ leżą na okręgu o środku w punkcie $S$. Odcinek $BD$ jest średnicą tego okręgu oraz $|\\sphericalangle ABD|=18^\\circ$. Punkt $D$ leży na krótszym łuku $CA$ (zobacz rysunek).\n\nMiara kąta ostrego $BCA$ jest równa', rysunek=fig16(),
  opcje={'A': '$36^\\circ$', 'B': '$60^\\circ$', 'C': '$72^\\circ$', 'D': '$81^\\circ$'}, poprawna='C',
  bledy={'A': 'To kąt środkowy $ASD$ ($2\\cdot18^\\circ$), a nie szukany.', 'D': 'Kąt $BAD$ jest prosty (oparty na średnicy): $|\\sphericalangle BDA|=90^\\circ-18^\\circ$.', 'B': 'Skorzystaj z trójkąta $ABD$: kąt przy $A$ jest prosty.'},
  hint=['Kąt wpisany oparty na średnicy jest prosty: $|\\sphericalangle BAD|=90^\\circ$.', 'Kąty $BCA$ i $BDA$ są wpisane i oparte na tym samym łuku $AB$.'],
  rozwiazanie='$|\\sphericalangle BAD|=90^\\circ$, więc $|\\sphericalangle BDA|=72^\\circ$. Kąt $BCA$ jest oparty na tym samym łuku, więc też ma $72^\\circ$.')

t('17', 'wybor', 1, 'III', 'VIII.10 VIII.6', 'Długość okręgu opisanego na trójkącie równobocznym jest równa $16$.\n\nWysokość tego trójkąta jest równa',
  opcje={'A': '$6$', 'B': '$\\dfrac{6}{\\sqrt\\pi}$', 'C': '$12$', 'D': '$\\dfrac{12}{\\pi}$'}, poprawna='D',
  bledy={'C': 'Pominięte $\\pi$: $R=\\tfrac{16}{2\\pi}=\\tfrac8\\pi$.', 'A': 'Długość okręgu to $2\\pi R$, a wysokość $h=\\tfrac32R$.', 'B': 'Długość okręgu to $2\\pi R$ (nie pole $\\pi R^2$).'},
  hint=['$2\\pi R=16\\Rightarrow R=\\tfrac8\\pi$.', 'W trójkącie równobocznym $R=\\tfrac23h$.'],
  rozwiazanie='$R=\\tfrac{8}{\\pi}$, $h=\\tfrac32R=\\tfrac{12}{\\pi}$.')

t('18', 'wybor', 1, 'IV', 'VIII.7', 'Ramiona kąta o wierzchołku w punkcie $A$ przecięto dwiema prostymi równoległymi $k$ oraz $l$. Prosta $k$ przecina ramiona tego kąta w punktach $B$ oraz $C$. Prosta $l$ przecina ramiona tego kąta w punktach $D$ oraz $E$. Punkty $B$ oraz $D$ leżą na jednym ramieniu tego kąta, a punkty $C$ oraz $E$ leżą na drugim ramieniu tego kąta. Ponadto $|AB|=6$, $|BC|=4$ oraz $|BD|=2$ (zobacz rysunek).\n\nOdcinek $DE$ ma długość', rysunek=fig18(),
  opcje={'A': '$\\tfrac83$', 'B': '$\\tfrac{16}{3}$', 'C': '$6$', 'D': '$8$'}, poprawna='B',
  bledy={'A': 'Proporcja z $|BD|$ zamiast $|AD|$: $\\tfrac{|DE|}{4}=\\tfrac{8}{6}$.', 'C': 'Odcinki na prostych równoległych nie rosną o stałą wartość – trzeba użyć proporcji.', 'D': 'Odwrócona proporcja nie daje $8$; poprawnie: $\\tfrac{|DE|}{|BC|}=\\tfrac{|AD|}{|AB|}$.'},
  hint=['Twierdzenie Talesa / podobieństwo trójkątów $ABC$ i $ADE$.', '$|AD|=6+2=8$; $\\tfrac{|DE|}{|BC|}=\\tfrac{|AD|}{|AB|}$.'],
  rozwiazanie='$\\triangle ABC\\sim\\triangle ADE$: $\\tfrac{|DE|}{4}=\\tfrac86$, więc $|DE|=\\tfrac{16}{3}$.')

t('19', 'wybor', 1, 'I', 'IX.3', 'W układzie współrzędnych $(x,y)$ punkty $A=(-3,1)$ oraz $B=(1,-3)$ są kolejnymi wierzchołkami kwadratu $ABCD$.\n\nObwód kwadratu $ABCD$ jest równy',
  opcje={'A': '$4\\sqrt2$', 'B': '$16\\sqrt2$', 'C': '$16$', 'D': '$32$'}, poprawna='B',
  bledy={'A': 'To długość boku, a nie obwód.', 'C': 'Bok to $\\sqrt{4^2+4^2}=4\\sqrt2$, a nie $4$.', 'D': 'To pole kwadratu, a nie obwód.'},
  hint=['$|AB|=\\sqrt{(x_B-x_A)^2+(y_B-y_A)^2}$.', 'Obwód $=4|AB|$.'],
  rozwiazanie='$|AB|=\\sqrt{16+16}=4\\sqrt2$, obwód $16\\sqrt2$.')

t('20', 'wybor', 1, 'II', 'IX.2', 'W układzie współrzędnych $(x,y)$ punkty $A=(-1,-4)$ oraz $B=(2,y_B)$ leżą na prostej $l$. Współczynnik kierunkowy prostej $l$ jest równy $3$.\n\nLiczba $y_B$ jest równa',
  opcje={'A': '$(-3)$', 'B': '$5$', 'C': '$7$', 'D': '$(-13)$'}, poprawna='B',
  bledy={'D': 'Błąd znaku: $y_B-(-4)=3\\cdot3$.', 'A': 'Przyrost $x$ to $3$, więc przyrost $y$ to $9$.', 'C': 'Przyrost $x$: $2-(-1)=3$, nie $1$.'},
  hint=['$a=\\dfrac{y_B-y_A}{x_B-x_A}$.', '$\\dfrac{y_B+4}{3}=3$.'],
  rozwiazanie='$\\dfrac{y_B+4}{2+1}=3\\Rightarrow y_B=5$.')

t('21', 'wybor', 1, 'III', 'X.3', 'Każda z krawędzi ostrosłupa prawidłowego czworokątnego ma długość $12$.\n\nWysokość tego ostrosłupa jest równa',
  opcje={'A': '$2\\sqrt3$', 'B': '$3\\sqrt2$', 'C': '$2\\sqrt6$', 'D': '$6\\sqrt2$'}, poprawna='D',
  bledy={'C': 'Połowa przekątnej podstawy to $6\\sqrt2$; $H^2=144-72$.', 'A': 'Połowa przekątnej podstawy to $6\\sqrt2$, nie $6$.', 'B': 'Sprawdź: $H^2=12^2-(6\\sqrt2)^2=72$.'},
  hint=['Trójkąt prostokątny: wysokość, krawędź boczna i połowa przekątnej podstawy.', 'Przekątna podstawy: $12\\sqrt2$.'],
  rozwiazanie='$H^2=12^2-(6\\sqrt2)^2=144-72=72$, $H=6\\sqrt2$.')

t('22', 'wybor', 1, 'III', 'X.4 VIII.6', 'Tworząca stożka o promieniu podstawy $1$ ma długość $3$.\n\nPowierzchnia boczna tego stożka po rozłożeniu na płaszczyznę jest wycinkiem koła o kącie środkowym o mierze',
  opcje={'A': '$60^\\circ$', 'B': '$90^\\circ$', 'C': '$120^\\circ$', 'D': '$150^\\circ$'}, poprawna='C',
  bledy={'A': 'Długość łuku wycinka równa się obwodowi podstawy: $\\tfrac{\\alpha}{360^\\circ}\\cdot2\\pi\\cdot3=2\\pi$.', 'B': 'Stosunek promienia do tworzącej to $\\tfrac13$ – kąt to $\\tfrac13\\cdot360^\\circ$.', 'D': 'Kąt to $360^\\circ\\cdot\\tfrac{r}{l}=120^\\circ$.'},
  hint=['Łuk wycinka (promień $3$) ma długość równą obwodowi podstawy ($2\\pi$).', '$\\tfrac{\\alpha}{360^\\circ}\\cdot2\\pi\\cdot3=2\\pi$.'],
  rozwiazanie='$\\tfrac{\\alpha}{360^\\circ}\\cdot6\\pi=2\\pi\\Rightarrow\\alpha=120^\\circ$.')

t('23', 'wybor', 1, 'III', 'XI.2', 'Wszystkich liczb naturalnych czterocyfrowych parzystych, w których zapisie dziesiętnym cyfry tysięcy i jedności są równe, jest',
  opcje={'A': '$400$', 'B': '$500$', 'C': '$900$', 'D': '$1600$'}, poprawna='A',
  bledy={'B': 'Cyfra tysięcy nie może być zerem – zostają $2,4,6,8$.', 'C': 'Liczba ma być parzysta – ostatnia (a więc i pierwsza) cyfra parzysta.', 'D': 'Ostatnia cyfra jest wyznaczona przez pierwszą – nie wybieramy jej osobno.'},
  hint=['Cyfra jedności jest parzysta, a cyfra tysięcy jest jej równa i różna od zera.', 'Cyfra tysięcy: $2,4,6,8$; środkowe dwie – dowolne.'],
  rozwiazanie='Cyfra tysięcy (= jedności): $4$ możliwości, setki i dziesiątki: po $10$. Razem $4\\cdot10\\cdot10=400$.')

t('24', 'wybor', 1, 'II', 'XII.2', 'W pewnej miejscowości zlokalizowane są dwie szkoły. W pierwszej z nich jest trzy razy więcej uczniów niż w drugiej. Średni wiek uczniów w pierwszej szkole to $9$ lat, a średni wiek uczniów w drugiej szkole to $13$ lat.\n\nŚredni wiek wszystkich uczniów obu szkół, wyrażony w latach, jest równy',
  opcje={'A': '$10$', 'B': '$10{,}5$', 'C': '$11$', 'D': '$11{,}5$'}, poprawna='A',
  bledy={'C': 'To zwykła średnia $9$ i $13$ – szkoły mają różną liczebność.', 'D': 'Wagi odwrócone: więcej uczniów jest w szkole ze średnią $9$.', 'B': 'Średnia ważona: $\\tfrac{3\\cdot9+1\\cdot13}{4}$.'},
  hint=['Średnia ważona liczebnościami: $3n$ uczniów i $n$ uczniów.', '$\\dfrac{3n\\cdot9+n\\cdot13}{4n}$.'],
  rozwiazanie='$\\dfrac{27n+13n}{4n}=10$.')

t('25', 'wybor', 1, 'III', 'XII.2', 'Na diagramie przedstawiono wyniki sprawdzianu z matematyki w pewnej klasie maturalnej. Na osi poziomej podano oceny, a na osi pionowej – liczbę uczniów, którzy otrzymali daną ocenę.\n\nMediana ocen uzyskanych z tego sprawdzianu przez uczniów tej klasy jest równa',
  rysunek=bar_chart([2, 1, 6, 5, 7, 5], ['1', '2', '3', '4', '5', '6'], 8, 'ocena', 'liczba|uczniów'),
  opcje={'A': '$3$', 'B': '$3{,}5$', 'C': '$4$', 'D': '$5$'}, poprawna='C',
  bledy={'D': 'To dominanta (najczęstsza ocena), a nie mediana.', 'B': 'To środek skali ocen $1$–$6$; mediana dotyczy uporządkowanych wyników uczniów.', 'A': 'Uczniów jest $26$; $13.$ i $14.$ wynik to $4$.'},
  hint=['Policz uczniów: $2+1+6+5+7+5=26$.', 'Mediana to średnia $13.$ i $14.$ wyniku po uporządkowaniu.'],
  rozwiazanie='Uczniów $26$. Narastająco: ocena $1$ – $2$, $2$ – $3$, $3$ – $9$, $4$ – $14$. Wyniki $13.$ i $14.$ to $4$, więc mediana $=4$.')

t('26', 'otwarte', 2, 'I', 'III.5 II.1', '**Rozwiąż równanie**\n$$(27x^3+1)(x^2-4)=0$$\n**w zbiorze liczb rzeczywistych.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawne rozwiązania: $x=-2$, $x=-\\tfrac13$, $x=2$.'},
           {'pkt': 1, 'kryterium': 'Zapis dwóch równań $27x^3+1=0$ oraz $x^2-4=0$ (lub rozkład na czynniki).'}],
  hint=['Iloczyn jest zerem, gdy któryś czynnik jest zerem.', '$27x^3=-1\\Rightarrow x^3=-\\tfrac1{27}$.'],
  rozwiazanie='$27x^3+1=0\\Rightarrow x=-\\tfrac13$; $x^2-4=0\\Rightarrow x=-2$ lub $x=2$. Rozwiązania: $-2$, $-\\tfrac13$, $2$.')

t('27', 'otwarte', 2, 'I', 'III.1 III.4', '**Rozwiąż równanie**\n$$\\frac{3x+4}{x-1}=\\frac{x+3}{3x},\\quad\\text{gdzie } x\\ne0 \\text{ i } x\\ne1.$$',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawne rozwiązania: $x=-\\tfrac34$ oraz $x=-\\tfrac12$.'},
           {'pkt': 1, 'kryterium': 'Przekształcenie do równania kwadratowego, np. $(3x+4)\\cdot3x=(x-1)(x+3)$.'}],
  hint=['Pomnóż na krzyż: $(3x+4)\\cdot3x=(x-1)(x+3)$.', 'Otrzymasz $8x^2+10x+3=0$.'],
  rozwiazanie='$9x^2+12x=x^2+2x-3\\Rightarrow8x^2+10x+3=0$, $\\Delta=4$, $x=\\tfrac{-10\\pm2}{16}$: $x=-\\tfrac34$ lub $x=-\\tfrac12$ (obie należą do dziedziny).')

t('28', 'otwarte', 2, 'IV', 'I.2 I.4', '**Wykaż, że dla każdej liczby całkowitej $n\\ge0$ liczba $7^n+7^{n+1}+7^{n+2}$ jest podzielna przez $19$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie: $7^n\\cdot57=19\\cdot3\\cdot7^n$.'},
           {'pkt': 1, 'kryterium': 'Zapis $7^n(1+7+7^2)$.'}],
  hint=['Wyłącz $7^n$ przed nawias.', '$1+7+49=57=3\\cdot19$.'],
  rozwiazanie='$7^n+7^{n+1}+7^{n+2}=7^n(1+7+49)=57\\cdot7^n=19\\cdot3\\cdot7^n$, a $3\\cdot7^n$ jest liczbą całkowitą.')

t('29', 'otwarte', 2, 'II', 'VI.5', 'Czterowyrazowy ciąg $(7,a_2,a_3,a_4)$ jest arytmetyczny. Suma wszystkich wyrazów tego ciągu jest równa $54$.\n\n**Oblicz drugi wyraz tego ciągu.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $a_2=\\tfrac{34}{3}$.'},
           {'pkt': 1, 'kryterium': 'Równanie z jedną niewiadomą, np. $7+(7+r)+(7+2r)+(7+3r)=54$.'}],
  hint=['Zapisz wyrazy przez $r$: $7$, $7+r$, $7+2r$, $7+3r$.', '$28+6r=54$.'],
  rozwiazanie='$28+6r=54\\Rightarrow r=\\tfrac{13}{3}$, $a_2=7+\\tfrac{13}{3}=\\tfrac{34}{3}$.')

t('30', 'otwarte', 2, 'IV', 'VIII.11', 'W trójkącie ostrokątnym $ABC$ punkt $D$ leży na boku $AB$ i odcinek $CD$ jest wysokością tego trójkąta. Punkt $E$ jest środkiem boku $AC$. Ponadto odcinki $DB$ oraz $DE$ mają równe długości (zobacz rysunek).\n\n**Wykaż, że $|\\sphericalangle CAB|=2\\cdot|\\sphericalangle ABE|$.**', rysunek=fig30(),
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 1, 'kryterium': 'Zapis $|AE|=|DE|$ (lub równości kątów w jednym z trójkątów równoramiennych $AED$, $EDB$) albo zależności $|\\sphericalangle ADE|=2|\\sphericalangle ABE|$.'}],
  hint=['Trójkąt $ADC$ jest prostokątny, a $E$ – środek przeciwprostokątnej: $|AE|=|DE|=|CE|$.', 'Kąt $ADE$ jest zewnętrzny dla trójkąta równoramiennego $EDB$.'],
  rozwiazanie='$E$ jest środkiem przeciwprostokątnej trójkąta $ADC$, więc $|DE|=|AE|$ i $|\\sphericalangle EDA|=|\\sphericalangle EAD|=\\alpha$. Trójkąt $EDB$ jest równoramienny ($|DE|=|DB|$): $|\\sphericalangle DEB|=|\\sphericalangle DBE|=\\beta$. Kąt $EDA$ jest zewnętrzny dla trójkąta $EDB$: $\\alpha=2\\beta$, czyli $|\\sphericalangle CAB|=2|\\sphericalangle ABE|$.')

t('31', 'otwarte', 2, 'II', 'XII.1 XI.2', 'Dany jest sześcioelementowy zbiór $K=\\{2,3,4,5,6,7\\}$. Ze zbioru $K$ losujemy bez zwracania kolejno dwa razy po jednej liczbie i zapisujemy je w kolejności losowania.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że liczba wylosowana za pierwszym razem będzie parzysta i jednocześnie iloczyn obu wylosowanych liczb będzie większy od $16$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $P(A)=\\tfrac{7}{30}$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $|\\Omega|=6\\cdot5=30$ albo wypisanie wszystkich $7$ zdarzeń sprzyjających.'}],
  hint=['Losowanie bez zwracania z kolejnością: $|\\Omega|=6\\cdot5$.', 'Pierwsza liczba $2$, $4$ albo $6$ – sprawdź każdą osobno.'],
  rozwiazanie='$|\\Omega|=30$. Pierwsza $2$: brak ($2\\cdot7=14$). Pierwsza $4$: $(4,5),(4,6),(4,7)$. Pierwsza $6$: $(6,3),(6,4),(6,5),(6,7)$. $|A|=7$, $P(A)=\\tfrac{7}{30}$.')

t('32', 'otwarte', 4, 'III', 'IX.1 IX.3 VIII.4', 'W układzie współrzędnych $(x,y)$ dany jest równoległobok $ABCD$, w którym $D=(6,19)$. Bok $AB$ tego równoległoboku zawiera się w prostej o równaniu $y=\\frac12x+9$, a bok $AD$ zawiera się w prostej o równaniu $y=4x-5$. Punkt $K=(10,14)$ jest środkiem odcinka $AB$. Przekątne równoległoboku $ABCD$ przecinają się w punkcie $S$.\n\n**Oblicz odległość punktu $S$ od początku układu współrzędnych.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $|OS|=\\sqrt{445}$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie współrzędnych $S=(11,18)$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie współrzędnych $B=(16,17)$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie współrzędnych $A=(4,11)$.'}],
  hint=['$A$ to punkt przecięcia prostych $AB$ i $AD$.', 'Z $K$ – środka $AB$ – wyznacz $B$; $S$ to środek przekątnej $BD$.'],
  rozwiazanie='$\\tfrac12x+9=4x-5\\Rightarrow A=(4,11)$. $K$ – środek $AB$: $B=(16,17)$. $S$ – środek $BD$: $S=(11,18)$. $|OS|=\\sqrt{121+324}=\\sqrt{445}$.')

t('33', 'otwarte', 4, 'III', 'X.4 X.5 VII.4', 'Odcinek $AD$ jest wysokością walca, a odcinek $AB$ jest średnicą podstawy walca. Odcinek $BD$ ma długość $4\\sqrt3$. Miara kąta $ABD$ jest równa $30^\\circ$ (zobacz rysunek).\n\n**Oblicz objętość i pole powierzchni całkowitej tego walca.**', rysunek=fig33(),
  schemat=[{'pkt': 4, 'kryterium': 'Poprawne wyniki: $V=18\\pi\\sqrt3$, $P_c=18\\pi+12\\pi\\sqrt3$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie objętości albo pola powierzchni całkowitej.'},
           {'pkt': 2, 'kryterium': 'Obliczenie $r=3$ oraz $H=2\\sqrt3$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $|AB|=6$ albo $H=2\\sqrt3$.'}],
  hint=['Trójkąt $ABD$ jest prostokątny (kąt prosty przy $A$).', '$|AB|=4\\sqrt3\\cos30^\\circ$, $|AD|=4\\sqrt3\\sin30^\\circ$.'],
  rozwiazanie='$|AB|=4\\sqrt3\\cdot\\tfrac{\\sqrt3}{2}=6$, $r=3$; $H=4\\sqrt3\\cdot\\tfrac12=2\\sqrt3$. $V=\\pi\\cdot9\\cdot2\\sqrt3=18\\pi\\sqrt3$, $P_c=2\\pi\\cdot9+2\\pi\\cdot3\\cdot2\\sqrt3=18\\pi+12\\pi\\sqrt3$.')

t('34', 'otwarte', 5, 'IV', 'V.8 V.9 III.4', 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=ax^2+bx+c$. Największa wartość funkcji $f$ jest równa $100$. Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości dodatnie, jest przedział $(-2,8)$.\n\n**Oblicz wartości współczynników $a$, $b$ oraz $c$.**',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $a=-4$, $b=24$, $c=64$.'},
           {'pkt': 4, 'kryterium': 'Kryterium za 3 pkt i obliczenie jednego ze współczynników.'},
           {'pkt': 3, 'kryterium': 'Zapis $f(x)=a(x+2)(x-8)$ i wierzchołek $W=(3,100)$.'},
           {'pkt': 2, 'kryterium': 'Zapis $f(x)=a(x+2)(x-8)$ albo wyznaczenie $p=3$ i $q=100$.'},
           {'pkt': 1, 'kryterium': 'Stwierdzenie, że $-2$ i $8$ są miejscami zerowymi (lub $p=3$).'}],
  hint=['Wartości dodatnie na $(-2,8)$: pierwiastki $-2$ i $8$, ramiona w dół.', 'Wierzchołek leży w połowie: $p=3$, $q=f(3)=100$.'],
  rozwiazanie='$f(x)=a(x+2)(x-8)$, $f(3)=a\\cdot5\\cdot(-5)=-25a=100\\Rightarrow a=-4$. $f(x)=-4(x^2-6x-16)=-4x^2+24x+64$: $a=-4$, $b=24$, $c=64$.')

A.zapisz()
