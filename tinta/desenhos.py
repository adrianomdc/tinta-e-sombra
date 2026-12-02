"""Biblioteca de desenhos reutilizáveis, no estilo nanquim.

Cada função desenha em torno da origem (0, 0), num tamanho-base de ~200 px.
Posicione e escale com:   with sc.at(x, y, escala): desenhos.navio(sc)
A origem é o ponto de apoio no chão (centro da base), salvo indicação.
"""
import math
from .engine import arc, bez, circle, rect, wavy, line, INK, RED, GOO, PAPER

def pessoa(sc, h=200, bracos='baixo', corte=None, capacete=False, coroa=False):
    """Boneco de palito. bracos: 'baixo' | 'cima' | 'frente' | 'cintura'. corte=y local (negativo) onde o corpo some (afundado)."""
    r = h * 0.11
    hy = -h + r
    sc.s(circle(0, hy, r, 30), 4)
    if capacete:
        sc.s(arc(0, hy, r * 1.3, r * 1.05, 180, 360, 20) + [(-r * 1.3, hy)], 5)
    if coroa:
        sc.s([(-r, hy - r), (-r, hy - r * 2), (-r * 0.5, hy - r * 1.4), (0, hy - r * 2.2), (r * 0.5, hy - r * 1.4), (r, hy - r * 2), (r, hy - r)], 4, RED)
    neck, hip = -h + 2 * r, -h * 0.42
    sc.s([(0, neck), (0, hip if corte is None else max(neck, min(hip, corte)))], 4)
    a = {'baixo': [(-h * .22, neck + h * .35), (0, neck + h * .09), (h * .22, neck + h * .35)],
         'cima': [(-h * .27, neck - h * .3), (0, neck + h * .09), (h * .27, neck - h * .3)],
         'frente': [(-h * .2, neck + h * .3), (0, neck + h * .09), (h * .3, neck + h * .05)],
         'cintura': [(-h * .05, hip), (-h * .18, neck + h * .2), (0, neck + h * .09), (h * .18, neck + h * .2), (h * .05, hip)]}[bracos]
    sc.s(a, 4)
    if corte is None:
        sc.s([(-h * .15, 0), (0, hip), (h * .15, 0)], 4)

def soldado(sc, h=200, lanca=True, escudo=True):
    pessoa(sc, h, 'frente', capacete=True)
    if lanca:
        sc.s([(h * .3, -h * 1.05), (h * .3, 0)], 4)
        sc.s([(h * .26, -h * 1.0), (h * .3, -h * 1.12), (h * .34, -h * 1.0)], 4)
    if escudo:
        sc.s(arc(-h * .18, -h * .55, h * .14, h * .2, 0, 360, 30), 4)
        sc.s([(-h * .18, -h * .72), (-h * .18, -h * .38)], 2)

def casa(sc, w=160, h=140):
    sc.s(rect(-w / 2, -h, w, h), 4)
    sc.s([(-w / 2 - 12, -h), (0, -h - w * 0.45), (w / 2 + 12, -h)], 4)
    sc.s(rect(-w * .12, -h * .45, w * .24, h * .45), 3)
    sc.s(rect(w * .2, -h * .8, w * .18, h * .2), 3)

def predio(sc, w=120, h=300, janelas=True):
    sc.s(rect(-w / 2, -h, w, h), 4)
    if janelas:
        for yy in range(int(-h + 40), -30, 55):
            for xx in range(int(-w / 2 + 18), int(w / 2 - 18), 32):
                sc.s([(xx, yy), (xx + 12, yy)], 3)

def igreja(sc, w=140, h=260):
    sc.s(rect(-w / 2, -h, w, h), 4)
    sc.s([(-w / 2, -h), (0, -h - 120), (w / 2, -h)], 4)
    sc.s([(0, -h - 120), (0, -h - 170)], 4); sc.s([(-14, -h - 150), (14, -h - 150)], 4)
    sc.s(arc(0, -50, 22, 30, 180, 360, 16) + [(22, 0), (-22, 0), (-22, -50)], 3)

def castelo(sc, w=360, h=220):
    sc.s(rect(-w / 2, -h, w, h), 4)
    for x in (-w / 2, w / 2 - 70):
        sc.s(rect(x, -h - 90, 70, h + 90), 4)
        for k in range(3):
            sc.s(rect(x + k * 25, -h - 110, 14, 20), 3)
    for k in range(int((w - 140) / 30)):
        sc.s(rect(-w / 2 + 75 + k * 30, -h - 18, 16, 18), 3)
    sc.s(arc(0, -70, 40, 60, 180, 360, 20) + [(40, 0), (-40, 0), (-40, -70)], 4)
    sc.s([(w / 2 - 35, -h - 110), (w / 2 - 35, -h - 180)], 3); sc.s([(w / 2 - 35, -h - 180), (w / 2 + 15, -h - 165), (w / 2 - 35, -h - 150)], 3, RED)

def coroa(sc, w=200):
    h = w * .5
    p = [(-w / 2, 0), (-w / 2, -h), (-w / 4, -h * .45), (0, -h * 1.1), (w / 4, -h * .45), (w / 2, -h), (w / 2, 0), (-w / 2, 0)]
    sc.s(p, 5); sc.fill(p, RED, 120)
    for x in (-w / 2, 0, w / 2):
        sc.s(circle(x, -h * (1.1 if x == 0 else 1) - 10, 8, 12), 3)

def piramide(sc, w=360):
    h = w * .62
    sc.s([(-w / 2, 0), (0, -h), (w / 2, 0), (-w / 2, 0)], 4)
    sc.s([(0, -h), (w * .15, 0)], 3)
    for k in range(1, 6):
        y = -h * k / 6
        x = w / 2 * (1 - k / 6)
        sc.s([(-x, y), (x * .3, y)], 2)

