#!/usr/bin/env python3
"""Arkusz PP sierpień 2026 (termin poprawkowy), formuła 2015 → matura/data/arkusze/PP-2026-08S.json.
Treść i klucz: CKE. Wymagania przypisane do podstawy z 2023 r. (najbliższe odpowiedniki).
Diagnozy błędów, podpowiedzi i rozwiązania: Q Matura."""
import math
from wspolne import Arkusz
from rysunki import Svg, Graph

A = Arkusz('PP-2026-08S', 'Matura poprawkowa PP formuła 2015, sierpień 2026', 'CKE, egzamin maturalny z matematyki (formuła 2015), poziom podstawowy, sierpień 2026 (termin poprawkowy), zad. ', kolejnosc=2.7)
t = A.task


def fig7():
    g = Graph(-5, 5, -5, 5, u=22)
    g.seg((-5, 1), (-3, 1)); g.seg((-3, 1), (1, -3)); g.seg((1, -3), (5, 1))
    g.pt((-5, 1), True); g.pt((5, 1), True)
    g.text(g.P(2.6, 2.4), 'y = f(x)')
    return g.svg()


def fig16():
    s = Svg(290, 280); c, r = (145, 140), 112
    P = lambda deg: (c[0] + r * math.cos(math.radians(deg)), c[1] - r * math.sin(math.radians(deg)))
    A_, C, D, B = P(175), P(-5), P(82), P(266)
    s.circle(c, r); s.angle(C, A_, D, r=26, label='γ', lr=16); s.angle(B, D, C, r=28, label='β', lr=17)
    s.line(A_, C); s.line(B, D); s.line(A_, D); s.line(D, C); s.line(C, B); s.dot(c, r=2.4)
    s.text((A_[0] - 12, A_[1] + 5), 'A'); s.text((C[0] + 12, C[1] + 5), 'C'); s.text((D[0], D[1] - 8), 'D'); s.text((B[0], B[1] + 18), 'B'); s.text((c[0] - 4, c[1] - 9), 'S')
    return s.svg()


def fig33():
    s = Svg(320, 230); A_, B, C, D = (40, 205), (220, 205), (290, 152), (110, 152); S = (165, 28)
    for p, q in ((A_, B), (B, C), (A_, S), (B, S), (C, S)): s.line(p, q)
    for p, q in ((A_, D), (D, C), (D, S)): s.line(p, q, dash=True, w=1.1)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B, 'B', 6, 16), (C, 'C', 12, 4), (D, 'D', -12, -4), (S, 'S', 0, -8)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


t('1', 'wybor', 1, 'I', 'I.3', 'Liczba $\\sqrt[3]{-27}+\\sqrt[5]{-1}$ jest równa',
  opcje={'A': '$(-4)$', 'B': '$(-2)$', 'C': '$2$', 'D': '$4$'}, poprawna='A',
  bledy={'B': '$\\sqrt[5]{-1}=-1$, a nie $1$.', 'C': 'Pierwiastki nieparzystego stopnia z liczb ujemnych są ujemne.', 'D': 'Oba pierwiastki są ujemne: $-3$ i $-1$.'},
  hint=['Pierwiastek nieparzystego stopnia z liczby ujemnej jest ujemny.', '$\\sqrt[3]{-27}=-3$, $\\sqrt[5]{-1}=-1$.'],
  rozwiazanie='$-3+(-1)=-4$.')

t('2', 'wybor', 1, 'I', 'I.1 I.4', 'Liczba $\\dfrac{3^{-1}\\cdot4^{0{,}5}}{3^{-2}\\cdot2^{-1}}$ jest równa',
  opcje={'A': '$\\tfrac1{12}$', 'B': '$12$', 'C': '$\\tfrac1{18}$', 'D': '$18$'}, poprawna='B',
  bledy={'A': 'Odwrócony iloraz: $\\tfrac23:\\tfrac1{18}=12$.', 'C': 'To sam mianownik ($\\tfrac19\\cdot\\tfrac12$).', 'D': 'Pominięte $4^{0{,}5}=2$ albo $2^{-1}$.'},
  hint=['$4^{0{,}5}=\\sqrt4=2$, $a^{-n}=\\tfrac1{a^n}$.', 'Licznik $\\tfrac23$, mianownik $\\tfrac1{18}$.'],
  rozwiazanie='$\\dfrac{\\tfrac13\\cdot2}{\\tfrac19\\cdot\\tfrac12}=\\dfrac{2/3}{1/18}=12$.')

t('3', 'wybor', 1, 'I', 'I.9', 'Liczba $\\log_8 4+\\log_8 32-\\log_8 2$ jest równa',
  opcje={'A': '$\\log_8 34$', 'B': '$2$', 'C': '$3$', 'D': '$8$'}, poprawna='B',
  bledy={'A': 'Suma logarytmów to logarytm iloczynu, nie sumy: $\\log_8\\tfrac{4\\cdot32}{2}$.', 'C': '$\\tfrac{4\\cdot32}{2}=64=8^2$.', 'D': '$\\log_8 64=2$, bo $8^2=64$.'},
  hint=['$\\log_a x+\\log_a y-\\log_a z=\\log_a\\tfrac{xy}{z}$.', '$\\tfrac{4\\cdot32}{2}=64$.'],
  rozwiazanie='$\\log_8\\tfrac{4\\cdot32}{2}=\\log_8 64=2$.')

