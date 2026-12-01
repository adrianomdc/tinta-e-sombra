"""Bonecos expressivos no estilo doodle (cabeça grande e redonda, rosto com emoção,
camiseta simples, braços e pernas de palito), balões de fala e efeitos de quadrinho.

Uso:  with sc.at(x, y_do_chao, escala): bonecos.boneco(sc, 300, rosto='panico', pose='cabeca')
       bonecos.balao(sc, x, y, 'SOCORRO!')

rostos: feliz, risada, medo, panico, surpreso, triste, chorando, bravo, pensativo, neutro,
        dormindo, malvado, confiante, apaixonado, nojo
poses:  baixo, cima, cintura, apontar, cabeca, rosto, ombros, joinha, correndo, queixo,
        frente, abraco_proprio, sentado, continencia
"""
import math
from .engine import arc, bez, circle, rect, INK, RED, PAPER, GOO

def desenhar_rosto(sc, cx, cy, r, expr="feliz", fx=1):
    e = r * 0.36            # distância dos olhos ao centro
    ey = cy - r * 0.12      # altura dos olhos
    my = cy + r * 0.38      # altura da boca
    L = lambda x: cx + fx * x
    def olhos_ponto(s=5):
        for x in (-e, e):
            sc.s(circle(L(x), ey, s, 10), 4); sc.fill(circle(L(x), ey, s, 10), INK, 255)
    def sobrancelhas(a=0.0, y=None, w=r * 0.22):
        y = y if y is not None else ey - r * 0.28
        for s_ in (-1, 1):
            x = s_ * e
            sc.s([(L(x - w), y + s_ * a * r), (L(x + w), y - s_ * a * r)], 4)
    if expr in ('feliz', 'confiante'):
        olhos_ponto()
        if expr == 'confiante':
            sc.s([(L(-e - r * .2), ey - r * .3), (L(-e + r * .2), ey - r * .38)], 4)
            sc.s(bez((L(-r * .3), my), (L(-r * .1), my + r * .12), (L(r * .2), my + r * .1), (L(r * .38), my - r * .1), 10), 4)
        else:
            sc.s(arc(cx, my - r * .12, r * .36, r * .26, 15, 165, 16), 4)
    elif expr == 'risada':
        for x in (-e, e):
            sc.s(arc(L(x), ey + 4, r * .14, r * .12, 200, 340, 8), 4)
        m = [(L(-r * .38), my - r * .1)] + arc(cx, my - r * .1, r * .38, r * .34, 0, 180, 18) + [(L(-r * .38), my - r * .1)]
        sc.s(m, 4); sc.fill(m, INK, 230)
        sc.s(arc(cx, my + r * .14, r * .16, r * .08, 180, 360, 8), 3, RED)
        for s_ in (-1, 1):
            sc.s([(L(s_ * r * 1.25), cy - r * .2), (L(s_ * r * 1.5), cy - r * .35)], 3)
            sc.s([(L(s_ * r * 1.3), cy + r * .05), (L(s_ * r * 1.6), cy + r * .05)], 3)
    elif expr in ('medo', 'surpreso'):
        for x in (-e, e):
            sc.s(circle(L(x), ey, r * .15, 14), 3)
            sc.s(circle(L(x), ey, 4, 8), 4)
        sobrancelhas(-0.12, ey - r * .36)
        if expr == 'medo':
            sc.s([(L(-r * .3 + k * r * .1), my + (6 if k % 2 else -6)) for k in range(7)], 4)
            gota(sc, L(r * 1.05), cy - r * .55, r * .18)
        else:
            sc.s(arc(cx, my, r * .14, r * .2, 0, 360, 16), 4)
    elif expr == 'panico':
        for s_ in (-1, 1):
            x = s_ * e
            sc.s([(L(x - s_ * r * .14), ey - r * .1), (L(x + s_ * r * .1), ey), (L(x - s_ * r * .14), ey + r * .1)], 4)
        m = arc(cx, my, r * .3, r * .26, 0, 360, 20)
        sc.s(m, 4); sc.fill(m, INK, 230)
        sc.s([(L(-r * .22), my - r * .08), (L(r * .22), my - r * .08)], 2, PAPER)
        gota(sc, L(r * 1.1), cy - r * .5, r * .18); gota(sc, L(-r * 1.15), cy - r * .2, r * .14)
    elif expr in ('triste', 'chorando'):
        olhos_ponto()
        sobrancelhas(-0.1)
        sc.s(arc(cx, my + r * .14, r * .26, r * .18, 200, 340, 12), 4)
        if expr == 'chorando':
            for x in (-e, e):
                sc.s([(L(x), ey + 8), (L(x), ey + r * .5)], 3)
                sc.s(circle(L(x), ey + r * .58, 6, 8), 3)
    elif expr in ('bravo', 'malvado'):
        olhos_ponto()
        sobrancelhas(0.14)
        if expr == 'bravo':
            sc.s(arc(cx, my + r * .12, r * .26, r * .14, 200, 340, 12), 4)
            for s_ in (-1, 1):
                sc.s([(L(s_ * r * 1.15), cy - r * .9), (L(s_ * r * 1.35), cy - r * 1.15)], 3)
        else:
            m = [(L(-r * .4), my - r * .15)] + arc(cx, my - r * .15, r * .4, r * .3, 0, 180, 16) + [(L(-r * .4), my - r * .15)]
            sc.s(m, 4)
            for k in range(-2, 3):
                sc.s([(L(k * r * .14), my - r * .15), (L(k * r * .14), my + r * .05)], 2)
    elif expr == 'pensativo':
        olhos_ponto()
        sc.s([(L(-e - r * .18), ey - r * .26), (L(-e + r * .18), ey - r * .26)], 4)
        sc.s(arc(L(e), ey - r * .26, r * .2, r * .1, 200, 340, 8), 4)
        sc.s([(L(-r * .2), my), (L(r * .22), my - r * .06)], 4)
    elif expr == 'dormindo':
        for x in (-e, e):
            sc.s([(L(x - r * .14), ey), (L(x + r * .14), ey)], 4)
        sc.s(arc(cx, my, r * .1, r * .12, 0, 360, 10), 3)
    elif expr == 'apaixonado':
        for x in (-e, e):
            coracao(sc, L(x), ey, r * .2)
        sc.s(arc(cx, my - r * .12, r * .36, r * .26, 15, 165, 16), 4)
    elif expr == 'nojo':
        sc.s([(L(-e - r * .14), ey), (L(-e + r * .14), ey)], 4); olhos_ponto(4)
        sc.s([(L(-r * .3), my), (L(-r * .1), my - r * .08), (L(r * .1), my + r * .04), (L(r * .3), my - r * .06)], 4)
    else:  # neutro
        olhos_ponto()
        sc.s([(L(-r * .22), my), (L(r * .22), my)], 4)

