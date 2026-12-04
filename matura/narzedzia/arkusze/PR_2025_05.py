#!/usr/bin/env python3
"""Arkusz PR maj 2025 (termin główny, formuła 2023) → matura/data/arkusze/PR-2025-05.json.
Treść i zasady oceniania: CKE (MMAP-R0-100-2505). Łatwości: sprawozdanie CKE 2025 (z indeksu bazy).
Podpowiedzi, rozwiązania skrócone i rysunki: Q Matura."""
import math
from wspolne import Arkusz
from rysunki import Svg

A = Arkusz('PR-2025-05', 'Matura PR, maj 2025', 'CKE, egzamin maturalny z matematyki, poziom rozszerzony, maj 2025 (termin główny), zad. ', poziom='PR', kolejnosc=7)
t = A.task
Z = 'Zapisz obliczenia.'


def fig3():
    s = Svg(260, 230); A_, B, C = (30, 205), (230, 205), (130, 32)
    D = (B[0] + (C[0] - B[0]) * (math.sqrt(3) - 1) / (math.sqrt(3) + 1), B[1] + (C[1] - B[1]) * (math.sqrt(3) - 1) / (math.sqrt(3) + 1))
    s.poly([A_, B, C]); s.line(A_, D)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B, 'B', 10, 14), (C, 'C', 0, -8), (D, 'D', 12, 0)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


def fig7():
    s = Svg(300, 200); A_, B, C, D = (20, 175), (280, 175), (170, 30), (118, 30)
    E, F = ((A_[0] + D[0]) / 2, (A_[1] + D[1]) / 2), ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    s.poly([A_, B, C, D]); s.line(E, F, dash=True)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B, 'B', 10, 14), (C, 'C', 8, -6), (D, 'D', -8, -6), (E, 'E', -12, 0), (F, 'F', 12, 0)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


def fig10():
    s = Svg(300, 260); A_, B, C, D, S = (60, 210), (200, 225), (260, 175), (120, 160), (60, 30)
    s.poly([A_, B, C], close=False); s.line(A_, D, dash=True); s.line(D, C, dash=True)
    for p in (A_, B, C): s.line(p, S)
    s.line(D, S, dash=True)
    for p, n_, dx, dy in ((A_, 'A', -12, 10), (B, 'B', 4, 16), (C, 'C', 12, 4), (D, 'D', -6, -8), (S, 'S', 0, -8)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


t('1', 'otwarte', 2, 'II', 'V.14',
  'W warunkach laboratoryjnych obserwowano wzrost liczebności populacji pewnego gatunku bakterii. Liczebność $N$ populacji zmienia się w czasie zgodnie z zależnością wykładniczą\n$$N(t)=N_0\\cdot k^t\\quad\\text{dla } t\\ge0,$$\ngdzie $N_0$ – liczebność w chwili $t=0$ rozpoczęcia obserwacji, $k$ – stała dodatnia, $t$ – czas w godzinach od rozpoczęcia obserwacji. Na początku obserwacji liczebność populacji była równa $10\\,000$, a po dwóch godzinach – $15\\,625$.\n\n**Oblicz, o ile procent wzrastała liczebność populacji tej bakterii w ciągu każdej godziny.** ' + Z,
  schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik: $25\\%$.'},
           {'pkt': 1, 'kryterium': 'Równanie z jedną niewiadomą $k$, np. $15\\,625=10\\,000\\cdot k^2$.'}],
  uwagi=['Odgadnięty wynik $25\\%$ ze sprawdzeniem i uzasadnieniem jedyności (funkcja wykładnicza jest rosnąca): 2 pkt; bez uzasadnienia jedyności: 1 pkt.'],
  odpowiedz='o $25\\%$', hint=['$N(0)=N_0=10\\,000$, a $N(2)=10\\,000\\cdot k^2$.', 'Iloraz $\\frac{N(t+1)}{N(t)}=k$ mówi, ile razy rośnie populacja w ciągu godziny.'],
  rozwiazanie='$k^2=\\frac{15\\,625}{10\\,000}=1{,}5625$, $k=1{,}25$. Co godzinę liczebność mnoży się przez $1{,}25$, czyli rośnie o $25\\%$.')

