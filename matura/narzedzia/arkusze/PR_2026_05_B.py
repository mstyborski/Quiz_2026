#!/usr/bin/env python3
"""Zadania bliźniacze Q Matura do arkusza PR maj 2026 → dopisywane do matura/data/arkusze/PR-2026-05.json
(sufiks -B, pole blizniak_od). Ta sama struktura i wymagania co oryginał, inne liczby lub konfiguracja.
Wyniki sprawdzone rachunkiem (asercje na końcu pliku; prawdopodobieństwo z zad. 2 – przeglądem wszystkich permutacji).
Skrypt jest idempotentny: usuwa stare bliźniaki tego arkusza i zapisuje nowe."""
import itertools, json, math, os
from fractions import Fraction as Fr
import wspolne  # noqa: F401 – dopisuje ścieżkę do narzędzi (rysunki)
from rysunki import Svg

ARK = 'PR-2026-05'
FP = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'arkusze', ARK + '.json')
doc = json.load(open(FP, encoding='utf-8'))
ORIG = {t['nr']: t for t in doc['tasks'] if not t.get('blizniak_od')}
B = []
Z = 'Zapisz obliczenia.'


def tw(nr, pkt, tresc, **kw):
    o = ORIG[nr]
    t = {'id': f'{ARK}-{nr}-B', 'blizniak_od': o['id'], 'zrodlo': f'Q Matura – zadanie bliźniacze do zad. {nr} (matura PR, maj 2026)',
         'poziom': 'PR', 'wym_ogolne': o['wym_ogolne'], 'wym_szczegolowe': o['wym_szczegolowe'], 'latwosc_cke': None,
         'arkusz': ARK, 'nr': nr, 'typ': 'otwarte', 'pkt': pkt, 'tresc': tresc}
    t.update(kw); B.append(t)


# ---------- rysunki ----------
def f4():
    s = Svg(260, 260); o, a = (35, 225), 190
    P = lambda x, y: (o[0] + x * a, o[1] - y * a)
    A_, B_, C_, D_, K, L, Pp = P(0, 0), P(1, 0), P(1, 1), P(0, 1), P(.5, 0), P(1, .5), P(.4, .2)
    s.poly([A_, B_, C_, D_]); s.line(A_, L); s.line(D_, K); s.dot(Pp, r=2.4)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B_, 'B', 10, 14), (C_, 'C', 10, -4), (D_, 'D', -10, -4), (K, 'K', 0, 16), (L, 'L', 12, 4), (Pp, 'P', -2, 18)):
        s.text((p[0] + dx, p[1] + dy), n_)
    return s.svg()


def quad11():
    A_ = (0.0, 0.0); B_ = (6.0, 0.0); D_ = (9 * math.cos(math.pi / 3), 9 * math.sin(math.pi / 3))
    # C: |BC| = 3, |CD| = 6, po przeciwnej stronie prostej BD niż A
    d = math.dist(B_, D_); aa = (9 - 36 + d * d) / (2 * d); h = math.sqrt(9 - aa * aa)
    ex = ((D_[0] - B_[0]) / d, (D_[1] - B_[1]) / d); C_ = (B_[0] + aa * ex[0] + h * ex[1], B_[1] + aa * ex[1] - h * ex[0])
    if C_[0] * D_[1] - C_[1] * D_[0] > 0 and (C_[0] - B_[0]) * (D_[1] - B_[1]) - (C_[1] - B_[1]) * (D_[0] - B_[0]) > 0: pass
    return A_, B_, C_, D_


