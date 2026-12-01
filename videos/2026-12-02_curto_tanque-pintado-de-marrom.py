"""Curto (2º corte do longo de 01/12) — O tanque pintado de marrom. Publicação: 02/12/2026 12:00."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Eles pintaram o tanque para esconder o vazamento… #shorts",
    descricao=("O tanque de melaço de Boston vazava desde o primeiro dia. A solução da empresa foi pintá-lo de marrom. "
               "Em 1919, ele estourou. Vídeo completo no canal Tinta & Sombra.\n\n"
               "Inscreva-se, curta e compartilhe.\n\n#historia #curiosidades #boston"),
    tags=["história", "boston", "inundação de melaço", "engenharia", "shorts"],
)
G = 1150

def cenas():
    S = []
    s = Scene("Esse tanque vazava desde o primeiro dia. E todo mundo em Boston sabia.",
              "Esse tanque *vazava* desde o primeiro dia. E todo mundo sabia.", en="This tank leaked from day one. And everyone knew.")
    d.chao(s, 80, 1000, G)
    with s.at(540, G): d.tanque_cilindro(s, 520, 700)
    for x in (360, 470, 610, 720):
        s.s([(x, 560 + (x % 7) * 20), (x + 3, 720 + (x % 5) * 30)], 5, GOO)
        b.gota(s, x + 3, 760 + (x % 5) * 30, 16)
    S.append(s)

    s = Scene("As crianças até levavam baldes para recolher o melaço que escorria.",
              "As crianças levavam *baldes* para recolher o melaço.", en="Kids even brought buckets to collect the molasses.")
    d.chao(s, 80, 1000, G)
    with s.at(760, G): d.tanque_cilindro(s, 400, 640)
    s.s([(580, 800), (582, 1000)], 5, GOO)
    with s.at(220, G): b.boneco(s, 300, 'risada', 'frente')
    with s.at(430, G): b.boneco(s, 260, 'feliz', 'baixo')
    with s.at(560, G, .5): d.balde(s, 160)
    S.append(s)

    s = Scene("Um funcionário avisou que o tanque podia estourar. Ninguém ouviu.",
              "Um funcionário *avisou do perigo*. Ninguém ouviu.", en="A worker warned of the danger. No one listened.")
    d.chao(s, 80, 1000, G)
    with s.at(300, G): b.boneco(s, 420, 'medo', 'frente')
    b.balao(s, 300, 580, 'VAI ESTOURAR!', 58, cauda=(20, 80))
    with s.at(780, G): b.boneco(s, 420, 'confiante', 'cintura', chapeu='cartola', flip=True)
    b.balao(s, 800, 470, 'bobagem.', 54, cauda=(-30, 80))
    S.append(s)

    s = Scene("E a empresa? Mandou pintar o tanque de marrom, para ninguém ver os vazamentos.",
              "A empresa mandou *pintar o tanque de marrom*.", en="The company had the tank painted brown.", hit=True)
    d.chao(s, 80, 1000, G)
    with s.at(660, G): d.tanque_pintado(s, 460, 680)
    with s.at(250, G): b.boneco(s, 380, 'confiante', 'apontar', chapeu='bone')
    b.grito(s, 250, 500, 'PRONTO!', 90, RED)
    S.append(s)

    s = Scene("Em mil novecentos e dezenove, ele estourou. E vinte e uma pessoas morreram na onda de melaço.",
              "Em *1919*, ele estourou. *21 pessoas* morreram.", en="In 1919, it burst. 21 people died.")
    with s.at(540, G): d.tanque_aberto(s, 500, 600)
    goo = [(80, G)] + bez((80, G - 20), (300, G - 160), (800, G - 170), (1000, G - 20), 30) + [(1000, G + 20), (80, G + 20)]
    s.s(goo[:-2], 5); s.fill(goo, GOO, 200)
    S.append(s)

    S.append(cena_final('short',
        gancho="O vídeo completo, com o julgamento que mudou as leis da engenharia, já está aqui no canal.",
        gancho_leg="Vídeo completo, com o *julgamento*, já está no canal!",
        gancho_en="The full video, with the trial, is already on the channel!"))
    return S