t('4', 'wybor', 1, 'I', 'II.1', 'Liczba $(\\pi+1)^2-(\\pi-1)^2$ jest równa',
  opcje={'A': '$0$', 'B': '$2$', 'C': '$4\\pi$', 'D': '$4\\pi+2$'}, poprawna='C',
  bledy={'A': '$(a+b)^2\\ne a^2+b^2$ – pamiętaj o wyrazie $2ab$.', 'B': 'Wyrazy $\\pi^2$ i $1$ się redukują, zostaje $2\\pi+2\\pi$.', 'D': 'Jedynki się redukują: $1-1=0$.'},
  hint=['Użyj wzoru $a^2-b^2=(a-b)(a+b)$.', '$a-b=2$, $a+b=2\\pi$.'],
  rozwiazanie='$(\\pi+1-\\pi+1)(\\pi+1+\\pi-1)=2\\cdot2\\pi=4\\pi$.')

t('5', 'wybor', 1, 'I', 'III.3', 'Dana jest nierówność\n$$\\frac{7+2x}{5}\\ge\\frac{4}{15}$$\nNajmniejszą liczbą całkowitą, która spełnia tę nierówność, jest',
  opcje={'A': '$(-4)$', 'B': '$(-3)$', 'C': '$(-2)$', 'D': '$(-1)$'}, poprawna='C',
  bledy={'B': '$x\\ge-\\tfrac{17}{6}\\approx-2{,}83$, więc $-3$ nie spełnia nierówności.', 'A': '$-4<-\\tfrac{17}{6}$ – nie spełnia nierówności.', 'D': '$-2$ też spełnia nierówność i jest mniejsza.'},
  hint=['Pomnóż obie strony przez $15$.', '$21+6x\\ge4$.'],
  rozwiazanie='$3(7+2x)\\ge4\\Rightarrow6x\\ge-17\\Rightarrow x\\ge-\\tfrac{17}{6}\\approx-2{,}83$. Najmniejsza liczba całkowita: $-2$.')

t('6', 'wybor', 1, 'I', 'III.5', 'Suma wszystkich rozwiązań równania $(x^2-4)(x^2-9)=0$ jest równa',
  opcje={'A': '$(-13)$', 'B': '$0$', 'C': '$5$', 'D': '$13$'}, poprawna='B',
  bledy={'C': 'Każde z równań $x^2=4$, $x^2=9$ ma dwa rozwiązania przeciwnych znaków.', 'D': 'To suma kwadratów rozwiązań ($4+9$); rozwiązania to $\\pm2$, $\\pm3$.', 'A': 'Rozwiązania to $\\pm2$ i $\\pm3$ – ich suma to $0$.'},
  hint=['$x^2=4$ ma dwa rozwiązania.', 'Rozwiązania: $-3,-2,2,3$.'],
  rozwiazanie='Rozwiązania: $\\pm2$, $\\pm3$; suma $0$.')

W7 = 'Na rysunku, w układzie współrzędnych $(x,y)$, przedstawiono wykres funkcji $f$.'
F7 = fig7()
t('7', 'wybor', 1, 'III', 'V.4 I.6', 'Zbiorem wartości funkcji $f$ jest przedział', wstep=W7, rysunek=F7,
  opcje={'A': '$\\langle-5,5\\rangle$', 'B': '$(-5,5)$', 'C': '$\\langle-3,1)$', 'D': '$\\langle-3,1\\rangle$'}, poprawna='D',
  bledy={'B': 'To dziedzina (odczyt z osi $Ox$).', 'A': 'Zbiór wartości odczytuje się z osi $Oy$.', 'C': 'Wartość $1$ jest osiągana na całym odcinku $(-5,-3\\rangle$ (np. $f(-3)=1$).'},
  hint=['Zbiór wartości – rzut wykresu na oś $Oy$.', 'Czy wartość $1$ jest osiągana w jakimś zamalowanym punkcie?'],
  rozwiazanie='Najmniejsza wartość $-3$ (dla $x=1$), największa $1$ – osiągana np. dla $x=-3$. Zbiór wartości: $\\langle-3,1\\rangle$.')

t('8', 'wybor', 1, 'III', 'V.4', 'Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje wartości ujemne, jest przedział', wstep=W7, rysunek=F7,
  opcje={'A': '$(-2,1)$', 'B': '$(-2,1\\rangle$', 'C': '$\\langle-2,4\\rangle$', 'D': '$(-2,4)$'}, poprawna='D',
  bledy={'C': 'W miejscach zerowych $f(x)=0$ – to nie są wartości ujemne.', 'A': 'Dla $x\\in\\langle1,4)$ wartości też są ujemne.', 'B': 'Wykres jest pod osią $Ox$ aż do $x=4$.'},
  hint=['Szukaj części wykresu pod osią $Ox$.', 'Miejsca zerowe to $-2$ i $4$.'],
  rozwiazanie='Wykres leży pod osią $Ox$ między miejscami zerowymi: $x\\in(-2,4)$.')