def f11():
    A_, B_, C_, D_ = quad11(); k = 25; o = (62, 262)
    P = lambda p: (o[0] + p[0] * k, o[1] - p[1] * k)
    # okrąg opisany: przez A, B, D
    ax, ay, bx, by, cx, cy = *A_, *B_, *D_
    dd = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax ** 2 + ay ** 2) * (by - cy) + (bx ** 2 + by ** 2) * (cy - ay) + (cx ** 2 + cy ** 2) * (ay - by)) / dd
    uy = ((ax ** 2 + ay ** 2) * (cx - bx) + (bx ** 2 + by ** 2) * (ax - cx) + (cx ** 2 + cy ** 2) * (bx - ax)) / dd
    R = math.dist((ux, uy), A_); r = 1.5 * math.sqrt(3); I = (2 * r * math.cos(math.pi / 6), 2 * r * math.sin(math.pi / 6))
    s = Svg(320, 300); s.circle(P((ux, uy)), R * k); s.circle(P(I), r * k); s.poly([P(A_), P(B_), P(C_), P(D_)])
    s.angle(P(A_), P(B_), P(D_), r=24, label='60°', lr=40)
    for p, n_, dx, dy in ((A_, 'A', -10, 14), (B_, 'B', 10, 14), (C_, 'C', 12, 0), (D_, 'D', -4, -8)):
        q = P(p); s.text((q[0] + dx, q[1] + dy), n_)
    q1, q2 = P(A_), P(B_); s.text(((q1[0] + q2[0]) / 2, q1[1] + 18), '6', italic=False)
    q2 = P(D_); s.text(((q1[0] + q2[0]) / 2 - 12, (q1[1] + q2[1]) / 2), '9', italic=False)
    return s.svg()


def f12():
    s = Svg(300, 240); k = 18; o = (150, 220); x, h, r = 12, 8, 3
    P = lambda a, b: (o[0] + a * k, o[1] - b * k)
    s.poly([P(-x / 2, 0), P(x / 2, 0), P(0, h)]); s.circle(P(0, r), r * k, fill='#e6e6e6')
    s.line(P(-r, r), P(r, r), dash=True, w=1); s.text((o[0], P(0, r)[1] - 6), '6 m', italic=False, size=12)
    s.text((o[0], o[1] + 16), 'x')
    return s.svg()


# ---------- zadania ----------
tw('1', 2, '**Oblicz granicę** $$\\lim_{n\\to+\\infty}\\frac{\\binom{n+1}{n-2}}{2n^3+5n-1}.$$ ' + Z,
   schemat=[{'pkt': 2, 'kryterium': 'Poprawna metoda i wynik $\\frac1{12}$.'}, {'pkt': 1, 'kryterium': 'Zapisanie $\\binom{n+1}{n-2}=\\frac{(n-1)n(n+1)}{6}$.'}],
   uwagi=['Błędny zapis symbolu Newtona, ale iloraz wielomianów stopnia trzeciego i konsekwentna granica – 1 pkt.'],
   odpowiedz='$\\frac1{12}$', hint=['$\\binom{n+1}{n-2}=\\binom{n+1}{3}$.', 'Licznik to wielomian stopnia trzeciego o współczynniku wiodącym $\\frac16$; podziel przez $n^3$.'],
   rozwiazanie='$\\dfrac{(n-1)n(n+1)/6}{2n^3+5n-1}\\to\\dfrac{1/6}{2}=\\dfrac1{12}$.')

tw('2', 3, 'Ze zbioru $\\{1,2,3,4,5,6,7,8\\}$ losujemy bez zwracania osiem razy po jednej liczbie i ustawiamy je w ciąg w kolejności losowania.\n\n**Oblicz prawdopodobieństwo zdarzenia $A$ polegającego na tym, że iloczyn każdych dwóch kolejnych wyrazów otrzymanego ciągu będzie liczbą parzystą.** Wynik podaj jako ułamek nieskracalny. ' + Z,
   schemat=[{'pkt': 3, 'kryterium': 'Poprawna metoda i wynik $\\frac1{14}$.'}, {'pkt': 2, 'kryterium': '$|\\Omega|=8!$ oraz $|A|=5\\cdot4!\\cdot4!$.'},
            {'pkt': 1, 'kryterium': '$|\\Omega|=8!$ albo spostrzeżenie, że żadne dwie liczby nieparzyste nie mogą stać obok siebie, albo liczba ustawień pozycji liczb nieparzystych równa $5$.'}],
   odpowiedz='$\\frac1{14}$', hint=['Iloczyn dwóch liczb jest nieparzysty tylko wtedy, gdy obie są nieparzyste – nieparzyste nie mogą sąsiadować.', 'Cztery nieparzyste na ośmiu miejscach bez sąsiadowania: między nimi muszą stać parzyste. Ile jest takich układów miejsc?'],
   rozwiazanie='Miejsca liczb nieparzystych: $\\{1,3,5,7\\},\\{1,3,5,8\\},\\{1,3,6,8\\},\\{1,4,6,8\\},\\{2,4,6,8\\}$ – $5$ układów. $|A|=5\\cdot4!\\cdot4!=2880$, $P(A)=\\frac{2880}{40320}=\\frac1{14}$.')