t('2', 'otwarte', 3, 'IV', 'II.R5',
  '**Wykaż, że** dla każdej dodatniej liczby rzeczywistej $a$ i dla każdej dodatniej liczby rzeczywistej $b$ takich, że $b\\ne\\frac12a$, prawdziwa jest nierówność\n$$(a+2b)^3\\gt 8a^2b+16ab^2 .$$',
  schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie: postać $(a-2b)^2(a+2b)\\gt0$ oraz uzasadnienie, że $a+2b\\gt0$ i $(a-2b)^2\\gt0$ dla $b\\ne\\frac12a$.'},
           {'pkt': 2, 'kryterium': 'Postać $(a-2b)^2(a+2b)\\gt0$ albo $(a-2b)^2\\gt0$.'},
           {'pkt': 1, 'kryterium': 'Wzór na sześcian sumy i postać $a^2(a-2b)-4b^2(a-2b)\\gt0$ albo $(a+2b)^2\\gt8ab$.'}],
  uwagi=['Sprawdzenie nierówności tylko dla wybranych $a$ i $b$: 0 pkt.'],
  odpowiedz='dowód', hint=['Rozpisz $(a+2b)^3$ i przenieś wszystko na lewą stronę: $a^3-2a^2b-4ab^2+8b^3\\gt0$.', 'Grupuj: $a^2(a-2b)-4b^2(a-2b)=(a-2b)(a-2b)(a+2b)$.'],
  rozwiazanie='$a^3-2a^2b-4ab^2+8b^3=(a-2b)(a^2-4b^2)=(a-2b)^2(a+2b)$. Dla $a,b\\gt0$ mamy $a+2b\\gt0$, a z $b\\ne\\frac12a$ wynika $(a-2b)^2\\gt0$, więc iloczyn jest dodatni.')

t('3', 'otwarte', 3, 'III', 'VII.R8',
  'W trójkącie równobocznym $ABC$ punkt $D$ leży na boku $BC$. Stosunek pola trójkąta $ABD$ do pola trójkąta $ADC$ jest równy $\\dfrac{\\sqrt3-1}{2}$.\n\n**Oblicz miarę kąta $DAC$.** ' + Z,
  rysunek=fig3(),
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $45^\\circ$.'},
           {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą (kątem), w którym funkcje trygonometryczne mają ten sam argument, np. $\\frac{\\sin60^\\circ\\cos\\alpha-\\cos60^\\circ\\sin\\alpha}{\\sin\\alpha}=\\frac{\\sqrt3-1}{2}$.'},
           {'pkt': 1, 'kryterium': 'Równanie z jednym kątem, np. $\\frac{\\sin(60^\\circ-\\alpha)}{\\sin\\alpha}=\\frac{\\sqrt3-1}{2}$, albo związek $\\frac{|BD|}{|CD|}=\\frac{\\sqrt3-1}{2}$.'}],
  odpowiedz='$45^\\circ$', hint=['Oba trójkąty mają wspólny bok $AD$: $P_{ABD}=\\frac12ab\\sin(60^\\circ-\\alpha)$, $P_{ADC}=\\frac12ab\\sin\\alpha$, gdzie $\\alpha=|\\sphericalangle DAC|$.', 'Rozpisz $\\sin(60^\\circ-\\alpha)$ i podziel przez $\\sin\\alpha$ – dostaniesz równanie na $\\operatorname{ctg}\\alpha$.'],
  rozwiazanie='$\\frac{\\sin(60^\\circ-\\alpha)}{\\sin\\alpha}=\\frac{\\sqrt3}{2}\\operatorname{ctg}\\alpha-\\frac12=\\frac{\\sqrt3-1}{2}$, więc $\\operatorname{ctg}\\alpha=1$, $\\alpha=45^\\circ$.')