def templo(sc, w=360, h=240, colunas=6):
    sc.s([(-w / 2 - 20, -h), (0, -h - 80), (w / 2 + 20, -h), (-w / 2 - 20, -h)], 4)
    sc.s(rect(-w / 2 - 10, -h, w + 20, 20), 3)
    for k in range(colunas):
        x = -w / 2 + 20 + k * (w - 40) / (colunas - 1)
        sc.s([(x - 10, -h + 20), (x - 10, -20)], 3); sc.s([(x + 10, -h + 20), (x + 10, -20)], 3)
    sc.s(rect(-w / 2 - 25, -20, w + 50, 20), 4)

def arvore(sc, h=220):
    sc.s([(-8, 0), (-6, -h * .45)], 4); sc.s([(8, 0), (6, -h * .45)], 4)
    sc.s(bez((-6, -h * .45), (-h * .45, -h * .5), (-h * .35, -h * 1.05), (0, -h), 20) + bez((0, -h), (h * .35, -h * 1.05), (h * .45, -h * .5), (6, -h * .45), 20), 4)

def montanhas(sc, w=600):
    sc.s([(-w / 2, 0), (-w * .2, -w * .45), (0, -w * .2), (w * .18, -w * .38), (w / 2, 0)], 4)
    sc.s([(-w * .28, -w * .34), (-w * .2, -w * .45), (-w * .12, -w * .34)], 3)

def sol(sc, r=70):
    sc.s(circle(0, 0, r, 40), 5)
    for a in range(0, 360, 30):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        sc.s([(c * r * 1.3, s * r * 1.3), (c * r * 1.75, s * r * 1.75)], 4)

def lua(sc, r=70):
    sc.s(arc(0, 0, r, r, 60, 300, 40) + bez((r * .5, -r * .87), (-r * .1, -r * .5), (-r * .1, r * .5), (r * .5, r * .87), 20), 5)

def nuvem(sc, w=220):
    sc.s(arc(-w * .25, 0, w * .22, w * .2, 90, 270, 16) + arc(0, -w * .1, w * .25, w * .25, 180, 360, 20) + arc(w * .27, 0, w * .2, w * .2, 270, 450, 16) + [(-w * .25, w * .2)], 4)

def onda(sc, w=900, h=700, cor=GOO):
    """Onda gigante quebrando para a direita; origem = base esquerda."""
    back = bez((0, 0), (w * .22, -h * .2), (w * .3, -h * .87), (w * .6, -h), 40)
    lip = bez((w * .6, -h), (w * .76, -h * 1.03), (w * .88, -h * .9), (w * .87, -h * .75), 24) + bez((w * .87, -h * .75), (w * .86, -h * .65), (w * .79, -h * .64), (w * .78, -h * .72), 14)
    front = bez((w * .77, -h * .76), (w * .7, -h * .55), (w * .78, -h * .18), (w, 0), 30)
    sc.s(back, 6); sc.s(lip, 6); sc.s(front, 5)
    sc.fill(back + lip + front + [(0, 0)], cor, 175)

def navio(sc, w=360):
    h = w * .22
    sc.s([(-w / 2, -h), (-w * .38, 0), (w * .38, 0), (w / 2, -h), (-w / 2, -h)], 5)
    for k in range(3):
        sc.s(circle(-w * .2 + k * w * .2, -h * .5, 7, 12), 3)
    for x, mh in ((-w * .18, w * .75), (w * .12, w * .9)):
        sc.s([(x, -h), (x, -h - mh)], 4)
        sc.s(bez((x - w * .02, -h - mh * .92), (x + w * .16, -h - mh * .75), (x + w * .16, -h - mh * .35), (x - w * .02, -h - mh * .2), 16) + [(x - w * .02, -h - mh * .92)], 4)
    sc.s([(w * .12, -h - w * .9), (w * .12 + 40, -h - w * .86), (w * .12, -h - w * .82)], 3, RED)

def agua(sc, w=800, linhas=2):
    for k in range(linhas):
        sc.s(wavy(-w / 2, w / 2, k * 28, 5, 60), 2)

def tanque_cilindro(sc, w=300, h=460, aneis=4):
    rx, ry = w / 2, w * .11
    sc.s(arc(0, -h, rx, ry, 0, 360, 60), 4)
    sc.s([(-rx, -h), (-rx, 0)], 4); sc.s([(rx, -h), (rx, 0)], 4)
    sc.s(arc(0, 0, rx, ry, 0, 180, 40), 4)
    for k in range(1, aneis + 1):
        sc.s(arc(0, -h * k / (aneis + 1), rx, ry, 10, 170, 30), 2)
    sc.s([(-rx, -h), (0, -h - 70), (rx, -h)], 4)

def carroca(sc, w=260):
    sc.s(rect(-w / 2, -w * .55, w, w * .3), 4)
    for x in (-w * .3, w * .3):
        sc.s(circle(x, -w * .18, w * .18, 30), 4)
        for a in range(0, 180, 45):
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            sc.s([(x + c * w * .18, -w * .18 + s * w * .18), (x - c * w * .18, -w * .18 - s * w * .18)], 2)
    sc.s([(w / 2, -w * .45), (w * .85, -w * .3)], 4)

def canhao(sc, w=260):
    sc.s([(-w * .45, -w * .38), (w * .45, -w * .52), (w * .47, -w * .42), (-w * .4, -w * .26), (-w * .45, -w * .38)], 5)
    sc.s(circle(-w * .1, -w * .18, w * .18, 30), 4)
    sc.s([(-w * .45, 0), (w * .3, 0)], 3)

def espada(sc, h=300):
    sc.s([(-10, -h * .2), (0, -h), (10, -h * .2), (-10, -h * .2)], 4)
    sc.s([(-h * .18, -h * .2), (h * .18, -h * .2)], 6)
    sc.s([(0, -h * .2), (0, 0)], 7); sc.s(circle(0, 8, 10, 14), 4)

