"""Curto (teaser do longo de 03/12) — Londres em chamas, 1666. Publicação: 03/12/2026 12:00."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Londres queimou por 5 dias… e só 6 mortes foram registradas? #shorts",
    descricao=("Em 1666, uma faísca numa padaria destruiu 13 mil casas em Londres. E um homem inocente foi executado. "
               "A história completa está no vídeo longo de hoje, às 19h, no canal.\n\nInscreva-se, curta e compartilhe.\n\n#historia #londres #curiosidades"),
    tags=["história", "grande incêndio de londres", "1666", "londres", "shorts"],
)
G = 1150

def cenas():
    S = []
    s = Scene("Em mil seiscentos e sessenta e seis, uma faísca numa padaria de Londres começou um pesadelo.",
              "Em *1666*, uma faísca numa *padaria* de Londres começou um pesadelo.", en="In 1666, a spark in a London bakery started a nightmare.")
    with s.at(540, G): d.casa(s, 640, 520)
    s.s(arc(540, 1040, 150, 110, 180, 360, 30) + [(690, 1040), (390, 1040)], 5)
    with s.at(540, 1035, .4): d.chamas(s, 360, 200)
    s.text("LONDRES, 1666", 'sc', 76, (540, 330))
    S.append(s)

    s = Scene("O fogo durou quase cinco dias, e destruiu mais de treze mil casas e oitenta e sete igrejas.",
              "Quase *5 dias*. Mais de *13 mil casas* e *87 igrejas*.", en="Almost five days. Over 13,000 houses and 87 churches.", hit=True)
    d.chao(s, 80, 1000, G)
    for k in range(5):
        with s.at(160 + k * 190, G): d.casa(s, 160, 200 + (k % 2) * 60)
    with s.at(540, G): d.chamas(s, 940, 560)
    S.append(s)

    s = Scene("O prefeito da cidade viu o começo do incêndio, disse que aquilo não era nada, e voltou a dormir.",
              "O prefeito disse que *não era nada*… e voltou a dormir.", en="The mayor said it was nothing… and went back to sleep.")
    with s.at(330, G): b.boneco(s, 440, 'confiante', 'ombros', chapeu='cartola')
    b.balao(s, 380, 580, 'isso não é nada!', 50, cauda=(-10, 80))
    with s.at(800, G): b.boneco(s, 300, 'dormindo', 'baixo')
    b.zzz(s, 860, 760)
    S.append(s)

    s = Scene("Oficialmente, só seis pessoas morreram. Mas a história tem um segredo ainda mais sombrio.",
              "Oficialmente, só *6 mortes*. Mas há um segredo *mais sombrio*.", en="Officially, only six deaths. But there's a darker secret.")
    with s.at(540, G, 1.8): d.livro(s, 360)
    s.text("6", 'mao', 220, (540, 600), RED)
    S.append(s)

    s = Scene("Um homem confessou o crime e foi executado. Só que ele nem estava em Londres quando o fogo começou.",
              "Um homem foi *executado* pelo crime. E ele *nem estava em Londres*.", en="A man was executed for it. And he wasn't even in London.", hit=True)
    with s.at(540, G): b.boneco(s, 520, 'triste', 'baixo')
    b.balao(s, 760, 520, 'FUI EU…?', 60, cauda=(-120, 80))
    b.interrogacoes(s, 250, 560)
    S.append(s)

    S.append(cena_final('short',
        gancho="Quem era ele, e por que confessou? A história completa está no vídeo longo de hoje, às dezenove horas, aqui no canal.",
        gancho_leg="Quem era ele? História completa: vídeo longo *hoje às 19h*!",
        gancho_en="Who was he? Full story: long video today at 7 PM!"))
    return S