t('4', 'otwarte', 3, 'III', 'XII.R1',
  'Doświadczenie losowe polega na czterokrotnym rzucie symetryczną sześcienną kostką do gry.\n\n**Oblicz prawdopodobieństwo zdarzenia polegającego na tym, że otrzymamy co najmniej jeden raz sześć oczek, pod warunkiem że otrzymamy dokładnie dwa razy pięć oczek.** ' + Z,
  schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik: $\\frac{9}{25}$.'},
           {'pkt': 2, 'kryterium': 'Moce zdarzeń $B$ i $A\\cap B$: $|B|=\\binom42\\cdot5\\cdot5$, $|A\\cap B|=\\binom42\\binom21\\cdot4+\\binom42$.'},
           {'pkt': 1, 'kryterium': 'Moc zdarzenia $B$ albo moc zdarzenia $A\\cap B$.'}],
  uwagi=['Pominięcie czynnika $\\binom42$ w liczniku i mianowniku bez komentarza: co najwyżej 2 pkt.'],
  odpowiedz='$\\frac{9}{25}$', hint=['$B$ – dokładnie dwie piątki: wybierz ich miejsca, a na pozostałych dwóch jest dowolna liczba oczek różna od $5$.', 'Wśród wyników z $B$ policz te bez szóstki ($\\binom42\\cdot4\\cdot4$) i odejmij.'],
  rozwiazanie='$|B|=6\\cdot25=150$, $|A\\cap B|=150-6\\cdot16=54$, $P(A|B)=\\frac{54}{150}=\\frac{9}{25}$.')

t('5', 'otwarte', 4, 'III', 'III.R4',
  '**Rozwiąż nierówność**\n$$|x-2|-2\\cdot|x+3|\\lt -2 .$$\n' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x\\in(-\\infty,-10)\\cup\\left(-\\frac23,+\\infty\\right)$.'},
           {'pkt': 3, 'kryterium': 'Przedziały $(-\\infty,-3)$, $[-3,2)$, $[2,+\\infty)$, nierówności bez wartości bezwzględnej w każdym z nich i rozwiązanie w dwóch przedziałach.'},
           {'pkt': 2, 'kryterium': 'Jak wyżej, z rozwiązaniem w jednym przedziale.'},
           {'pkt': 1, 'kryterium': 'Przedziały i nierówność bez wartości bezwzględnej w jednym z nich.'}],
  uwagi=['Błąd nierachunkowy przy opuszczaniu wartości bezwzględnej: za ten przypadek 0 pkt.'],
  odpowiedz='$x\\in(-\\infty,-10)\\cup\\left(-\\frac23,+\\infty\\right)$', hint=['Punkty $-3$ i $2$ dzielą oś na trzy przedziały; w każdym opuść wartości bezwzględne z właściwym znakiem.', 'Na końcu weź część wspólną rozwiązania z przedziałem i zsumuj wyniki.'],
  rozwiazanie='$x\\lt-3$: $-x+2+2x+6\\lt-2\\Rightarrow x\\lt-10$. $-3\\le x\\lt2$: $-x+2-2x-6\\lt-2\\Rightarrow x\\gt-\\frac23$. $x\\ge2$: $x-2-2x-6\\lt-2\\Rightarrow x\\gt-6$, cały przedział. Razem: $(-\\infty,-10)\\cup\\left(-\\frac23,\\infty\\right)$.')

t('6', 'otwarte', 4, 'III', 'VI.R2',
  'Ciąg $(a_n)$, określony dla każdej liczby naturalnej $n\\ge1$, jest geometryczny i zbieżny. W tym ciągu $a_1+a_3=20$ i $a_1^2+a_3^2=328$.\n\n**Oblicz sumę wszystkich wyrazów tego ciągu. Rozważ wszystkie przypadki.** ' + Z,
  schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $27$ lub $\\frac{27}{2}$.'},
           {'pkt': 3, 'kryterium': 'Wszystkie pary $(a_1,q)$: $(18,\\frac13)$, $(18,-\\frac13)$, $(2,3)$, $(2,-3)$ albo jedna para z sumą szeregu.'},
           {'pkt': 2, 'kryterium': 'Obliczenie $a_1=2$ oraz $a_1=18$.'},
           {'pkt': 1, 'kryterium': 'Równanie z jedną niewiadomą, np. $a_1^2+(20-a_1)^2=328$.'}],
  uwagi=['Odrzucenie $q=\\pm3$ bez komentarza: co najwyżej 3 pkt.'],
  odpowiedz='$27$ lub $\\frac{27}{2}$', hint=['Podstaw $a_3=20-a_1$ do drugiego równania.', 'Ciąg geometryczny jest zbieżny, gdy $|q|\\lt1$; sprawdź, które $q$ spełniają ten warunek.'],
  rozwiazanie='$2a_1^2-40a_1+72=0$, $a_1=2$ lub $18$. Dla $a_1=2$: $q^2=9$ – ciąg rozbieżny. Dla $a_1=18$: $q=\\pm\\frac13$, $S=\\frac{18}{1-\\frac13}=27$ albo $S=\\frac{18}{1+\\frac13}=\\frac{27}2$.')

