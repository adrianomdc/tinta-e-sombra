"""Curto (teaser do longo de 05/12) — O homem que se declarou Imperador dos EUA. Publicação: 05/12/2026 12:00."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="O homem falido que se declarou Imperador dos EUA #shorts",
    descricao=("Em 1859, Joshua Norton, falido, se proclamou Imperador dos Estados Unidos. E São Francisco entrou no jogo. "
               "A história completa está no vídeo longo de hoje, às 19h, no canal.\n\nInscreva-se, curta e compartilhe.\n\n#historia #sanfrancisco #curiosidades"),
    tags=["história", "imperador norton", "são francisco", "personagens históricos", "shorts"],
)
G = 1150

def cenas():
    S = []
    s = Scene("Em mil oitocentos e cinquenta e nove, um homem falido entrou num jornal de São Francisco e anunciou: era o Imperador dos Estados Unidos.",
              "Em *1859*, um homem falido anunciou: era o *Imperador dos Estados Unidos*.", en="In 1859, a bankrupt man announced: he was Emperor of the United States.")
    with s.at(540, G): b.boneco(s, 580, 'confiante', 'cima', chapeu='coroa')
    b.grito(s, 540, 330, 'NORTON I', 110, RED)
    S.append(s)

    s = Scene("O jornal publicou como piada. Mas a cidade resolveu entrar no jogo.",
              "O jornal publicou como piada. Mas a cidade *entrou no jogo*.", en="The paper printed it as a joke. But the city played along.")
    with s.at(540, 1100, 1.6): d.jornal(s, 300, 400, 'NORTON I')
    S.append(s)

    s = Scene("Ele tinha o próprio dinheiro, e muitos comerciantes aceitavam.",
              "Ele tinha *dinheiro próprio*, e comerciantes aceitavam.", en="He had his own money, and shops accepted it.")
    with s.at(540, 820, 1.8): d.nota_dinheiro(s, 300, '50 CENTS')
    with s.at(540, G): b.boneco(s, 260, 'feliz', 'joinha')
    S.append(s)

    s = Scene("Quando um policial o prendeu, a cidade ficou furiosa. E a polícia passou a bater continência para ele.",
              "Quando foi preso, a cidade se revoltou. E a polícia passou a *bater continência*.", en="When he was arrested, the city revolted. And police began saluting him.", hit=True)
    d.chao(s, 80, 1000, G)
    with s.at(280, G): b.boneco(s, 440, 'feliz', 'baixo', chapeu='coroa')
    with s.at(760, G): b.boneco(s, 420, 'feliz', 'continencia', chapeu='bone', flip=True)
    S.append(s)

    s = Scene("E quando ele morreu, milhares de pessoas foram ao funeral do imperador sem império.",
              "No funeral, *milhares* se despediram do imperador sem império.", en="At his funeral, thousands said goodbye to the emperor without an empire.")
    d.chao(s, 80, 1000, G)
    with s.at(540, 1060, 1.6): d.tumulo(s, 160)
    with s.at(540, G + 20, 1.4): d.multidao(s, 660, 10, 110)
    S.append(s)

    S.append(cena_final('short',
        gancho="E ele ainda previu uma ponte que só seria construída décadas depois. A história completa está no vídeo longo de hoje, às dezenove horas.",
        gancho_leg="Ele previu uma *ponte* décadas antes! Vídeo longo *hoje às 19h*.",
        gancho_en="He predicted a bridge decades early! Long video today at 7 PM."))
    return S
