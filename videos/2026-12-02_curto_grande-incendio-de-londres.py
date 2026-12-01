"""Curto — O Grande Incêndio de Londres (1666). Publicação: 02/12/2026 12:00.
Fontes: Museum of London (londonmuseum.org.uk), Royal Museums Greenwich (rmg.co.uk), The Gazette."""
import math
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Londres queimou por 5 dias… e só 6 mortes foram registradas? #shorts",
    descricao=("Em setembro de 1666, um incêndio que começou numa padaria destruiu mais de 13 mil casas em Londres. "
               "Oficialmente, só seis mortes foram registradas.\n\nFontes: Museum of London; Royal Museums Greenwich.\n\n#historia #curiosidades #londres"),
    tags=["história", "grande incêndio de londres", "1666", "londres", "curiosidades históricas"],
)

def cenas():
    S = []
    a = Scene("Em setembro de mil seiscentos e sessenta e seis, Londres pegou fogo. E queimou por quase cinco dias.",
              "Em setembro de *1666*, Londres pegou fogo. E queimou por quase *5 dias*.")
    d.chao(a, 70, 1010, 1100)
    for x, w, h in ((150, 110, 200), (270, 90, 260), (390, 120, 180)):
        with a.at(x, 1100): d.predio(a, w, h, janelas=False)
    with a.at(560, 1100): d.igreja(a, 150, 300)
    a.s(arc(800, 870, 110, 110, 180, 360, 30) + [(910, 870), (910, 1100), (690, 1100), (690, 870)], 4)
    a.s([(800, 760), (800, 700)], 4)
    with a.at(300, 900, 0.8): d.chamas(a, 420, 260)
    with a.at(780, 760, 0.7): d.chamas(a, 360, 240)
    a.text("LONDRES, 1666", 'sc', 84, (540, 380))
    S.append(a)

    b = Scene("Tudo começou de madrugada, numa padaria da rua Pudding Lane.",
              "Tudo começou de madrugada, numa *padaria* da rua Pudding Lane.")
    with b.at(540, 1150): d.casa(b, 520, 420)
    b.s(arc(540, 1020, 110, 90, 180, 360, 30) + [(650, 1020), (430, 1020)], 5)
    with b.at(540, 1015, 0.35): d.chamas(b, 400, 200)
    with b.at(870, 560): d.lua(b, 50)
    b.text("Pudding Lane", 'italico', 64, (540, 330))
    S.append(b)

    c = Scene("O verão tinha sido seco, as casas eram coladas umas nas outras, e o vento soprava forte.",
              "Verão seco, casas *coladas* umas nas outras e um *vento forte*.")
    d.chao(c, 70, 1010, 1150)
    for k in range(6):
        with c.at(160 + k * 152, 1150): d.casa(c, 140, 180 + (k % 3) * 40)
    for y in (480, 560, 640):
        c.s(bez((90, y), (300, y - 40), (600, y + 40), (980, y - 10), 30), 3)
    d.seta(c, 820, 610, 980, 600)
    S.append(c)

    e = Scene("O fogo destruiu mais de treze mil casas e oitenta e sete igrejas.",
              "O fogo destruiu mais de *13 mil casas* e *87 igrejas*.", hit=True)
    d.chao(e, 70, 1010, 1150)
    for k in range(5):
        with e.at(160 + k * 190, 1150): d.casa(e, 150, 170 + (k % 2) * 60)
    with e.at(540, 1060, 1.0): d.chamas(e, 900, 460)
    with e.at(300, 640): d.fumaca(e, 330)
    with e.at(760, 600): d.fumaca(e, 300)
    S.append(e)

    f = Scene("Cerca de cem mil pessoas ficaram sem casa.", "Cerca de *100 mil pessoas* ficaram sem casa.")
    with f.at(540, 1120, 1.4): d.multidao(f, 620, 9, 150)
    for x in (230, 520, 820):
        f.s(circle(x, 1150, 30, 20), 3)
    f.s(wavy(80, 1000, 760, 8, 120), 3)
    with f.at(300, 700, 0.5): d.chamas(f, 300, 180, preencher=False)
    with f.at(780, 700, 0.5): d.chamas(f, 300, 180, preencher=False)
    S.append(f)

    g = Scene("Mas o mais estranho veio depois: oficialmente, só seis mortes foram registradas.",
              "O mais estranho: oficialmente, só *6 mortes* foram registradas.")
    with g.at(540, 1150, 1.9): d.pergaminho(g, 320, 300, linhas=6)
    g.text("6", 'sc', 260, (540, 860), RED)
    S.append(g)

    h = Scene("Os historiadores desconfiam. A morte dos mais pobres, provavelmente, nunca foi anotada.",
              "Os historiadores desconfiam: a morte dos mais pobres *nunca foi anotada*.")
    with h.at(540, 1150, 1.6): d.livro(h, 360)
    h.s([(380, 960), (700, 900)], 6, RED)
    with h.at(860, 1150): d.vela(h, 220)
    S.append(h)

    S.append(cena_final('short'))
    return S