t('9', 'wybor', 1, 'III', 'V.4', 'Zbiorem wszystkich argumentów, dla których funkcja $f$ przyjmuje największą wartość, jest przedział', wstep=W7, rysunek=F7,
  opcje={'A': '$\\langle-5,-3\\rangle$', 'B': '$\\langle-5,-3)$', 'C': '$(-5,-3\\rangle$', 'D': '$(-5,-3)$'}, poprawna='C',
  bledy={'A': 'Punkt $(-5,1)$ jest niezamalowany – $-5$ nie należy do dziedziny.', 'B': 'Odwrócone końce: $-5$ wykluczone, $-3$ należy.', 'D': 'Dla $x=-3$ wartość też wynosi $1$.'},
  hint=['Największa wartość to $1$.', 'Gdzie wykres jest na wysokości $1$? Sprawdź kółka na końcach.'],
  rozwiazanie='$f(x)=1$ na odcinku od $-5$ (puste kółko) do $-3$ (włącznie): $(-5,-3\\rangle$.')

W10 = 'Funkcja kwadratowa $f$ jest określona wzorem $f(x)=2(x-2)^2+4$.'
t('10', 'wybor', 1, 'III', 'V.8', 'W układzie współrzędnych $(x,y)$ osią symetrii wykresu funkcji $f$ jest prosta o równaniu', wstep=W10,
  opcje={'A': '$x=-2$', 'B': '$x=2$', 'C': '$x=-4$', 'D': '$x=4$'}, poprawna='B',
  bledy={'A': 'W postaci $a(x-p)^2+q$ wierzchołek ma pierwszą współrzędną $p=2$ (znak przeciwny niż w nawiasie z plusem).', 'D': '$4$ to $q$ – druga współrzędna wierzchołka.', 'C': 'Oś symetrii to $x=p$, gdzie $p=2$.'},
  hint=['Postać kanoniczna $a(x-p)^2+q$: wierzchołek $(p,q)$.', 'Oś symetrii przechodzi przez wierzchołek: $x=p$.'],
  rozwiazanie='$W=(2,4)$, oś symetrii: $x=2$.')

t('11', 'wybor', 1, 'I', 'II.1 V.8', 'Wzorem funkcji $f$ zapisanym w postaci ogólnej jest', wstep=W10,
  opcje={'A': '$f(x)=2x^2-4$', 'B': '$f(x)=2x^2+12$', 'C': '$f(x)=2x^2-4x+12$', 'D': '$f(x)=2x^2-8x+12$'}, poprawna='D',
  bledy={'B': '$(x-2)^2=x^2-4x+4$, nie $x^2+4$.', 'C': 'Mnożymy cały nawias przez $2$: $2\\cdot(-4x)=-8x$.', 'A': '$(x-2)^2\\ne x^2-4$; brakuje wyrazu $-4x$.'},
  hint=['$(x-2)^2=x^2-4x+4$.', 'Pomnóż przez $2$ i dodaj $4$.'],
  rozwiazanie='$2(x^2-4x+4)+4=2x^2-8x+12$.')

W12 = 'Ciąg $(a_n)$ jest określony wzorem $a_n=32\\cdot\\left(\\frac12\\right)^{n-5}$ dla każdej liczby naturalnej $n\\ge1$.'
t('12', 'wybor', 1, 'I', 'VI.1', 'Trzeci wyraz ciągu $(a_n)$ jest równy', wstep=W12,
  opcje={'A': '$8$', 'B': '$64$', 'C': '$128$', 'D': '$256$'}, poprawna='C',
  bledy={'A': '$\\left(\\tfrac12\\right)^{-2}=4$, a nie $\\tfrac14$.', 'B': '$\\left(\\tfrac12\\right)^{-2}=4$, nie $2$.', 'D': 'Wykładnik to $3-5=-2$, a nie $-3$.'},
  hint=['Podstaw $n=3$: wykładnik $-2$.', '$\\left(\\tfrac12\\right)^{-2}=2^2=4$.'],
  rozwiazanie='$a_3=32\\cdot\\left(\\tfrac12\\right)^{-2}=32\\cdot4=128$.')

t('13', 'wybor', 1, 'III', 'VI.4', 'Ciąg $(a_n)$ jest', wstep=W12,
  opcje={'A': 'arytmetyczny i różnica tego ciągu jest równa $\\tfrac12$.', 'B': 'arytmetyczny i różnica tego ciągu jest równa $2$.', 'C': 'geometryczny i iloraz tego ciągu jest równy $\\tfrac12$.', 'D': 'geometryczny i iloraz tego ciągu jest równy $2$.'}, poprawna='C',
  bledy={'D': 'Każdy kolejny wyraz to poprzedni pomnożony przez $\\tfrac12$.', 'A': 'Iloraz kolejnych wyrazów jest stały – to ciąg geometryczny.', 'B': 'Iloraz kolejnych wyrazów jest stały – to ciąg geometryczny.'},
  hint=['Oblicz $\\tfrac{a_{n+1}}{a_n}$.', '$\\tfrac{a_{n+1}}{a_n}=\\left(\\tfrac12\\right)^{(n-4)-(n-5)}$.'],
  rozwiazanie='$\\dfrac{a_{n+1}}{a_n}=\\left(\\tfrac12\\right)^1=\\tfrac12$ – ciąg geometryczny o ilorazie $\\tfrac12$.')

