"""Curto — A onda de melaço de Boston (1919). Publicação: 01/12/2026 12:00 (estreia do canal)."""
import math
from tinta import Scene, RED, GOO, PAPER, bez, arc, circle, rect, wavy, desenhos as d, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Em 1919, uma onda de melaço matou 21 pessoas #shorts",
    descricao=("Em 15 de janeiro de 1919, um tanque com quase 9 milhões de litros de melaço se rompeu em Boston "
               "e uma onda de 7 metros varreu o bairro North End.\n\n#historia #curiosidades #boston"),
    tags=["história", "curiosidades históricas", "boston", "inundação de melaço", "fatos bizarros"],
)

def cenas():
    S = []
    a = Scene("Em mil novecentos e dezenove, uma onda de melaço matou vinte e uma pessoas em Boston.",
              "Em 1919, uma onda de *melaço* matou *21 pessoas* em Boston.")
    d.chao(a, 70, 1010, 1100)
    for x, w, h in ((160, 120, 280), (285, 90, 340), (410, 130, 220), (530, 80, 300)):
        with a.at(x, 1100): d.predio(a, w, h)
    a.s([(240, 760), (285, 640), (330, 760)], 4)
    with a.at(790, 1100): d.tanque_cilindro(a, 300, 460)
    with a.at(540, 1140): d.agua(a, 900)
    a.text("BOSTON, 1919", 'sc', 84, (540, 380))
    S.append(a)

    b = Scene("E não, isso não é piada.", "E não, isso *não é piada*.", keep=True)
    b.s(wavy(330, 750, 430, 5, 70), 5, RED)
    for x in (690, 760, 850, 905):
        b.s([(x, 650), (x + 2, 700), (x - 1, 735)], 5, RED)
        b.s(circle(x - 1, 742, 8, 14), 4, RED)
    b.text("MELAÇO", 'sc', 58, (790, 870), RED)
    S.append(b)

    c = Scene("Em quinze de janeiro, um tanque gigante, perto do porto, se rompeu.",
              "Em 15 de janeiro, um tanque gigante perto do porto *se rompeu*.", hit=True)
    with c.at(540, 1150): d.tanque_cilindro(c, 500, 730, aneis=3)
    c.s([(560, 1150), (540, 1060), (575, 990), (520, 900), (560, 820), (515, 730), (548, 660)], 6, RED)
    c.s([(520, 900), (460, 870), (430, 890)], 4, RED)
    c.s([(560, 820), (620, 790), (650, 805)], 4, RED)
    for ang in range(0, 360, 30):
        c.s([(540 + 315 * math.cos(math.radians(ang)), 860 + 390 * math.sin(math.radians(ang))),
             (540 + 378 * math.cos(math.radians(ang)), 860 + 468 * math.sin(math.radians(ang)))], 3)
    S.append(c)

    e4 = Scene("Eram quase nove milhões de litros.", "Eram quase *9 milhões de litros*.", keep=True)
    spill = bez((470, 1150), (300, 1150), (150, 1170), (70, 1185), 20) + bez((70, 1185), (300, 1215), (780, 1215), (1010, 1185), 30) + bez((1010, 1185), (900, 1165), (750, 1150), (620, 1150), 20)
    e4.s(spill, 4); e4.fill(spill + [(470, 1150)], GOO, 190)
    e4.s(bez((548, 1150), (530, 1100), (560, 1060), (545, 1000), 16), 10, GOO)
    e4.text("8,7 milhões de litros", 'sc', 70, (540, 300), RED)
    S.append(e4)

    e = Scene("A onda passou de sete metros de altura, e corria a quase sessenta quilômetros por hora.",
              "A onda passou de *7 metros* de altura e corria a quase *60 km/h*.", hit=True)
    with e.at(40, 1130): d.onda(e, 950, 700)
    for i in range(4):
        e.s(bez((200 + i * 70, 1080 - i * 30), (330 + i * 40, 760 - i * 40), (470 + i * 30, 560 - i * 20), (640 + i * 25, 520 + i * 25), 18), 2, PAPER)
    for y in (560, 620, 680):
        e.s([(60, y + 60), (170, y)], 3)
    d.chao(e, 50, 1030, 1130)
    with e.at(985, 1130): d.pessoa(e, 70)
    d.regua(e, 1030, 430, 1125)
    e.text("7 m", 'sc', 80, (950, 360), RED)
    S.append(e)

    f = Scene("Derrubou prédios, arrastou carroças, e prendeu pessoas como areia movediça.",
              "Derrubou prédios, arrastou carroças e prendeu pessoas como *areia movediça*.")
    f.s([(130, 640), (350, 600), (390, 1060), (170, 1080), (130, 640)], 4)
    for yy in (700, 780, 860, 940):
        f.s([(170, yy + 10 - (yy - 700) * 0.02), (330, yy - 20)], 3)
    f.s([(420, 720), (1010, 720)], 6); f.s([(420, 760), (1010, 760)], 4)
    for x in (480, 640, 800, 960):
        f.s([(x, 760), (x + (40 if x == 800 else 0), 1060)], 5)
    with f.at(720, 1080, 1.0): d.carroca(f, 260)
    goo = wavy(60, 1020, 1040, 10, 120)
    f.s(goo, 5); f.fill(goo + wavy(60, 1020, 1190, 14, 110)[::-1], GOO, 200); f.s(wavy(60, 1020, 1190, 14, 110), 4)
    with f.at(300, 1130): d.pessoa(f, 190, 'cima', corte=-90)
    with f.at(905, 1120): d.pessoa(f, 170, 'cima', corte=-80)
    S.append(f)

    g = Scene("Os socorristas mal conseguiam andar. O melaço grudava em tudo.",
              "Os socorristas mal conseguiam andar. O melaço *grudava em tudo*.")
    goo = wavy(60, 1020, 1000, 8, 150)
    g.s(goo, 5); g.fill(goo + wavy(60, 1020, 1180, 14, 110)[::-1], GOO, 200); g.s(wavy(60, 1020, 1180, 14, 110), 4)
    for x in (360, 720):
        with g.at(x, 1000): d.pessoa(g, 500, 'frente', capacete=True)
        for dx in (-70, -50, 55, 72):
            g.s(bez((x + dx, 1000), (x + dx + 8, 940), (x + dx - 8, 900), (x + dx, 860 + abs(dx)), 14), 3, GOO)
    g.s(bez((470, 640), (540, 700), (600, 700), (650, 640), 20), 3)
    S.append(g)

    h = Scene("Moradores contavam que, em dias quentes, o bairro cheirava a melaço por décadas.",
              "Moradores contavam que, em dias quentes, o bairro cheirava a *melaço* por décadas.")
    d.chao(h, 70, 1010, 1120)
    for x, w, hh in ((220, 220, 260), (520, 200, 220), (820, 240, 280)):
        with h.at(x, 1120): d.casa(h, w, hh)
    with h.at(860, 440): d.sol(h, 70)
    for x in (240, 520, 800):
        h.s([(x + 18 * math.sin(y / 30), y) for y in range(800, 560, -6)], 4, RED)
    h.text("North End, Boston", 'sc', 64, (380, 380))
    S.append(h)

    S.append(cena_final('short'))
    return S
