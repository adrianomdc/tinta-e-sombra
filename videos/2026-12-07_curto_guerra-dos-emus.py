"""Curto (teaser do longo de 07/12) — A Guerra dos Emus. Publicação: 07/12/2026 12:00.
Fontes: Britannica (Emu War); National Geographic; Scientific American; Australian Geographic."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Em 1932, a Austrália declarou guerra contra aves. E perdeu #shorts",
    descricao=("Em 1932, o exército australiano mandou metralhadoras contra cerca de 20 mil emus que devoravam o trigo de ex-soldados. "
               "As aves venceram. A história completa está no vídeo longo de hoje, às 19h, no canal.\n\n"
               "Fontes: Britannica; National Geographic; Scientific American; Australian Geographic.\n\n"
               "Inscreva-se, curta e compartilhe.\n\n#historia #curiosidades #guerradosemus"),
    tags=["história", "guerra dos emus", "emu war", "austrália", "curiosidades", "shorts"],
)
G = 1150

def cenas():
    S = []
    s = Scene("Em mil novecentos e trinta e dois, o exército da Austrália declarou guerra. Contra aves.",
              "Em *1932*, a Austrália declarou guerra. *Contra aves*.", en="In 1932, Australia declared war. On birds.")
    d.chao(s, 80, 1000, G)
    with s.at(280, G): b.boneco(s, 420, 'bravo', 'apontar', chapeu='capacete')
    with s.at(780, G): d.emu(s, 480, flip=True, olhar='debochado')
    s.text("1932", 'mao', 120, (540, 380), RED)
    S.append(s)

    s = Scene("Cerca de vinte mil emus estavam devorando o trigo de fazendeiros que eram ex-soldados da Primeira Guerra.",
              "Cerca de *20 mil emus* devoravam o trigo de *ex-soldados*.", en="About 20,000 emus were eating ex-soldiers' wheat.")
    d.chao(s, 80, 1000, G)
    for x in range(110, 990, 34):
        s.s([(x, G), (x + 6, G - (40 if (x // 34) % 2 else 90))], 3)
    for k, x in enumerate((220, 460, 700, 900)):
        with s.at(x, G): d.emu(s, 300 - 20 * (k % 2))
    s.text("20.000", 'mao', 110, (540, 420), RED)
    S.append(s)

    s = Scene("O governo mandou um major, dois soldados, duas metralhadoras e dez mil balas.",
              "O governo mandou *2 metralhadoras* e *10 mil balas*.", en="The government sent 2 machine guns and 10,000 rounds.")
    d.chao(s, 80, 1000, G)
    with s.at(280, G): b.boneco(s, 440, 'confiante', 'cintura', chapeu='capacete')
    with s.at(740, G): d.metralhadora(s, 380)
    s.text("10.000", 'mao', 110, (700, 560), RED)
    S.append(s)

    s = Scene("Mas os emus se espalhavam, corriam mais que os caminhões, e a metralhadora travou na hora errada.",
              "Os emus *se espalhavam*, corriam mais que os caminhões, e a arma *travou*.", en="The emus scattered, outran the trucks, and the gun jammed.", hit=True)
    d.chao(s, 80, 1000, G)
    with s.at(280, G): d.metralhadora(s, 320)
    b.grito(s, 280, 760, 'CLEC!', 100)
    with s.at(640, G): d.emu(s, 300, correndo=True, olhar='debochado')
    with s.at(880, G - 60, .8): d.emu(s, 300, correndo=True)
    S.append(s)

    s = Scene("Em menos de uma semana, o exército recuou. E as plantações continuaram sendo invadidas.",
              "Em menos de uma semana, o exército *recuou*.", en="In under a week, the army withdrew.")
    d.chao(s, 80, 1000, G)
    with s.at(260, G): b.boneco(s, 400, 'chorando', 'correndo', chapeu='capacete', flip=True)
    with s.at(740, G): d.emu(s, 520, olhar='debochado')
    S.append(s)

    S.append(cena_final('short',
        gancho="Mas essa guerra ainda teve um segundo round. A história completa está no vídeo longo de hoje, às dezenove horas.",
        gancho_leg="E ainda teve *um 2º round*! Vídeo longo *hoje às 19h*.",
        gancho_en="And there was a round 2! Long video today at 7 PM."))
    return S
