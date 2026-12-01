"""Curto — A Pedra de Roseta. Publicação: 04/12/2026 12:00.
Fontes: Britannica; Smithsonian Magazine; Live Science; National Geographic."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="A pedra esquecida que fez os hieróglifos falarem #shorts",
    descricao=("Em 1799, soldados franceses acharam no Egito uma pedra com o mesmo texto escrito três vezes. "
               "Em 1822, Champollion decifrou os hieróglifos.\n\nFontes: Britannica; Smithsonian; Live Science.\n\n#historia #egito #curiosidades"),
    tags=["história", "pedra de roseta", "hieróglifos", "champollion", "egito antigo"],
)

def cenas():
    S = []
    a = Scene("Em mil setecentos e noventa e nove, soldados franceses derrubavam um muro velho no Egito.",
              "Em *1799*, soldados franceses derrubavam um muro velho no Egito.")
    d.chao(a, 70, 1010, 1150)
    for r in range(5):
        for k in range(5 - (r % 2)):
            a.s(rect(520 + k * 90 + (r % 2) * 45, 1150 - (r + 1) * 60, 90, 60), 3)
    with a.at(260, 1150): d.soldado(a, 340, lanca=False, escudo=False)
    a.s([(320, 900), (470, 820)], 6); a.s([(450, 790), (500, 850)], 6)
    with a.at(200, 520, 0.6): d.piramide(a, 300)
    a.text("EGITO, 1799", 'sc', 80, (560, 380))
    S.append(a)

    b = Scene("No meio das pedras, havia uma diferente: escura, pesada, coberta de escrita.",
              "No meio das pedras, havia uma diferente: escura e *coberta de escrita*.")
    with b.at(540, 1180, 1.45): d.pedra_inscrita(b)
    S.append(b)

    c = Scene("Era o mesmo texto, escrito três vezes: em hieróglifos, em demótico e em grego.",
              "O mesmo texto, *3 vezes*: hieróglifos, demótico e grego.", keep=True)
    for y, t in ((520, 'hieróglifos'), (800, 'demótico'), (1040, 'grego')):
        c.text(t, 'italico', 46, (540, 320 if y == 520 else y - 50), RED)
    S.append(c)

    e = Scene("Ninguém sabia ler hieróglifos havia mais de mil anos. Mas o grego, sim.",
              "Ninguém lia hieróglifos havia *mais de mil anos*. Mas o grego, sim.")
    for k, (x, y) in enumerate(((260, 620), (540, 560), (820, 640))):
        e.s(circle(x, y, 60, 30), 4)
        e.text("?", 'sc', 110, (x, y + 6), RED)
    with e.at(540, 1150, 1.6): d.livro(e, 360)
    e.text("grego", 'italico', 54, (540, 930), RED)
    S.append(e)

    f = Scene("Mais de vinte anos depois, o francês Jean-François Champollion decifrou o código.",
              "Mais de 20 anos depois, *Champollion* decifrou o código.", hit=True)
    with f.at(380, 1150): d.pessoa(f, 560, 'frente')
    with f.at(740, 1000, 1.2): d.pergaminho(f, 300, 260, linhas=4)
    f.text("1822", 'sc', 110, (740, 520), RED)
    S.append(f)

    g = Scene("Conta-se que ele correu até o irmão, gritou que tinha conseguido, e desmaiou.",
              "Conta-se que ele correu até o irmão, gritou *consegui!*… e desmaiou.")
    with g.at(380, 1150): d.pessoa(g, 520, 'cima')
    g.s([(640, 1140), (900, 1140)], 5)
    g.s(circle(930, 1110, 32, 20), 4); g.s([(640, 1110), (880, 1110)], 4)
    for x in (560, 610, 660):
        g.s([(x, 640), (x + 20, 600)], 3, RED)
    S.append(g)

    h = Scene("Graças a uma pedra esquecida num muro, o Egito antigo voltou a falar.",
              "Graças a uma pedra esquecida, o *Egito antigo voltou a falar*.")
    d.chao(h, 70, 1010, 1150)
    with h.at(380, 1150): d.piramide(h, 520)
    with h.at(800, 1150): d.piramide(h, 300)
    with h.at(820, 480): d.sol(h, 70)
    S.append(h)

    S.append(cena_final('short'))
    return S
