"""Curto — A Guerra do Balde (1325). Publicação: 05/12/2026 12:00.
Fontes: HistoryNet; TheCollector; Britannica/Wikipedia (Battle of Zappolino)."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Uma guerra por causa de um balde? A história real #shorts",
    descricao=("Em 1325, Bolonha e Módena se enfrentaram em Zappolino. A lenda diz que foi por um balde. "
               "A verdade é outra, mas o balde existe até hoje.\n\nFontes: HistoryNet; TheCollector.\n\n#historia #italia #curiosidades"),
    tags=["história", "guerra do balde", "zappolino", "idade média", "itália"],
)

def cenas():
    S = []
    a = Scene("Dizem que, em mil trezentos e vinte e cinco, duas cidades italianas foram à guerra por causa de um balde.",
              "Dizem que, em *1325*, duas cidades italianas foram à guerra por causa de *um balde*.")
    with a.at(540, 1100, 2.6): d.balde(a, 160)
    a.text("ITÁLIA, 1325", 'sc', 80, (540, 380))
    S.append(a)

    b = Scene("De um lado, Bolonha, com cerca de trinta e dois mil soldados. Do outro, Módena, com só sete mil.",
              "*Bolonha*: cerca de 32 mil soldados. *Módena*: só 7 mil.")
    with b.at(280, 900, 0.8): d.castelo(b, 300, 200)
    with b.at(800, 900, 0.6): d.castelo(b, 300, 200)
    b.text("BOLONHA", 'sc', 60, (280, 950)); b.text("MÓDENA", 'sc', 60, (800, 950))
    b.text("32.000", 'sc', 96, (280, 1110), RED); b.text("7.000", 'sc', 96, (800, 1110), RED)
    S.append(b)

    c = Scene("Em novembro, os exércitos se enfrentaram em Zappolino.", "Em novembro, os exércitos se enfrentaram em *Zappolino*.", hit=True)
    d.chao(c, 70, 1010, 1150)
    for k in range(4):
        with c.at(130 + k * 80, 1150): d.soldado(c, 200)
    for k in range(2):
        with c.at(880 + k * 90, 1150): d.soldado(c, 200)
    with c.at(540, 600): d.montanhas(c, 600)
    S.append(c)

    e = Scene("E, contra todas as chances, Módena venceu.", "E, contra todas as chances, *Módena venceu*.", keep=True)
    e.s([(930, 950), (930, 760)], 4)
    e.s([(930, 760), (1010, 790), (930, 820)], 4, RED); e.fill([(930, 760), (1010, 790), (930, 820)], RED, 200)
    d.seta(e, 820, 1000, 600, 1000)
    S.append(e)

    f = Scene("Na volta, os soldados de Módena levaram um troféu: o balde de madeira de um poço de Bolonha.",
              "Os soldados de Módena levaram um troféu: o *balde de madeira* de um poço de Bolonha.")
    f.s(arc(400, 1080, 150, 36, 0, 360, 40), 4)
    f.s([(250, 1080), (250, 1150)], 4); f.s([(550, 1080), (550, 1150)], 4); f.s(arc(400, 1150, 150, 36, 0, 180, 30), 4)
    f.s([(270, 1080), (270, 820), (530, 820), (530, 1080)], 4)
    with f.at(780, 1100, 1.4): d.balde(f, 160)
    d.seta(f, 520, 900, 660, 900)
    S.append(f)

    g = Scene("A verdade é que a guerra já vinha de muito antes. O balde não causou a briga, virou o símbolo dela.",
              "A guerra vinha de antes. O balde *não causou* a briga: virou o *símbolo* dela.")
    with g.at(540, 1150, 1.8): d.pergaminho(g, 340, 280, linhas=6)
    g.s([(380, 820), (700, 1100)], 6, RED); g.s([(700, 820), (380, 1100)], 6, RED)
    S.append(g)

    h = Scene("E ele existe até hoje, guardado em Módena.", "E ele existe até hoje, *guardado em Módena*.")
    d.chao(h, 70, 1010, 1150)
    h.s(rect(620, 520, 140, 630), 4); h.s([(620, 520), (690, 380), (760, 520)], 4)
    for y in (620, 760, 900):
        h.s(rect(670, y, 40, 60), 3)
    with h.at(340, 1100, 1.6): d.balde(h, 160)
    S.append(h)

    S.append(cena_final('short'))
    return S
