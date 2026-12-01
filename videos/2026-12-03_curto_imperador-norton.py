"""Curto — Joshua Norton, o imperador dos EUA. Publicação: 03/12/2026 12:00.
Fontes: American Heritage (americanheritage.com); KQED; Mental Floss."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="O homem que se declarou Imperador dos Estados Unidos #shorts",
    descricao=("Em 1859, Joshua Norton publicou num jornal de São Francisco que era o Imperador dos Estados Unidos. "
               "A cidade entrou na brincadeira.\n\nFontes: American Heritage; KQED.\n\n#historia #curiosidades #sanfrancisco"),
    tags=["história", "imperador norton", "são francisco", "personagens históricos", "curiosidades históricas"],
)

def cenas():
    S = []
    a = Scene("Em mil oitocentos e cinquenta e nove, um homem entrou num jornal de São Francisco com um anúncio inacreditável.",
              "Em *1859*, um homem entrou num jornal de São Francisco com um anúncio inacreditável.")
    d.chao(a, 70, 1010, 1150)
    with a.at(640, 1150): d.predio(a, 420, 560, janelas=True)
    a.text("BULLETIN", 'sc', 64, (640, 640))
    with a.at(260, 1150): d.pessoa(a, 300, 'frente')
    with a.at(260, 855, 0.8): d.cartola(a, 90)
    S.append(a)

    b = Scene("Ele se declarava Imperador dos Estados Unidos.", "Ele se declarava *Imperador dos Estados Unidos*.", hit=True)
    with b.at(540, 1150): d.pessoa(b, 640, 'cima', coroa=True)
    b.text("NORTON I", 'sc', 110, (540, 360), RED)
    S.append(b)

    c = Scene("Seu nome era Joshua Norton, um comerciante que tinha perdido toda a fortuna.",
              "Joshua Norton, um comerciante que tinha *perdido toda a fortuna*.")
    with c.at(400, 1150): d.pessoa(c, 520, 'cintura')
    c.s(rect(620, 760, 260, 300), 4)
    c.s(wavy(640, 860, 820, 3, 40), 2); c.s(wavy(640, 860, 880, 3, 40), 2)
    d.seta(c, 650, 1000, 860, 1180)
    for x, y in ((700, 1140), (760, 1170), (820, 1130)):
        c.s(circle(x, y, 18, 16), 3)
    S.append(c)

    e = Scene("O jornal publicou a proclamação como piada. Mas a cidade resolveu entrar na brincadeira.",
              "O jornal publicou como piada. Mas a cidade *entrou na brincadeira*.")
    with e.at(540, 1080, 1.6): d.jornal(e, 300, 380, 'NORTON I')
    S.append(e)

    f = Scene("Depois, ele se nomeou Protetor do México, e chegou a decretar o fim do Congresso.",
              "Depois, virou *Protetor do México* e decretou o *fim do Congresso*.")
    with f.at(540, 1100, 2.0): d.pergaminho(f, 320, 260, linhas=5)
    f.s(circle(800, 1020, 50, 30), 5, RED); f.fill(circle(800, 1020, 50, 30), RED, 180)
    S.append(f)

    g = Scene("Ninguém obedeceu, é claro. Mas o imperador virou o personagem mais querido da cidade.",
              "Ninguém obedeceu. Mas ele virou o personagem *mais querido* da cidade.")
    with g.at(540, 1120): d.pessoa(g, 420, 'baixo', coroa=True)
    with g.at(540, 1160, 1.3): d.multidao(g, 700, 10, 130)
    S.append(g)

    h = Scene("Quando ele morreu, em mil oitocentos e oitenta, milhares de pessoas foram ao seu funeral.",
              "Quando morreu, em *1880*, *milhares* foram ao seu funeral.")
    with h.at(540, 1050, 2.0): d.tumulo(h, 200)
    h.text("NORTON I", 'sc', 56, (540, 700))
    with h.at(540, 1160, 1.2): d.multidao(h, 760, 11, 110)
    S.append(h)

    S.append(cena_final('short'))
    return S