t('7', 'otwarte', 4, 'IV', 'VIII.11',
  'W trapezie $ABCD$ o podstawach $AB$ i $CD$ punkt $E$ jest środkiem ramienia $AD$, a punkt $F$ jest środkiem ramienia $BC$. Stosunek pola trapezu $EFCD$ do pola trapezu $ABFE$ jest równy $\\frac12$.\n\n**Wykaż, że** $\\dfrac{|CD|}{|AB|}=\\dfrac15$.',
  rysunek=fig7(),
  schemat=[{'pkt': 4, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 3, 'kryterium': 'Związek między podstawami, np. $\\frac{\\frac{a+b}{2}+b}{a+\\frac{a+b}{2}}=\\frac12$.'},
           {'pkt': 2, 'kryterium': 'Równanie z polami trapezów (wysokości $\\frac h2$) oraz $|EF|=\\frac{a+b}{2}$.'},
           {'pkt': 1, 'kryterium': 'Jedno z równań z polami trapezów $EFCD$, $ABFE$, $ABCD$.'}],
  uwagi=['Błędne założenie, że trapezy $ABFE$ i $EFCD$ są podobne: 0 pkt.'],
  odpowiedz='dowód', hint=['$EF$ jest linią średnią: $|EF|=\\frac{a+b}{2}$, a oba trapezy mają wysokość $\\frac h2$.', 'Z $\\frac{d+b}{a+d}=\\frac12$ wyznacz $a$ przez $b$ i $d$, potem podstaw $d=\\frac{a+b}2$.'],
  rozwiazanie='$\\frac{(d+b)h/4}{(a+d)h/4}=\\frac12\\Rightarrow a=d+2b$. Z $d=\\frac{a+b}{2}$: $2a=a+b+4b$, czyli $a=5b$ i $\\frac{|CD|}{|AB|}=\\frac15$.')

t('8', 'otwarte', 5, 'IV', 'IX.R2 IX.R3',
  'W kartezjańskim układzie współrzędnych $(x,y)$ dane są okręgi o równaniach\n$$\\mathcal O_1:\\ (x-1)^2+(y+3)^2=5,\\qquad \\mathcal O_2:\\ (x-2)^2+(y-4)^2=45 .$$\nTe okręgi przecinają się w punktach $A$ oraz $B$. Punkt $A$ ma pierwszą współrzędną dodatnią. Punkt $M$ spełnia warunek $\\overrightarrow{AM}=-2\\cdot\\overrightarrow{BM}$.\n\n**Oblicz współrzędne punktów $A$, $B$ oraz $M$.** ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $A=\\left(\\frac{16}5,-\\frac{13}5\\right)$, $B=(-1,-2)$, $M=\\left(\\frac25,-\\frac{11}5\\right)$.'},
           {'pkt': 4, 'kryterium': 'Równanie wektorowe dla $M$ z poprawnymi $A$ i $B$, np. $\\left[x_M-\\frac{16}5,\\,y_M+\\frac{13}5\\right]=-2[x_M+1,\\,y_M+2]$.'},
           {'pkt': 3, 'kryterium': 'Współrzędne punktów $A$ i $B$.'},
           {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą dające współrzędne punktów przecięcia okręgów.'},
           {'pkt': 1, 'kryterium': 'Równanie prostej $AB$, np. $x+7y=-15$.'}],
  uwagi=['Pomylenie punktów $A$ i $B$: co najwyżej 4 pkt.'],
  odpowiedz='$A=\\left(\\frac{16}5,-\\frac{13}5\\right)$, $B=(-1,-2)$, $M=\\left(\\frac25,-\\frac{11}5\\right)$', hint=['Odejmij równania okręgów stronami – dostaniesz równanie prostej $AB$: $x+7y=-15$.', 'Z $\\overrightarrow{AM}=-2\\overrightarrow{BM}$ wynika $3M=A+2B$.'],
  rozwiazanie='Prosta $AB$: $x=-7y-15$; po podstawieniu do $\\mathcal O_1$: $50y^2+230y+260=0$, $y=-2$ lub $y=-\\frac{13}5$. $A=\\left(\\frac{16}5,-\\frac{13}5\\right)$, $B=(-1,-2)$, $M=\\frac{A+2B}{3}=\\left(\\frac25,-\\frac{11}5\\right)$.')