def escudo(sc, w=200):
    p = [(-w / 2, -w), (w / 2, -w), (w / 2, -w * .45), (0, 0), (-w / 2, -w * .45), (-w / 2, -w)]
    sc.s(p, 5); sc.s([(0, -w), (0, -w * .05)], 3, RED); sc.s([(-w / 2, -w * .62), (w / 2, -w * .62)], 3, RED)

def pergaminho(sc, w=320, h=220, linhas=5):
    sc.s(rect(-w / 2, -h, w, h), 4)
    sc.s(arc(-w / 2, -h / 2, 18, h / 2, 90, 270, 20), 4); sc.s(arc(w / 2, -h / 2, 18, h / 2, -90, 90, 20), 4)
    for k in range(linhas):
        y = -h + 35 + k * (h - 60) / max(1, linhas - 1)
        sc.s(wavy(-w / 2 + 30, w / 2 - 30 - (60 if k == linhas - 1 else 0), y, 2, 30), 2)

def livro(sc, w=300):
    h = w * .6
    sc.s(bez((0, -h * .1), (-w * .2, -h * .2), (-w * .4, -h * .15), (-w / 2, -h * .05), 12) + [(-w / 2, -h)] + bez((-w / 2, -h), (-w * .4, -h * 1.1), (-w * .2, -h * 1.15), (0, -h), 12) + [(0, -h * .1)], 4)
    sc.s(bez((0, -h * .1), (w * .2, -h * .2), (w * .4, -h * .15), (w / 2, -h * .05), 12) + [(w / 2, -h)] + bez((w / 2, -h), (w * .4, -h * 1.1), (w * .2, -h * 1.15), (0, -h), 12), 4)
    for k in range(4):
        y = -h * .85 + k * h * .18
        sc.s([(-w * .42, y), (-w * .08, y - 6)], 2); sc.s([(w * .08, y - 6), (w * .42, y)], 2)

def ampulheta(sc, h=300):
    w = h * .55
    sc.s([(-w / 2, -h), (w / 2, -h)], 5); sc.s([(-w / 2, 0), (w / 2, 0)], 5)
    sc.s(bez((-w * .42, -h), (-w * .42, -h * .6), (-8, -h * .55), (-8, -h / 2), 14) + bez((-8, -h / 2), (-8, -h * .45), (-w * .42, -h * .4), (-w * .42, 0), 14), 4)
    sc.s(bez((w * .42, -h), (w * .42, -h * .6), (8, -h * .55), (8, -h / 2), 14) + bez((8, -h / 2), (8, -h * .45), (w * .42, -h * .4), (w * .42, 0), 14), 4)
    p = [(-w * .3, -8), (0, -h * .2), (w * .3, -8)]
    sc.s(p, 3, RED); sc.fill(p + [(-w * .3, -8)], RED, 200)
    sc.s([(0, -h * .48), (0, -h * .2)], 2, RED)

def bussola(sc, r=150):
    sc.s(circle(0, 0, r, 50), 4); sc.s(circle(0, 0, r * .8, 50), 2)
    sc.s([(0, -r * 1.2), (r * .15, -r * .15), (r * 1.2, 0), (r * .15, r * .15), (0, r * 1.2), (-r * .15, r * .15), (-r * 1.2, 0), (-r * .15, -r * .15), (0, -r * 1.2)], 4)
    sc.s([(0, -r * 1.2), (r * .15, -r * .15), (0, 0), (0, -r * 1.2)], 3, RED)

def globo(sc, r=180):
    sc.s(circle(0, 0, r, 50), 5)
    for k in (-.6, 0, .6):
        sc.s(arc(0, r * k * .9, r * math.sqrt(1 - (k * .9) ** 2), r * .12, 0, 180, 30), 2)
    sc.s(arc(0, 0, r * .45, r, -90, 90, 30), 2); sc.s(arc(0, 0, r * .45, r, 90, 270, 30), 2)

def mapa_moldura(sc, w=700, h=440):
    """Folha de mapa antigo com rosa dos ventos no canto; origem = centro."""
    sc.s(rect(-w / 2, -h / 2, w, h), 4); sc.s(rect(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28), 2)
    with sc.at(w / 2 - 80, h / 2 - 80, .35):
        bussola(sc, 150)

def costa(sc, pts):
    """Linha de costa com hachuras do lado do mar (pts em coordenadas locais)."""
    sc.s(pts, 4)
    for (x0, y0), (x1, y1) in list(zip(pts, pts[1:]))[::2]:
        sc.s([(x0 + 6, y0 + 10), (x0 + 22, y0 + 22)], 2)

def seta(sc, x0, y0, x1, y1, cor=RED, w=4):
    sc.s([(x0, y0), (x1, y1)], w, cor)
    a = math.atan2(y1 - y0, x1 - x0)
    for d in (2.6, -2.6):
        sc.s([(x1, y1), (x1 + 26 * math.cos(a + d), y1 + 26 * math.sin(a + d))], w, cor)

def regua(sc, x, y0, y1, cor=RED):
    """Seta dupla de medida vertical."""
    sc.s([(x, y0), (x, y1)], 4, cor)
    sc.s([(x - 15, y0 + 25), (x, y0), (x + 15, y0 + 25)], 4, cor)
    sc.s([(x - 15, y1 - 25), (x, y1), (x + 15, y1 - 25)], 4, cor)

def vela(sc, h=200):
    sc.s(rect(-22, -h, 44, h), 4)
    chama = bez((0, -h - 10), (-26, -h - 40), (-6, -h - 70), (0, -h - 95), 14) + bez((0, -h - 95), (8, -h - 70), (26, -h - 40), (0, -h - 10), 14)
    sc.s(chama, 3, RED); sc.fill(chama, RED, 150)

def tumulo(sc, w=140):
    p = [(-w / 2, 0), (-w / 2, -w * .9)] + arc(0, -w * .9, w / 2, w / 2, 180, 360, 20) + [(w / 2, 0)]
    sc.s(p, 4); sc.s([(-w * .2, -w * .9), (w * .2, -w * .9)], 3); sc.s([(0, -w * 1.15), (0, -w * .55)], 3)

