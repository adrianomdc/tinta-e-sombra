from .engine import Scene, INK, RED, GOO, PAPER, SHADE, bez, arc, circle, rect, wavy, line
from . import desenhos

def cena_final(fmt='short'):
    """Cartão de encerramento padrão do canal (narração com o bordão)."""
    from . import desenhos as d
    sc = Scene("A história não esquece. Mas às vezes, ela esconde.", caption='')
    if fmt == 'short':
        with sc.at(540, 920, 1.0): d.penapena_logo(sc)
        sc.text("TINTA & SOMBRA", 'sc', 104, (540, 400))
        sc.text("A história não esquece.", 'italico', 68, (540, 1190))
        sc.text("Mas às vezes, ela esconde.", 'italico', 68, (540, 1280))
        sc.text("Siga para mais histórias", 'sc', 48, (540, 1440), RED)
    else:
        with sc.at(560, 760, 1.15): d.penapena_logo(sc)
        sc.text("TINTA & SOMBRA", 'sc', 120, (1220, 380))
        sc.text("A história não esquece.", 'italico', 64, (1220, 540))
        sc.text("Mas às vezes, ela esconde.", 'italico', 64, (1220, 625))
        sc.text("Inscreva-se para mais histórias", 'sc', 46, (1220, 760), RED)
    return sc