t('9', 'otwarte', 5, 'IV', 'VII.R6',
  '**Rozwiąż równanie**\n$$3\\cos^2x+\\sqrt3\\sin(2x)-3\\sin^2x=0$$\nw przedziale $[-\\pi,\\pi]$. ' + Z,
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $x\\in\\left\\{-\\frac{2\\pi}3,-\\frac\\pi6,\\frac\\pi3,\\frac{5\\pi}6\\right\\}$.'},
           {'pkt': 4, 'kryterium': 'Założenie $\\cos x\\ne0$ i rozwiązania alternatywy $\\operatorname{tg}x=\\sqrt3$ lub $\\operatorname{tg}x=-\\frac{\\sqrt3}3$ w $[-\\pi,\\pi]$ z drobnym błędem albo bez sprawdzenia założenia.'},
           {'pkt': 3, 'kryterium': 'Rozwiązanie alternatywy w $\\mathbb R$: $x=\\frac\\pi3+k\\pi$, $x=-\\frac\\pi6+k\\pi$.'},
           {'pkt': 2, 'kryterium': 'Alternatywa: $\\operatorname{tg}x=\\sqrt3$ lub $\\operatorname{tg}x=-\\frac{\\sqrt3}3$ (albo równoważna postać).'},
           {'pkt': 1, 'kryterium': 'Postać $-3\\operatorname{tg}^2x+2\\sqrt3\\operatorname{tg}x+3=0$ albo $3\\cos2x+\\sqrt3\\sin2x=0$.'}],
  odpowiedz='$-\\frac{2\\pi}3,\\ -\\frac\\pi6,\\ \\frac\\pi3,\\ \\frac{5\\pi}6$', hint=['$3\\cos^2x-3\\sin^2x=3\\cos2x$; równanie ma postać $3\\cos2x+\\sqrt3\\sin2x=0$.', 'Podziel przez $\\cos2x$ (sprawdź, że $\\cos2x\\ne0$): $\\operatorname{tg}2x=-\\sqrt3$.'],
  rozwiazanie='$\\operatorname{tg}2x=-\\sqrt3\\Rightarrow2x=-\\frac\\pi3+k\\pi$, $x=-\\frac\\pi6+\\frac{k\\pi}2$. W $[-\\pi,\\pi]$: $-\\frac{2\\pi}3,-\\frac\\pi6,\\frac\\pi3,\\frac{5\\pi}6$.')