tw('3', 3, '**Wykaż, że dla każdej dodatniej liczby rzeczywistej $x$ i każdej dodatniej liczby rzeczywistej $y$ prawdziwa jest nierówność** $$\\frac{x^2}{y}+\\frac{y^2}{x}\\ge x+y.$$',
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie, np. doprowadzenie do $(x+y)(x-y)^2\\ge0$ z uzasadnieniem.'}, {'pkt': 2, 'kryterium': 'Doprowadzenie do $(x+y)(x-y)^2\\ge0$ (lub $(x-y)^2\\ge0$ po podzieleniu przez $x+y$) bez pełnego uzasadnienia.'},
            {'pkt': 1, 'kryterium': 'Przekształcenie do postaci $W(x,y)\\ge0$, np. $x^3+y^3-x^2y-xy^2\\ge0$.'}],
   odpowiedz='dowód', hint=['Pomnóż obie strony przez $xy\\gt 0$.', '$x^3+y^3-x^2y-xy^2=(x+y)(x-y)^2$.'],
   rozwiazanie='$x^3+y^3\\ge x^2y+xy^2\\iff x^2(x-y)-y^2(x-y)\\ge0\\iff(x+y)(x-y)^2\\ge0$ – prawda dla $x,y\\gt 0$.')

tw('4', 3, 'Punkty $K$ i $L$ są środkami boków $AB$ i $BC$ kwadratu $ABCD$ o boku $a$. Odcinki $AL$ i $DK$ przecinają się w punkcie $P$ (zobacz rysunek).\n\n**Wykaż, że odcinki $AL$ i $DK$ są prostopadłe oraz $|DP|=\\frac45\\cdot|DK|$.**', rysunek=f4(),
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Uzasadnienie $AL\\perp DK$ oraz równanie z niewiadomą $|DP|$ (np. z podobieństwa trójkątów) albo współrzędne $P=\\left(\\frac25a,\\frac15a\\right)$.'},
            {'pkt': 1, 'kryterium': 'Uzasadnienie $AL\\perp DK$ albo obliczenie jednego z odcinków $AP$, $DP$, $PK$, albo współrzędne $P$.'}],
   odpowiedz='dowód', hint=['Trójkąty $DAK$ i $ABL$ są przystające (cecha bkb) – porównaj ich kąty.', 'W trójkącie prostokątnym $DAK$ odcinek $AP$ jest wysokością: $|DP|\\cdot|DK|=|DA|^2$.'],
   rozwiazanie='$\\triangle DAK\\cong\\triangle ABL$, więc $|\\sphericalangle ADK|=|\\sphericalangle BAL|$ i $|\\sphericalangle APD|=90^\\circ$. $|DK|=\\frac{\\sqrt5}2a$, $|DP|=\\frac{a^2}{|DK|}=\\frac{2a}{\\sqrt5}=\\frac45|DK|$.')

