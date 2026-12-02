"""Curto (2º corte do longo de 07/12) — Medalhas para os emus. Publicação: 08/12/2026 12:00.
Fontes: Britannica (Emu War); Scientific American; Australian Geographic; National Geographic."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="O exército perdeu para emus e o Parlamento sugeriu medalhas… para as aves #shorts",
    descricao=("Na Guerra dos Emus de 1932, o major Meredith gastou cerca de 10 balas por ave e chegou a dizer que os emus "
               "encaravam metralhadoras com a invulnerabilidade de tanques. No Parlamento, a piada: as medalhas deviam ir para os emus. "
               "O vídeo completo já está no canal.\n\n"
               "Fontes: Britannica; Scientific American; Australian Geographic; National Geographic.\n\n"
               "Inscreva-se, curta e compartilhe.\n\n#historia #curiosidades #guerradosemus"),
    tags=["história", "guerra dos emus", "emu war", "austrália", "curiosidades", "shorts"],
)
G = 1150

def cenas():
    S = []
    s = Scene("Na Guerra dos Emus, o exército australiano tentou de tudo. Até prender uma metralhadora num caminhão.",
              "Na *Guerra dos Emus*, tentaram até uma *metralhadora num caminhão*.", en="In the Emu War, they even tried a machine gun on a truck.")
    d.chao(s, 80, 1000, G)
    with s.at(420, G): d.caminhao(s, 560)
    with s.at(360, G - 225, .55): d.metralhadora(s, 360)
    with s.at(880, G): d.emu(s, 300, correndo=True, olhar='debochado')
    S.append(s)

    s = Scene("No terreno esburacado, o caminhão não alcançava as aves. E ninguém conseguia mirar.",
              "O caminhão *não alcançava* as aves. Ninguém conseguia *mirar*.", en="The truck couldn't catch the birds. No one could aim.")
    d.chao(s, 80, 1000, G)
    with s.at(360, G): d.caminhao(s, 460, inclinado=-8)
    b.grito(s, 360, 760, 'TUM! TUM!', 80)
    with s.at(820, G): d.emu(s, 320, correndo=True)
    S.append(s)

    s = Scene("O major Meredith calculou: cerca de dez balas para cada emu abatido.",
              "O major calculou: *10 balas* para cada emu.", en="The major calculated: 10 bullets per emu.")
    with s.at(300, G): b.boneco(s, 440, 'pensativo', 'queixo', chapeu='capacete')
    s.text("10 balas", 'mao', 90, (720, 560), RED)
    s.text("=", 'mao', 90, (720, 680))
    with s.at(740, G): d.emu(s, 320)
    S.append(s)

    s = Scene("Anos depois, ele disse que os emus encaravam metralhadoras com a invulnerabilidade de tanques.",
              "Os emus encaravam metralhadoras com a *invulnerabilidade de tanques*.", en="The emus faced machine guns with the invulnerability of tanks.", hit=True)
    d.chao(s, 80, 1000, G)
    with s.at(300, G): d.emu(s, 520, olhar='bravo')
    s.text("=", 'mao', 130, (560, 820), RED)
    with s.at(800, G - 30, .7): d.tanque_guerra(s, 400)
    S.append(s)

    s = Scene("No Parlamento, alguém perguntou se haveria medalhas para essa guerra. A resposta: para os emus, que venceram todos os rounds.",
              "Medalhas? *Para os emus*, que venceram *todos os rounds*.", en="Medals? For the emus, who won every round.")
    d.chao(s, 80, 1000, G)
    with s.at(540, G): d.emu(s, 620, olhar='debochado')
    s.s(circle(680, 840, 44, 20), 5, RED); s.fill(circle(680, 840, 44, 20), RED, 255)
    b.estrelinha(s, 680, 840, 18)
    S.append(s)

    S.append(cena_final('short',
        gancho="O vídeo completo da Guerra dos Emus já está no canal.",
        gancho_leg="O vídeo completo *já está no canal*!",
        gancho_en="The full video is already on the channel!"))
    return S