def boneco(sc, h=300, rosto_expr='feliz', pose='baixo', flip=False, corte=None, preencher=True,
           chapeu=None, rosto=None):
    """Boneco expressivo com a base dos pés em (0, 0). corte = y local onde o corpo some (afundado, atrás de algo).
    chapeu: None | 'capacete' | 'coroa' | 'cartola' | 'bone'."""
    expr = rosto or rosto_expr
    fx = -1 if flip else 1
    P = lambda x, y: (fx * x, y)
    r = h * 0.17
    hy = -h + r
    neck = -h + 2 * r
    hip = -h * 0.4
    sh = h * 0.085
    torso = [P(-sh * .6, neck + 2), P(sh * .6, neck + 2), P(sh * 1.05, neck + h * .05), P(sh * 1.3, hip), P(-sh * 1.3, hip), P(-sh * 1.05, neck + h * .05), P(-sh * .6, neck + 2)]
    if corte is not None and corte < hip:
        torso = [(x, min(y, corte)) for x, y in torso]
    if preencher:
        sc.fill(circle(0, hy, r, 36), PAPER, 255)
        sc.fill(torso, PAPER, 255)
    sc.s(circle(0, hy, r, 40), 4)
    desenhar_rosto(sc, 0, hy, r, expr, fx)
    if chapeu == 'capacete':
        sc.s(arc(0, hy - r * .4, r * 1.08, r * .8, 180, 360, 24) + [P(-r * 1.3, hy - r * .4), P(r * 1.3, hy - r * .4)], 5)
    elif chapeu == 'coroa':
        c = [P(-r * .7, hy - r * .85), P(-r * .75, hy - r * 1.55), P(-r * .35, hy - r * 1.15), P(0, hy - r * 1.7), P(r * .35, hy - r * 1.15), P(r * .75, hy - r * 1.55), P(r * .7, hy - r * .85)]
        sc.s(c, 4, RED); sc.fill(c + [P(-r * .7, hy - r * .85)], RED, 150)
    elif chapeu == 'cartola':
        sc.s([P(-r * 1.1, hy - r * .85), P(r * 1.1, hy - r * .85)], 5)
        sc.s([P(-r * .65, hy - r * .85), P(-r * .6, hy - r * 1.9), P(r * .6, hy - r * 1.9), P(r * .65, hy - r * .85)], 4)
    elif chapeu == 'bone':
        sc.s(arc(0, hy - r * .35, r * .95, r * .7, 180, 360, 20) + [P(r * 1.6, hy - r * .4)], 4)
    sc.s(torso, 4)
    if corte is not None and corte < hip:
        pass
    else:
        if pose == 'correndo':
            sc.s([P(-sh * .5, hip), P(-h * .12, -h * .16), P(-h * .3, -h * .06)], 4)
            sc.s([P(sh * .5, hip), P(h * .18, -h * .18), P(h * .2, 0), P(h * .28, 0)], 4)
        elif pose == 'sentado':
            sc.s([P(-sh * .6, hip), P(h * .12, hip + 6), P(h * .14, 0)], 4)
            sc.s([P(sh * .6, hip), P(h * .25, hip + 6), P(h * .27, 0)], 4)
        else:
            for s_ in (-1, 1):
                sc.s([P(s_ * sh * .55, hip), P(s_ * h * .1, 0), P(s_ * h * .17, 0)], 4)
    shy = neck + h * .05
    sx = sh * 1.0
    arms = {
        'baixo': [[P(-sx, shy), P(-h * .24, hip + h * .08)], [P(sx, shy), P(h * .24, hip + h * .08)]],
        'cima': [[P(-sx, shy), P(-h * .3, shy - h * .18), P(-h * .36, shy - h * .34)], [P(sx, shy), P(h * .3, shy - h * .18), P(h * .36, shy - h * .34)]],
        'cintura': [[P(-sx, shy), P(-h * .3, shy + h * .13), P(-sh * 1.1, hip - 4)], [P(sx, shy), P(h * .3, shy + h * .13), P(sh * 1.1, hip - 4)]],
        'apontar': [[P(-sx, shy), P(-h * .24, hip + h * .08)], [P(sx, shy), P(h * .52, shy - h * .04)]],
        'cabeca': [[P(-sx, shy), P(-h * .34, hy + r * .2), P(-r * .95, hy - r * .4)], [P(sx, shy), P(h * .34, hy + r * .2), P(r * .95, hy - r * .4)]],
        'rosto': [[P(-sx, shy), P(-h * .26, shy + h * .12), P(-r * .8, hy + r * .4)], [P(sx, shy), P(h * .26, shy + h * .12), P(r * .8, hy + r * .4)]],
        'ombros': [[P(-sx, shy), P(-h * .26, shy + h * .12), P(-h * .4, shy + h * .02)], [P(sx, shy), P(h * .26, shy + h * .12), P(h * .4, shy + h * .02)]],
        'joinha': [[P(-sx, shy), P(-h * .24, hip + h * .08)], [P(sx, shy), P(h * .3, shy + h * .12), P(h * .33, shy - h * .03)]],
        'correndo': [[P(-sx, shy), P(-h * .28, shy + h * .02), P(-h * .36, shy - h * .1)], [P(sx, shy), P(h * .22, shy + h * .16), P(h * .34, shy + h * .1)]],
        'queixo': [[P(-sx, shy), P(-h * .24, hip + h * .08)], [P(sx, shy), P(h * .26, shy + h * .16), P(r * .3, hy + r * 1.0)]],
        'frente': [[P(-sx, shy), P(h * .1, shy + h * .1), P(h * .4, shy + h * .02)], [P(sx, shy), P(h * .3, shy + h * .06), P(h * .5, shy)]],
        'abraco_proprio': [[P(-sx, shy), P(-h * .05, shy + h * .16), P(sh * .9, shy + h * .06)], [P(sx, shy), P(h * .05, shy + h * .16), P(-sh * .9, shy + h * .06)]],
        'sentado': [[P(-sx, shy), P(-h * .2, hip)], [P(sx, shy), P(h * .2, hip)]],
        'continencia': [[P(-sx, shy), P(-h * .24, hip + h * .08)], [P(sx, shy), P(h * .3, shy - h * .02), P(r * .75, hy - r * .55)]],
    }[pose]
    for a in arms:
        if corte is not None and min(y for _, y in a) > corte:
            continue
        sc.s(a, 4)
    if pose == 'joinha':
        hx, hy2 = P(h * .33, shy - h * .03)
        sc.s([(hx - 8, hy2), (hx - 8, hy2 - 26)], 4)
    if pose == 'correndo':
        for k in range(3):
            sc.s([P(-h * .45 - k * 10, -h * .5 + k * h * .12), P(-h * .7 - k * 10, -h * .5 + k * h * .12)], 3)