tw('5', 4, '**Rozwiąż nierówność** $$|3x-6|-|x^2-4|\\lt 0.$$ ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik $x\\in(-\\infty,-5)\\cup(1,2)\\cup(2,+\\infty)$.'},
            {'pkt': 3, 'kryterium': 'Rozwiązanie w dwóch z trzech przedziałów albo nierówność $3-|x+2|\\lt 0$ z warunkiem $x\\ne2$, albo postać $(x-2)^2(x-1)(x+5)\\gt 0$.'},
            {'pkt': 2, 'kryterium': 'Poprawne rozpisanie przypadków i rozwiązanie w jednym z nich.'}, {'pkt': 1, 'kryterium': 'Podział na przedziały i zapis nierówności bez wartości bezwzględnej w jednym z nich.'}],
   odpowiedz='$(-\\infty,-5)\\cup(1,2)\\cup(2,+\\infty)$', hint=['$|3x-6|=3|x-2|$, $|x^2-4|=|x-2|\\cdot|x+2|$.', 'Dla $x\\ne2$ podziel przez $|x-2|\\gt 0$.'],
   rozwiazanie='$|x-2|(3-|x+2|)\\lt 0\\iff x\\ne2\\ \\wedge\\ |x+2|\\gt 3\\iff x\\ne2\\ \\wedge\\ (x\\lt -5\\ \\vee\\ x\\gt 1)$.')

tw('6', 4, 'Ciąg arytmetyczny $(a_n)$ ma skończenie wiele wyrazów, więcej niż $6$. Pierwszy wyraz to $2$, ostatni to $(-2022)$. Drugi, trzeci i szósty wyraz tworzą – w tej kolejności – ciąg geometryczny.\n\n**Oblicz sumę wszystkich wyrazów ciągu $(a_n)$.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik $-512\\,070$.'}, {'pkt': 3, 'kryterium': 'Obliczenie liczby wyrazów $n=507$.'},
            {'pkt': 2, 'kryterium': 'Rozwiązanie równania: $r=0$ lub $r=-4$ (albo $r=-4$).'}, {'pkt': 1, 'kryterium': 'Równanie $(2+2r)^2=(2+r)(2+5r)$.'}],
   odpowiedz='$-512\\,070$', hint=['$a_2=2+r$, $a_3=2+2r$, $a_6=2+5r$.', '$(2+2r)^2=(2+r)(2+5r)$; odrzuć $r=0$ (ciąg stały nie kończy się na $-2022$), potem $2+(n-1)r=-2022$.'],
   rozwiazanie='$r^2+4r=0$, $r=-4$. $2-4(n-1)=-2022\\Rightarrow n=507$. $S=\\frac{2-2022}{2}\\cdot507=-512\\,070$.')

tw('7', 4, '**Rozwiąż równanie** $$\\sin(6x)-\\sin(2x)=0.$$ ' + Z,
   schemat=[{'pkt': 4, 'kryterium': 'Poprawny wynik: $x=\\frac{\\pi k}{2}$ lub $x=\\frac{\\pi}{8}+\\frac{\\pi k}{4}$, $k\\in\\mathbb Z$.'},
            {'pkt': 3, 'kryterium': 'Alternatywa prostszych równań i rozwiązanie jednego z nich.'}, {'pkt': 2, 'kryterium': 'Przekształcenie do alternatywy, np. $\\sin2x=0$ lub $\\cos4x=0$.'},
            {'pkt': 1, 'kryterium': 'Zastosowanie wzoru na różnicę sinusów (albo sinus potrojonego kąta).'}],
   odpowiedz='$x=\\frac{\\pi k}2$ lub $x=\\frac{\\pi}{8}+\\frac{\\pi k}{4}$', hint=['Różnica sinusów: $\\sin\\alpha-\\sin\\beta=2\\cos\\frac{\\alpha+\\beta}2\\sin\\frac{\\alpha-\\beta}2$.', '$2\\cos4x\\sin2x=0$.'],
   rozwiazanie='$2\\cos4x\\sin2x=0$: $\\sin2x=0\\Rightarrow x=\\frac{\\pi k}2$; $\\cos4x=0\\Rightarrow4x=\\frac\\pi2+\\pi k\\Rightarrow x=\\frac\\pi8+\\frac{\\pi k}4$.')

