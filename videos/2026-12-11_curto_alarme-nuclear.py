"""Curto (teaser do longo de 11/12) — Petrov e o falso alarme nuclear. Publicação: 11/12/2026 12:00.
Fontes: Britannica (Stanislav Petrov); History.com; VOA."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="O alarme dizia: 5 mísseis nucleares a caminho. Ele não acreditou #shorts",
    descricao=("Em 26 de setembro de 1983, o sistema de alerta soviético mostrou cinco mísseis nucleares americanos a caminho. "
               "O tenente-coronel Stanislav Petrov decidiu que era defeito. A história completa está no vídeo longo de hoje, às 19h, no canal.\n\n"
               "Fontes: Britannica; History.com; VOA.\n\n"
               "Inscreva-se, curta e compartilhe.\n\n#historia #guerrafria #curiosidades"),
    tags=["história", "stanislav petrov", "guerra fria", "alarme nuclear", "1983", "shorts"],
)
G = 1150

def cenas():
    S = []
    s = Scene("Mil novecentos e oitenta e três. Num bunker perto de Moscou, uma tela acende: míssil nuclear lançado pelos Estados Unidos.",
              "*1983*. Num bunker soviético, a tela acende: *míssil nuclear lançado*.", en="1983. In a Soviet bunker, the screen lights up: nuclear missile launched.", hit=True)
    with s.at(540, 1000): d.tela_radar(s, 620, [(.3, -.3)], 'LANÇAMENTO')
    S.append(s)

    s = Scene("De plantão, o tenente-coronel Stanislav Petrov. Depois veio outro alerta. E outro. Cinco mísseis, segundo a máquina.",
              "De plantão, *Stanislav Petrov*. Depois, *5 mísseis* na tela.", en="On duty, Stanislav Petrov. Then, 5 missiles on screen.")
    with s.at(260, G): b.boneco(s, 420, 'panico', 'cabeca', chapeu='bone')
    for k in range(5):
        with s.at(560 + k * 95, G): d.missil(s, 300, RED)
    S.append(s)

    s = Scene("O protocolo mandava avisar os chefes. E isso podia levar a um contra-ataque nuclear.",
              "Avisar os chefes podia levar a um *contra-ataque nuclear*.", en="Reporting it could lead to a nuclear counterattack.")
    with s.at(300, 820, 1.4): d.telefone_antigo(s, 1.0)
    with s.at(760, G): b.boneco(s, 440, 'bravo', 'apontar', chapeu='cartola', flip=True)
    S.append(s)

    s = Scene("Mas algo não fazia sentido. Um ataque de verdade não começaria com só cinco mísseis.",
              "Um ataque de verdade *não teria só 5 mísseis*.", en="A real attack wouldn't have just 5 missiles.")
    with s.at(330, G): b.boneco(s, 460, 'pensativo', 'queixo', chapeu='bone')
    s.text("5?", 'mao', 200, (760, 640), RED)
    S.append(s)

    s = Scene("Petrov pegou o telefone e relatou: alarme falso. Ele estava certo.",
              "Ele relatou: *alarme falso*. E estava *certo*.", en="He reported: false alarm. And he was right.", hit=True)
    with s.at(400, G): b.boneco(s, 500, 'confiante', 'rosto', chapeu='bone')
    b.balao(s, 680, 520, 'ALARME FALSO!', 60, cauda=(-180, 90))
    S.append(s)

    S.append(cena_final('short',
        gancho="E o mundo só soube disso quinze anos depois. A história completa está no vídeo longo de hoje, às dezenove horas.",
        gancho_leg="O mundo só soube *15 anos depois*. Vídeo longo *hoje às 19h*.",
        gancho_en="The world only found out 15 years later. Long video today at 7 PM."))
    return S
