from .engine import Scene, INK, RED, GOO, PAPER, SHADE, bez, arc, circle, rect, wavy, line
from . import desenhos, bonecos

def cta_meio(fmt='longo'):
    """Chamada no meio do vídeo longo (coloque por volta de 1/3 do roteiro)."""
    from . import bonecos as b
    sc = Scene("Se você está curtindo essa história, se inscreva no canal e ative o sininho. Agora, vamos continuar.",
               "Curtindo a história? *Inscreva-se* e ative o *sininho*!",
               en="Enjoying the story? Subscribe and turn on notifications!")
    if fmt == 'longo':
        with sc.at(600, 800): b.boneco(sc, 520, 'risada', 'apontar')
        b.botao_inscrever(sc, 1180, 430, 520)
        b.sino(sc, 1560, 420, 1.3)
        b.balao(sc, 640, 170, 'ei, você!', 56, cauda=(-20, 80))
    else:
        with sc.at(330, 1180): b.boneco(sc, 520, 'risada', 'apontar')
        b.botao_inscrever(sc, 700, 720, 420); b.sino(sc, 760, 480, 1.2)
    return sc

def cena_final(fmt='short', gancho=None, gancho_leg=None, gancho_en=None):
    """Encerramento padrão com bordão e chamada para inscrever, curtir e compartilhar.
    Nos Shorts, passe o gancho para o vídeo longo, ex.:
      gancho="A história completa está no vídeo longo de hoje, às dezenove horas, aqui no canal."
      gancho_leg="História completa: vídeo longo *hoje às 19h* no canal!"
      gancho_en="Full story: long video today at 7 PM on the channel!"
    """
    from . import desenhos as d, bonecos as b
    if fmt == 'short':
        narr = (gancho + ' ' if gancho else '') + "Inscreva-se, curte e compartilha. A história não esquece. Mas às vezes, ela esconde."
        leg = gancho_leg or "A história não esquece. Mas às vezes, ela *esconde*."
        en = gancho_en or "History never forgets. But sometimes, it hides."
        sc = Scene(narr, leg + " *Inscreva-se, curta e compartilhe!*",
                   en=en + " Subscribe, like and share!", min_dur=5.0, pad=1.5)
        sc.text("TINTA & SOMBRA", 'sc', 92, (540, 330))
        with sc.at(540, 600, 0.45): d.penapena_logo(sc)
        with sc.at(300, 1200): b.boneco(sc, 460, 'feliz', 'joinha')
        b.botao_inscrever(sc, 720, 820, 400)
        b.joinha(sc, 640, 1050, 0.9); b.compartilhar(sc, 860, 1060, 0.9)
    else:
        sc = Scene("A história não esquece. Mas às vezes, ela esconde. Se você gostou, curta o vídeo, compartilhe com alguém, "
                   "e se inscreva no Tinta e Sombra. Até a próxima história.",
                   "A história não esquece. Mas às vezes, ela *esconde*. Curta, compartilhe e *inscreva-se*!",
                   en="History never forgets. But sometimes, it hides. Like, share and subscribe!", min_dur=6.0, pad=1.5)
        with sc.at(300, 660, 0.75): d.penapena_logo(sc)
        sc.text("TINTA & SOMBRA", 'sc', 110, (1000, 170))
        with sc.at(820, 800): b.boneco(sc, 460, 'feliz', 'joinha')
        b.botao_inscrever(sc, 1350, 380, 480)
        b.joinha(sc, 1240, 620, 1.0); b.compartilhar(sc, 1480, 630, 1.0); b.sino(sc, 1660, 380, 1.0)
    return sc
