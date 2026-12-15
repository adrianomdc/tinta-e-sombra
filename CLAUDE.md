# Causo de Pescador — produção automática

Canal de YouTube **@causodepescador** (o mesmo canal que antes era "Tinta & Sombra"; o manual antigo está em `arquivo/`).
Histórias de pescador — causos populares que circulam pelo Brasil e pela internet, exagerados de propósito — em **desenho animado colorido** no espírito dos desenhos clássicos (traço preto grosso, cores chapadas, raios girando na abertura), com **personagens originais**: o **Tonho Lorota** (barrigudo, camisa vermelha, bigode, voz `pm_santa`) e o **cumpadi Bené** (magro, camisa azul, voz `pm_alex`), com uma **narradora** (`pf_dora`). Fala **do interior, leve e natural** — como um tio do interior conversa de verdade: "cê", "tá", "pra", "né", um "uai" ou "rapaz" de vez em quando (no máximo 1 marca regional por fala). **Não** escreva caipira forçado ("ocê", "num", "tiquim", "sô" em toda frase, plural caipira "dois metro"): soa caricato, a voz sintética pronuncia mal e o público estranha (dados de 15/12/2026). Nunca use personagens com dono (Pica-pau etc.). Por enquanto **só YouTube**.

## Agenda (horário de Brasília)
- **3 vídeos longos por semana** ("Roda de Causo nº N", 5 causos cada, ~4–5 min), segunda, quarta e sexta às **19:00**.
- **7 Shorts por semana**, 1 por dia: às **12:00** em segunda, quarta, sexta e domingo, e às **13:00** em terça, quinta e sábado (dia seguinte a uma Roda). **Todo Short é um causo de uma Roda da mesma semana** (os 7 melhores dos 15). `tipo`: teaser quando sai no dia da Roda; corte nos outros (só muda a frase da descrição).
- **Limite do Buffer grátis: 2 posts no YouTube a cada 24 h (janela móvel).** Mais que isso falha ("daily posting limit"). A agenda acima foi montada para nunca passar disso; não acrescente posts fora dela. (Em 11/12/2026 o usuário escolheu ficar no plano grátis com 1 Short por dia.) Shorts que sobraram ficam como rascunho no Buffer com a tag `reserva` e nunca entram na fila sozinhos.
- **TikTok** (@causo.de.pescador, Buffer canal `6b1de2335ead0a865db2f43b`, desde 12/12/2026): **14 Shorts por semana**, 2 por dia às **12:00** e **19:00** — os mesmos vídeos verticais (14 dos 15 causos; os 7 do YouTube e mais 7). Limite do Buffer no TikTok: 25/24 h. Legenda: título sem `#shorts` + resumo + pergunta pra comentar + `#causo #pescaria #humor #pescador #comedia` (máx. 5 hashtags); `metadata.tiktok = {isAiGenerated: true}`. Rodas não vão pro TikTok.
- Por quê (dados do canal, 09/12/2026): 96,6% das visualizações vêm do feed de Shorts; as Rodas quase não têm público. Nos Shorts, quem abriu com personagem fazendo uma afirmação absurda segurou 46–54% do público no início; quem abriu com a narradora apresentando a cena segurou 37%.

## Como é feito (pasta `causo/`)
- `motor.py`: desenho, câmera, cenas, objetos, legendas (PT grande + EN pequena), áudio (voz Chatterbox Multilingual com o timbre Kokoro de cada personagem como molde, via `voz_cbx.py` no venv `~/.cache/tinta/cbx`; cache em `~/.cache/tinta/voz`) + viola sintetizada + efeitos, render.
- `build.py`: monta os vídeos da semana a partir de `semanas/AAAA-MM-DD.py` (segunda-feira da semana). Modelo: `semanas/2026-12-07.py`.
- Um causo (`C(titulo, en, prop, falas)`) é escrito uma vez e vira Short (vertical) e capítulo da Roda (horizontal).
- Fala: `F(quem, texto_falado, legenda, legenda_en, L=False, **cena)`.
  - `quem`: `narr`, `tonho` ou `bene`. Números **por extenso** no texto falado; na legenda, algarismos e 1–2 destaques entre `*asteriscos*`.
  - `L=True`: só entra no vídeo longo (prosa entre os compadres). O Short usa as outras falas: 5–7 falas, **20–30 s**.
  - **Regras do Short (viralização):** a 1ª fala sem `L` é SEMPRE o Tonho ou o Bené fazendo a afirmação absurda ("Bené, eu pesquei um peixe que fala!"), nunca a narradora apresentando a cena (apresentação vai com `L=True`). Algo acontece na tela já na 1ª fala (`balao`, `obj` com `anim`, `fx`). A última fala é a virada/piada, curta, e o vídeo acaba nela (o motor já corta o cartão final e emenda no começo: loop). Narradora no meio só se for indispensável.
  - **Diálogo (o que segurou público em 15/12/2026: boi 55%, cachorro 49%, relógio 48%; trator 16% e frigideira 34% perderam):**
    - Estrutura de piada: **afirmação absurda e concreta** (entende-se sem contexto: nada de "Peixe forte?") → **2 escaladas**, cada uma mais absurda ("e tinha dois metro" → "e me pediu o celular") → **reação do Bené** (desconfiado/irônico) → **virada** que pega o ouvinte de surpresa, de preferência retomando algo dito antes (callback).
    - Falas curtas: **no máximo 12 palavras**, uma ideia por fala, ritmo de pingue-pongue entre os dois. Nada de explicação; o desenho mostra.
    - A piada final tem 4–9 palavras e é dita pelo Bené (desmascarando) ou pelo Tonho (dobrando a mentira). O motor dá um zoom seco nela.
    - Antes de usar o causo, responda: "dá pra contar a graça numa frase?" e "a última fala surpreende?". Se não, troque o causo.
  - O título do Short aparece fixo no alto do vídeo o tempo todo (o motor faz sozinho): escreva-o como gancho curto de até ~45 letras, com 1–2 palavras em CAIXA ALTA (ficam amarelas), um emoji e `#shorts` no fim. Ex.: "Ele pescou um lampião... e tava ACESO! 🎣 #shorts".
  - Cena (padrão `conversa`, os dois na canoa): `noite=True`, `cam='largo'|'meio'|'tonho'|'bene'|'obj'`, `canoa=False`, `gente=False`,
    `tonho=D(olho=..., braco=..., emo=...)`, `bene=D(...)`, `obj=D(p=objeto, x, y, s, anim)` ou lista, `balao=objeto` (+`balao_anim`),
    `fx='?'|'!'`, `sfx='boing'|'splash'|'sopro'|'buzina'` (+`sfx_t` 0..1).
  - olhos: normal, arregalado, desconfiado, bravo, fechado · braços: vara, alto, cintura, aponta, segura · emo: bravo, suor, risada, apaixonado, triste, zzz.
  - anim: sobe (sai da água), pula, pop (explosão), cresce, encolhe, treme, voa.
  - Objetos (`motor.PROPS`): lambari, dourado, sardinha, peixe, lampiao, lampiao_apagado, cobra, sapo, garrafa, tatu, relogio, trator, navio, mosquito, gelo, foto, jacare, boi, frigideira, viola. Crie objetos novos em `motor.py` (função `p_nome`) quando o causo pedir.
  - Mantenha objetos entre x≈800 e 1000 e acima de y≈900 para aparecerem nos dois formatos; o Bené fica em x=760, o Tonho em x=300.