def relogio(sc, r=120, h=10, m=10):
    sc.s(circle(0, 0, r, 50), 5)
    for k in range(12):
        a = math.radians(k * 30)
        sc.s([(math.sin(a) * r * .82, -math.cos(a) * r * .82), (math.sin(a) * r * .95, -math.cos(a) * r * .95)], 3)
    ah, am = math.radians((h % 12) * 30 + m * .5), math.radians(m * 6)
    sc.s([(0, 0), (math.sin(ah) * r * .5, -math.cos(ah) * r * .5)], 6)
    sc.s([(0, 0), (math.sin(am) * r * .75, -math.cos(am) * r * .75)], 4, RED)

def aviao(sc, w=360):
    sc.s(bez((-w / 2, 0), (-w * .3, -w * .08), (w * .3, -w * .08), (w / 2, 0), 20) + bez((w / 2, 0), (w * .3, w * .06), (-w * .3, w * .06), (-w / 2, 0), 20), 4)
    sc.s([(-w * .05, -w * .04), (w * .1, -w * .3), (w * .2, -w * .3), (w * .12, -w * .02)], 4)
    sc.s([(-w * .05, w * .03), (w * .1, w * .25), (w * .2, w * .25), (w * .12, w * .03)], 4)
    sc.s([(-w * .45, -w * .02), (-w * .5, -w * .15), (-w * .42, -w * .15), (-w * .38, -w * .04)], 4)

def tanque_guerra(sc, w=360):
    sc.s([(-w / 2, -w * .1), (w / 2, -w * .1)] + arc(w / 2 - w * .1, 0, w * .1, w * .1, -90, 90, 10) + [(-w / 2 + w * .1, w * .1)] + arc(-w / 2 + w * .1, 0, w * .1, w * .1, 90, 270, 10), 4)
    for k in range(6):
        sc.s(circle(-w * .38 + k * w * .152, 0, w * .05, 12), 3)
    sc.s(rect(-w * .38, -w * .28, w * .7, w * .18), 4)
    sc.s(rect(-w * .18, -w * .42, w * .34, w * .14), 4)
    sc.s([(w * .16, -w * .36), (w * .62, -w * .38)], 6)

def multidao(sc, w=600, n=9, h=120):
    for k in range(n):
        x = -w / 2 + k * w / (n - 1)
        hh = h * (0.85 + 0.15 * math.sin(k * 1.7))
        sc.s(circle(x, -hh, hh * .14, 16), 3)
        sc.s(arc(x, -hh * .25, hh * .22, hh * .62, 180, 360, 16), 3)

def chao(sc, x0, x1, y=0):
    sc.s(wavy(x0, x1, y, 2, 180), 4)

def penapena_logo(sc, s=1.0):
    """Logo do canal: pena de nanquim com gota vermelha (origem = ponta da pena)."""
    nib = [(0, 0), (-60, -90), (-90, -180), (-90, -270), (0, -400), (90, -270), (90, -180), (60, -90), (0, 0)]
    sc.s(nib, 6); sc.fill(nib, INK, 255)
    sc.s([(0, -230), (0, -15)], 5, PAPER)
    drop = bez((0, 40), (-25, 75), (-35, 95), (-25, 115), 12) + bez((-25, 115), (-12, 135), (12, 135), (25, 115), 12) + bez((25, 115), (35, 95), (25, 75), (0, 40), 12)
    sc.s(drop, 4, RED); sc.fill(drop, RED, 255)

def chamas(sc, w=300, h=260, preencher=True):
    """Labaredas com várias línguas de fogo curvas (origem = base central)."""
    import random as _r
    rnd = _r.Random(int(w * 7 + h))
    n = max(3, int(w / 140))
    tw = w / n
    pts = [(-w / 2, 0)]
    for k in range(n):
        x0 = -w / 2 + k * tw
        top = -h * rnd.uniform(0.55, 1.0)
        lean = rnd.uniform(-0.35, 0.35) * tw
        base_y = 0 if k == 0 else -h * rnd.uniform(0.12, 0.28)
        tip = (x0 + tw * .5 + lean, top)
        pts += bez((x0, base_y), (x0 - tw * .2, top * .55), (x0 + tw * .15, top * .8), tip, 14)[1:]
        nxt = 0 if k == n - 1 else -h * rnd.uniform(0.12, 0.28)
        pts += bez(tip, (x0 + tw * .75, top * .75), (x0 + tw * 1.2, top * .4), (x0 + tw, nxt), 14)[1:]
    sc.s(pts + [(-w / 2, 0)], 4, RED)
    if preencher:
        sc.fill(pts, RED, 85)
    for k in range(n):
        x = -w / 2 + (k + .5) * tw
        hh = h * rnd.uniform(0.3, 0.5)
        inner = bez((x - tw * .25, 0), (x - tw * .35, -hh * .55), (x - tw * .05, -hh * .8), (x + tw * .05, -hh), 10) + bez((x + tw * .05, -hh), (x + tw * .3, -hh * .7), (x + tw * .35, -hh * .3), (x + tw * .22, 0), 10)
        sc.s(inner, 3, RED)

def fumaca(sc, h=300):
    for k in range(3):
        x = k * 30 - 30
        sc.s([(x + 22 * math.sin(y / 40 + k), y) for y in range(0, -h, -8)], 3)

def balde(sc, w=160):
    h = w * 1.0
    sc.s([(-w / 2, -h), (-w * .38, 0), (w * .38, 0), (w / 2, -h)], 5)
    sc.s(arc(0, -h, w / 2, w * .12, 0, 360, 40), 4)
    for y in (-h * .3, -h * .7):
        sc.s(arc(0, y, w * (.38 + .12 * (-y / h)), w * .1, 10, 170, 24), 3)
    for x in (-w * .15, w * .15):
        sc.s([(x, -h + 5), (x * .85, -8)], 2)
    sc.s(arc(0, -h, w * .55, w * .55, 180, 360, 30), 3)