t('10', 'otwarte', 5, 'IV', 'X.3 X.5',
  'Podstawą ostrosłupa $ABCDS$ jest kwadrat $ABCD$. Krawędź boczna $SA$ jest wysokością ostrosłupa, a krawędź podstawy ma długość $3\\sqrt{34}$. Cosinus kąta $\\beta$ między ścianami bocznymi $CDS$ i $BCS$ tego ostrosłupa jest równy $\\left(-\\frac{9}{25}\\right)$.\n\n**Oblicz pole powierzchni bocznej tego ostrosłupa.** ' + Z,
  rysunek=fig10(),
  schemat=[{'pkt': 5, 'kryterium': 'Poprawny wynik: $918$.'},
           {'pkt': 4, 'kryterium': 'Obliczenie $|SC|=34$ i $|BE|=15$ ($E$ – spodek wysokości trójkąta $BCS$ opuszczonej z $B$).'},
           {'pkt': 3, 'kryterium': 'Obliczenie $|CE|=9$ i równanie pozwalające obliczyć jedną z krawędzi bocznych.'},
           {'pkt': 2, 'kryterium': 'Obliczenie $|BE|=15$.'},
           {'pkt': 1, 'kryterium': 'Wartość funkcji trygonometrycznej połowy kąta $\\beta$ albo równanie z twierdzenia cosinusów dla trójkąta $BDE$.'}],
  uwagi=['Rozważanie ostrosłupa prawidłowego: co najwyżej 1 pkt.'],
  odpowiedz='$918$', hint=['Kąt między ścianami $BCS$ i $CDS$ to kąt $BED$, gdzie $BE\\perp SC$ i $DE\\perp SC$; $|BE|=|DE|$ i $|BD|=6\\sqrt{17}$.', 'Twierdzenie cosinusów w trójkącie $BED$ daje $|BE|$; potem trójkąt prostokątny $SBC$ (kąt prosty przy $B$) i $|BC|^2=|CE|\\cdot|SC|$.'],
  rozwiazanie='$612=2x^2\\left(1+\\frac9{25}\\right)\\Rightarrow x=|BE|=15$, $|CE|=\\sqrt{306-225}=9$, $|SC|=\\frac{306}9=34$, $|SB|=5\\sqrt{34}$, $|SA|=4\\sqrt{34}$. $P_b=2\\cdot\\frac12\\cdot3\\sqrt{34}\\cdot4\\sqrt{34}+2\\cdot\\frac12\\cdot3\\sqrt{34}\\cdot5\\sqrt{34}=408+510=918$.')

t('11', 'otwarte', 6, 'III', 'III.R3 III.R5',
  'Funkcja $f$ jest określona wzorem\n$$f(x)=(2-m)x^2-2(2m+1)x+m+8$$\ndla każdej liczby rzeczywistej $x$, gdzie $m$ jest liczbą rzeczywistą różną od $2$.\n\n**Wyznacz wszystkie wartości parametru $m$, dla których funkcja $f$ ma dokładnie dwa miejsca zerowe $x_1$ oraz $x_2$ tego samego znaku, które spełniają warunek** $$(x_1-x_2)^2\\le180 .$$\n' + Z,
  schemat=[{'pkt': 6, 'kryterium': 'Poprawny wynik: $m\\in(-8,-3)\\cup\\left(1,\\frac32\\right]$.'},
           {'pkt': 5, 'kryterium': 'Rozwiązanie wszystkich trzech warunków z błędem w części wspólnej albo poprawne dwa etapy i nierówność trzeciego etapu z błędem rachunkowym.'},
           {'pkt': 4, 'kryterium': 'Rozwiązanie nierówności $(x_1-x_2)^2\\le180$: $m\\in\\left(-\\infty,\\frac32\\right]\\cup\\left[\\frac{13}4,+\\infty\\right)$ (3 pkt za ten etap) i jeden z warunków $\\Delta\\gt0$, $x_1x_2\\gt0$.'},
           {'pkt': 3, 'kryterium': 'Warunki $\\Delta\\gt0$: $m\\in(-\\infty,-3)\\cup(1,\\infty)$ oraz $x_1x_2\\gt0$: $m\\in(-8,2)$, i nierówność z niewiadomą $m$ równoważna warunkowi trzeciemu.'},
           {'pkt': 2, 'kryterium': 'Rozwiązanie warunków $\\Delta\\gt0$ i $\\frac{m+8}{2-m}\\gt0$.'},
           {'pkt': 1, 'kryterium': 'Rozwiązanie jednego z warunków: $\\Delta\\gt0$ albo $x_1x_2\\gt0$.'}],
  uwagi=['Schemat CKE ma trzy etapy: $\\Delta\\gt0$ (1 pkt), $x_1x_2\\gt0$ (1 pkt), warunek $(x_1-x_2)^2\\le180$ (3 pkt), oraz 1 pkt za część wspólną. Warunek $\\Delta\\ge0$: 0 pkt za I etap.'],
  odpowiedz='$m\\in(-8,-3)\\cup\\left(1,\\frac32\\right]$', hint=['Trzy warunki: $\\Delta\\gt0$, $x_1x_2=\\frac{m+8}{2-m}\\gt0$ oraz $(x_1-x_2)^2=\\frac{\\Delta}{(2-m)^2}\\le180$.', '$\\Delta=20(m+3)(m-1)$; nierówność $\\frac{20(m+3)(m-1)}{(2-m)^2}\\le180$ pomnóż przez dodatnie $(2-m)^2$.'],
  rozwiazanie='$\\Delta=20(m^2+2m-3)\\gt0\\iff m\\in(-\\infty,-3)\\cup(1,\\infty)$; $\\frac{m+8}{2-m}\\gt0\\iff m\\in(-8,2)$; $(m+3)(m-1)\\le9(2-m)^2\\iff8m^2-38m+39\\ge0\\iff m\\le\\frac32\\vee m\\ge\\frac{13}4$. Część wspólna: $(-8,-3)\\cup\\left(1,\\frac32\\right]$.')