- `LONGOS`: data, slug, causos (5), thumb (causo, índice da fala, palavras, vermelha), título, descrição com `{capitulos}`. `SHORTS`: data, slug, causo, tipo (teaser|corte), título (termina com `#shorts`), descrição.
- Regras de conteúdo: causos populares recontados **com palavras próprias** (nunca copiar texto de ninguém); sem violência, sem bebida em excesso glamourizada, sem ofensa a ninguém; humor de exagero. Não repetir causos de semanas anteriores (veja `semanas/`).

## Gerar
```
bash setup.sh                                             # dependências e voz (uma vez); fonte LuckiestGuy em ~/.cache/tinta/fonts (veja setup.sh)
cd causo && python build.py semanas/AAAA-MM-DD.py --amostra --so NOME   # quadros em work/NOME/ — OLHE antes de renderizar
cd causo && python build.py semanas/AAAA-MM-DD.py --vozes              # TODAS as falas da semana primeiro (~9 s por segundo de fala, ~2 h; rode em segundo plano)
cd causo && python build.py semanas/AAAA-MM-DD.py                       # todos os vídeos em out/ (+ _thumb.jpg e _capitulos.txt nos longos)
```
Render: Short ~3 min, longo ~18 min (2 núcleos: rode longos e Shorts em paralelo). Confira com ffprobe: Shorts < 60 s.

## Publicar (rascunhos sempre; agendar só depois do "sim" do usuário para o lote)
Mídia num branch por semana `causo-AAAA-MM-DD` (segunda da semana) em github.com/adrianomdc/tinta-e-sombra (`git init` numa pasta temporária, copie `out/*.mp4` e `out/*_thumb.jpg`, commit, push). Link: `https://raw.githubusercontent.com/adrianomdc/tinta-e-sombra/causo-AAAA-MM-DD/<arquivo>` (confira HTTP 200).
Buffer: organização `6b0dff511fabd9d13497e805`, canal YouTube `6b0e08c78541f09ecbff24fe` (plano grátis: máx. 10 agendados). `create_post` com `saveToDraft: true`, `schedulingType: automatic`, `mode: customScheduled`, `dueAt` em -03:00, `assets: [{video: {url}}]`, `text` = descrição (capítulos de `out/<nome>_capitulos.txt` no lugar de `{capitulos}`), `metadata.youtube` = `{type: 'short'|'regularVideo', title, categoryId: '23', privacy: 'public', madeForKids: false, isAiGenerated: true}`. Antes, `list_posts`: se houver rascunho no mesmo horário, use `edit_post`.
Descrição do Short: 1 frase de gancho + pergunta pra comentar ("E você, já ouviu lorota maior? Conta aí 👇") + frase da Roda + o fecho de sempre.
Fila contínua (pedido do usuário em 09/12/2026): a tarefa agendada "Repor fila do Buffer" roda às 12:10 e 19:10 e transforma os rascunhos futuros mais próximos em agendados, mantendo sempre 10 na fila. A produção semanal só cria rascunhos.
Pós-publicação (YouTube Studio pelo navegador do app): enviar a capa `_thumb.jpg` de cada longo (o Buffer não envia) e, se os Recursos avançados estiverem ativos, ligar cada Short ao seu longo em "Vídeo relacionado". O seletor de arquivo do Studio é preenchido por JavaScript (fetch do raw.githubusercontent + DataTransfer).

Fora da fila contínua acima, nunca publique nem agende sem o "sim" do usuário. Nunca apague branches nem posts sem pedido do usuário.
