"""Longo — A Grande Inundação de Melaço de Boston (1919). Publicação: 01/12/2026 19:00.
Fontes: Britannica; NPR (2019); Boston.gov (City Archives); History.com; Mental Floss; Boston.com; APS News."""
import math
from tinta import Scene, RED, GOO, PAPER, INK, bez, arc, circle, rect, wavy, desenhos as d, bonecos as b, cena_final, cta_meio

FORMATO = 'longo'
YOUTUBE = dict(
    titulo="A Onda de Melaço que Matou 21 Pessoas em Boston (1919) | Tinta & Sombra",
    descricao=("Em 15 de janeiro de 1919, um tanque com quase 9 milhões de litros de melaço estourou em Boston. "
               "Uma onda de até 7 metros varreu o bairro North End. A empresa sabia que o tanque vazava e mandou pintá-lo de marrom.\n\n"
               "{capitulos}\n\n"
               "Fontes: Britannica; NPR; City of Boston Archives; History.com; Mental Floss; Boston.com.\n\n"
               "Inscreva-se no Tinta & Sombra, curta e compartilhe.\n\n#historia #boston #curiosidades"),
    tags=["história", "inundação de melaço", "boston 1919", "desastres históricos", "fatos bizarros", "história em desenho"],
)

G = 800  # linha do chão

def cidade(sc, x0=160, x1=1760):
    d.chao(sc, x0, x1, G)
    for x, w, h in ((260, 120, 300), (400, 100, 380), (530, 140, 260)):
        with sc.at(x, G): d.predio(sc, w, h)