def jornal(sc, w=300, h=380, manchete='EXTRA'):
    sc.s(rect(-w / 2, -h, w, h), 4)
    sc.s([(-w / 2 + 15, -h + 70), (w / 2 - 15, -h + 70)], 3)
    sc.text(manchete, 'sc', int(w * .17), (0, -h + 42))
    for k in range(8):
        y = -h + 100 + k * 30
        sc.s([(-w / 2 + 20, y), (-6, y)], 2); sc.s([(6, y), (w / 2 - 20, y)], 2)

def cartola(sc, w=120):
    sc.s([(-w * .7, 0), (w * .7, 0)], 5)
    sc.s([(-w * .45, 0), (-w * .42, -w * .9), (w * .42, -w * .9), (w * .45, 0)], 4)
    sc.s([(-w * .44, -w * .18), (w * .44, -w * .18)], 4, RED)

def pedra_inscrita(sc, w=420, h=560):
    """Estela quebrada com três faixas de escrita (hieróglifos, demótico, grego); origem = base central."""
    p = [(-w / 2, 0), (-w / 2, -h * .78), (-w * .3, -h * .9), (-w * .05, -h), (w * .2, -h * .93), (w / 2, -h * .8), (w / 2, 0), (-w / 2, 0)]
    sc.s(p, 6); sc.fill(p, (80, 72, 66), 110)
    top, mid, low = -h * .74, -h * .48, -h * .22
    for y in (mid + h * .06, low + h * .06):
        sc.s([(-w / 2 + 10, y), (w / 2 - 10, y)], 2)
    for r in range(3):
        y = top + r * 34
        for k in range(7):
            x = -w / 2 + 40 + k * (w - 80) / 6
            g = (r + k) % 4
            if g == 0: sc.s(circle(x, y, 9, 12), 2)
            elif g == 1: sc.s([(x - 9, y + 9), (x, y - 9), (x + 9, y + 9)], 2)
            elif g == 2: sc.s(bez((x - 10, y), (x - 4, y - 14), (x + 4, y + 14), (x + 10, y), 8), 2)
            else: sc.s([(x, y - 10), (x, y + 10)], 2); sc.s([(x - 7, y - 4), (x + 7, y - 4)], 2)
    for r in range(4):
        sc.s(wavy(-w / 2 + 30, w / 2 - 30, mid + 20 + r * 26, 4, 14), 2)
    for r in range(4):
        y = low + 25 + r * 26
        for k in range(14):
            x = -w / 2 + 34 + k * (w - 68) / 13
            sc.s([(x - 6, y + 7), (x, y - 7), (x + 6, y + 7)] if k % 3 == 0 else ([(x - 6, y - 7), (x + 6, y - 7), (x, y + 7)] if k % 3 == 1 else [(x, y - 7), (x, y + 7)]), 2)

def muralha(sc, w=900, amp=120):
    """Muralha serpenteando sobre morros, com torres (origem = esquerda, na base)."""
    pts = [(x, -amp * (0.5 + 0.5 * math.sin(x / w * 7.5))) for x in range(0, int(w) + 1, 10)]
    sc.s([(x, y + 40) for x, y in pts], 3)
    sc.s(pts, 5)
    for k in range(0, len(pts) - 2, 3):
        x, y = pts[k]
        sc.s([(x, y), (x, y - 14), (x + 12, y - 14), (x + 12, y)], 2)
    for k in (8, 40, 72):
        if k < len(pts):
            x, y = pts[k]
            sc.s(rect(x - 22, y - 70, 44, 70), 4)
            sc.s([(x - 22, y - 70), (x, y - 100), (x + 22, y - 70)], 4)

def capsula(sc, w=200):
    """Cápsula espacial simples com janela."""
    sc.s([(-w * .5, 0), (-w * .25, -w * .9), (w * .25, -w * .9), (w * .5, 0), (-w * .5, 0)], 5)
    sc.s(circle(0, -w * .45, w * .14, 24), 4)
    sc.s([(-w * .25, -w * .9), (-w * .1, -w * 1.05), (w * .1, -w * 1.05), (w * .25, -w * .9)], 4)
    sc.s([(-w * .45, 0), (-w * .55, w * .2), (w * .55, w * .2), (w * .45, 0)], 4)

def terra_arco(sc, w=1000, h=220):
    """Curvatura da Terra vista da órbita (origem = centro do arco)."""
    sc.s(arc(0, h * 3.5, w * .75, h * 4, 200, 340, 60), 5)
    sc.s(arc(0, h * 3.5 + 18, w * .75, h * 4, 205, 335, 60), 2)

def termometro(sc, h=320, nivel=0.5):
    w = h * .16
    sc.s(arc(0, -w * .6, w * .6, w * .6, -60, 240, 24), 4)
    sc.s([(-w * .3, -w * 1.1), (-w * .3, -h), ], 4); sc.s([(w * .3, -w * 1.1), (w * .3, -h)], 4)
    sc.s(arc(0, -h, w * .3, w * .3, 180, 360, 10), 4)
    sc.fill(circle(0, -w * .6, w * .5, 20), RED, 230)
    top = -w * 1.1 - (h - w * 1.1) * nivel
    sc.fill(rect(-w * .15, top, w * .3, -w * 1.1 - top + 4), RED, 230)
    for k in range(5):
        y = -w * 1.4 - k * (h - w * 1.6) / 5
        sc.s([(w * .3, y), (w * .55, y)], 2)