t('14', 'wybor', 1, 'II', 'VI.7 VI.6', 'Trzywyrazowy ciąg $(x,\\ x+4,\\ 2x+8)$, o wszystkich wyrazach dodatnich, jest geometryczny.\n\nIloraz tego ciągu jest równy',
  opcje={'A': '$(-4)$', 'B': '$(-1)$', 'C': '$2$', 'D': '$4$'}, poprawna='C',
  bledy={'D': 'To wartość $x$, a nie iloraz.', 'A': 'Wyrazy są dodatnie, więc iloraz jest dodatni.', 'B': 'Wyrazy są dodatnie, więc iloraz jest dodatni.'},
  hint=['Zauważ: $2x+8=2(x+4)$.', 'Warunek: $(x+4)^2=x(2x+8)$.'],
  rozwiazanie='$(x+4)^2=2x(x+4)\\Rightarrow x+4=2x\\Rightarrow x=4$. Ciąg $(4,8,16)$, iloraz $2$.')

t('15', 'wybor', 1, 'I', 'VII.2', 'Kąt $\\alpha$ jest ostry i spełnia warunek $\\sin\\alpha+\\sin^2\\alpha=\\cos\\alpha-\\cos^2\\alpha+1$.\n\nTangens kąta $\\alpha$ jest równy',
  opcje={'A': '$\\tfrac12$', 'B': '$\\tfrac{\\sqrt2}{2}$', 'C': '$1$', 'D': '$2$'}, poprawna='C',
  bledy={'B': 'To $\\sin45^\\circ$, a nie $\\operatorname{tg}45^\\circ$.', 'A': 'Z $1-\\cos^2\\alpha=\\sin^2\\alpha$ wynika $\\sin\\alpha=\\cos\\alpha$.', 'D': 'Z równania wynika $\\sin\\alpha=\\cos\\alpha$.'},
  hint=['Użyj jedynki trygonometrycznej: $1-\\cos^2\\alpha=\\sin^2\\alpha$.', 'Po redukcji: $\\sin\\alpha=\\cos\\alpha$.'],
  rozwiazanie='Prawa strona to $\\cos\\alpha+\\sin^2\\alpha$, więc $\\sin\\alpha=\\cos\\alpha$ i $\\operatorname{tg}\\alpha=1$.')

t('16', 'wybor', 1, 'IV', 'VIII.5', 'Cztery różne punkty: $A$, $B$, $C$ oraz $D$, leżą na okręgu o środku w punkcie $S$. Odcinek $AC$ jest średnicą tego okręgu. Cięciwa $BD$ przecina tę średnicę. Oznaczmy przez $\\beta$ miarę kąta wpisanego $DBC$, natomiast przez $\\gamma$ – miarę kąta wpisanego $ACD$ (zobacz rysunek).\n\nSuma $\\beta+\\gamma$ jest równa', rysunek=fig16(),
  opcje={'A': '$60^\\circ$', 'B': '$90^\\circ$', 'C': '$120^\\circ$', 'D': '$135^\\circ$'}, poprawna='B',
  bledy={'C': 'Kąty $DBC$ i $DAC$ są równe (ten sam łuk), a w trójkącie $ADC$ kąt przy $D$ jest prosty.', 'D': 'Kąt $ADC$ jest prosty (oparty na średnicy): $\\beta+\\gamma=180^\\circ-90^\\circ$.', 'A': 'Kąt $ADC$ jest prosty, więc pozostałe kąty trójkąta $ADC$ dają $90^\\circ$.'},
  hint=['Kąt $DBC$ jest oparty na tym samym łuku co kąt $DAC$.', 'Kąt $ADC$ jest oparty na średnicy.'],
  rozwiazanie='$|\\sphericalangle DAC|=\\beta$ (ten sam łuk $DC$), $|\\sphericalangle ADC|=90^\\circ$. W trójkącie $ADC$: $\\beta+\\gamma=90^\\circ$.')

t('17', 'wybor', 1, 'I', 'VIII.1 VII.4', 'W prostokątnym trójkącie równoramiennym przeciwprostokątna ma długość $8$.\n\nObwód tego trójkąta jest równy',
  opcje={'A': '$4(\\sqrt2+2)$', 'B': '$4(\\sqrt2+4)$', 'C': '$8(\\sqrt2+1)$', 'D': '$8(\\sqrt2+2)$'}, poprawna='C',
  bledy={'D': 'Przyprostokątna to $\\tfrac{8}{\\sqrt2}=4\\sqrt2$, nie $8$.', 'A': 'Dwie przyprostokątne $4\\sqrt2$ i przeciwprostokątna $8$: $8\\sqrt2+8$.', 'B': 'Przyprostokątna to $4\\sqrt2$; obwód $2\\cdot4\\sqrt2+8$.'},
  hint=['Przeciwprostokątna $=a\\sqrt2$.', '$a=4\\sqrt2$; obwód $=2a+8$.'],
  rozwiazanie='$a\\sqrt2=8\\Rightarrow a=4\\sqrt2$. Obwód $8\\sqrt2+8=8(\\sqrt2+1)$.')

