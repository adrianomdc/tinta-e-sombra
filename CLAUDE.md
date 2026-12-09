# Causo de Pescador — produção automática

Canal de YouTube **@causodepescador** (o mesmo canal que antes era "Tinta & Sombra"; o manual antigo está em `arquivo/`).
Histórias de pescador — causos populares que circulam pelo Brasil e pela internet, exagerados de propósito — em **desenho animado colorido** no espírito dos desenhos clássicos (traço preto grosso, cores chapadas, raios girando na abertura), com **personagens originais**: o **Tonho Lorota** (barrigudo, camisa vermelha, bigode, voz `pm_santa`) e o **cumpadi Bené** (magro, camisa azul, voz `pm_alex`), com uma **narradora** (`pf_dora`). Linguajar **matuto** ("ocê", "uai", "sô", "num", "tiquim", plural caipira: "dois metro", "as palavra"). Nunca use personagens com dono (Pica-pau etc.). Por enquanto **só YouTube**.

## Agenda (horário de Brasília)
- **3 vídeos longos por semana** ("Roda de Causo nº N", 5 causos cada, ~4–5 min), segunda, quarta e sexta às **19:00**.
- **7 Shorts por semana**, todo dia às **12:00**. **Todo Short é um causo de uma Roda da mesma semana**: no dia da Roda, teaser ("a roda de causo completa é hoje, às sete da noite"); nos outros dias, corte ("a roda completa já tá no canal"). 2 Shorts por Roda + 1 terceiro corte da Roda mais forte.

## Como é feito (pasta `causo/`)
- `motor.py`: desenho, câmera, cenas, objetos, legendas (PT grande + EN pequena), áudio (voz Chatterbox Multilingual com o timbre Kokoro de cada personagem como molde, via `voz_cbx.py` no venv `~/.cache/tinta/cbx`; cache em `~/.cache/tinta/voz`) + viola sintetizada + efeitos, render.
- `build.py`: monta os vídeos da semana a partir de `semanas/AAAA-MM-DD.py` (segunda-feira da semana). Modelo: `semanas/2026-12-07.py`.
- Um causo (`C(titulo, en, prop, falas)`) é escrito uma vez e vira Short (vertical) e capítulo da Roda (horizontal).
- Fala: `F(quem, texto_falado, legenda, legenda_en, L=False, **cena)`.
  - `quem`: `narr`, `tonho` ou `bene`. Números **por extenso** no texto falado; na legenda, algarismos e 1–2 destaques entre `*asteriscos*`.
  - `L=True`: só entra no vídeo longo (prosa entre os compadres). O Short usa as outras falas: 6–8 falas, **30–45 s**, gancho forte na 1ª fala.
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
Fila contínua (pedido do usuário em 09/12/2026): a tarefa agendada "Repor fila do Buffer" roda às 12:10 e 19:10 e transforma os rascunhos futuros mais próximos em agendados, mantendo sempre 10 na fila. A produção semanal só cria rascunhos.
Pós-publicação (YouTube Studio pelo navegador do app): enviar a capa `_thumb.jpg` de cada longo (o Buffer não envia) e, se os Recursos avançados estiverem ativos, ligar cada Short ao seu longo em "Vídeo relacionado". O seletor de arquivo do Studio é preenchido por JavaScript (fetch do raw.githubusercontent + DataTransfer).

Fora da fila contínua acima, nunca publique nem agende sem o "sim" do usuário. Nunca apague branches nem posts sem pedido do usuário.
