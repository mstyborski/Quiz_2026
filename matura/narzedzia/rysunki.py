"""Q Matura: pomocnicze funkcje do rysunków SVG w zadaniach (styl jak w arkuszach CKE: czarne linie, szara kratka,
etykiety kursywą). Używane przez skrypty arkuszy w matura/narzedzia/arkusze/*.py. Wynik to tekst SVG wpisywany
w pole „rysunek” zadania (renderowany w aplikacji bez zewnętrznych plików)."""
import math

INK, GRID, SHADE = '#222', '#bbb', '#d9d9d9'
FONT = 'font-family="Cambria Math, Times New Roman, serif"'


def f(x): return ('%.1f' % x).rstrip('0').rstrip('.')


class Svg:
    def __init__(self, w, h, size=14):
        self.w, self.h, self.size, self.el = w, h, size, []

    def add(self, s): self.el.append(s); return self

    def line(self, a, b, dash=False, w=1.4, color=INK):
        return self.add(f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="{color}" stroke-width="{w}"' + (' stroke-dasharray="5 4"' if dash else '') + '/>')

    def poly(self, pts, fill='none', w=1.4, close=True, dash=False):
        d = ' '.join(f'{f(x)},{f(y)}' for x, y in pts)
        tag = 'polygon' if close else 'polyline'
        return self.add(f'<{tag} points="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"' + (' stroke-dasharray="5 4"' if dash else '') + '/>')

    def circle(self, c, r, fill='none', w=1.4):
        return self.add(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(r)}" fill="{fill}" stroke="{INK}" stroke-width="{w}"/>')

    def ellipse(self, c, rx, ry, dash_back=False, w=1.4):
        if not dash_back: return self.add(f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(rx)}" ry="{f(ry)}" fill="none" stroke="{INK}" stroke-width="{w}"/>')
        x0, x1, y = c[0] - rx, c[0] + rx, c[1]
        self.add(f'<path d="M{f(x0)} {f(y)} A{f(rx)} {f(ry)} 0 0 0 {f(x1)} {f(y)}" fill="none" stroke="{INK}" stroke-width="{w}"/>')
        return self.add(f'<path d="M{f(x0)} {f(y)} A{f(rx)} {f(ry)} 0 0 1 {f(x1)} {f(y)}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-dasharray="5 4"/>')

    def dot(self, p, open_=False, r=3.2):
        return self.add(f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="{r}" fill="{"white" if open_ else INK}" stroke="{INK}" stroke-width="1.3"/>')

    def text(self, p, s, italic=True, anchor='middle', size=None, bold=False):
        st = (' font-style="italic"' if italic else '') + (' font-weight="bold"' if bold else '')
        return self.add(f'<text x="{f(p[0])}" y="{f(p[1])}" text-anchor="{anchor}" font-size="{size or self.size}"{st}>{s}</text>')

    def angle(self, v, a, b, r=18, fill=SHADE, label=None, lr=None):
        """Łuk kąta przy wierzchołku v między ramionami va i vb (wypełniony), opcjonalnie z etykietą."""
        a1 = math.atan2(a[1] - v[1], a[0] - v[0]); a2 = math.atan2(b[1] - v[1], b[0] - v[0])
        d = (a2 - a1) % (2 * math.pi)
        if d > math.pi: a1, a2, d = a2, a1, 2 * math.pi - d
        p1 = (v[0] + r * math.cos(a1), v[1] + r * math.sin(a1)); p2 = (v[0] + r * math.cos(a2), v[1] + r * math.sin(a2))
        self.add(f'<path d="M{f(v[0])} {f(v[1])} L{f(p1[0])} {f(p1[1])} A{r} {r} 0 0 1 {f(p2[0])} {f(p2[1])} Z" fill="{fill}" stroke="{INK}" stroke-width="0.9"/>')
        if label:
            m = a1 + d / 2; rr = lr or r + 12
            self.text((v[0] + rr * math.cos(m), v[1] + rr * math.sin(m) + 5), label, italic=False, size=self.size - 1)
        return self

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" {FONT} font-size="{self.size}">'
                f'<rect width="100%" height="100%" fill="white"/>' + ''.join(self.el) + '</svg>')


def arrow_defs():
    return '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#222"/></marker></defs>'


class Graph(Svg):
    """Układ współrzędnych w kratce: x∈[x0,x1], y∈[y0,y1], u pikseli na jednostkę."""
    def __init__(self, x0, x1, y0, y1, u=24, pad=24, labels=True, size=13):
        self.x0, self.x1, self.y0, self.y1, self.u, self.pad = x0, x1, y0, y1, u, pad
        super().__init__((x1 - x0) * u + 2 * pad, (y1 - y0) * u + 2 * pad, size)
        self.add(arrow_defs())
        for i in range(x0, x1 + 1): self.line(self.P(i, y0), self.P(i, y1), w=0.7, color=GRID)
        for j in range(y0, y1 + 1): self.line(self.P(x0, j), self.P(x1, j), w=0.7, color=GRID)
        self.add(f'<line x1="{f(self.P(x0, 0)[0] - 6)}" y1="{f(self.P(0, 0)[1])}" x2="{f(self.P(x1, 0)[0] + 10)}" y2="{f(self.P(0, 0)[1])}" stroke="{INK}" stroke-width="1.2" marker-end="url(#ar)"/>')
        self.add(f'<line x1="{f(self.P(0, 0)[0])}" y1="{f(self.P(0, y0)[1] + 6)}" x2="{f(self.P(0, 0)[0])}" y2="{f(self.P(0, y1)[1] - 10)}" stroke="{INK}" stroke-width="1.2" marker-end="url(#ar)"/>')
        self.text((self.P(x1, 0)[0] + 12, self.P(0, 0)[1] + 16), 'x'); self.text((self.P(0, 0)[0] + 12, self.P(0, y1)[1] - 4), 'y')
        if labels:
            for i in range(x0, x1 + 1):
                if i: self.text((self.P(i, 0)[0], self.P(0, 0)[1] + 15), ('−' if i < 0 else '') + str(abs(i)), italic=False)
            for j in range(y0, y1 + 1):
                if j: self.text((self.P(0, 0)[0] - 6, self.P(0, j)[1] + 4), ('−' if j < 0 else '') + str(abs(j)), italic=False, anchor='end')
            self.text((self.P(0, 0)[0] - 6, self.P(0, 0)[1] + 15), '0', italic=False, anchor='end')

    def P(self, x, y): return (self.pad + (x - self.x0) * self.u, self.pad + (self.y1 - y) * self.u)

    def seg(self, a, b, w=2): return self.line(self.P(*a), self.P(*b), w=w)

    def pt(self, a, open_=False): return self.dot(self.P(*a), open_)

    def fn(self, g, a, b, n=80, w=2):
        pts = [self.P(a + (b - a) * i / n, g(a + (b - a) * i / n)) for i in range(n + 1)]
        return self.poly(pts, close=False, w=w)


def bar_chart(values, labels, ymax, xtitle='', ytitle='', w=330, h=230):
    s = Svg(w, h, 13); left, bottom, top, right = 70, h - 46, 14, w - 12
    ux = (right - left) / len(values); uy = (bottom - top) / ymax
    for j in range(ymax + 1):
        y = bottom - j * uy
        s.line((left, y), (right, y), w=0.6, color=GRID); s.text((left - 8, y + 4), str(j), italic=False, anchor='end')
    for i, v in enumerate(values):
        x = left + i * ux + ux * 0.22
        s.add(f'<rect x="{f(x)}" y="{f(bottom - v * uy)}" width="{f(ux * 0.56)}" height="{f(v * uy)}" fill="{SHADE}" stroke="{INK}" stroke-width="1.1"/>')
        s.text((left + i * ux + ux / 2, bottom + 17), labels[i], italic=False)
    s.line((left, top), (left, bottom), w=1.2); s.line((left, bottom), (right, bottom), w=1.2)
    if xtitle: s.text(((left + right) / 2, h - 6), xtitle, italic=False)
    if ytitle:
        for k, part in enumerate(ytitle.split('|')): s.text((26, (top + bottom) / 2 - 8 + 16 * k), part, italic=False)
    return s.svg()


def inter(p1, d1, p2, d2):
    """Punkt przecięcia prostych p1 + t·d1 i p2 + s·d2."""
    det = d1[0] * (-d2[1]) - d1[1] * (-d2[0])
    t = ((p2[0] - p1[0]) * (-d2[1]) - (p2[1] - p1[1]) * (-d2[0])) / det
    return (p1[0] + t * d1[0], p1[1] + t * d1[1])
