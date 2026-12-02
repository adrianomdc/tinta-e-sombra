"""Curto (2º corte do longo de 11/12) — O reflexo do sol que quase começou uma guerra nuclear. Publicação: 12/12/2026 12:00.
Fontes: Britannica (Stanislav Petrov); Forden, Podvig e Postol (False alarm, nuclear danger); History.com."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Um reflexo do sol nas nuvens quase começou uma guerra nuclear #shorts",
    descricao=("Em 1983, satélites soviéticos 'viram' cinco mísseis americanos subindo. Era a luz do sol refletida em nuvens altas. "
               "Stanislav Petrov desconfiou da máquina, e estava certo. O vídeo completo já está no canal.\n\n"
               "Fontes: Britannica; Forden, Podvig e Postol; History.com.\n\n"
               "Inscreva-se, curta e compartilhe.\n\n#historia #guerrafria #curiosidades"),
    tags=["história", "stanislav petrov", "guerra fria", "satélite", "1983", "shorts"],
)
G = 1150

def cenas():
    S = []
    s = Scene("Em mil novecentos e oitenta e três, satélites soviéticos viram cinco mísseis americanos subindo.",
              "Em *1983*, satélites soviéticos \"viram\" *5 mísseis* subindo.", en="In 1983, Soviet satellites \"saw\" 5 missiles rising.")
    with s.at(540, 420): d.satelite(s, 380)
    for k in range(5):
        with s.at(300 + k * 120, G): d.missil(s, 300, RED)
    S.append(s)

    s = Scene("Os satélites se chamavam Oko, que em russo quer dizer olho. A missão deles era ver o brilho de um foguete.",
              "Os satélites *Oko* (\"olho\") procuravam o *brilho* de foguetes.", en="The Oko (\"eye\") satellites looked for rocket glow.")
    with s.at(540, 480): d.satelite(s, 340)
    s.s(arc(540, 820, 160, 80, 0, 360, 30), 5); s.s(circle(540, 820, 50, 20), 5, RED); s.fill(circle(540, 820, 30, 14), INK, 255)
    S.append(s)

    s = Scene("Só que não havia foguete nenhum. Era a luz do sol, refletida em nuvens muito altas.",
              "Não era foguete. Era *luz do sol* em *nuvens altas*.", en="No rocket. It was sunlight on high clouds.", hit=True)
    with s.at(220, 400): d.sol(s, 90)
    with s.at(540, 840): d.nuvem(s, 380)
    with s.at(860, 420): d.satelite(s, 260)
    d.seta(s, 290, 460, 480, 760); d.seta(s, 620, 760, 820, 480)
    S.append(s)

    s = Scene("Perto do equinócio, o sol, o satélite e as bases americanas ficavam alinhados. Foi o engano perfeito.",
              "No *equinócio*, sol, satélite e bases ficavam *alinhados*.", en="At the equinox, sun, satellite and bases lined up.")
    with s.at(200, 450): d.sol(s, 70)
    with s.at(540, 620): d.satelite(s, 240)
    with s.at(860, 920): d.globo(s, 150)
    s.s([(260, 490), (860, 830)], 4, RED)
    S.append(s)

    s = Scene("No bunker, Stanislav Petrov desconfiou da máquina. E avisou que era defeito.",
              "No bunker, *Petrov desconfiou* da máquina.", en="In the bunker, Petrov distrusted the machine.")
    with s.at(330, G): b.boneco(s, 460, 'confiante', 'cintura', chapeu='bone')
    with s.at(780, G): d.tela_radar(s, 360, [(.3, -.3)], 'DEFEITO')
    S.append(s)

    S.append(cena_final('short',
        gancho="A história completa do homem que não acreditou na máquina já está no canal.",
        gancho_leg="O vídeo completo *já está no canal*!",
        gancho_en="The full video is already on the channel!"))
    return S