def telefone_antigo(sc, s=1.0):
    sc.s(rect(-60 * s, -120 * s, 120 * s, 120 * s), 4)
    sc.s(circle(0, -60 * s, 30 * s, 20), 3)
    sc.s(bez((-90 * s, -150 * s), (-60 * s, -190 * s), (60 * s, -190 * s), (90 * s, -150 * s), 16), 7)
    sc.s([(60 * s, -60 * s), (110 * s, -40 * s), (100 * s, 0)], 3)

def dinamite(sc, s=1.0):
    for k in range(3):
        x = (k - 1) * 34 * s
        sc.s(rect(x - 15 * s, -150 * s, 30 * s, 150 * s), 4, RED); sc.fill(rect(x - 15 * s, -150 * s, 30 * s, 150 * s), RED, 170)
    sc.s([(-60 * s, -90 * s), (60 * s, -90 * s)], 4)
    sc.s(bez((0, -150 * s), (10 * s, -190 * s), (40 * s, -180 * s), (50 * s, -215 * s), 10), 3)

def balanca(sc, w=300):
    sc.s([(0, 0), (0, -w)], 5); sc.s([(-w * .3, 0), (w * .3, 0)], 6)
    sc.s([(-w * .5, -w * .85), (w * .5, -w * .95)], 5); sc.s(circle(0, -w * .9, 10, 10), 4)
    for x, y in ((-w * .5, -w * .85), (w * .5, -w * .95)):
        sc.s([(x, y), (x - w * .12, y + w * .3)], 2); sc.s([(x, y), (x + w * .12, y + w * .3)], 2)
        sc.s(arc(x, y + w * .3, w * .14, w * .05, 0, 180, 12) + [(x - w * .14, y + w * .3)], 4)

def martelo_juiz(sc, s=1.0):
    sc.s([(-80 * s, -10 * s), (60 * s, -110 * s)], 7)
    sc.s([(30 * s, -150 * s), (110 * s, -60 * s)], 2)
    sc.s(rect(-10 * s, -6 * s, 140 * s, 24 * s), 4)

def garrafa(sc, h=220, x_vermelho=False):
    w = h * .3
    p = [(-w / 2, 0), (-w / 2, -h * .55)] + bez((-w / 2, -h * .55), (-w / 2, -h * .7), (-w * .18, -h * .72), (-w * .18, -h * .8), 8) + [(-w * .18, -h), (w * .18, -h), (w * .18, -h * .8)] + bez((w * .18, -h * .8), (w * .18, -h * .72), (w / 2, -h * .7), (w / 2, -h * .55), 8) + [(w / 2, 0), (-w / 2, 0)]
    sc.s(p, 4); sc.s(rect(-w * .4, -h * .45, w * .8, h * .22), 2)
    if x_vermelho:
        sc.s([(-w, -h * 1.05), (w, h * .05)], 7, RED); sc.s([(w, -h * 1.05), (-w, h * .05)], 7, RED)

def placa(sc, w=220, h=130):
    sc.s([(0, 0), (0, -h * .9)], 5); sc.s(rect(-w / 2, -h * .9 - h, w, h), 4)
    for k in range(3):
        y = -h * 1.6 + k * h * .25
        sc.s([(-w * .38, y), (w * .38 - (40 if k == 2 else 0), y)], 2)

def campo_beisebol(sc, w=500):
    sc.s([(0, 0), (-w / 2, -w * .35), (0, -w * .7), (w / 2, -w * .35), (0, 0)], 4)
    sc.s(arc(0, -w * .3, w * .85, w * .65, 205, 335, 30), 3)
    for x, y in ((0, 0), (-w / 2, -w * .35), (0, -w * .7), (w / 2, -w * .35)):
        sc.s(rect(x - 10, y - 10, 20, 20), 3)

def calendario(sc, w=240, texto='4 MESES'):
    h = w * 1.05
    sc.s(rect(-w / 2, -h, w, h), 4); sc.s(rect(-w / 2, -h, w, h * .25), 4)
    sc.fill(rect(-w / 2, -h, w, h * .25), RED, 200)
    for x in (-w * .25, w * .25):
        sc.s([(x, -h - 20), (x, -h + 15)], 5)
    sc.text(texto, 'mao', int(w * .2), (0, -h * .45))

def pa(sc, h=260):
    sc.s([(0, -h), (0, -h * .3)], 5); sc.s([(-20, -h), (20, -h)], 5)
    p = [(-h * .14, -h * .3), (h * .14, -h * .3), (h * .12, -h * .05), (0, 0), (-h * .12, -h * .05), (-h * .14, -h * .3)]
    sc.s(p, 4)

def trem_elevado(sc, w=900, h=280, torto=False):
    """Trilho elevado sobre colunas (origem = esquerda, no chão)."""
    top = -h
    if torto:
        sc.s([(0, top), (w * .45, top), (w * .55, top + h * .35), (w, top + h * .1)], 6)
        sc.s([(0, top + 30), (w * .45, top + 30), (w * .55, top + h * .35 + 30), (w, top + h * .1 + 30)], 4)
    else:
        sc.s([(0, top), (w, top)], 6); sc.s([(0, top + 30), (w, top + 30)], 4)
    for k in range(5):
        x = w * (0.08 + k * 0.21)
        lean = (40 if torto and k == 2 else 0)
        sc.s([(x, top + 30 + (h * .3 if torto and 2 <= k <= 3 else 0)), (x + lean, 0)], 5)
        sc.s([(x - 25, top + 30 + (h * .3 if torto and 2 <= k <= 3 else 0)), (x, top + 75 + (h * .3 if torto and 2 <= k <= 3 else 0))], 2)

def caminhao(sc, w=300, inclinado=0):
    h = w * .4
    a = math.radians(inclinado)
    R = lambda x, y: (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a))
    for poly in ([(-w / 2, -h * .3), (w * .15, -h * .3), (w * .15, -h), (-w / 2, -h), (-w / 2, -h * .3)],
                 [(w * .15, -h * .3), (w / 2, -h * .3), (w / 2, -h * .7), (w * .35, -h * .9), (w * .15, -h * .9)]):
        sc.s([R(x, y) for x, y in poly], 4)
    for x in (-w * .3, w * .3):
        cx, cy = R(x, -h * .15)
        sc.s(circle(cx, cy, h * .17, 16), 4)