tw('8', 4, 'W ostrosłupie prawidłowym trójkątnym $ABCS$ długość okręgu opisanego na podstawie $ABC$ jest równa $4\\sqrt3\\pi$, a cosinus kąta między krawędziami bocznymi $SB$ i $SC$ jest równy $\\frac13$.\n\n**Oblicz długość krawędzi podstawy oraz cosinus kąta między ścianami bocznymi $SAC$ i $SBC$.** ' + Z,
   schemat=[{'pkt': 4, 'kryterium': '$a=6$ oraz cosinus kąta między ścianami równy $\\frac14$.'}, {'pkt': 3, 'kryterium': 'Wysokość ściany opuszczona na krawędź boczną $2\\sqrt6$ albo $\\sin\\frac\\beta2$, albo $a$ i zależność między kątami.'},
            {'pkt': 2, 'kryterium': '$a=6$ i długość krawędzi bocznej $b=3\\sqrt3$ (albo $\\sin\\alpha=\\frac{2\\sqrt2}3$).'}, {'pkt': 1, 'kryterium': '$a=6$.'}],
   odpowiedz='$a=6$, $\\cos\\beta=\\frac14$', hint=['$R=2\\sqrt3$, a w trójkącie równobocznym $a=R\\sqrt3$.', 'Z twierdzenia cosinusów w ścianie: $a^2=2b^2\\left(1-\\frac13\\right)$; potem wysokość $h$ ściany opuszczona na krawędź $SC$.'],
   rozwiazanie='$R=2\\sqrt3$, $a=6$. $36=2b^2\\cdot\\frac23\\Rightarrow b^2=27$. Wysokości ścian $SAC$ i $SBC$ opuszczone na $SC$: $h=b\\sin\\alpha=3\\sqrt3\\cdot\\frac{2\\sqrt2}3=2\\sqrt6$; spotykają się w jednym punkcie krawędzi $SC$. Twierdzenie cosinusów: $36=24+24-48\\cos\\beta\\Rightarrow\\cos\\beta=\\frac14$.')

tw('9', 5, 'Punkty $A=(1,-1)$ oraz $B=(5,1)$ są wierzchołkami trójkąta $ABC$, w którym $|CA|=|CB|$. Jedno z ramion trójkąta zawiera się w prostej $x+3y-8=0$. Na boku $AC$ obrano punkt $M$ taki, że $|AM|:|MC|=1:3$.\n\n**Wyznacz równanie okręgu o środku w punkcie $M$, przechodzącego przez punkt $C$.** ' + Z,
   schemat=[{'pkt': 5, 'kryterium': '$\\left(x-\\frac54\\right)^2+\\left(y+\\frac14\\right)^2=\\frac{45}8$.'}, {'pkt': 4, 'kryterium': '$C=(2,2)$ i $M=\\left(\\frac54,-\\frac14\\right)$ albo $C$ i $|MC|=\\frac34\\sqrt{10}$.'},
            {'pkt': 3, 'kryterium': '$C=(2,2)$.'}, {'pkt': 2, 'kryterium': 'Równanie z jedną niewiadomą (współrzędna $C$) albo symetralna $AB$ i zależność $M$ od $C$.'},
            {'pkt': 1, 'kryterium': 'Symetralna $AB$: $2x+y-6=0$ albo $C$ w zależności od jednej zmiennej.'}],
   odpowiedz='$\\left(x-\\frac54\\right)^2+\\left(y+\\frac14\\right)^2=\\frac{45}8$', hint=['Sprawdź, przez który z punktów $A$, $B$ przechodzi prosta $x+3y-8=0$ – to ramię wychodzące z tego wierzchołka.', '$C$ leży na symetralnej odcinka $AB$; $M=A+\\frac14(C-A)$.'],
   rozwiazanie='Prosta przechodzi przez $B$, więc zawiera ramię $BC$. Symetralna $AB$: $2x+y-6=0$; z $x+3y-8=0$: $C=(2,2)$. $M=\\left(\\frac54,-\\frac14\\right)$, $|MC|^2=\\frac9{16}+\\frac{81}{16}=\\frac{45}8$.')