W12 = 'Rozważamy wszystkie stożki, których wysokość jest większa od $5$, a odległość środka podstawy od tworzącej jest równa $5$.'

t('12.1', 'otwarte', 2, 'IV', 'X.5',
  '**Wykaż, że** objętość $V$ stożka, jako funkcja wysokości $h$ stożka, wyraża się wzorem $$V(h)=\\frac\\pi3\\cdot\\frac{25h^3}{h^2-25}.$$',
  wstep=W12,
  schemat=[{'pkt': 2, 'kryterium': 'Pełne rozumowanie.'},
           {'pkt': 1, 'kryterium': 'Związek między promieniem $r$ a wysokością $h$, np. $rh=5\\sqrt{h^2+r^2}$ albo $r=\\frac{5h}{\\sqrt{h^2-25}}$.'}],
  odpowiedz='dowód', hint=['W przekroju osiowym odległość $5$ to wysokość trójkąta prostokątnego o przyprostokątnych $r$, $h$ opuszczona na przeciwprostokątną (tworzącą).', 'Pole tego trójkąta liczone na dwa sposoby: $rh=5\\sqrt{r^2+h^2}$; wyznacz $r^2$.'],
  rozwiazanie='$r^2h^2=25(r^2+h^2)\\Rightarrow r^2=\\frac{25h^2}{h^2-25}$, więc $V=\\frac13\\pi r^2h=\\frac\\pi3\\cdot\\frac{25h^3}{h^2-25}$.')

t('12.2', 'otwarte', 4, 'IV', 'XIII.R4 XIII.R5 XIII.R6',
  'Objętość $V$ stożka, jako funkcja wysokości $h$, wyraża się wzorem $V(h)=\\dfrac\\pi3\\cdot\\dfrac{25h^3}{h^2-25}$ dla $h\\in(5,+\\infty)$.\n\n**Wyznacz wysokość tego z rozważanych stożków, którego objętość jest najmniejsza. Oblicz tę najmniejszą objętość.** ' + Z,
  wstep=W12,
  schemat=[{'pkt': 4, 'kryterium': 'Uzasadnienie minimum dla $h=5\\sqrt3$ i $V(5\\sqrt3)=\\frac{125\\sqrt3\\pi}{2}$.'},
           {'pkt': 3, 'kryterium': 'Uzasadnienie (np. monotoniczność), że minimum jest dla $h=5\\sqrt3$.'},
           {'pkt': 2, 'kryterium': 'Miejsce zerowe pochodnej: $h=5\\sqrt3$.'},
           {'pkt': 1, 'kryterium': 'Pochodna, np. $V\'(h)=\\frac\\pi3\\cdot\\frac{75h^2(h^2-25)-25h^3\\cdot2h}{(h^2-25)^2}$.'}],
  uwagi=['Pochodna ilorazu liczona jako iloraz pochodnych: 0 pkt.'],
  odpowiedz='$h=5\\sqrt3$, $V=\\frac{125\\sqrt3\\,\\pi}{2}$', hint=['Pochodna ilorazu; licznik upraszcza się do $25h^2(h^2-75)$.', 'Zbadaj znak pochodnej w $(5,5\\sqrt3)$ i w $(5\\sqrt3,\\infty)$.'],
  rozwiazanie='$V\'(h)=\\frac\\pi3\\cdot\\frac{25h^2(h^2-75)}{(h^2-25)^2}$: ujemna dla $h\\in(5,5\\sqrt3)$, dodatnia dla $h\\gt5\\sqrt3$. Minimum: $V(5\\sqrt3)=\\frac\\pi3\\cdot\\frac{25\\cdot375\\sqrt3}{50}=\\frac{125\\sqrt3\\pi}2$.')