def barco_bombeiro(sc, w=360):
    h = w * .2
    sc.s([(-w / 2, -h), (-w * .4, 0), (w * .4, 0), (w / 2, -h), (-w / 2, -h)], 5)
    sc.s(rect(-w * .25, -h * 2.2, w * .35, h * 1.2), 4)
    sc.s([(w * .2, -h), (w * .2, -h * 2.4), (w * .4, -h * 2.8)], 5, RED)
    for k in range(4):
        sc.s(bez((w * .4, -h * 2.8), (w * .6 + k * 20, -h * 4), (w * .85 + k * 30, -h * 3), (w + k * 40, -h * 1.6), 14), 2)

def tanque_aberto(sc, w=420, h=520):
    """Tanque estourado: chapas abertas para os lados (origem = base central)."""
    for s_ in (-1, 1):
        sc.s([(s_ * w * .5, 0), (s_ * w * .55, -h * .55), (s_ * w * .8, -h * .9), (s_ * w * .95, -h * .7)], 5)
        sc.s([(s_ * w * .2, 0), (s_ * w * .12, -h * .4), (s_ * w * .3, -h * .75)], 4)
    sc.s(arc(0, 0, w * .5, w * .1, 0, 180, 30), 4)
    for k in range(6):
        a = math.radians(-160 + k * 28)
        sc.s([(math.cos(a) * w * .7, -h * .5 + math.sin(a) * h * .6), (math.cos(a) * w * .9, -h * .5 + math.sin(a) * h * .75)], 3)

def tanque_pintado(sc, w=300, h=460):
    """Tanque com tinta marrom (para esconder vazamentos)."""
    tanque_cilindro(sc, w, h)
    sc.fill([(-w / 2, -h), (w / 2, -h), (w / 2, 0), (-w / 2, 0)], GOO, 150)

def ponte_suspensa(sc, w=1200, h=360):
    """Ponte pênsil (origem = extremidade esquerda, no nível da água)."""
    deck = -h * .35
    sc.s([(0, deck), (w, deck)], 6); sc.s([(0, deck + 18), (w, deck + 18)], 3)
    for x in (w * .25, w * .75):
        sc.s(rect(x - 18, -h, 36, h), 4)
        sc.s([(x - 18, -h * .75), (x + 18, -h * .75)], 3)
    cable = bez((0, deck), (w * .12, -h * .6), (w * .2, -h * .95), (w * .25, -h), 12) + bez((w * .25, -h), (w * .42, -h * .3), (w * .58, -h * .3), (w * .75, -h), 20) + bez((w * .75, -h), (w * .8, -h * .95), (w * .88, -h * .6), (w, deck), 12)
    sc.s(cable, 3)
    for k in range(1, 24):
        x = w * k / 24
        sc.s([(x, deck), (x, deck - 30 - 80 * abs(math.sin(k / 24 * math.pi * 2)))], 1)

def nota_dinheiro(sc, w=340, texto='50 CENTS', topo='NORTON I'):
    h = w * .45
    sc.s(rect(-w / 2, -h, w, h), 4); sc.s(rect(-w / 2 + 14, -h + 14, w - 28, h - 28), 2)
    sc.s(circle(0, -h / 2, h * .26, 20), 3)
    sc.text(topo, 'mao', int(h * .16), (0, -h * .82))
    sc.text(texto, 'mao', int(h * .17), (0, -h * .16), RED)

def emu(sc, h=300, flip=False, olhar='normal', correndo=False):
    """Emu (ave australiana) com os pés em (0, 0). olhar: 'normal' | 'bravo' | 'debochado'. flip = olha para a esquerda."""
    f = -1 if flip else 1
    P = lambda x, y: (f * x, y)
    corpo = [P(*p) for p in arc(-h * .05, -h * .55, h * .3, h * .17, 0, 360, 40)]
    sc.fill(corpo, (70, 55, 48), 210); sc.s(corpo, 4)
    for k in range(7):  # penas desgrenhadas
        x = -h * .28 + k * h * .07
        sc.s([P(x, -h * .45), P(x - h * .03, -h * .36)], 3)
    sc.s([P(*p) for p in bez((h * .17, -h * .62), (h * .24, -h * .75), (h * .16, -h * .85), (h * .22, -h * .96), 14)], 5)
    hx, hy, r = h * .23, -h * .98, h * .055
    sc.fill([P(*p) for p in circle(hx, hy, r, 20)], PAPER, 255); sc.s([P(*p) for p in circle(hx, hy, r, 20)], 4)
    sc.s([P(hx + r * .8, hy - r * .1), P(hx + r * 2.6, hy + r * .25), P(hx + r * .8, hy + r * .5)], 4)
    ex, ey = hx + r * .25, hy - r * .15
    sc.s([P(*p) for p in circle(ex, ey, r * .38, 10)], 3); sc.fill([P(*p) for p in circle(ex + r * .1, ey, r * .17, 8)], INK, 255)
    if olhar == 'bravo':
        sc.s([P(ex - r * .6, ey - r * .75), P(ex + r * .6, ey - r * .35)], 4)
    elif olhar == 'debochado':
        sc.s([P(ex - r * .5, ey - r * .25), P(ex + r * .5, ey - r * .25)], 4)
    if correndo:
        sc.s([P(-h * .05, -h * .42), P(-h * .2, -h * .2), P(-h * .32, -h * .1)], 4)
        sc.s([P(h * .05, -h * .42), P(h * .12, -h * .2), P(h * .06, 0), P(h * .14, 0)], 4)
        for k in range(3):
            sc.s([P(-h * .42 - k * 12, -h * .6 + k * h * .1), P(-h * .65 - k * 12, -h * .6 + k * h * .1)], 3)
    else:
        for s_ in (-1, 1):
            sc.s([P(s_ * h * .06, -h * .42), P(s_ * h * .08 - h * .03, -h * .2), P(s_ * h * .06, 0)], 4)
            sc.s([P(s_ * h * .06, 0), P(s_ * h * .06 + h * .07, 0)], 3)