tw('10', 5, '**Wyznacz wszystkie wartości parametru $m\\ne0$, dla których funkcja kwadratowa** $$f(x)=m^2x^2-2mx-m+1$$ **ma dwa różne miejsca zerowe należące do przedziału $(-3,1)$.** ' + Z,
   schemat=[{'pkt': 5, 'kryterium': 'Wynik $m\\in\\left(\\frac{3+\\sqrt5}2,+\\infty\\right)$.'}, {'pkt': 4, 'kryterium': 'Rozwiązanie wszystkich warunków: $\\Delta\\gt 0$, $-3\\lt p\\lt 1$, $f(-3)\\gt 0$, $f(1)\\gt 0$.'},
            {'pkt': 3, 'kryterium': 'Rozwiązanie trzech z tych warunków.'}, {'pkt': 2, 'kryterium': 'Rozwiązanie dwóch z tych warunków.'}, {'pkt': 1, 'kryterium': 'Zapisanie wszystkich warunków albo rozwiązanie jednego z nich.'}],
   uwagi=['Warunek $\\Delta\\ge0$ zamiast $\\Delta\\gt 0$ – 0 pkt za tę część.'],
   odpowiedz='$m\\in\\left(\\frac{3+\\sqrt5}2,+\\infty\\right)$', hint=['Ramiona w górę ($m^2\\gt 0$): potrzebne $\\Delta\\gt 0$, $-3\\lt p\\lt 1$, $f(-3)\\gt 0$, $f(1)\\gt 0$.', '$\\Delta=4m^3$, $p=\\frac1m$, $f(-3)=9m^2+5m+1$, $f(1)=m^2-3m+1$.'],
   rozwiazanie='$\\Delta\\gt 0\\iff m\\gt 0$; $p=\\frac1m\\lt 1\\iff m\\gt 1$ (dla $m\\gt 0$; $p\\gt -3$ zachodzi zawsze); $f(-3)=9m^2+5m+1\\gt 0$ zawsze ($\\Delta\\lt 0$); $f(1)=m^2-3m+1\\gt 0\\iff m\\lt \\frac{3-\\sqrt5}2\\vee m\\gt \\frac{3+\\sqrt5}2$. Razem $m\\gt \\frac{3+\\sqrt5}2$.')

tw('11', 6, 'W czworokącie $ABCD$: $|AB|=6$, $|AD|=9$, $|\\sphericalangle BAD|=60^\\circ$. W ten czworokąt wpisano okrąg i na nim opisano okrąg (zobacz rysunek).\n\n**Oblicz długości boków $BC$ i $CD$ oraz pole czworokąta $ABCD$.** ' + Z, rysunek=f11(),
   schemat=[{'pkt': 6, 'kryterium': '$|BC|=3$, $|CD|=6$, $P=18\\sqrt3$.'}, {'pkt': 5, 'kryterium': '$|BC|=3$ i $|CD|=6$.'}, {'pkt': 4, 'kryterium': 'Równanie z jedną niewiadomą (długość $BC$ lub $CD$).'},
            {'pkt': 3, 'kryterium': 'Trzy warunki: $6+|CD|=9+|BC|$, $|\\sphericalangle BCD|=120^\\circ$, $|BD|^2=63$.'}, {'pkt': 2, 'kryterium': 'Dwa z tych warunków.'}, {'pkt': 1, 'kryterium': 'Jeden z tych warunków.'}],
   odpowiedz='$|BC|=3$, $|CD|=6$, $P=18\\sqrt3$', hint=['Opisany na okręgu: $|AB|+|CD|=|AD|+|BC|$. Wpisany w okrąg: $|\\sphericalangle BCD|=120^\\circ$.', '$|BD|^2=36+81-54=63$; twierdzenie cosinusów w trójkącie $BCD$.'],
   rozwiazanie='$|CD|=|BC|+3$; $63=c^2+(c+3)^2+c(c+3)\\Rightarrow3c^2+9c-54=0\\Rightarrow c=3$, $|CD|=6$. $P=\\frac12\\cdot6\\cdot9\\cdot\\frac{\\sqrt3}2+\\frac12\\cdot3\\cdot6\\cdot\\frac{\\sqrt3}2=\\frac{27\\sqrt3}2+\\frac{9\\sqrt3}2=18\\sqrt3$.')