t('18', 'wybor', 1, 'II', 'VIII.8', 'Trójkąt $ABC$ o bokach długości $|AB|=6$, $|AC|=9$ i $|BC|=12$ jest podobny do trójkąta $KLM$ o obwodzie $36$.\n\nNajkrótszy bok trójkąta $KLM$ ma długość',
  opcje={'A': '$4$', 'B': '$4{,}5$', 'C': '$8$', 'D': '$8{,}5$'}, poprawna='C',
  bledy={'A': 'Skala $\\tfrac{36}{27}=\\tfrac43>1$ – trójkąt $KLM$ jest większy.', 'B': 'Skala to $\\tfrac43$, a nie $\\tfrac34$.', 'D': 'Najkrótszy bok: $6\\cdot\\tfrac43=8$.'},
  hint=['Obwód $ABC$ to $27$; skala podobieństwa $k=\\tfrac{36}{27}$.', 'Najkrótszy bok: $6\\cdot k$.'],
  rozwiazanie='$k=\\tfrac{36}{27}=\\tfrac43$, najkrótszy bok $6\\cdot\\tfrac43=8$.')

t('19', 'wybor', 1, 'I', 'IX.3 IX.4', 'W układzie współrzędnych $(x,y)$ dany jest okrąg $\\mathcal O$ o środku w punkcie $S=(-8,-6)$. Odcinek $AB$, gdzie $A=(4,-15)$ i $B=(-20,y_B)$, jest średnicą okręgu $\\mathcal O$.\n\nWspółrzędna $y_B$ punktu $B$ jest równa',
  opcje={'A': '$3$', 'B': '$8$', 'C': '$\\left(-\\tfrac12\\right)$', 'D': '$\\left(-\\tfrac92\\right)$'}, poprawna='A',
  bledy={'D': 'Środek średnicy to $S$: $\\tfrac{-15+y_B}{2}=-6$.', 'B': 'Błąd znaku: $y_B=-12+15$.', 'C': 'Środek okręgu jest środkiem odcinka $AB$: $\\tfrac{-15+y_B}{2}=-6$.'},
  hint=['Środek okręgu jest środkiem średnicy.', '$\\tfrac{-15+y_B}{2}=-6$.'],
  rozwiazanie='$\\tfrac{-15+y_B}{2}=-6\\Rightarrow y_B=3$.')

W20 = 'W układzie współrzędnych $(x,y)$ punkty $A=(0,-6)$, $B=(4,2)$ oraz $C=(0,4)$ są wierzchołkami trójkąta prostokątnego.'
t('20', 'wybor', 1, 'II', 'IX.2', 'Bok $AB$ tego trójkąta zawiera się w prostej o równaniu', wstep=W20,
  opcje={'A': '$y=-x+6$', 'B': '$y=-x-6$', 'C': '$y=2x+6$', 'D': '$y=2x-6$'}, poprawna='D',
  bledy={'C': 'Prosta przechodzi przez $A=(0,-6)$, więc $b=-6$.', 'B': 'Współczynnik kierunkowy: $\\tfrac{2-(-6)}{4-0}=2$.', 'A': 'Współczynnik kierunkowy to $2$, a $b=-6$.'},
  hint=['$a=\\dfrac{y_B-y_A}{x_B-x_A}$.', '$A$ leży na osi $Oy$, więc $b=-6$.'],
  rozwiazanie='$a=\\tfrac{8}{4}=2$, $b=-6$: $y=2x-6$.')

t('21', 'wybor', 1, 'IV', 'VII.1 IX.3', 'Tangens kąta ostrego $CAB$ jest równy', wstep=W20,
  opcje={'A': '$\\tfrac12$', 'B': '$2$', 'C': '$\\tfrac{\\sqrt5}{5}$', 'D': '$\\tfrac{2\\sqrt5}{5}$'}, poprawna='A',
  bledy={'B': 'Odwrócony iloraz – to tangens kąta $ACB$.', 'C': 'To $\\sin\\sphericalangle CAB$.', 'D': 'To $\\cos\\sphericalangle CAB$.'},
  hint=['Sprawdź, przy którym wierzchołku jest kąt prosty: $\\overrightarrow{BA}\\cdot\\overrightarrow{BC}$.', 'Kąt prosty przy $B$: $\\operatorname{tg}\\sphericalangle CAB=\\tfrac{|BC|}{|AB|}$.'],
  rozwiazanie='$|AB|=\\sqrt{80}=4\\sqrt5$, $|BC|=\\sqrt{20}=2\\sqrt5$, $|AC|=10$; $20+80=100$, więc kąt prosty jest przy $B$. $\\operatorname{tg}\\sphericalangle CAB=\\tfrac{2\\sqrt5}{4\\sqrt5}=\\tfrac12$.')