def gota(sc, x, y, s=14):
    g = bez((x, y - s), (x - s * .2, y - s * .3), (x - s * .6, y + s * .2), (x, y + s * .5), 8) + bez((x, y + s * .5), (x + s * .6, y + s * .2), (x + s * .2, y - s * .3), (x, y - s), 8)
    sc.s(g, 3)

def coracao(sc, x, y, s=20, cor=RED):
    p = bez((x, y + s), (x - s * 1.6, y - s * .2), (x - s * .7, y - s * 1.3), (x, y - s * .4), 10) + bez((x, y - s * .4), (x + s * .7, y - s * 1.3), (x + s * 1.6, y - s * .2), (x, y + s), 10)
    sc.s(p, 3, cor); sc.fill(p, cor, 220)

def balao(sc, x, y, texto, size=54, cauda=(-40, 70), cor=INK, pensamento=False):
    """Balão de fala com texto manuscrito; (x, y) = centro. cauda = ponta, relativa ao centro."""
    w = max(110, len(texto) * size * 0.5 + 50)
    h = size * 1.55
    if pensamento:
        sc.s(arc(x, y, w / 2, h / 2, 0, 360, 40), 4)
        for k, f in enumerate((.55, .75, .92)):
            sc.s(circle(x + cauda[0] * f, y + cauda[1] * f, 9 - k * 2.5, 10), 3)
    else:
        a0 = math.degrees(math.atan2(cauda[1], cauda[0]))
        pts = arc(x, y, w / 2, h / 2, a0 + 14, a0 + 346, 44)
        sc.s(pts + [(x + cauda[0], y + cauda[1]), pts[0]], 4)
    sc.fill(arc(x, y, w / 2 - 3, h / 2 - 3, 0, 360, 40), PAPER, 255)
    sc.text(texto, 'mao', size, (x, y + 2), cor)

