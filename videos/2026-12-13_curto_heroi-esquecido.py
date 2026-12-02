"""Curto (3º corte do longo de 11/12) — O herói que foi repreendido. Publicação: 13/12/2026 12:00.
Fontes: Britannica (Stanislav Petrov); VOA (Petrov dies at 77); The Register (obituário, 2017)."""
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final

FORMATO = 'short'
YOUTUBE = dict(
    titulo="Ele evitou uma guerra nuclear e levou bronca #shorts",
    descricao=("Em 1983, Stanislav Petrov decidiu que um alerta de mísseis nucleares era falso, e estava certo. "
               "Em vez de medalha, foi repreendido. A história ficou em segredo por 15 anos. O vídeo completo já está no canal.\n\n"
               "Fontes: Britannica; VOA; The Register.\n\n"
               "Inscreva-se, curta e compartilhe.\n\n#historia #guerrafria #curiosidades"),
    tags=["história", "stanislav petrov", "guerra fria", "herói esquecido", "1983", "shorts"],
)
G = 1150

def cenas():
    S = []
    s = Scene("Em mil novecentos e oitenta e três, Stanislav Petrov viu cinco mísseis nucleares numa tela. E decidiu que era um alarme falso.",
              "Em *1983*, Petrov viu *5 mísseis* na tela e disse: *alarme falso*.", en="In 1983, Petrov saw 5 missiles on screen and said: false alarm.")
    with s.at(300, G): b.boneco(s, 440, 'confiante', 'rosto', chapeu='bone')
    with s.at(770, G): d.tela_radar(s, 380, [(.3, -.3), (.5, -.1), (.1, -.5)], None)
    S.append(s)

    s = Scene("Ele estava certo. Talvez tenha evitado uma guerra nuclear.",
              "Ele estava *certo*. Talvez tenha evitado *uma guerra nuclear*.", en="He was right. He may have prevented a nuclear war.")
    with s.at(540, G): b.boneco(s, 560, 'feliz', 'cima', chapeu='bone')
    with s.at(830, 480): d.globo(s, 120)
    S.append(s)

    s = Scene("E o que ele ganhou? Uma bronca. Foi repreendido por falhas no registro daquela noite.",
              "O prêmio? *Uma bronca* por falhas no registro.", en="His reward? A reprimand over the logbook.", hit=True)
    with s.at(300, G): b.boneco(s, 440, 'triste', 'baixo', chapeu='bone')
    with s.at(760, G): b.boneco(s, 460, 'bravo', 'apontar', chapeu='cartola', flip=True)
    b.balao(s, 700, 480, 'O REGISTRO!', 56, cauda=(-40, 80))
    S.append(s)

    s = Scene("Reconhecer o herói seria admitir que o sistema tinha falhado. Então, tudo ficou em segredo.",
              "Um herói seria admitir *a falha*. Tudo virou *segredo*.", en="A hero meant admitting failure. It all became secret.")
    with s.at(540, 900, 1.6): d.pergaminho(s, 300, 260, linhas=4)
    s.text("SECRETO", 'mao', 80, (540, 600), RED)
    S.append(s)

    s = Scene("O mundo só conheceu a história quinze anos depois. E Petrov sempre disse: só fiz o meu trabalho.",
              "O mundo só soube *15 anos depois*. Ele dizia: *\"só fiz meu trabalho\"*.", en="The world learned 15 years later. He said: \"I just did my job.\"")
    with s.at(540, G): b.boneco(s, 520, 'neutro', 'ombros', chapeu='bone')
    s.text("1998", 'mao', 110, (540, 380), RED)
    S.append(s)

    S.append(cena_final('short',
        gancho="A história completa de Stanislav Petrov já está no canal.",
        gancho_leg="O vídeo completo *já está no canal*!",
        gancho_en="The full video is already on the channel!"))
    return S
