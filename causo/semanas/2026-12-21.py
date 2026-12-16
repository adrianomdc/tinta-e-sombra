"""Semana 21–27/12/2026. Causos e piadas de pescador tradicionais, que circulam em muitas versões nas rodas de conversa
e na internet (o peixe que pescou o pescador e o soltou por ser pequeno, o peixe comprado na peixaria, a bota pescada,
o peixe "velho e mentiroso", o objeto perdido achado na barriga do peixe, a isca que o pescador comeu etc.),
recontados pelo canal com palavras próprias. Diálogo no estilo novo do CLAUDE.md (15/12/2026)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from motor import F, C

D = dict  # atalho para estados dos personagens/objetos

CAUSOS = {
'lua': C('A lua na rede', 'The moon in the net', 'lua', [
    F('narr', 'Noite de lua cheia, e o Tonho resolveu jogar a rede no rio.', 'Noite de *LUA CHEIA*...', 'A full moon night...', L=True, noite=True, cam='largo', obj=D(p='lua', x=860, y=560, s=0.8)),
    F('tonho', 'Bené, ontem eu pesquei a lua com a minha rede!', 'Pesquei a *LUA* na rede!', 'I caught the moon in my net!', noite=True, tonho=D(braco='alto', olho='arregalado'), obj=D(p='lua', x=540, y=680, s=0.8, anim='sobe'), sfx='splash', sfx_t=0.3),
    F('bene', 'A lua? Ela tá ali no céu, Tonho!', 'Ela tá *ALI NO CÉU*!', "It's right there in the sky!", noite=True, bene=D(olho='desconfiado', braco='aponta'), obj=D(p='lua', x=860, y=560, s=0.6), fx='?'),
    F('tonho', 'Agora tá. Ontem ela dormiu dentro do meu balde.', 'Dormiu *NO MEU BALDE*!', 'It slept in my bucket!', noite=True, tonho=D(braco='segura', emo='zzz'), obj=D(p='lua', x=540, y=720, s=0.6, anim='treme')),
    F('tonho', 'O rio ficou escuro, e os peixes vieram reclamar comigo.', 'Os peixes vieram *RECLAMAR*!', 'The fish came to complain!', noite=True, tonho=D(emo='suor'), obj=D(p='fila', x=540, y=830, s=0.9, anim='pula'), fx='!'),
    F('bene', 'E por que cê devolveu a lua, então?', 'E por que *DEVOLVEU*?', 'So why did you give it back?', noite=True, bene=D(olho='desconfiado', braco='cintura')),
    F('tonho', 'Era minguante, uai. Muito pequena, tive que soltar.', 'Era *MINGUANTE*. Muito pequena!', 'It was a crescent. Too small!', noite=True, tonho=D(emo='risada', braco='cintura'), obj=D(p='lua', x=540, y=680, s=0.6, anim='encolhe')),
    F('narr', 'Dizem que, na lua cheia, o Tonho ainda leva a rede pro rio.', 'Na lua cheia, *LEVA A REDE*', 'He still brings the net at full moon', L=True, noite=True, obj=D(p='lua', x=860, y=560, s=0.8)),
]),
'bota': C('A bota do sapo', "The frog's boot", 'bota', [
    F('narr', 'Tem dia que o peixe some, e o anzol só traz tralha.', 'Tem dia que *SÓ VEM TRALHA*...', 'Some days the hook brings only junk...', L=True, cam='largo'),
    F('tonho', 'Bené, hoje eu pesquei uma bota de couro!', 'Pesquei uma *BOTA*!', 'I caught a boot!', tonho=D(braco='alto'), obj=D(p='bota', x=540, y=680, s=0.9, anim='sobe'), sfx='splash', sfx_t=0.3),
    F('bene', 'Uma bota? Grande coisa, Tonho.', 'Grande *COISA*!', 'Big deal!', bene=D(olho='desconfiado', braco='cintura'), obj=D(p='bota', x=540, y=680, s=0.9)),
    F('tonho', 'Joguei de novo, e veio o outro pé!', 'Veio *O OUTRO PÉ*!', 'Then came the other one!', obj=[D(p='bota', x=440, y=680, s=0.8), D(p='bota', x=640, y=680, s=0.8, anim='pop')], sfx='boing', sfx_t=0.3),
    F('tonho', 'Joguei a terceira vez, e a linha pesou demais.', 'A linha *PESOU DEMAIS*!', 'The line got really heavy!', tonho=D(emo='suor', braco='alto', olho='arregalado'), fx='!'),
    F('bene', 'Ih. Veio a meia, então?', 'Veio *A MEIA*?', 'The socks, then?', bene=D(emo='risada', braco='cintura')),
    F('tonho', 'Veio um sapo: a bota era a casa dele!', 'A bota era *A CASA DO SAPO*!', "The boot was the frog's house!", tonho=D(olho='arregalado'), bene=D(olho='arregalado'), obj=[D(p='bota', x=480, y=700, s=0.8), D(p='sapo', x=640, y=640, s=0.8, anim='pop')], sfx='boing', sfx_t=0.2),
    F('narr', 'O Tonho devolveu as botas. E o sapo, dizem, nunca mais deixou a porta aberta.', 'Nunca mais deixou *A PORTA ABERTA*', 'He never left the door open again', L=True, obj=D(p='sapo', x=540, y=720, s=0.8)),
]),
'fila': C('A fila dos peixes', 'The fish queue', 'senha', [
    F('tonho', 'Bené, os peixes fazem fila pra morder o meu anzol!', 'Os peixes fazem *FILA*!', 'The fish line up for my hook!', tonho=D(braco='alto'), obj=D(p='fila', x=540, y=830, s=1.0, anim='pula'), sfx='boing', sfx_t=0.4),
    F('bene', 'Fila? Desde quando peixe tem educação?', 'Peixe tem *EDUCAÇÃO*?', 'Since when do fish have manners?', bene=D(olho='desconfiado', braco='cintura'), fx='?'),
    F('tonho', 'Tem até senha. Hoje o dourado era o número quarenta.', 'Tem até *SENHA*: nº 40!', 'They take numbers! #40!', obj=D(p='senha', x=540, y=680, s=0.9, anim='pop'), sfx='boing', sfx_t=0.3),
    F('tonho', 'E o lambari furou a fila e levou bronca!', 'O lambari *FUROU A FILA*!', 'The minnow cut in line!', tonho=D(olho='bravo', braco='aponta'), obj=D(p='fila', x=540, y=800, s=1.0, anim='treme'), fx='!'),
    F('bene', 'E por que esse povo todo quer ser pescado?', 'Por que querem *SER PESCADOS*?', 'Why do they want to be caught?', bene=D(olho='desconfiado', braco='cintura')),
    F('tonho', 'Querem aparecer nos meus causos, uai.', 'Querem *APARECER NO CAUSO*!', 'They want to be in my stories!', tonho=D(emo='risada', braco='cintura'), obj=D(p='fila', x=540, y=830, s=1.0, anim='pula')),
    F('bene', 'Então tá explicado por que os peixes do Tonho são tão grandes.', 'Por isso são *TÃO GRANDES*!', "That's why his fish are so big!", L=True, bene=D(emo='risada')),
]),
'tesouro': C('O baú do fundo do rio', 'The river chest', 'bau', [
    F('tonho', 'Bené, eu pesquei um baú de tesouro no rio!', 'Pesquei um *BAÚ DE TESOURO*!', 'I caught a treasure chest!', tonho=D(braco='alto', olho='arregalado'), obj=D(p='bau', x=540, y=700, s=0.9, anim='sobe'), sfx='splash', sfx_t=0.3),
    F('bene', 'Tesouro? Então hoje o café é por sua conta.', 'Então *PAGA O CAFÉ*!', "Then coffee's on you!", bene=D(emo='risada', braco='cintura'), obj=D(p='bau', x=540, y=700, s=0.9)),
    F('tonho', 'Tinha um cadeado enorme. Levei a tarde inteira pra abrir.', 'Um *CADEADO* enorme!', 'A huge padlock!', tonho=D(emo='suor', braco='segura'), obj=D(p='bau', x=540, y=700, s=0.9, anim='treme')),
    F('tonho', 'E na tampa, a assinatura do Capitão Bagre!', 'Assinado pelo *CAPITÃO BAGRE*!', 'Signed by Captain Catfish!', cam='obj', obj=D(p='bau', x=540, y=700, s=1.0), fx='!'),
    F('bene', 'E dentro? Ouro, joia, moeda?', '*OURO*? Joia?', 'Gold? Jewels?', bene=D(olho='arregalado', braco='alto')),
    F('tonho', 'Minhoca. Tesouro de peixe, né?', 'Minhoca! *TESOURO DE PEIXE*!', 'Worms! Fish treasure!', tonho=D(emo='risada', braco='cintura'), obj=[D(p='bau', x=540, y=740, s=0.9), D(p='minhoca', x=540, y=600, s=0.6, anim='pop')], sfx='boing', sfx_t=0.2),
    F('bene', 'E o meu café, Tonho?', 'E o meu *CAFÉ*?', 'And my coffee?', L=True, bene=D(olho='desconfiado')),
    F('tonho', 'Pago com minhoca. Aceita?', 'Pago com *MINHOCA*!', "I'll pay in worms!", L=True, tonho=D(emo='risada')),
]),
'maos': C('O causo de mão amarrada', 'The tied-hands tale', 'corda', [
    F('bene', 'Tonho, hoje cê vai contar o causo de mão amarrada!', 'Hoje é de *MÃO AMARRADA*!', 'Hands tied today!', bene=D(braco='aponta'), obj=D(p='corda', x=540, y=700, s=0.8, anim='pop'), sfx='boing', sfx_t=0.3),
    F('tonho', 'Pode amarrar. Hoje eu conto sem exagerar nada.', 'Hoje é *SEM EXAGERO*!', 'No exaggeration today!', tonho=D(braco='segura', emo='apaixonado')),
    F('bene', 'Então fala: de que tamanho era o peixe?', 'De que *TAMANHO* era?', 'So how big was it?', bene=D(olho='desconfiado', braco='cintura')),
    F('tonho', 'Era assim, ó. Pequenininho.', 'Era *PEQUENININHO*!', 'Teeny tiny!', cam='tonho', tonho=D(braco='segura')),
    F('bene', 'Tá vendo? Sem as mãos, cê fala a verdade!', 'Sem as mãos, *FALA A VERDADE*!', 'No hands, no lies!', bene=D(emo='risada', braco='cintura')),
    F('tonho', 'Isso aí era só o dente dele, Bené.', 'Isso era *SÓ O DENTE*!', 'That was just his tooth!', tonho=D(emo='risada', olho='arregalado'), bene=D(olho='arregalado'), obj=D(p='peixe', x=540, y=680, s=1.5, anim='pop'), sfx='boing', sfx_t=0.3),
    F('narr', 'Na próxima, dizem, o Bené vai amarrar a língua.', 'Na próxima, *AMARRA A LÍNGUA*', 'Next time, he ties the tongue', L=True),
]),
'pescado': C('O peixe que pescou o Tonho', 'The fish that caught Tonho', 'peixe', [
    F('narr', 'No fim da tarde, o Tonho voltou pra casa molhado da cabeça aos pés.', 'Voltou *TODO MOLHADO*...', 'He came home soaking wet...', L=True, cam='largo'),
    F('tonho', 'Bené, ontem um peixe me pescou!', 'Um peixe *ME PESCOU*!', 'A fish caught ME!', tonho=D(olho='arregalado', emo='suor', braco='alto'), obj=D(p='peixe', x=540, y=680, s=0.9, anim='sobe'), sfx='splash', sfx_t=0.3),
    F('bene', 'Te pescou? Peixe nem tem vara, Tonho.', 'Peixe nem tem *VARA*!', "Fish don't have rods!", bene=D(olho='desconfiado', braco='cintura'), fx='?'),
    F('tonho', 'Ele puxou a linha com tanta força que eu caí no rio!', 'Eu *CAÍ NO RIO*!', 'I fell in the river!', tonho=D(olho='arregalado', braco='alto'), obj=D(p='peixe', x=540, y=830, s=0.9, anim='pula'), sfx='splash', sfx_t=0.6),
    F('tonho', 'Me arrastou pro fundo e me olhou de cima a baixo.', 'Me olhou *DE CIMA A BAIXO*!', 'He looked me up and down!', cam='obj', obj=D(p='peixe', x=540, y=680, s=1.4, anim='treme')),
    F('bene', 'E como é que cê escapou dessa?', 'E como cê *ESCAPOU*?', 'How did you escape?', bene=D(olho='arregalado')),
    F('tonho', 'Ele me achou pequeno e me soltou.', 'Me achou *PEQUENO* e me soltou!', 'He said I was too small!', tonho=D(emo='suor', olho='fechado'), bene=D(emo='risada', braco='cintura')),
    F('bene', 'Pequeno, Tonho? Com essa barriga?', 'Com essa *BARRIGA*?', 'With that belly?', L=True, bene=D(emo='risada', braco='aponta')),
]),
'peixaria': C('O pescador da peixaria', 'The fish-market fisherman', 'peixe_etiqueta', [
    F('tonho', 'Bené, pesquei cinco tilápias, e já vieram limpinhas!', '*5 TILÁPIAS* já limpinhas!', 'Five tilapias, already cleaned!', tonho=D(braco='alto'), obj=D(p='peixe_etiqueta', x=540, y=720, s=0.8, anim='pop'), sfx='boing', sfx_t=0.3),
    F('bene', 'Limpinhas? Sem escama e sem espinha?', 'Sem *ESCAMA*?', 'No scales?', bene=D(olho='desconfiado', braco='cintura'), fx='?'),
    F('tonho', 'E embrulhadas no jornal, pra não sujar a canoa!', 'Embrulhadas *NO JORNAL*!', 'Wrapped in newspaper!', tonho=D(emo='apaixonado', braco='segura')),
    F('bene', 'Tonho, essa aqui tem etiqueta: doze e noventa o quilo.', 'Tem *ETIQUETA*: R$ 12,90!', 'It has a price tag!', cam='obj', bene=D(braco='aponta', olho='desconfiado'), obj=D(p='peixe_etiqueta', x=540, y=720, s=1.0, anim='treme')),
    F('tonho', 'Ué, e daí? O moço jogou, eu peguei!', 'O moço jogou, *EU PEGUEI*!', 'The guy threw it, I caught it!', tonho=D(emo='risada', braco='alto'), obj=D(p='peixe_etiqueta', x=540, y=830, s=0.8, anim='pula')),
    F('bene', 'Na peixaria, Tonho? Isso é compra, não é pescaria!', 'Isso é *COMPRA*!', "That's shopping!", L=True, bene=D(olho='bravo', emo='bravo')),
    F('narr', 'E o peixeiro, dizem, já deixa o Tonho arremessar a rede no balcão.', 'Arremessa a rede *NO BALCÃO*', 'He casts his net at the counter', L=True),
]),
'bilhete': C('O lambari que cresceu', 'The minnow that grew up', 'bilhete', [
    F('tonho', 'Bené, um peixe me mandou um bilhete pelo anzol!', 'Um peixe me mandou *BILHETE*!', 'A fish sent me a note!', tonho=D(olho='arregalado', braco='alto'), obj=D(p='bilhete', x=540, y=680, s=0.8, anim='pop'), sfx='boing', sfx_t=0.3),
    F('bene', 'Bilhete? Peixe agora sabe escrever?', 'Peixe sabe *ESCREVER*?', 'Fish can write now?', bene=D(olho='desconfiado', braco='cintura'), fx='?'),
    F('tonho', 'Lembra do lambari pequeno que eu soltei ano passado?', 'Aquele lambari *PEQUENINHO*...', 'That tiny minnow...', obj=D(p='lambari', x=540, y=830, s=0.35, anim='pula')),
    F('tonho', 'Voltou grandão, pulou na canoa e me entregou o papel.', 'Voltou *GRANDÃO*!', 'He came back huge!', tonho=D(olho='arregalado'), obj=D(p='lambari', x=540, y=700, s=1.2, anim='cresce'), sfx='splash', sfx_t=0.4),
    F('bene', 'E o que tava escrito nesse bilhete?', 'E o que tava *ESCRITO*?', 'What did it say?', bene=D(olho='arregalado', braco='alto')),
    F('tonho', 'Agora eu cresci. Duvido cê me pegar!', '*DUVIDO* CÊ ME PEGAR!', '"Bet you can\'t catch me!"', tonho=D(olho='bravo', emo='bravo'), bene=D(emo='risada'), obj=D(p='lambari', x=540, y=700, s=1.2, anim='voa'), sfx='splash', sfx_t=0.7),
    F('narr', 'Desde então, o Tonho só solta peixe pequeno de olho fechado.', 'Solta peixe *DE OLHO FECHADO*', 'Now he releases fish with eyes shut', L=True),
]),
'alianca': C('A barriga do pintado', "The catfish's belly", 'anel', [
    F('tonho', 'Bené, achei minha aliança dentro da barriga de um pintado!', 'Achei a *ALIANÇA* no peixe!', 'Found my ring inside a fish!', tonho=D(braco='alto', emo='apaixonado'), obj=D(p='anel', x=540, y=680, s=0.8, anim='pop'), sfx='boing', sfx_t=0.3),
    F('bene', 'Aquela que cê perdeu faz dez anos?', 'Perdida faz *10 ANOS*?', 'Lost ten years ago?', bene=D(olho='arregalado')),
    F('tonho', 'Essa! E tinha também a chave da sua caminhonete!', 'E a chave da *SUA CAMINHONETE*!', 'And your truck keys!', tonho=D(braco='aponta'), obj=D(p='chave', x=540, y=680, s=0.9, anim='pop'), sfx='boing', sfx_t=0.3),
    F('tonho', 'E o controle da televisão, ainda com pilha!', 'E o *CONTROLE DA TV*!', 'And the TV remote!', obj=D(p='controle', x=540, y=680, s=0.8, anim='pop'), fx='!'),
    F('bene', 'E o meu guarda-chuva, que sumiu na pescaria?', 'E o meu *GUARDA-CHUVA*?', 'And my umbrella?', bene=D(olho='desconfiado', braco='cintura')),
    F('tonho', 'Esse o pintado ainda tá usando.', 'Esse ele *AINDA TÁ USANDO*!', "He's still using that one!", tonho=D(emo='risada', braco='cintura'), obj=D(p='guarda_chuva_peixe', x=550, y=640, s=0.8, anim='cresce')),
    F('narr', 'Dizem que, quando chove, o pintado sobe pra beira do rio de guarda-chuva aberto.', 'Passeia de *GUARDA-CHUVA ABERTO*', 'He strolls with the umbrella open', L=True, obj=D(p='guarda_chuva_peixe', x=550, y=640, s=0.8)),
]),
'velho': C('O peixe mais velho do rio', 'The oldest fish in the river', 'peixe_velho', [
    F('tonho', 'Bené, pesquei um peixe tão velho que tinha bengala!', 'Um peixe de *BENGALA*!', 'A fish with a cane!', tonho=D(braco='alto'), obj=D(p='peixe_velho', x=540, y=660, s=0.8, anim='sobe'), sfx='splash', sfx_t=0.3),
    F('bene', 'Peixe de bengala, Tonho? Essa é nova.', 'Essa é *NOVA*!', "That's a new one!", bene=D(olho='desconfiado', braco='cintura'), fx='?'),
    F('tonho', 'Tinha barba branca até o rabo e usava dentadura.', 'Barba branca e *DENTADURA*!', 'White beard and dentures!', cam='obj', obj=D(p='peixe_velho', x=540, y=660, s=0.9, anim='treme')),
    F('tonho', 'Mordeu a isca, e a dentadura ficou no anzol!', 'A dentadura *FICOU NO ANZOL*!', 'His dentures stayed on the hook!', tonho=D(olho='arregalado', emo='suor'), obj=D(p='peixe_velho', x=540, y=830, s=0.8, anim='pula'), sfx='boing', sfx_t=0.5),
    F('bene', 'E quantos anos esse vovô tinha?', 'Quantos *ANOS* ele tinha?', 'How old was he?', bene=D(olho='desconfiado')),
    F('tonho', 'Disse que tinha trinta. Mentiu a idade!', 'Ele *MENTIU A IDADE*!', 'He lied about his age!', tonho=D(braco='cintura', olho='bravo')),
    F('bene', 'Mentiroso? Então era parente seu!', 'Então era *PARENTE SEU*!', 'Then he must be your relative!', bene=D(emo='risada', braco='aponta'), tonho=D(olho='bravo', emo='bravo')),
    F('narr', 'O Tonho jura que não. Mas, dizem, o peixe também tinha bigode.', 'O peixe também tinha *BIGODE*', 'The fish had a mustache too', L=True),
]),
'celular': C('O celular do fundo do rio', 'The phone from the river bottom', 'celular', [
    F('tonho', 'Bené, eu pesquei um celular, e ele tava tocando!', 'Pesquei um *CELULAR* tocando!', 'I caught a ringing phone!', tonho=D(braco='alto', olho='arregalado'), obj=D(p='celular', x=540, y=680, s=0.9, anim='sobe'), sfx='splash', sfx_t=0.3),
    F('bene', 'Tocando? Debaixo da água, Tonho?', 'Debaixo *DA ÁGUA*?', 'Underwater?', bene=D(olho='desconfiado', braco='cintura'), fx='?'),
    F('tonho', 'E com sinal cheio! Melhor que o sinal lá de casa.', 'Com *SINAL CHEIO*!', 'Full signal!', tonho=D(emo='apaixonado'), obj=D(p='celular', x=540, y=680, s=0.9, anim='treme')),
    F('tonho', 'Atendi, e a ligação era pra mim!', 'A ligação era *PRA MIM*!', 'The call was for me!', cam='tonho', tonho=D(olho='arregalado', braco='segura')),
    F('bene', 'Pra você? E quem era?', 'E quem *ERA*?', 'Who was it?', bene=D(olho='arregalado', braco='alto')),
    F('tonho', 'Um bagre, pedindo o celular dele de volta.', 'Um bagre pedindo *O CELULAR DE VOLTA*!', 'A catfish wanting his phone back!', tonho=D(emo='risada', braco='cintura'), obj=D(p='peixe', x=540, y=830, s=0.8, anim='pula'), sfx='splash', sfx_t=0.6),
    F('narr', 'Dizem que o bagre agora deixa o celular no silencioso.', 'Agora deixa *NO SILENCIOSO*', 'Now he keeps it on silent', L=True),
]),
'vara': C('O peixe que roubou a vara', 'The fish that stole the rod', 'dourado_pescador', [
    F('tonho', 'Bené, um dourado roubou a minha vara de pescar!', 'Um dourado *ROUBOU MINHA VARA*!', 'A goldfish stole my rod!', tonho=D(braco='alto', olho='bravo', emo='bravo'), obj=D(p='dourado_pescador', x=560, y=700, s=0.7, anim='pop'), sfx='boing', sfx_t=0.3),
    F('bene', 'Roubou como? Cê tava dormindo de novo?', 'Cê tava *DORMINDO*?', 'Were you asleep again?', bene=D(olho='desconfiado', braco='cintura'), fx='?'),
    F('tonho', 'Cochilei cinco minutos, e ele saiu nadando com ela.', 'Saiu *NADANDO* com ela!', 'He swam off with it!', tonho=D(emo='suor'), obj=D(p='dourado_pescador', x=560, y=740, s=0.6, anim='voa'), sfx='splash', sfx_t=0.6),
    F('tonho', 'Hoje eu vi ele pescando na outra margem, de chapéu!', 'Pescando *DE CHAPÉU*!', 'Fishing in a hat!', cam='obj', obj=D(p='dourado_pescador', x=560, y=700, s=0.9)),
    F('bene', 'E ele pegou alguma coisa?', 'E ele *PEGOU* alguma coisa?', 'Did he catch anything?', bene=D(olho='desconfiado')),
    F('tonho', 'Pegou mais peixe que eu, o safado.', 'Pegou *MAIS PEIXE QUE EU*!', 'He caught more than me!', tonho=D(olho='bravo', emo='bravo', braco='cintura'), bene=D(emo='risada')),
    F('bene', 'Então quem devia roubar a vara era você, Tonho!', 'Rouba a vara *DE VOLTA*!', 'Steal it back!', L=True, bene=D(emo='risada', braco='aponta')),
]),
'sol': C('O peixe de férias', 'The fish on vacation', 'peixe_oculos', [
    F('tonho', 'Bené, vi um tucunaré tomando sol de óculos escuros!', 'Peixe de *ÓCULOS ESCUROS*!', 'A fish in sunglasses!', tonho=D(braco='aponta', olho='arregalado'), obj=D(p='peixe_oculos', x=540, y=720, s=0.8, anim='pop'), sfx='boing', sfx_t=0.3),
    F('bene', 'Óculos? Peixe nem tem orelha pra segurar, Tonho!', 'Peixe nem tem *ORELHA*!', "Fish don't even have ears!", bene=D(olho='desconfiado', braco='cintura'), fx='?'),
    F('tonho', 'E tava boiando de barriga pra cima, todo folgado.', 'Boiando *DE BARRIGA PRA CIMA*!', 'Floating belly up!', obj=D(p='peixe_oculos', x=540, y=760, s=0.8, anim='voa')),
    F('tonho', 'Passou até protetor solar na escama, pra não descascar.', 'Passou *PROTETOR SOLAR*!', 'He wore sunscreen!', tonho=D(emo='suor'), obj=D(p='peixe_oculos', x=540, y=720, s=0.8), fx='!'),
    F('bene', 'E cê pescou o folgado?', 'E cê *PESCOU*?', 'Did you catch him?', bene=D(olho='desconfiado', braco='cintura')),
    F('tonho', 'Não deu. Ele tava de férias.', 'Ele tava *DE FÉRIAS*!', 'He was on vacation!', tonho=D(emo='risada', braco='cintura'), obj=D(p='peixe_oculos', x=540, y=830, s=0.8, anim='pula')),
    F('narr', 'O tucunaré, dizem, só volta ao trabalho depois do carnaval.', 'Só volta *DEPOIS DO CARNAVAL*', 'Back to work after Carnival', L=True),
]),
'reboque': C('O dourado rebocador', 'The tugboat goldfish', 'placa', [
    F('tonho', 'Bené, um dourado rebocou a minha canoa rio acima!', 'Rebocou a *CANOA*!', 'A goldfish towed my canoe!', tonho=D(braco='alto', emo='suor'), obj=D(p='dourado', x=560, y=840, s=0.7, anim='voa'), sfx='splash', sfx_t=0.3),
    F('bene', 'Rio acima? Contra a correnteza, Tonho?', 'Contra a *CORRENTEZA*?', 'Against the current?', bene=D(olho='desconfiado', braco='cintura'), fx='?'),
    F('tonho', 'E mais rápido que lancha! Meu chapéu voou longe.', 'Mais rápido *QUE LANCHA*!', 'Faster than a speedboat!', tonho=D(olho='arregalado', braco='alto'), obj=D(p='dourado', x=560, y=840, s=0.7, anim='voa'), fx='!'),
    F('tonho', 'Passou no radar da ponte e levou multa!', 'Levou *MULTA* no radar!', 'Got a speeding ticket!', obj=D(p='placa', x=550, y=640, s=0.8, anim='pop'), sfx='buzina', sfx_t=0.4),
    F('bene', 'Multa? E quem pagou, Tonho?', 'E quem *PAGOU*?', 'Who paid it?', bene=D(olho='desconfiado', emo='risada')),
    F('tonho', 'Eu, uai. A canoa tá no meu nome.', 'A canoa tá *NO MEU NOME*!', "The canoe's in my name!", tonho=D(olho='bravo', emo='bravo', braco='cintura'), bene=D(emo='risada')),
    F('narr', 'Desde então, o Tonho só pesca com a canoa amarrada no pé de ingá.', 'Canoa amarrada *NO PÉ DE INGÁ*', 'Canoe tied to a tree', L=True),
]),
'pao': C('Isca de pão de queijo', 'Cheese-bread bait', 'pao_de_queijo', [
    F('tonho', 'Bené, os peixes daqui só mordem isca de pão de queijo!', 'Só mordem *PÃO DE QUEIJO*!', 'They only bite cheese bread!', tonho=D(braco='alto'), obj=D(p='pao_de_queijo', x=540, y=700, s=0.8, anim='pop'), sfx='boing', sfx_t=0.3),
    F('bene', 'Pão de queijo? Peixe mineiro, então?', 'Peixe *MINEIRO*?', 'Mineiro fish?', bene=D(olho='desconfiado', emo='risada'), fx='?'),
    F('tonho', 'E tem que ser quentinho, senão eles cospem de volta!', 'Tem que ser *QUENTINHO*!', 'It has to be warm!', obj=[D(p='pao_de_queijo', x=480, y=700, s=0.6), D(p='lambari', x=640, y=830, s=0.4, anim='pula')]),
    F('tonho', 'Trouxe uma fornada inteira hoje, numa sacola térmica.', 'Uma *FORNADA INTEIRA*!', 'A whole batch!', tonho=D(braco='segura', emo='apaixonado'), obj=D(p='pao_de_queijo', x=540, y=700, s=0.9, anim='cresce')),
    F('bene', 'E aí? Quantos peixes cê pegou?', 'Quantos *PEIXES* cê pegou?', 'How many fish did you catch?', bene=D(olho='desconfiado', braco='cintura')),
    F('tonho', 'Nenhum. Comi as iscas antes de chegar no rio.', 'Comi *AS ISCAS* no caminho!', 'I ate the bait on the way!', tonho=D(emo='suor', olho='fechado'), bene=D(olho='bravo', emo='bravo'), obj=D(p='pao_de_queijo', x=540, y=700, s=0.8, anim='encolhe')),
    F('bene', 'E ainda deixou a sacola vazia na minha canoa!', 'Deixou a *SACOLA VAZIA*!', 'And left me the empty bag!', L=True, bene=D(olho='bravo', braco='cintura')),
]),
}

ABERTURA = 'Puxa uma cadeira, que hoje tem roda de causo! Cinco lorotas fresquinhas, contadas pelo Tonho Lorota e pelo cumpadi Bené.'
FECHO = '\n\nCausos populares de pescador, que circulam em várias versões pelo Brasil e pela internet, recontados pelo canal.\n\nInscreva-se, curta e compartilhe com o seu cumpadi pescador!\n\n#causo #pescaria #humor'

LONGOS = [
    dict(data='2026-12-21', slug='roda-de-causo-7', abertura=ABERTURA, titulo_tela='Puxa uma cadeira!', sub='Nº 7',
         causos=['lua', 'bota', 'fila', 'tesouro', 'maos'],
         thumb=dict(causo='lua', fala=1, palavras=['PESCOU', 'A LUA?!'], vermelha='A LUA?!'),
         titulo='Roda de Causo #7: O Pescador que Pescou a Lua e Outras Lorotas 🌙',
         descricao='Cinco causos de pescador numa roda só: a lua que caiu na rede, a bota que era casa de sapo, a fila de peixes com senha, o baú do Capitão Bagre e o causo contado de mão amarrada.\n\n{capitulos}' + FECHO),
    dict(data='2026-12-23', slug='roda-de-causo-8', abertura=ABERTURA, titulo_tela='Puxa uma cadeira!', sub='Nº 8',
         causos=['pescado', 'peixaria', 'bilhete', 'alianca', 'velho'],
         thumb=dict(causo='pescado', fala=1, palavras=['O PEIXE', 'ME PESCOU!'], vermelha='ME PESCOU!'),
         titulo='Roda de Causo #8: O Peixe que Pescou o Pescador e Outras Lorotas 🐟',
         descricao='Mais cinco causos: o peixe que pescou o Tonho e devolveu, as tilápias que vieram com etiqueta, o lambari que voltou com um bilhete, a aliança na barriga do pintado e o peixe tão velho que tinha bengala.\n\n{capitulos}' + FECHO),
    dict(data='2026-12-25', slug='roda-de-causo-9', abertura=ABERTURA, titulo_tela='Puxa uma cadeira!', sub='Nº 9',
         causos=['celular', 'vara', 'sol', 'reboque', 'pao'],
         thumb=dict(causo='celular', fala=0, palavras=['PESCOU UM', 'CELULAR!'], vermelha='CELULAR!'),
         titulo='Roda de Causo #9: O Celular do Fundo do Rio e Outras Lorotas 📱',
         descricao='Cinco causos novos: o celular que tocou debaixo da água, o dourado que roubou a vara, o tucunaré de férias, a canoa que levou multa e a isca de pão de queijo que não chegou no rio.\n\n{capitulos}' + FECHO),
]

def _sh(data, slug, causo, tipo, titulo, resumo, hora):
    gancho = 'A roda de causo completa é hoje, às 19h, no canal.' if tipo == 'teaser' else 'A roda de causo completa já está no canal.'
    return dict(data=data, slug=slug, causo=causo, tipo=tipo, titulo=titulo, hora=hora, resumo=resumo,
                descricao=f'{resumo}\n\nE você, já ouviu lorota maior? Conta aí 👇\n\n{gancho}' + FECHO)

# YouTube: os 7 primeiros (1 por dia; 12:00 seg/qua/sex/dom, 13:00 ter/qui/sáb). TikTok: todos os 14 (TIKTOK abaixo).
SHORTS = [
    _sh('2026-12-21', 'lua', 'lua', 'teaser', 'Ele pescou a LUA com a rede! 🌙 #shorts', 'O Tonho jogou a rede numa noite de lua e trouxe a lua pro balde. Mas soltou.', '12:00'),
    _sh('2026-12-22', 'bota', 'bota', 'corte', 'Pescou uma bota… e veio o DONO! 👢 #shorts', 'Primeiro veio uma bota, depois a outra. Na terceira, a linha pesou.', '13:00'),
    _sh('2026-12-23', 'pescado', 'pescado', 'teaser', 'Um peixe PESCOU o pescador! 🐟 #shorts', 'O Tonho caiu no rio e ficou cara a cara com o peixe. O peixe não gostou do tamanho.', '12:00'),
    _sh('2026-12-24', 'peixaria', 'peixaria', 'corte', 'Pescou tilápia… com ETIQUETA de preço! 🏷️ #shorts', 'As cinco tilápias do Tonho vieram limpinhas e embrulhadas no jornal.', '13:00'),
    _sh('2026-12-25', 'celular', 'celular', 'teaser', 'Pescou um CELULAR… e ele tava tocando! 📱 #shorts', 'O celular veio do fundo do rio, com sinal cheio. E a ligação era pro Tonho.', '12:00'),
    _sh('2026-12-26', 'vara', 'vara', 'corte', 'O peixe ROUBOU a vara do pescador! 🎣 #shorts', 'O Tonho cochilou cinco minutos. O dourado aproveitou.', '13:00'),
    _sh('2026-12-27', 'sol', 'sol', 'corte', 'Peixe tomando sol de ÓCULOS ESCUROS! 😎 #shorts', 'O tucunaré tava boiando, de protetor solar e tudo.', '12:00'),
    # só TikTok
    _sh('2026-12-22', 'fila', 'fila', 'corte', 'Os peixes fazem FILA pro anzol dele! 🎣 #shorts', 'No anzol do Tonho tem fila, senha e até peixe furando a fila.', ''),
    _sh('2026-12-22', 'tesouro', 'tesouro', 'corte', 'Pescou um BAÚ DE TESOURO no rio! 💰 #shorts', 'O baú tinha cadeado e a assinatura do Capitão Bagre.', ''),
    _sh('2026-12-24', 'bilhete', 'bilhete', 'corte', 'O peixe mandou um BILHETE pelo anzol! ✉️ #shorts', 'O lambari que o Tonho soltou ano passado voltou com recado.', ''),
    _sh('2026-12-24', 'alianca', 'alianca', 'corte', 'Achou a ALIANÇA na barriga do peixe! 💍 #shorts', 'Dentro do pintado tinha aliança, chave e controle da TV.', ''),
    _sh('2026-12-25', 'velho', 'velho', 'corte', 'Pescou um peixe de BENGALA! 👴 #shorts', 'Barba branca, dentadura e bengala. E ainda mentia a idade.', ''),
    _sh('2026-12-27', 'reboque', 'reboque', 'corte', 'O peixe puxou a canoa e levou MULTA! 🚨 #shorts', 'O dourado rebocou a canoa rio acima, mais rápido que lancha.', ''),
    _sh('2026-12-27', 'pao', 'pao', 'corte', 'Os peixes só mordem PÃO DE QUEIJO! 🧀 #shorts', 'A isca tem que ser quentinha. O problema é chegar com ela no rio.', ''),
]

# TikTok (@causo.de.pescador): 2 por dia, 12:00 e 19:00
TIKTOK = [('2026-12-21 12:00', 'lua'), ('2026-12-21 19:00', 'bota'), ('2026-12-22 12:00', 'fila'), ('2026-12-22 19:00', 'tesouro'),
          ('2026-12-23 12:00', 'pescado'), ('2026-12-23 19:00', 'peixaria'), ('2026-12-24 12:00', 'bilhete'), ('2026-12-24 19:00', 'alianca'),
          ('2026-12-25 12:00', 'velho'), ('2026-12-25 19:00', 'celular'), ('2026-12-26 12:00', 'vara'), ('2026-12-26 19:00', 'sol'),
          ('2026-12-27 12:00', 'reboque'), ('2026-12-27 19:00', 'pao')]