def grito(sc, x, y, texto, size=90, cor=INK):
    """Onomatopeia/grito em letra de mão com tracinhos de impacto (como 'PANIC!', 'OMG!')."""
    sc.text(texto, 'mao', size, (x, y), cor)
    w = len(texto) * size * 0.28 + 20
    for a in (-150, -120, -60, -30):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        sc.s([(x + c * w, y + s * size * .6), (x + c * (w + 30), y + s * (size * .6 + 25))], 3)

def interrogacoes(sc, x, y, s=1.0, n=2):
    for k in range(n):
        sc.text('?', 'mao', int(70 * s), (x + k * 55 * s, y - (k % 2) * 30 * s))

def estrelinha(sc, x, y, s=14):
    sc.s([(x, y - s), (x, y + s)], 3); sc.s([(x - s, y), (x + s, y)], 3)
    sc.s([(x - s * .6, y - s * .6), (x + s * .6, y + s * .6)], 2); sc.s([(x - s * .6, y + s * .6), (x + s * .6, y - s * .6)], 2)

def tremor(sc, x, y, h=120):
    """Riscos de tremor dos dois lados (medo, frio, choque)."""
    for s_ in (-1, 1):
        for k in range(3):
            yy = y - h / 2 + k * h / 3
            sc.s([(x + s_ * 20, yy), (x + s_ * 34, yy + 10), (x + s_ * 20, yy + 20)], 3)