def cenas():
    S = []
    # ---------- abertura ----------
    a = Scene("Quinze de janeiro de mil novecentos e dezenove. Meio-dia e meia, em Boston. Um dia de inverno estranhamente quente.",
              "15 de janeiro de *1919*. Meio-dia e meia, em *Boston*.", en="January 15, 1919. Half past noon, in Boston.")
    cidade(a)
    with a.at(1300, G): d.tanque_cilindro(a, 380, 520)
    with a.at(1650, 190): d.sol(a, 55)
    a.text("BOSTON, 1919", 'sc', 84, (960, 120))
    S.append(a)

    s = Scene("Pessoas almoçavam, crianças brincavam na rua, e trabalhadores descansavam ao lado de um tanque gigante.",
              "Gente almoçando, *crianças brincando*… ao lado de um tanque gigante.", en="People eating lunch, children playing… next to a giant tank.")
    d.chao(s, 160, 1760, G)
    with s.at(1450, G): d.tanque_cilindro(s, 380, 560)
    with s.at(380, G): b.boneco(s, 360, 'feliz', 'frente')
    with s.at(640, G): b.boneco(s, 230, 'risada', 'cima')
    with s.at(820, G): b.boneco(s, 220, 'feliz', 'correndo', flip=True)
    with s.at(1080, G): b.boneco(s, 340, 'dormindo', 'sentado', chapeu='bone')
    b.zzz(s, 1120, 360)
    S.append(s)

    s = Scene("De repente, um barulho que ninguém esqueceria. Parecia uma metralhadora.",
              "De repente, um barulho… parecia uma *metralhadora*.", en="Suddenly, a noise… like a machine gun.", hit=True)
    d.chao(s, 160, 1760, G)
    with s.at(1300, G): d.tanque_cilindro(s, 380, 560)
    for k, (x, y) in enumerate(((1530, 330), (1600, 420), (1560, 520), (1080, 380), (1020, 470))):
        s.s(circle(x, y, 10, 10), 4); s.s([(x - 30 if x > 1300 else x + 30, y + 8), (x - 70 if x > 1300 else x + 70, y + 20)], 2)
    b.grito(s, 1300, 130, 'RA-TA-TA-TA!', 90, RED)
    with s.at(500, G): b.boneco(s, 380, 'surpreso', 'rosto')
    with s.at(760, G): b.boneco(s, 340, 'medo', 'abraco_proprio')
    S.append(s)

    s = Scene("Segundos depois, uma onda escura, de até sete metros de altura, avançava pelas ruas.",
              "Segundos depois, uma *onda de até 7 metros* avançava pelas ruas.", en="Seconds later, a wave up to 7 meters high swept the streets.")
    with s.at(160, G): d.onda(s, 1050, 680)
    for x, e in ((1300, 'panico'), (1480, 'medo'), (1650, 'panico')):
        with s.at(x, G): b.boneco(s, 260, e, 'correndo')
    b.grito(s, 1480, 300, 'CORRE!', 90)
    d.chao(s, 160, 1760, G)
    S.append(s)

    s = Scene("Não era água. Era melaço. E essa é a história de um dos desastres mais estranhos de todos os tempos.",
              "Não era água. Era *melaço*.", en="It wasn't water. It was molasses.")
    s.capitulo = None
    with s.at(700, G): b.boneco(s, 520, 'surpreso', 'cabeca')
    b.balao(s, 1200, 250, 'MELAÇO?!', 90, cauda=(-160, 90))
    goo = wavy(160, 1760, 760, 8, 160)
    s.s(goo, 4); s.fill(goo + [(1760, 820), (160, 820)], GOO, 200)
    S.append(s)

    s = Scene("Mas para entender como isso aconteceu, a gente precisa voltar quatro anos no tempo.",
              "Para entender, vamos voltar *4 anos* no tempo.", en="To understand it, let's go back four years.")
    with s.at(760, 450): d.relogio(s, 220, 10, 50)
    s.s(arc(760, 450, 300, 300, 200, 330, 30), 5, RED)
    d.seta(s, 1000, 260, 1050, 230)
    s.text("1915", 'mao', 200, (1350, 450), RED)
    S.append(s)

    # ---------- o tanque ----------
    s = Scene("Em mil novecentos e quinze, a empresa Purity Distilling construiu um tanque enorme no bairro de North End, perto do porto.",
              "Em *1915*, a Purity Distilling construiu um tanque enorme perto do porto.", en="In 1915, Purity Distilling built a huge tank near the harbor.")
    s.capitulo = "O tanque"
    d.chao(s, 160, 1100, G)
    with s.at(700, G): d.tanque_cilindro(s, 420, 560)
    with s.at(1450, G - 10): d.agua(s, 620, 3)
    with s.at(1450, G - 40, .9): d.navio(s, 380)
    s.text("North End", 'mao', 70, (700, 120))
    S.append(s)

    s = Scene("Ele tinha quinze metros de altura e vinte e sete de largura. Cabiam quase nove milhões de litros.",
              "*15 m* de altura, *27 m* de largura: quase *9 milhões de litros*.", en="15 m tall, 27 m wide: almost 9 million liters.")
    d.chao(s, 160, 1760, G)
    with s.at(960, G): d.tanque_cilindro(s, 640, 600)
    d.regua(s, 1330, 200, G)
    s.text("15 m", 'mao', 70, (1440, 480), RED)
    with s.at(560, G): b.boneco(s, 140, 'surpreso', 'baixo')
    S.append(s)

    s = Scene("O melaço chegava de navio do Caribe. Dele, se fazia rum e álcool industrial.",
              "O melaço vinha de navio do Caribe e virava *rum* e *álcool industrial*.", en="Molasses came by ship from the Caribbean and became rum and industrial alcohol.")
    with s.at(450, 720): d.agua(s, 600, 2)
    with s.at(450, 700): d.navio(s, 420)
    d.seta(s, 720, 520, 980, 520)
    with s.at(1180, G): d.garrafa(s, 260)
    with s.at(1420, G): d.garrafa(s, 300)
    s.text("RUM", 'mao', 54, (1180, 690))
    S.append(s)

    s = Scene("E álcool, naquela época, valia ouro: a Primeira Guerra Mundial precisava dele para fabricar munição.",
              "Na *Primeira Guerra*, álcool virava *munição*.", en="In World War I, alcohol was used to make munitions.")
    d.chao(s, 160, 1760, G)
    with s.at(700, G): d.canhao(s, 380)
    with s.at(1150, G): b.boneco(s, 380, 'bravo', 'apontar', chapeu='capacete', flip=True)
    with s.at(1450, G): d.garrafa(s, 220)
    S.append(s)

    s = Scene("Por isso, o tanque foi construído às pressas. E o homem encarregado da obra não era engenheiro.",
              "O tanque foi feito *às pressas*. E o responsável *não era engenheiro*.", en="The tank was rushed. And the man in charge wasn't an engineer.")
    d.chao(s, 160, 1760, G)
    with s.at(1250, G): d.tanque_cilindro(s, 420, 520)
    for x in (1010, 1490):
        s.s([(x, G), (x, 220)], 3)
    for y in (300, 450, 600):
        s.s([(1010, y), (1490, y)], 2)
    with s.at(560, G): b.boneco(s, 420, 'confiante', 'ombros', chapeu='cartola')
    b.balao(s, 640, 170, 'tá ótimo!', 60, cauda=(-40, 80))
    S.append(s)

    s = Scene("Ele nunca encheu o tanque com água para testar se aguentava o peso. Simplesmente começou a usar.",
              "Nunca fizeram o *teste com água*. Só começaram a usar.", en="It was never tested with water. They just started using it.")
    d.chao(s, 160, 1760, G)
    with s.at(1200, G): d.tanque_cilindro(s, 420, 520)
    with s.at(600, G, 1.6): d.balde(s, 160)
    s.s([(450, 300), (760, 640)], 8, RED); s.s([(760, 300), (450, 640)], 8, RED)
    s.text("TESTE", 'mao', 70, (600, 230), RED)
    S.append(s)

    # ---------- os vazamentos ----------
    s = Scene("E o tanque vazava. Desde o primeiro dia.", "E o tanque *vazava*. Desde o primeiro dia.", en="And the tank leaked. From day one.", hit=True)
    s.capitulo = "Os vazamentos"
    d.chao(s, 160, 1760, G)
    with s.at(960, G): d.tanque_cilindro(s, 520, 600)
    for x in (760, 860, 1000, 1110, 1180):
        s.s([(x, 260 + (x % 7) * 20), (x + 3, 420 + (x % 5) * 30)], 5, GOO)
        b.gota(s, x + 3, 460 + (x % 5) * 30, 16)
    S.append(s)

    s = Scene("O melaço escorria pelas emendas do aço. Crianças do bairro levavam baldes para recolher o doce.",
              "Crianças levavam *baldes* para recolher o melaço que escorria.", en="Kids brought buckets to collect the leaking molasses.")
    d.chao(s, 160, 1760, G)
    with s.at(1250, G): d.tanque_cilindro(s, 460, 560)
    s.s([(1050, 520), (1052, 700)], 5, GOO)
    with s.at(600, G): b.boneco(s, 260, 'risada', 'frente')
    with s.at(840, G): b.boneco(s, 240, 'feliz', 'baixo')
    with s.at(1030, G, .55): d.balde(s, 160)
    with s.at(700, G, .5): d.balde(s, 160)
    S.append(s)

    s = Scene("Os moradores reclamavam. Um funcionário chegou a avisar que o tanque podia estourar.",
              "Moradores reclamavam. Um funcionário *avisou do perigo*.", en="Residents complained. A worker warned of the danger.")
    d.chao(s, 160, 1760, G)
    with s.at(560, G): b.boneco(s, 420, 'medo', 'frente')
    b.balao(s, 520, 170, 'VAI ESTOURAR!', 64, cauda=(30, 80))
    with s.at(1150, G): b.boneco(s, 420, 'confiante', 'cintura', chapeu='cartola', flip=True)
    b.balao(s, 1300, 200, 'bobagem.', 56, cauda=(-60, 80))
    S.append(s)

    s = Scene("E qual foi a solução da empresa? Pintar o tanque de marrom, para os vazamentos não aparecerem.",
              "A solução da empresa? *Pintar o tanque de marrom.*", en="The company's solution? Paint the tank brown.", hit=True)
    d.chao(s, 160, 1760, G)
    with s.at(1150, G): d.tanque_pintado(s, 480, 560)
    with s.at(600, G): b.boneco(s, 400, 'confiante', 'apontar', chapeu='bone')
    s.s([(800, 450), (880, 420)], 8, GOO)
    b.grito(s, 520, 160, 'PRONTO!', 90, RED)
    S.append(s)

    s = Scene("Em mil novecentos e dezoito, alguém ainda ligou para a empresa ameaçando explodir o tanque com dinamite.",
              "Em *1918*, alguém ligou ameaçando explodir o tanque com *dinamite*.", en="In 1918, someone called threatening to blow up the tank with dynamite.")
    with s.at(560, 700): d.telefone_antigo(s, 1.5)
    with s.at(1000, 760): d.dinamite(s, 1.6)
    with s.at(1450, G): b.boneco(s, 420, 'malvado', 'frente', flip=True)
    S.append(s)

    s = Scene("Guarde essa ameaça. Ela vai voltar nessa história.", "Guarde essa ameaça. *Ela vai voltar.*", en="Remember that threat. It will come back.")
    with s.at(760, G): b.boneco(s, 500, 'pensativo', 'queixo')
    s.s(arc(1200, 300, 230, 150, 0, 360, 40), 4)
    for k, f in enumerate((.4, .6, .8)):
        s.s(circle(760 + 440 * (1 - f) + 50, 380 + 120 * (1 - f), 12 - k * 3, 10), 3)
    with s.at(1200, 400, .8): d.dinamite(s, 1.0)
    b.interrogacoes(s, 1420, 200)
    S.append(s)

    S.append(cta_meio('longo'))

    # ---------- o dia ----------
    s = Scene("Agora, voltamos para janeiro de mil novecentos e dezenove. Dias antes, um navio despejou mais melaço no tanque, deixando-o quase cheio.",
              "Dias antes, um navio *encheu o tanque* quase até a boca.", en="Days before, a ship filled the tank almost to the top.")
    s.capitulo = "O dia do desastre"
    d.chao(s, 160, 1150, G)
    with s.at(800, G): d.tanque_cilindro(s, 460, 560)
    s.s([(570, 300), (1030, 300)], 4, RED)
    s.text("CHEIO", 'mao', 60, (800, 260), RED)
    with s.at(1480, 760): d.agua(s, 560, 2)
    with s.at(1480, 740, .9): d.navio(s, 360)
    s.s(bez((1340, 700), (1250, 600), (1150, 500), (1035, 300), 20), 6)
    S.append(s)

    s = Scene("Na manhã do desastre, a temperatura subiu de repente. O frio intenso deu lugar a um dia quase ameno.",
              "Na manhã do desastre, a *temperatura subiu* de repente.", en="On the morning of the disaster, the temperature suddenly rose.")
    with s.at(700, G): d.termometro(s, 560, 0.75)
    d.seta(s, 820, 600, 820, 300)
    with s.at(1300, 330): d.sol(s, 90)
    with s.at(1300, G): b.boneco(s, 300, 'feliz', 'cima')
    S.append(s)

    s = Scene("O melaço dentro do tanque se expandiu. E o aço, já fraco, chegou ao limite.",
              "O melaço se expandiu. E o aço chegou ao *limite*.", en="The molasses expanded. And the steel reached its limit.")
    d.chao(s, 160, 1760, G)
    with s.at(960, G): d.tanque_cilindro(s, 520, 560)
    for s_ in (-1, 1):
        s.s(arc(960, 520, 330, 260, -40 if s_ > 0 else 140, 40 if s_ > 0 else 220, 16), 3, RED)
    s.s([(900, 760), (930, 650), (890, 560), (940, 470)], 5, RED)
    d.seta(s, 1240, 420, 1360, 380); d.seta(s, 680, 420, 560, 380); d.seta(s, 1240, 620, 1360, 660); d.seta(s, 680, 620, 560, 660)
    S.append(s)

    s = Scene("Ao meio-dia e meia, os rebites começaram a estourar, um atrás do outro.",
              "Ao *meio-dia e meia*, os rebites começaram a estourar.", en="At 12:30, the rivets began to pop, one after another.", hit=True)
    d.chao(s, 160, 1760, G)
    with s.at(960, G): d.tanque_cilindro(s, 520, 560)
    for k, (x, y) in enumerate(((1320, 300), (1420, 380), (1380, 520), (600, 340), (520, 460), (640, 560))):
        s.s(circle(x, y, 12, 10), 4); s.fill(circle(x, y, 12, 10), INK, 255)
    b.grito(s, 1500, 200, 'POP!', 100, RED); b.grito(s, 450, 220, 'POP!', 90, RED)
    S.append(s)

    s = Scene("O tanque se abriu como uma flor de aço. E quase nove milhões de litros de melaço foram para a rua de uma só vez.",
              "O tanque se abriu. *9 milhões de litros* de uma só vez.", en="The tank burst open. 9 million liters at once.")
    with s.at(960, G): d.tanque_aberto(s, 520, 560)
    spill = bez((640, G), (400, G - 60), (250, G - 20), (160, G), 20) + bez((1760, G), (1600, G - 30), (1450, G - 70), (1280, G), 20)
    goo = [(160, G)] + bez((160, G - 30), (500, G - 200), (1400, G - 220), (1760, G - 30), 40) + [(1760, G + 20), (160, G + 20)]
    s.s(goo[:-2], 5); s.fill(goo, GOO, 200)
    S.append(s)

    # ---------- a onda ----------
    s = Scene("A onda tinha até sete metros de altura, e corria a cerca de cinquenta e seis quilômetros por hora.",
              "Até *7 metros* de altura, a cerca de *56 km/h*.", en="Up to 7 meters high, at about 56 km/h.")
    s.capitulo = "A onda"
    with s.at(160, G): d.onda(s, 1100, 680)
    d.regua(s, 1500, 120, G)
    s.text("7 m", 'mao', 90, (1620, 430), RED)
    for y in (300, 360, 420):
        s.s([(1330, y), (1440, y)], 3)
    d.chao(s, 160, 1760, G)
    S.append(s)

    s = Scene("Ninguém conseguia correr mais rápido do que aquilo.", "Ninguém conseguia correr *mais rápido*.", en="No one could outrun it.")
    with s.at(160, G, .8): d.onda(s, 900, 650)
    for x, e, h in ((1000, 'panico', 320), (1250, 'medo', 300), (1500, 'panico', 340)):
        with s.at(x, G): b.boneco(s, h, e, 'correndo')
    b.balao(s, 1500, 170, 'SOCORRO!', 64, cauda=(-20, 90))
    d.chao(s, 160, 1760, G)
    S.append(s)

    s = Scene("A onda entortou as vigas do trem elevado, arrancou o quartel dos bombeiros da base, e jogou um caminhão no porto.",
              "Entortou o *trem elevado*, arrancou o *quartel dos bombeiros* e jogou um caminhão no porto.",
              en="It bent the elevated railway, ripped the fire station off its base and threw a truck into the harbor.")
    d.chao(s, 160, 1200, G)
    with s.at(180, G): d.trem_elevado(s, 700, 380, torto=True)
    with s.at(1050, G - 30): d.casa(s, 200, 220)
    s.text("BOMBEIROS", 'mao', 34, (1050, 600))
    with s.at(1550, G): d.agua(s, 400, 2)
    with s.at(1500, G - 40): d.caminhao(s, 240, inclinado=35)
    goo = wavy(160, 1250, G - 40, 10, 140)
    s.s(goo, 4); s.fill(goo + [(1250, G + 20), (160, G + 20)], GOO, 190)
    S.append(s)

    s = Scene("E o pior: melaço não é água. Quanto mais a pessoa se mexia, mais ficava presa.",
              "Melaço não é água: quanto mais você se mexe, *mais fica preso*.", en="Molasses isn't water: the more you move, the more stuck you get.")
    goo = wavy(160, 1760, 620, 10, 160)
    s.s(goo, 5); s.fill(goo + [(1760, 830), (160, 830)], GOO, 200)
    with s.at(700, G): b.boneco(s, 420, 'panico', 'cima', corte=-185)
    with s.at(1200, G): b.boneco(s, 380, 'medo', 'cima', corte=-180)
    b.grito(s, 950, 150, 'NÃO CONSIGO SAIR!', 70)
    S.append(s)

    s = Scene("E, conforme a tarde esfriava, o melaço ficava ainda mais grosso, quase como cola.",
              "Com o frio da tarde, o melaço virou quase *cola*.", en="As the afternoon cooled, the molasses became almost like glue.")
    with s.at(560, G): d.termometro(s, 520, 0.2)
    d.seta(s, 680, 320, 680, 620)
    goo = wavy(900, 1700, 560, 6, 120)
    s.s(goo, 5); s.fill(goo + [(1700, G), (900, G)], GOO, 230)
    for x in (1000, 1180, 1360, 1540):
        s.s(bez((x, 560), (x + 10, 480), (x - 10, 420), (x + 5, 360), 10), 3, GOO)
    S.append(s)

    s = Scene("Vinte e uma pessoas morreram, entre elas crianças. Cento e cinquenta ficaram feridas. Dezenas de cavalos também não sobreviveram.",
              "*21 mortos*, *150 feridos* e dezenas de cavalos.", en="21 dead, 150 injured and dozens of horses.", hit=True)
    d.chao(s, 160, 1760, G)
    for x in (500, 700, 900, 1100, 1300):
        with s.at(x, G): d.tumulo(s, 120)
    with s.at(1550, G): d.vela(s, 200)
    s.text("21", 'mao', 180, (900, 230), RED)
    S.append(s)

    # ---------- resgate e limpeza ----------
    s = Scene("Bombeiros, marinheiros e moradores tentaram ajudar. Mas cada passo era uma luta.",
              "Bombeiros e marinheiros tentaram ajudar. *Cada passo era uma luta.*", en="Firefighters and sailors tried to help. Every step was a struggle.")
    s.capitulo = "Resgate e limpeza"
    goo = wavy(160, 1760, 700, 8, 160)
    s.s(goo, 5); s.fill(goo + [(1760, 830), (160, 830)], GOO, 200)
    for x, e in ((600, 'bravo'), (960, 'medo'), (1320, 'bravo')):
        with s.at(x, G): b.boneco(s, 420, e, 'frente', chapeu='capacete', corte=-110)
    S.append(s)

    s = Scene("Para limpar, usaram água salgada do mar, bombeada por um barco dos bombeiros, e areia para absorver o melaço.",
              "Usaram *água do mar* e *areia* para limpar.", en="They used seawater and sand to clean it up.")
    with s.at(600, 740): d.agua(s, 700, 2)
    with s.at(560, 720): d.barco_bombeiro(s, 420)
    goo = wavy(1100, 1760, 700, 6, 120)
    s.s(goo, 4); s.fill(goo + [(1760, G), (1100, G)], GOO, 180)
    with s.at(1450, 700): b.boneco(s, 300, 'bravo', 'frente', chapeu='bone')
    with s.at(1300, 700): d.pa(s, 260)
    S.append(s)

    s = Scene("O trabalho levou semanas. Foram mais de oitenta mil horas de trabalho.",
              "Semanas de limpeza: mais de *80 mil horas* de trabalho.", en="Weeks of cleanup: over 80,000 hours of work.")
    d.chao(s, 160, 1760, G)
    for x in (500, 800, 1100):
        with s.at(x, G): b.boneco(s, 320, 'triste', 'frente', chapeu='bone')
        with s.at(x + 120, G): d.pa(s, 240)
    with s.at(1480, 400): d.relogio(s, 150, 3, 45)
    S.append(s)

    s = Scene("O porto de Boston ficou marrom até o verão.", "O porto de Boston ficou *marrom até o verão*.", en="Boston Harbor stayed brown until summer.")
    agua = wavy(160, 1760, 520, 8, 140)
    s.s(agua, 4); s.fill(agua + [(1760, 820), (160, 820)], GOO, 150)
    for y in (600, 680, 760):
        s.s(wavy(200, 1720, y, 6, 90), 2, PAPER)
    with s.at(1450, 230): d.sol(s, 80)
    with s.at(600, 520, .8): d.navio(s, 360)
    S.append(s)

    s = Scene("E a última vítima só foi encontrada quatro meses depois, no fundo do porto.",
              "A última vítima só foi achada *4 meses depois*.", en="The last victim was found only four months later.")
    with s.at(700, 700): d.calendario(s, 300, '4 MESES')
    agua = wavy(1000, 1760, 560, 6, 120)
    s.s(agua, 4); s.fill(agua + [(1760, G), (1000, G)], GOO, 120)
    with s.at(1380, 700): d.vela(s, 180)
    S.append(s)

    # ---------- o julgamento ----------
    s = Scene("Então veio a pergunta: de quem era a culpa?", "Então veio a pergunta: *de quem era a culpa?*", en="Then came the question: whose fault was it?")
    s.capitulo = "O julgamento"
    with s.at(960, G): b.boneco(s, 540, 'pensativo', 'queixo')
    b.interrogacoes(s, 1200, 220, 1.4, 3)
    S.append(s)

    s = Scene("A empresa tinha uma resposta pronta: anarquistas teriam colocado uma bomba no tanque. Lembra da ameaça com dinamite?",
              "A empresa culpou *anarquistas* e uma *bomba*. Lembra da dinamite?", en="The company blamed anarchists and a bomb. Remember the dynamite?")
    with s.at(600, G): b.boneco(s, 460, 'confiante', 'apontar', chapeu='cartola')
    b.balao(s, 640, 160, 'FOI UMA BOMBA!', 64, cauda=(0, 80))
    with s.at(1300, G - 20): d.dinamite(s, 1.8)
    s.text("?", 'mao', 160, (1480, 300), RED)
    S.append(s)

    s = Scene("Mais de cem moradores processaram a empresa. O caso durou seis anos, e ouviu mais de três mil testemunhas.",
              "Mais de *100 moradores* processaram. *6 anos* e mais de *3 mil testemunhas*.", en="Over 100 residents sued. Six years and more than 3,000 witnesses.")
    with s.at(960, G): d.balanca(s, 520)
    with s.at(960, G + 30, 1.6): d.multidao(s, 900, 12, 110)
    S.append(s)

    s = Scene("No fim, a Justiça concluiu: não houve bomba. O tanque estourou porque foi mal construído.",
              "Veredito: *não houve bomba*. O tanque era *mal construído*.", en="Verdict: there was no bomb. The tank was badly built.", hit=True)
    with s.at(700, G): d.balanca(s, 480)
    with s.at(1150, 560, 1.4): d.martelo_juiz(s)
    s.text("CULPADA", 'mao', 120, (1350, 230), RED)
    S.append(s)

    s = Scene("Foi um dos primeiros grandes processos do país a usar peritos técnicos, e ele mudou as regras da engenharia nos Estados Unidos.",
              "O caso mudou as *regras da engenharia* nos Estados Unidos.", en="The case changed engineering rules in the United States.")
    with s.at(700, G): b.boneco(s, 460, 'confiante', 'apontar', chapeu='capacete')
    with s.at(1250, G, 1.7): d.pergaminho(s, 340, 300, linhas=6)
    S.append(s)

    s = Scene("Depois dele, obras como aquela passaram a exigir cálculos e a assinatura de engenheiros responsáveis.",
              "Obras passaram a exigir *cálculos* e *engenheiros responsáveis*.", en="Projects began to require calculations and licensed engineers.")
    s.s(rect(500, 150, 920, 600), 5)
    for k in range(1, 6):
        s.s([(500, 150 + k * 100), (1420, 150 + k * 100)], 1)
        s.s([(500 + k * 153, 150), (500 + k * 153, 750)], 1)
    with s.at(960, 650): d.tanque_cilindro(s, 260, 360)
    s.s(circle(1300, 650, 70, 30), 5, RED); s.text("OK", 'mao', 60, (1300, 652), RED)
    S.append(s)

    # ---------- final ----------
    s = Scene("E tem um detalhe que parece roteiro de filme: no dia seguinte ao desastre, os Estados Unidos aprovaram a Lei Seca.",
              "No dia seguinte, os EUA aprovaram a *Lei Seca*.", en="The very next day, the US ratified Prohibition.")
    s.capitulo = "O que ficou"
    with s.at(800, G): d.garrafa(s, 420, x_vermelho=True)
    with s.at(1250, G): b.boneco(s, 420, 'surpreso', 'rosto')
    s.text("16/01/1919", 'mao', 70, (800, 150))
    S.append(s)

    s = Scene("Hoje, onde ficava o tanque, existe um parque com um campo de beisebol e uma pequena placa.",
              "Hoje, no lugar, há um *parque* e uma pequena *placa*.", en="Today, there's a park and a small plaque there.")
    d.chao(s, 160, 1760, G)
    with s.at(900, G - 20, .9): d.campo_beisebol(s, 600)
    with s.at(400, G): d.arvore(s, 300)
    with s.at(1450, G): d.placa(s, 240, 140)
    with s.at(1650, G): d.arvore(s, 260)
    S.append(s)

    s = Scene("Mas os moradores contavam que, em dias quentes, o bairro cheirou a melaço por décadas.",
              "Em dias quentes, o bairro *cheirou a melaço* por décadas.", en="On hot days, the neighborhood smelled of molasses for decades.")
    d.chao(s, 160, 1760, G)
    for x, w, h in ((400, 240, 260), (720, 220, 220), (1040, 250, 280)):
        with s.at(x, G): d.casa(s, w, h)
    with s.at(1500, G): b.boneco(s, 400, 'nojo', 'queixo')
    with s.at(1500, 200): d.sol(s, 60)
    for x in (420, 720, 1040):
        s.s([(x + 18 * math.sin(y / 30), y) for y in range(470, 230, -6)], 4, RED)
    S.append(s)

    S.append(cena_final('longo'))
    S[0].capitulo = 'Introdução'
    return S

def _thumb():
    t = Scene("")
    d.chao(t, 60, 1150, 900)
    with t.at(60, 900): d.onda(t, 820, 760)
    with t.at(1000, 900): b.boneco(t, 420, 'panico', 'cabeca')
    return t

THUMB = dict(palavras=['ONDA', 'DE', 'MELAÇO'], vermelha='MELAÇO', cena=_thumb)