W12 = 'W projekcie parku zaplanowano trawnik w kształcie trójkąta równoramiennego o podstawie długości $x$ metrów nieprzekraczającej $15$ metrów. Na trawniku ma znajdować się okrągły staw o średnicy $6$ metrów, styczny do każdego z boków trójkąta (zobacz rysunek). Projektantowi zależy, aby przy tak ustalonej wielkości stawu pole trawnika było najmniejsze.'
tw('12.1', 3, '**Wykaż, że pole $P$ (w m²) trawnika o podstawie $x$ metrów jest określone wzorem** $$P(x)=\\frac{3x^3}{x^2-36}.$$', wstep=W12, rysunek=f12(),
   schemat=[{'pkt': 3, 'kryterium': 'Pełne rozumowanie.'}, {'pkt': 2, 'kryterium': 'Układ równań pozwalający wyznaczyć wysokość $h$ w zależności od $x$.'},
            {'pkt': 1, 'kryterium': 'Związek między $h$, $x$ i ramieniem $b$, np. $\\frac12xh=3\\left(\\frac12x+b\\right)$ lub $b^2=\\frac{x^2}4+h^2$.'}],
   odpowiedz='dowód', hint=['Pole trójkąta: $P=r\\cdot p$, gdzie $p$ – połowa obwodu, $r=3$.', '$P=\\frac12xh$ i $P=3\\left(\\frac x2+b\\right)$, $b=\\sqrt{\\frac{x^2}4+h^2}$; wyznacz $h$.'],
   rozwiazanie='$\\frac12xh=\\frac32x+3b\\Rightarrow b=\\frac{x(h-3)}{6}$; z $b^2=\\frac{x^2}4+h^2$: $x^2(h^2-6h)=36h^2\\Rightarrow h=\\frac{6x^2}{x^2-36}$, więc $P=\\frac12xh=\\frac{3x^3}{x^2-36}$.')

tw('12.2', 4, 'Pole trawnika o podstawie $x$ metrów jest określone wzorem $P(x)=\\dfrac{3x^3}{x^2-36}$ dla $x\\in(6,15]$.\n\n**Wyznacz długość $x$ podstawy, dla której pole trawnika jest najmniejsze. Oblicz to najmniejsze pole.** ' + Z, wstep=W12,
   schemat=[{'pkt': 4, 'kryterium': '$x=6\\sqrt3$ i $P(6\\sqrt3)=27\\sqrt3$ z uzasadnieniem.'}, {'pkt': 3, 'kryterium': 'Uzasadnienie, że minimum jest dla $x=6\\sqrt3$.'},
            {'pkt': 2, 'kryterium': 'Miejsce zerowe pochodnej: $x=6\\sqrt3$.'}, {'pkt': 1, 'kryterium': 'Pochodna $P\'(x)=\\frac{9x^2(x^2-36)-6x^4}{(x^2-36)^2}$.'}],
   uwagi=['Pochodna ilorazu liczona jako iloraz pochodnych – 0 pkt.'],
   odpowiedz='$x=6\\sqrt3$ m, $P=27\\sqrt3$ m²', hint=['Pochodna ilorazu.', "$P'(x)=\\frac{3x^2(x^2-108)}{(x^2-36)^2}$."],
   rozwiazanie='$P\'\\lt 0$ dla $x\\in(6,6\\sqrt3)$, $P\'\\gt 0$ dla $x\\in(6\\sqrt3,15]$; $P(6\\sqrt3)=\\frac{3\\cdot648\\sqrt3}{72}=27\\sqrt3$ (trójkąt równoboczny).')