def zzz(sc, x, y):
    for k, s in enumerate((30, 40, 52)):
        sc.text('z' if k < 2 else 'Z', 'mao', s, (x + k * 30, y - k * 34))

# ---------- chamadas (inscrever, curtir, compartilhar) ----------
def botao_inscrever(sc, x, y, w=420):
    h = w * .26
    p = arc(x - w / 2 + h / 2, y, h / 2, h / 2, 90, 270, 14) + arc(x + w / 2 - h / 2, y, h / 2, h / 2, -90, 90, 14) + [(x - w / 2 + h / 2, y + h / 2)]
    sc.s(p, 5, RED); sc.fill(p, RED, 235)
    sc.text('INSCREVA-SE', 'mao', int(h * .55), (x, y + 2), PAPER)

def joinha(sc, x, y, s=1.0):
    p = [(x - 40 * s, y - 10 * s), (x - 40 * s, y + 60 * s), (x + 45 * s, y + 60 * s), (x + 55 * s, y + 20 * s), (x + 50 * s, y - 10 * s),
         (x + 10 * s, y - 10 * s), (x + 15 * s, y - 55 * s), (x, y - 62 * s), (x - 15 * s, y - 15 * s), (x - 40 * s, y - 10 * s)]
    sc.s(p, 5); sc.s(rect(x - 70 * s, y - 12 * s, 26 * s, 74 * s), 5)
    for k in range(3):
        sc.s([(x + 20 * s, y + (5 + k * 17) * s), (x + 50 * s, y + (5 + k * 17) * s)], 2)

def compartilhar(sc, x, y, s=1.0):
    sc.s(bez((x - 55 * s, y + 50 * s), (x - 50 * s, y - 10 * s), (x - 10 * s, y - 25 * s), (x + 40 * s, y - 25 * s), 16), 6)
    sc.s([(x + 15 * s, y - 55 * s), (x + 50 * s, y - 25 * s), (x + 15 * s, y + 5 * s)], 6)

def sino(sc, x, y, s=1.0):
    b = [(x - 45 * s, y + 35 * s)] + bez((x - 45 * s, y + 35 * s), (x - 30 * s, y + 10 * s), (x - 40 * s, y - 50 * s), (x, y - 55 * s), 12) + bez((x, y - 55 * s), (x + 40 * s, y - 50 * s), (x + 30 * s, y + 10 * s), (x + 45 * s, y + 35 * s), 12) + [(x - 45 * s, y + 35 * s)]
    sc.s(b, 5); sc.s(circle(x, y + 48 * s, 10 * s, 10), 4); sc.s(circle(x, y - 62 * s, 7 * s, 8), 3)
    for s_ in (-1, 1):
        sc.s(arc(x, y - 10 * s, 70 * s, 60 * s, -60 if s_ > 0 else 200, -20 if s_ > 0 else 240, 6), 3)
