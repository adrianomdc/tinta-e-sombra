"""Curto (2º corte do longo de 03/12) — Enquanto Londres queimava, ele enterrou o queijo. Publicação: 04/12/2026 12:00."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Londres pegava fogo… e ele enterrou o queijo #shorts",
    descricao=("Durante o Grande Incêndio de Londres, em 1666, Samuel Pepys enterrou seu vinho e seu queijo parmesão no jardim. "
               "Vídeo completo sobre o incêndio no canal Tinta & Sombra.\n\nInscreva-se, curta e compartilhe.\n\n#historia #londres #curiosidades"),
    tags=["história", "samuel pepys", "incêndio de londres", "1666", "shorts"],
)
G = 1150

def cenas():
    S = []
    s = Scene("Setembro de mil seiscentos e sessenta e seis. Londres está pegando fogo.",
              "Setembro de *1666*. Londres está *pegando fogo*.", en="September 1666. London is on fire.")
    d.chao(s, 80, 1000, G)
    for k in range(5):
        with s.at(160 + k * 190, G): d.casa(s, 160, 220)
    with s.at(540, G): d.chamas(s, 940, 500)
    S.append(s)

    s = Scene("Um funcionário da Marinha chamado Samuel Pepys anotava tudo em seu diário.",
              "*Samuel Pepys* anotava tudo em seu diário.", en="Samuel Pepys wrote everything down in his diary.")
    with s.at(330, G): b.boneco(s, 460, 'medo', 'frente', chapeu='cartola')
    with s.at(760, 1000, 1.1): d.livro(s, 300)
    S.append(s)

    s = Scene("Ele correu até o rei para avisar do perigo. E o rei mandou derrubar casas para conter o fogo.",
              "Ele avisou o *rei*. O rei mandou *derrubar casas* para conter o fogo.", en="He warned the king. The king ordered houses pulled down.")
    with s.at(330, G): b.boneco(s, 420, 'medo', 'correndo', chapeu='cartola')
    with s.at(780, G): b.boneco(s, 480, 'bravo', 'apontar', chapeu='coroa', flip=True)
    S.append(s)

    s = Scene("Mas no dia quatro, com as chamas se aproximando, Pepys fez algo inesperado: cavou um buraco no jardim.",
              "No dia 4, Pepys fez algo inesperado: *cavou um buraco* no jardim.", en="On the 4th, Pepys did something unexpected: he dug a hole in the garden.")
    d.chao(s, 80, 1000, G)
    with s.at(330, G): b.boneco(s, 440, 'medo', 'frente', chapeu='cartola')
    with s.at(520, G): d.pa(s, 300)
    s.s(arc(780, G, 200, 70, 0, 180, 30), 4); s.fill(arc(780, G, 200, 70, 0, 180, 30), GOO, 150)
    with s.at(800, 600, .5): d.chamas(s, 300, 200)
    S.append(s)

    s = Scene("E enterrou ali seu vinho e seu bem mais precioso: um queijo parmesão.",
              "E enterrou seu vinho e seu bem mais precioso: um *queijo parmesão*.", en="And he buried his wine and his most precious item: a Parmesan cheese.", hit=True)
    d.chao(s, 80, 1000, G)
    s.s(arc(540, G + 20, 220, 70, 0, 360, 30), 5); s.fill(arc(540, G + 20, 220, 70, 0, 360, 30), (230, 190, 90), 230)
    with s.at(820, G): d.garrafa(s, 260)
    with s.at(330, 800): b.boneco(s, 360, 'apaixonado', 'abraco_proprio', chapeu='cartola')
    b.balao(s, 600, 520, 'meu queijo!', 60, cauda=(-80, 80))
    S.append(s)

    S.append(cena_final('short',
        gancho="O incêndio completo, com o prefeito que voltou a dormir e o inocente condenado, está no vídeo longo do canal.",
        gancho_leg="O incêndio completo, com o *inocente condenado*, está no canal!",
        gancho_en="The full fire story, with the innocent man, is on the channel!"))
    return S