# ---------- kontrola rachunków ----------
lim = lambda n: (n - 1) * n * (n + 1) / 6 / (2 * n ** 3 + 5 * n - 1); assert abs(lim(1e6) - 1 / 12) < 1e-5
n = sum(all(p[i] * p[i + 1] % 2 == 0 for i in range(7)) for p in itertools.permutations(range(1, 9))); assert Fr(n, math.factorial(8)) == Fr(1, 14) == Fr(5 * 24 * 24, 40320)
a = 1.0; P_ = (2 / 5, 1 / 5); assert math.isclose(math.dist((0, 1), P_) / math.dist((0, 1), (.5, 0)), .8) and abs((1 * .5 + .5 * (-1))) < 1e-12
sol = lambda x: abs(3 * x - 6) - abs(x * x - 4) < 0; assert all(sol(x) == ((x < -5 or x > 1) and x != 2) for x in [i / 4 for i in range(-40, 40)])
assert (2 + 2 * -4) ** 2 == (2 - 4) * (2 - 20) and 2 - 4 * 506 == -2022 and (2 - 2022) * 507 // 2 == -512070
f7 = lambda x: math.sin(6 * x) - math.sin(2 * x); assert all(abs(f7(x)) < 1e-9 for x in (0, math.pi / 2, math.pi / 8, math.pi / 8 + math.pi / 4, 3 * math.pi / 8))
b2, h2 = 27, 27 * (1 - 1 / 9); assert math.isclose(h2, 24) and math.isclose((2 * h2 - 36) / (2 * h2), .25)
C_, M_ = (2, 2), (5 / 4, -1 / 4); assert 2 + 6 - 8 == 0 and 5 + 3 - 8 == 0 and (2 - 1) ** 2 + 9 == (2 - 5) ** 2 + 1 and math.isclose((C_[0] - M_[0]) ** 2 + (C_[1] - M_[1]) ** 2, 45 / 8)
phi2 = (3 + 5 ** .5) / 2; ok = lambda m: m * m * 4 * m > 0 and -3 < 1 / m < 1 and 9 * m * m + 5 * m + 1 > 0 and m * m - 3 * m + 1 > 0
assert ok(phi2 + 1e-6) and not ok(phi2 - 1e-6) and not ok(1.5) and not ok(-1)
A_, B_, C11, D_ = quad11(); assert math.isclose(math.dist(B_, C11), 3) and math.isclose(math.dist(C11, D_), 6) and math.isclose(math.dist(B_, D_) ** 2, 63)
assert 3 * 9 + 9 * 3 - 54 == 0 and math.isclose(.5 * 6 * 9 * math.sin(math.pi / 3) + .5 * 3 * 6 * math.sin(2 * math.pi / 3), 18 * math.sqrt(3))
x = 6 * math.sqrt(3); assert math.isclose(3 * x ** 3 / (x * x - 36), 27 * math.sqrt(3)) and min(3 * t ** 3 / (t * t - 36) for t in [6.01 + i / 100 for i in range(900)]) >= 27 * math.sqrt(3) - 1e-6
h = 6 * 144 / (144 - 36); assert math.isclose(h, 8) and math.isclose(.5 * 12 * h, 3 * (6 + math.hypot(6, h)))

doc['tasks'] = [t for t in doc['tasks'] if not t.get('blizniak_od')] + B
json.dump(doc, open(FP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
cp = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'content.json'); core = json.load(open(cp, encoding='utf-8'))
K = core['indeks']['kol']; W = [w for w in core['indeks']['wiersze'] if not (w[0].startswith(ARK + '-') and w[0].endswith('-B'))]
for t in B:
    r = [None] * len(K); r[K.index('id')] = t['id']; r[K.index('poziom')] = 'PR'; r[K.index('zrodlo')] = 'bliźniacze Q Matura (do matury PR, maj 2026)'
    r[K.index('nr')] = t['nr']; r[K.index('pkt')] = t['pkt']; r[K.index('typ')] = 'o'; r[K.index('wym')] = t['wym_szczegolowe']
    r[K.index('w_aplikacji')] = 1; r[K.index('stara_numeracja')] = 0; W.append(r)
core['indeks']['wiersze'] = W; json.dump(core, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(ARK, '+', len(B), 'bliźniaków')
