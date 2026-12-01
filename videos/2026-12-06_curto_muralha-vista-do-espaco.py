"""Curto — Dá para ver a Muralha da China do espaço? Publicação: 06/12/2026 12:00.
Fontes: NASA ("China's Wall Less Great in View from Space", 2005); Scientific American; Live Science; Al Jazeera (2003)."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Dá para ver a Muralha da China do espaço? #shorts",
    descricao=("O mito diz que a Muralha da China é a única obra humana visível do espaço. "
               "Em 2003, o primeiro astronauta chinês foi conferir.\n\nFontes: NASA; Scientific American; Live Science.\n\n#historia #china #curiosidades"),
    tags=["história", "muralha da china", "mitos", "espaço", "yang liwei"],
)

def cenas():
    S = []
    a = Scene("Você já ouviu que a Muralha da China é a única obra humana visível do espaço?",
              "A Muralha da China é a *única obra humana* visível do espaço?")
    with a.at(90, 1100): d.muralha(a, 900, 160)
    with a.at(540, 1130): d.montanhas(a, 900)
    a.text("?", 'sc', 220, (540, 520), RED)
    S.append(a)

    b = Scene("Essa ideia circula há quase cem anos, e já apareceu até em livros escolares.",
              "Essa ideia circula há quase *100 anos*, até em livros escolares.")
    with b.at(540, 1120, 1.7): d.livro(b, 360)
    with b.at(380, 870, 0.32): d.muralha(b, 900, 140)
    S.append(b)

    c = Scene("Em dois mil e três, o primeiro astronauta chinês, Yang Liwei, foi à órbita e procurou.",
              "Em *2003*, o primeiro astronauta chinês, *Yang Liwei*, foi à órbita e procurou.")
    with c.at(540, 1000): d.terra_arco(c, 1000, 220)
    with c.at(540, 640): d.capsula(c, 200)
    for x, y in ((150, 400), (300, 300), (880, 360), (960, 520), (220, 600)):
        c.s(circle(x, y, 4, 8), 3)
    S.append(c)

    e = Scene("Ao voltar, ele admitiu: a paisagem era linda, mas ele não viu a muralha.",
              "Ao voltar, admitiu: a paisagem era linda, mas *ele não viu a muralha*.", hit=True)
    with e.at(540, 1150): d.pessoa(e, 560, 'cintura')
    e.s(circle(540, 700, 120, 30), 3)
    e.text("NÃO", 'sc', 120, (830, 640), RED)
    S.append(e)

    f = Scene("O motivo: a muralha é muito estreita, e tem quase a mesma cor do terreno ao redor.",
              "O motivo: ela é *muito estreita* e tem a *mesma cor* do terreno.")
    d.chao(f, 70, 1010, 1150)
    f.s([(100, 900), (980, 820)], 4); f.s([(100, 960), (980, 880)], 4)
    for k in range(12):
        x = 120 + k * 72
        f.s([(x, 900 - (x - 100) * 0.09), (x, 880 - (x - 100) * 0.09), (x + 30, 880 - (x - 100) * 0.09), (x + 30, 897 - (x - 100) * 0.09)], 3)
    d.regua(f, 1000, 820, 880)
    with f.at(250, 1150): d.pessoa(f, 160)
    S.append(f)

    g = Scene("Da órbita, é mais fácil ver estradas, cidades e as luzes à noite. E da Lua, nem pensar.",
              "Da órbita se veem *cidades e luzes*. E da Lua, *nem pensar*.")
    with g.at(540, 1050): d.terra_arco(g, 1000, 220)
    for x, y in ((330, 900), (420, 870), (540, 860), (640, 868), (760, 890), (480, 900), (600, 905)):
        g.s(circle(x, y, 6, 8), 4, RED)
    with g.at(840, 420): d.lua(g, 70)
    S.append(g)

    S.append(cena_final('short'))
    return S