t('22', 'wybor', 1, 'II', 'IX.1 IX.2', 'W układzie współrzędnych $(x,y)$ proste $k$ oraz $l$ są określone równaniami\n$$k:\\ y=(m-3)x+(m+4)\\qquad l:\\ y=-5x+1$$\nProste $k$ oraz $l$ są równoległe, gdy liczba $m$ jest równa',
  opcje={'A': '$(-5)$', 'B': '$(-3)$', 'C': '$(-2)$', 'D': '$1$'}, poprawna='C',
  bledy={'A': 'Porównuje się cały współczynnik $m-3$ z $-5$.', 'B': 'Z $m-3=-5$ wynika $m=-2$.', 'D': 'Porównano wyrazy wolne zamiast współczynników kierunkowych.'},
  hint=['Proste równoległe mają równe współczynniki kierunkowe.', '$m-3=-5$.'],
  rozwiazanie='$m-3=-5\\Rightarrow m=-2$ (wyrazy wolne $2$ i $1$ są różne, więc proste się nie pokrywają).')

t('23', 'wybor', 1, 'I', 'X.5 VIII.3', 'Każda z krawędzi graniastosłupa prawidłowego sześciokątnego ma długość $3$.\n\nObjętość tego graniastosłupa jest równa',
  opcje={'A': '$27$', 'B': '$81$', 'C': '$\\tfrac{27\\sqrt3}{4}$', 'D': '$\\tfrac{81\\sqrt3}{2}$'}, poprawna='D',
  bledy={'C': 'Sześciokąt foremny to sześć trójkątów równobocznych; trzeba też pomnożyć przez wysokość.', 'A': 'Podstawa to sześciokąt, nie kwadrat.', 'B': 'Pole sześciokąta foremnego: $6\\cdot\\tfrac{a^2\\sqrt3}{4}$.'},
  hint=['Pole podstawy: $6\\cdot\\tfrac{a^2\\sqrt3}{4}$.', 'Objętość: pole podstawy razy wysokość $3$.'],
  rozwiazanie='$P=6\\cdot\\tfrac{9\\sqrt3}{4}=\\tfrac{27\\sqrt3}{2}$, $V=3P=\\tfrac{81\\sqrt3}{2}$.')

t('24', 'wybor', 1, 'I', 'X.4 VII.4', 'Tworząca stożka ma długość $12$ i jest nachylona do płaszczyzny podstawy pod kątem $60^\\circ$.\n\nWysokość tego stożka jest równa',
  opcje={'A': '$6$', 'B': '$3\\sqrt6$', 'C': '$6\\sqrt2$', 'D': '$6\\sqrt3$'}, poprawna='D',
  bledy={'A': 'To promień podstawy ($12\\cos60^\\circ$).', 'C': 'Kąt to $60^\\circ$, nie $45^\\circ$.', 'B': '$H=12\\sin60^\\circ=6\\sqrt3$.'},
  hint=['Wysokość leży naprzeciw kąta $60^\\circ$.', '$H=12\\sin60^\\circ$.'],
  rozwiazanie='$H=12\\cdot\\tfrac{\\sqrt3}{2}=6\\sqrt3$.')

t('25', 'wybor', 1, 'IV', 'X.3', 'W pewnym ostrosłupie prawidłowym liczba wszystkich krawędzi jest o $9$ większa od liczby wszystkich wierzchołków.\n\nPodstawą tego ostrosłupa jest',
  opcje={'A': 'sześciokąt foremny.', 'B': 'ośmiokąt foremny.', 'C': 'dziewięciokąt foremny.', 'D': 'dziesięciokąt foremny.'}, poprawna='D',
  bledy={'C': 'Ostrosłup o $n$-kątnej podstawie ma $n+1$ wierzchołków – pamiętaj o wierzchołku $S$.', 'A': 'Ostrosłup ma $2n$ krawędzi i $n+1$ wierzchołków.', 'B': 'Ostrosłup ma $2n$ krawędzi i $n+1$ wierzchołków.'},
  hint=['Ostrosłup o podstawie $n$-kąta: krawędzie $2n$, wierzchołki $n+1$.', '$2n-(n+1)=9$.'],
  rozwiazanie='$2n-(n+1)=9\\Rightarrow n=10$ – dziesięciokąt foremny.')

t('26', 'otwarte', 2, 'I', 'III.4', '**Rozwiąż nierówność**\n$$x(3x-2)<1$$',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $x\\in\\left(-\\tfrac13,1\\right)$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie pierwiastków trójmianu $3x^2-2x-1$: $-\\tfrac13$ i $1$.'}],
  hint=['Nie rozwiązuj „czynnikami” – po prawej jest $1$. Przenieś: $3x^2-2x-1<0$.', '$\\Delta=16$.'],
  rozwiazanie='$3x^2-2x-1<0$, $\\Delta=16$, $x_1=-\\tfrac13$, $x_2=1$. Ramiona w górę: $x\\in\\left(-\\tfrac13,1\\right)$.')

