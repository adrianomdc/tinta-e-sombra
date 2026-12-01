"""Curto (resumo/teaser do longo de 01/12) — A onda de melaço de Boston. Publicação: 01/12/2026 12:00."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Em 1919, uma onda de melaço matou 21 pessoas #shorts",
    descricao=("Um tanque com quase 9 milhões de litros de melaço estourou em Boston e criou uma onda de 7 metros. "
               "A história completa está no vídeo longo de hoje, às 19h, no canal.\n\n"
               "Inscreva-se, curta e compartilhe.\n\n#historia #curiosidades #boston"),
    tags=["história", "boston", "inundação de melaço", "fatos bizarros", "shorts"],
)
G = 1150

def cenas():
    S = []
    s = Scene("Em mil novecentos e dezenove, uma onda de melaço de sete metros varreu as ruas de Boston.",
              "Em *1919*, uma onda de *melaço* de 7 metros varreu Boston.", en="In 1919, a 7-meter wave of molasses swept through Boston.")
    with s.at(80, G, .9): d.onda(s, 760, 700)
    with s.at(860, G): b.boneco(s, 300, 'panico', 'correndo')
    b.grito(s, 820, 620, 'CORRE!', 80)
    d.chao(s, 80, 1000, G)
    s.text("BOSTON, 1919", 'sc', 76, (540, 330))
    S.append(s)

    s = Scene("Um tanque com quase nove milhões de litros estourou ao meio-dia e meia.",
              "Um tanque com quase *9 milhões de litros* estourou.", en="A tank holding almost 9 million liters burst open.", hit=True)
    with s.at(540, G): d.tanque_aberto(s, 520, 620)
    goo = [(80, G)] + bez((80, G - 20), (300, G - 160), (800, G - 170), (1000, G - 20), 30) + [(1000, G + 20), (80, G + 20)]
    s.s(goo[:-2], 5); s.fill(goo, GOO, 200)
    b.grito(s, 260, 420, 'POP!', 100, RED); b.grito(s, 820, 380, 'POP!', 90, RED)
    S.append(s)

    s = Scene("A onda corria a cinquenta e seis quilômetros por hora. Ninguém conseguia fugir.",
              "A onda corria a *56 km/h*. Ninguém conseguia fugir.", en="The wave moved at 56 km/h. No one could escape.")
    with s.at(80, G, .55): d.onda(s, 700, 650)
    for x, e in ((560, 'panico'), (760, 'medo'), (940, 'panico')):
        with s.at(x, G): b.boneco(s, 260, e, 'correndo')
    b.balao(s, 760, 620, 'SOCORRO!', 60, cauda=(0, 80))
    d.chao(s, 80, 1000, G)
    S.append(s)

    s = Scene("E quem caía no melaço ficava preso, como em areia movediça.",
              "Quem caía no melaço ficava preso, como em *areia movediça*.", en="Anyone who fell in got stuck, like in quicksand.")
    goo = wavy(80, 1000, 960, 10, 140)
    s.s(goo, 5); s.fill(goo + [(1000, 1220), (80, 1220)], GOO, 200)
    with s.at(330, G): b.boneco(s, 420, 'panico', 'cima', corte=-185)
    with s.at(760, G): b.boneco(s, 380, 'medo', 'cima', corte=-180)
    S.append(s)

    s = Scene("Vinte e uma pessoas morreram. E a empresa dona do tanque escondia um segredo.",
              "*21 pessoas* morreram. E a empresa escondia um *segredo*.", en="21 people died. And the company was hiding a secret.", hit=True)
    d.chao(s, 80, 1000, G)
    for x in (200, 360, 520):
        with s.at(x, G): d.tumulo(s, 110)
    with s.at(820, G): b.boneco(s, 420, 'malvado', 'cintura', chapeu='cartola')
    b.balao(s, 800, 520, 'shhh…', 60, cauda=(0, 80))
    S.append(s)

    S.append(cena_final('short',
        gancho="O segredo e a história completa estão no vídeo longo de hoje, às dezenove horas, aqui no canal.",
        gancho_leg="O segredo e a história completa: vídeo longo *hoje às 19h*!",
        gancho_en="The secret and the full story: long video today at 7 PM!"))
    return S
