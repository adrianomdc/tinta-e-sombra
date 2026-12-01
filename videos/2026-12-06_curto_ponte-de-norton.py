"""Curto (2º corte do longo de 05/12) — O 'louco' que previu a Ponte da Baía. Publicação: 06/12/2026 12:00."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Chamaram ele de louco. Décadas depois, a ponte foi construída #shorts",
    descricao=("Em 1872, o 'Imperador' Joshua Norton decretou a construção de uma ponte entre São Francisco e Oakland. Riram dele. "
               "Em 1936, a Ponte da Baía foi inaugurada. Vídeo completo no canal Tinta & Sombra.\n\nInscreva-se, curta e compartilhe.\n\n#historia #sanfrancisco #curiosidades"),
    tags=["história", "imperador norton", "ponte da baía", "são francisco", "shorts"],
)
G = 1150

def cenas():
    S = []
    s = Scene("Em mil oitocentos e setenta e dois, o autoproclamado Imperador dos Estados Unidos baixou um decreto.",
              "Em *1872*, o autoproclamado *Imperador dos EUA* baixou um decreto.", en="In 1872, the self-proclaimed Emperor of the US issued a decree.")
    with s.at(330, G): b.boneco(s, 480, 'confiante', 'apontar', chapeu='coroa')
    with s.at(760, 1000, 1.3): d.pergaminho(s, 260, 260, linhas=5)
    S.append(s)

    s = Scene("Ele ordenou a construção de uma ponte ligando São Francisco a Oakland, sobre a baía.",
              "Ele ordenou uma *ponte* entre São Francisco e Oakland.", en="He ordered a bridge between San Francisco and Oakland.")
    s.s(wavy(80, 1000, 900, 6, 80), 3); s.s(wavy(80, 1000, 940, 6, 70), 2)
    s.s([(150, 880), (930, 880)], 5, RED)
    s.text("SÃO FRANCISCO", 'mao', 40, (230, 820)); s.text("OAKLAND", 'mao', 40, (870, 820))
    S.append(s)

    s = Scene("A cidade riu. Afinal, era o decreto de um homem que muitos achavam louco.",
              "A cidade *riu*. Muitos achavam que ele era *louco*.", en="The city laughed. Many thought he was mad.")
    d.chao(s, 80, 1000, G)
    for x in (200, 420, 640, 860):
        with s.at(x, G): b.boneco(s, 320, 'risada', 'baixo')
    b.grito(s, 540, 620, 'HAHAHA!', 100)
    S.append(s)

    s = Scene("Mas em mil novecentos e trinta e seis, a Ponte da Baía foi inaugurada, praticamente no lugar que ele tinha indicado.",
              "Em *1936*, a ponte foi inaugurada quase *onde ele indicou*.", en="In 1936, the bridge opened almost exactly where he said.", hit=True)
    s.s(wavy(80, 1000, 1000, 6, 80), 3)
    with s.at(100, 1000, .73): d.ponte_suspensa(s, 1200, 520)
    s.text("1936", 'mao', 130, (540, 420), RED)
    S.append(s)

    s = Scene("Até hoje, há quem queira dar o nome dele à ponte.",
              "Até hoje, há quem queira dar *o nome dele* à ponte.", en="To this day, some want to name the bridge after him.")
    with s.at(540, G): b.boneco(s, 560, 'feliz', 'cima', chapeu='coroa')
    s.text("PONTE NORTON?", 'mao', 80, (540, 380), RED)
    S.append(s)

    S.append(cena_final('short',
        gancho="A história completa do imperador mais estranho da América está no vídeo longo do canal.",
        gancho_leg="A história completa do *imperador* está no canal!",
        gancho_en="The emperor's full story is on the channel!"))
    return S