t('27', 'otwarte', 2, 'IV', 'II.1 II.2', '**Wykaż, że dla każdej liczby rzeczywistej $x\\ne1$ i dla każdej liczby rzeczywistej $y$ prawdziwa jest nierówność**\n$$x^2+(y-1)(y+1)>2(x-1)$$',
  schemat=[{'pkt': 2, 'kryterium': 'Przekształcenie do $(x-1)^2+y^2>0$ i uzasadnienie z założeniem $x\\ne1$.'},
           {'pkt': 1, 'kryterium': 'Przekształcenie do postaci $(x-1)^2+y^2>0$ (bez pełnego uzasadnienia).'}],
  hint=['Wymnóż i przenieś wszystko na lewą stronę: $x^2-2x+1+y^2>0$.', 'Rozpoznaj $(x-1)^2$ i wykorzystaj założenie $x\\ne1$.'],
  rozwiazanie='$x^2+y^2-1>2x-2\\Leftrightarrow(x-1)^2+y^2>0$. Dla $x\\ne1$ mamy $(x-1)^2>0$, a $y^2\\ge0$, więc suma jest dodatnia.')

t('28', 'otwarte', 2, 'II', 'IV.2', 'W pewnym sklepie czekolada $\\mathcal C$ kosztuje $x$ złotych, a baton $\\mathcal B$ kosztuje $y$ złotych. Piotr kupił w tym sklepie $8$ czekolad $\\mathcal C$ oraz $4$ batony $\\mathcal B$ i zapłacił za te zakupy $82$ złote. Natalia kupiła w tym sklepie $3$ czekolady $\\mathcal C$ oraz $9$ batonów $\\mathcal B$ i zapłaciła za te zakupy $60$ złotych.\n\n**Oblicz cenę $x$ czekolady $\\mathcal C$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $8{,}30$ zł.'},
           {'pkt': 1, 'kryterium': 'Układ równań $8x+4y=82$, $3x+9y=60$ albo równanie z jedną niewiadomą.'}],
  hint=['Ułóż układ: $8x+4y=82$, $3x+9y=60$.', 'Z pierwszego: $y=20{,}5-2x$.'],
  rozwiazanie='$y=20{,}5-2x$; $3x+9(20{,}5-2x)=60\\Rightarrow-15x=-124{,}5\\Rightarrow x=8{,}3$. Czekolada kosztuje $8{,}30$ zł.')

t('29', 'otwarte', 2, 'III', 'V.5 II.1', 'Funkcja liniowa $f$ jest określona wzorem $f(x)=5x+m^2+6m$, gdzie $m$ jest pewną liczbą rzeczywistą. W układzie współrzędnych $(x,y)$ wykres funkcji $f$ przecina oś $Oy$ w punkcie o współrzędnych $(0,-9)$.\n\n**Oblicz $m$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $m=-3$ (z uzasadnieniem, że to jedyne rozwiązanie).'},
           {'pkt': 1, 'kryterium': 'Zapis równania $m^2+6m=-9$.'}],
  hint=['Punkt przecięcia z osią $Oy$: $f(0)=m^2+6m$.', '$m^2+6m+9=0$ – kwadrat sumy.'],
  rozwiazanie='$f(0)=m^2+6m=-9\\Rightarrow(m+3)^2=0\\Rightarrow m=-3$.')

t('30', 'otwarte', 2, 'II', 'XII.2', 'Wśród $100$ osób przeprowadzono ankietę z pytaniem: *Ile godzin snu potrzebujesz, aby być wypoczętym?* Każdy z ankietowanych zaznaczył dokładnie jedną odpowiedź. Wyniki:\n\n| Deklarowana liczba godzin snu | $5$ | $6$ | $7$ | $8$ | $9$ |\n|---|---|---|---|---|---|\n| Liczba osób | $4$ | $14$ | $32$ | $38$ | $12$ |\n\n**Oblicz średnią arytmetyczną oraz medianę deklarowanej liczby godzin snu przez ankietowanych.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawne wyniki: średnia $7{,}4$, mediana $7{,}5$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie średniej $7{,}4$ albo mediany $7{,}5$.'}],
  hint=['Średnia: $\\dfrac{\\sum(\\text{godziny}\\cdot\\text{liczba osób})}{100}$.', 'Mediana przy $100$ odpowiedziach: średnia $50.$ i $51.$ wyniku.'],
  rozwiazanie='Średnia: $\\tfrac{20+84+224+304+108}{100}=7{,}4$. Narastająco: $4,18,50,88$ – $50.$ wynik to $7$, $51.$ to $8$, mediana $7{,}5$.')