def metralhadora(sc, w=320):
    """Metralhadora Lewis num bipé (origem = chão, no centro)."""
    y = -w * .32
    sc.s(rect(-w * .3, y - w * .06, w * .62, w * .12), 4)          # cano com radiador
    for k in range(6):
        sc.s([(-w * .25 + k * w * .1, y - w * .06), (-w * .25 + k * w * .1, y + w * .06)], 2)
    sc.s([(w * .32, y), (w * .5, y)], 5)
    sc.s(arc(-w * .05, y - w * .09, w * .16, w * .04, 0, 360, 24), 4)   # carregador de prato
    sc.s([(-w * .3, y), (-w * .5, y + w * .08), (-w * .5, y - w * .02), (-w * .3, y - w * .04)], 4)   # coronha
    sc.s([(w * .2, y + w * .06), (w * .08, 0)], 4); sc.s([(w * .2, y + w * .06), (w * .32, 0)], 4)

def satelite(sc, w=300):
    """Satélite com painéis solares (origem = centro)."""
    sc.s(rect(-w * .12, -w * .12, w * .24, w * .24), 4)
    for s_ in (-1, 1):
        x0 = s_ * w * .14
        x1 = s_ * w * .5
        sc.s([(x0, 0), (s_ * w * .2, 0)], 3)
        sc.s(rect(min(s_ * w * .2, x1), -w * .09, abs(x1 - s_ * w * .2), w * .18), 3)
        for k in range(1, 4):
            xx = s_ * w * .2 + (x1 - s_ * w * .2) * k / 4
            sc.s([(xx, -w * .09), (xx, w * .09)], 1)
    sc.s([(0, w * .12), (0, w * .22)], 3); sc.s(arc(0, w * .25, w * .07, w * .03, 0, 180, 10), 3)

def missil(sc, h=300, cor=INK):
    """Míssil em pé (origem = base)."""
    w = h * .12
    sc.s([(-w / 2, 0), (-w / 2, -h * .75), (0, -h), (w / 2, -h * .75), (w / 2, 0), (-w / 2, 0)], 4, cor)
    for s_ in (-1, 1):
        sc.s([(s_ * w / 2, -h * .2), (s_ * w * 1.2, 0), (s_ * w / 2, 0)], 4, cor)

def tela_radar(sc, w=420, pontos=(), texto=None):
    """Monitor com radar circular; pontos = [(dx, dy) relativos ao centro] em vermelho. Origem = base."""
    h = w * .8
    sc.s(rect(-w / 2, -h, w, h), 5); sc.s(rect(-w / 2 + 16, -h + 16, w - 32, h - 32), 2)
    cx, cy, r = 0, -h / 2, h * .36
    for k in (1, .66, .33):
        sc.s(circle(cx, cy, r * k, 36), 2)
    sc.s([(cx - r, cy), (cx + r, cy)], 1); sc.s([(cx, cy - r), (cx, cy + r)], 1)
    sc.s([(cx, cy), (cx + r * .7, cy - r * .7)], 3)
    for dx, dy in pontos:
        sc.s(circle(cx + dx * r, cy + dy * r, 9, 10), 4, RED); sc.fill(circle(cx + dx * r, cy + dy * r, 9, 10), RED, 255)
    sc.s([(-w * .15, 0), (-w * .2, w * .08)], 4); sc.s([(w * .15, 0), (w * .2, w * .08)], 4)
    if texto:
        sc.text(texto, 'mao', int(w * .11), (0, -h - w * .09), RED)

def poste_entalhado(sc, h=500, texto='CROATOAN', cor=RED):
    """Poste de madeira com palavra entalhada na vertical (origem = base)."""
    w = h * .16
    sc.s([(-w / 2, 0), (-w / 2, -h), (w / 2, -h - 10), (w / 2, 0)], 5)
    for s_ in (-1, 1):  # veios da madeira, só nas bordas
        sc.s([(s_ * w * .38, -h * .15), (s_ * w * .36, -h * .55)], 1)
    n = len(texto)
    for i, ch in enumerate(texto):
        sc.text(ch, 'mao', int(min(w * .8, h * .8 / n)), (0, -h * .9 + i * h * .82 / max(1, n - 1)), cor)

def palicada(sc, w=600, h=260):
    """Paliçada de troncos pontudos (origem = base central)."""
    n = max(4, int(w / 45))
    for k in range(n):
        x = -w / 2 + k * w / (n - 1)
        hh = h * (0.9 + 0.1 * math.sin(k * 2.1))
        sc.s([(x - 18, 0), (x - 18, -hh), (x, -hh - 30), (x + 18, -hh), (x + 18, 0)], 4)
    sc.s([(-w / 2, -h * .7), (w / 2, -h * .7)], 3)

def australia(sc, w=600, cor=INK):
    """Contorno simplificado da Austrália (origem = centro). Campion fica em (-w*.3, -w*.05)."""
    k = w / 600
    p = [(40, 170), (120, 110), (190, 120), (230, 60), (290, 80), (300, 40), (350, 30), (380, 90), (420, 30), (450, 10), (470, 90),
         (520, 150), (560, 200), (590, 280), (570, 350), (530, 410), (470, 450), (420, 440), (380, 400), (330, 380), (300, 340),
         (240, 330), (160, 360), (80, 380), (40, 350), (20, 280), (40, 170)]
    sc.s([((x - 300) * k, (y - 240) * k) for x, y in p], 4, cor)
    sc.s(circle((480 - 300) * k, (490 - 240) * k, 18 * k, 12), 3, cor)