# ---------- kontrola rachunków ----------
assert math.isclose(1.25 ** 2 * 10000, 15625)
assert (2 * 2 - 2 * 2) == 0 and all(((a + 2 * b) ** 3 > 8 * a * a * b + 16 * a * b * b) == (a != 2 * b) for a in (1, 2, 3) for b in (.5, 1, 1.5))
al = math.pi / 4; assert math.isclose(math.sin(math.pi / 3 - al) / math.sin(al), (math.sqrt(3) - 1) / 2)
import itertools
B_ = [r for r in itertools.product(range(1, 7), repeat=4) if r.count(5) == 2]; assert len(B_) == 150 and sum(6 in r for r in B_) == 54
sol5 = lambda x: abs(x - 2) - 2 * abs(x + 3) < -2; assert all(sol5(x) == (x < -10 or x > -2 / 3) for x in [i / 7 for i in range(-120, 60)])
for a1, q in ((18, 1 / 3), (18, -1 / 3)): assert math.isclose(a1 + a1 * q * q, 20) and math.isclose(a1 ** 2 + (a1 * q * q) ** 2, 328)
O1 = lambda p: (p[0] - 1) ** 2 + (p[1] + 3) ** 2 - 5; O2 = lambda p: (p[0] - 2) ** 2 + (p[1] - 4) ** 2 - 45
Ap, Bp = (16 / 5, -13 / 5), (-1, -2); assert all(abs(O(p)) < 1e-9 for O in (O1, O2) for p in (Ap, Bp))
Mp = (2 / 5, -11 / 5); assert all(math.isclose(Mp[i] - Ap[i], -2 * (Mp[i] - Bp[i]), abs_tol=1e-12) for i in (0, 1))
f9 = lambda x: 3 * math.cos(x) ** 2 + math.sqrt(3) * math.sin(2 * x) - 3 * math.sin(x) ** 2
assert all(abs(f9(x)) < 1e-9 for x in (-2 * math.pi / 3, -math.pi / 6, math.pi / 3, 5 * math.pi / 6))
a = 3 * math.sqrt(34); assert math.isclose(2 * 225 * (1 + 9 / 25), 2 * a * a) and math.isclose(math.sqrt(a * a - 225), 9) and math.isclose(a * a / 9, 34)
assert math.isclose(a * 4 * math.sqrt(34) + a * 5 * math.sqrt(34), 918)
ok11 = lambda m: m != 2 and 20 * (m + 3) * (m - 1) > 0 and (m + 8) / (2 - m) > 0 and 20 * (m + 3) * (m - 1) / (2 - m) ** 2 <= 180 + 1e-9
assert all(ok11(m) == (-8 < m < -3 or 1 < m <= 1.5) for m in [i / 8 for i in range(-100, 60)])
V = lambda h: math.pi / 3 * 25 * h ** 3 / (h * h - 25); h0 = 5 * math.sqrt(3)
assert math.isclose(V(h0), 125 * math.sqrt(3) * math.pi / 2) and min(V(5.01 + i / 100) for i in range(2000)) >= V(h0) - 1e-6

A.zapisz()