t('31', 'otwarte', 2, 'II', 'XII.1', 'Doświadczenie losowe polega na dwukrotnym rzucie symetryczną sześcienną kostką do gry. Zdarzenie $A$ polega na tym, że suma liczb wyrzuconych oczek będzie liczbą parzystą większą od $7$.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$.**',
  schemat=[{'pkt': 2, 'kryterium': 'Poprawny wynik: $P(A)=\\tfrac{9}{36}=\\tfrac14$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie $|\\Omega|=36$ albo wypisanie wszystkich $9$ zdarzeń sprzyjających.'}],
  hint=['$|\\Omega|=6\\cdot6=36$.', 'Sumy $8$, $10$ i $12$ – policz pary dla każdej.'],
  rozwiazanie='Suma $8$: $5$ par, $10$: $3$ pary, $12$: $1$ para. $|A|=9$, $P(A)=\\tfrac{9}{36}=\\tfrac14$.')

t('32', 'otwarte', 4, 'IV', 'VIII.12 VII.4', 'W trapezie równoramiennym $ABCD$ przekątna $BD$ ma długość $39$ i tworzy z dłuższą podstawą $AB$ taki kąt ostry $\\alpha$, że $\\cos\\alpha=\\frac{12}{13}$. Różnica długości podstaw $AB$ i $CD$ tego trapezu jest równa $40$.\n\n**Oblicz długość ramienia $AD$ tego trapezu.**',
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $|AD|=25$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie wysokości $h=15$ oraz $|AE|=20$ ($E$ – spodek wysokości z $D$).'},
           {'pkt': 2, 'kryterium': 'Obliczenie wysokości $h=15$ albo $|BE|=36$.'},
           {'pkt': 1, 'kryterium': 'Zapis $\\sin\\alpha=\\tfrac{5}{13}$ albo $|AE|=20$.'}],
  hint=['Poprowadź wysokość $DE$: trójkąt $BED$ jest prostokątny.', 'W trapezie równoramiennym $|AE|=\\tfrac{|AB|-|CD|}{2}=20$.'],
  rozwiazanie='$\\sin\\alpha=\\tfrac{5}{13}$, $h=39\\cdot\\tfrac5{13}=15$. $|AE|=\\tfrac{40}{2}=20$, więc $|AD|=\\sqrt{20^2+15^2}=25$.')

t('33', 'otwarte', 4, 'III', 'X.5 X.3', 'Dany jest ostrosłup prawidłowy czworokątny $ABCDS$ (zobacz rysunek). Pole powierzchni całkowitej tego ostrosłupa jest równe $80$ i jest $5$ razy większe od pola jego podstawy.\n\n**Oblicz wysokość tego ostrosłupa.**', rysunek=fig33(),
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $H=2\\sqrt{15}$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie wysokości ściany bocznej $h=8$.'},
           {'pkt': 2, 'kryterium': 'Obliczenie krawędzi podstawy $a=4$.'},
           {'pkt': 1, 'kryterium': 'Obliczenie pola podstawy $16$ albo pola powierzchni bocznej $64$.'}],
  hint=['Pole podstawy $\\tfrac{80}{5}=16$, więc $a=4$; pole boczne $64$.', 'Jedna ściana ma pole $16=\\tfrac12\\cdot4\\cdot h$; potem Pitagoras z połową krawędzi.'],
  rozwiazanie='$P_p=16$, $a=4$, $P_b=64$, ściana: $\\tfrac12\\cdot4\\cdot h=16\\Rightarrow h=8$. $H=\\sqrt{8^2-2^2}=\\sqrt{60}=2\\sqrt{15}$.')

t('34', 'otwarte', 5, 'III', 'VI.5 IV.1', 'Ciąg arytmetyczny $(a_n)$ jest określony dla każdej liczby naturalnej $n\\ge1$. Suma $S_{10}$ dziesięciu początkowych kolejnych wyrazów tego ciągu jest równa $90$. Średnia arytmetyczna pierwszego, siódmego i ósmego wyrazu tego ciągu jest równa $10$.\n\n**a) Oblicz pierwszy wyraz i różnicę ciągu $(a_n)$.**\n\n**b) Oblicz liczbę $k$, dla której $a_k=-1500$.**',
  schemat=[{'pkt': 5, 'kryterium': 'Poprawne wyniki: $a_1=36$, $r=-6$, $k=257$.'},
           {'pkt': 4, 'kryterium': 'Obliczenie $a_1=36$, $r=-6$ i zapis równania $36+(k-1)(-6)=-1500$.'},
           {'pkt': 3, 'kryterium': 'Obliczenie $a_1=36$ i $r=-6$.'},
           {'pkt': 2, 'kryterium': 'Układ równań $2a_1+9r=18$, $3a_1+13r=30$.'},
           {'pkt': 1, 'kryterium': 'Jedno z równań układu.'}],
  hint=['$S_{10}=\\tfrac{2a_1+9r}{2}\\cdot10=90$ oraz $a_1+a_7+a_8=30$.', 'Układ: $2a_1+9r=18$, $3a_1+13r=30$.'],
  rozwiazanie='$2a_1+9r=18$, $3a_1+13r=30\\Rightarrow r=-6$, $a_1=36$. $36-6(k-1)=-1500\\Rightarrow k-1=256\\Rightarrow k=257$.')

A.zapisz()
