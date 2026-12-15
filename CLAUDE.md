# Quiz Bíblico — produção automática (TikTok)

Vídeos verticais de **quiz bíblico** para o TikTok. Cada vídeo: chamada ("Olá! Vamos testar seus conhecimentos bíblicos? Serão apenas 5 perguntas."), **5 perguntas** — 2 fáceis, 2 médias, 1 difícil, nessa ordem —, cada uma com **4 alternativas** e **contagem de 5 s**; ao fim da contagem a certa fica verde e a narradora a anuncia. Fecho: "Quantas você acertou? Comenta aqui embaixo, e segue pra mais quiz!". Narradora `pf_dora` (Kokoro) lê tudo o que aparece; música e efeitos são sintetizados no código (originais). ~90–100 s por vídeo (o usuário aprovou ler as 4 alternativas em 15/12/2026).

## Agenda e conta
- **1 quiz por dia, às 19:00** (horário de Brasília) — 7 por semana (pedido do usuário em 15/12/2026). Datas especiais (Natal, Páscoa) ganham quiz temático.
- Conta do TikTok: **@sabe.da.biblia** ("Sabe da Bíblia? | Quiz diário"; foto em `marca/perfil.png`). Buffer: organização `6b0dff511fabd9d13497e805`, canal TikTok `6b21c6e0b77058c040da3948` (desde 15/12/2026).

## Como é feito
- `video.py`: desenho, animação, voz (cache em `~/.cache/quiz/voz`), música, render. `render(perguntas, saida, work, amostra)`.
- `build.py`: monta os vídeos da semana a partir de `semanas/AAAA-MM-DD.py` (segunda-feira da semana). Modelo: `semanas/2026-12-21.py`.
- Quiz: `dict(slug, data, titulo, perguntas)`; pergunta: `(nível, texto, [A, B, C, D], índice da certa, referência)`. Níveis exatamente `FÁCIL, FÁCIL, MÉDIA, MÉDIA, DIFÍCIL` (o motor confere).
- `LEGENDA` da semana: título + chamada pra comentar + até 5 hashtags; vira `out/SLUG_legenda.txt`.

## Regras de conteúdo
- **Toda resposta e toda referência conferidas** no texto bíblico (tradução Almeida) antes de gerar. Na dúvida, troque a pergunta. Só uma alternativa pode estar certa; nada de pergunta que dependa de tradução ou de interpretação teológica disputada.
- Varie a letra da resposta certa entre as perguntas; alternativas erradas plausíveis e do mesmo tipo (nomes com nomes, números com números).
- Texto da pergunta curto (cabe em 2–3 linhas); alternativa com até ~20 letras.
- Respeitoso com todas as denominações; sem polêmica, sem ironia com a fé.
- Não repetir perguntas de semanas anteriores (veja `semanas/`).
- Título: gancho curto de desafio ("Só quem lê a Bíblia acerta as 5! 📖").

## Gerar
```
bash setup.sh                                                   # uma vez
python build.py semanas/AAAA-MM-DD.py --amostra                 # quadros em work/SLUG/ — OLHE antes de renderizar
python build.py semanas/AAAA-MM-DD.py                           # vídeos em out/ (+ _capa.jpg, _legenda.txt); ~1,5 min por vídeo
```

## Publicar (rascunhos sempre; agendar só depois do "sim" do usuário)
Mídia num branch por semana `quiz-AAAA-MM-DD` em github.com/adrianomdc/quiz (copie `out/*.mp4`, commit, push); link `https://raw.githubusercontent.com/adrianomdc/quiz/quiz-AAAA-MM-DD/<arquivo>` (confira HTTP 200). No Buffer, só `saveToDraft: true` até o usuário aprovar o lote; TikTok: `metadata.tiktok = {isAiGenerated: true}`.
Nunca publique nem agende sem o "sim" do usuário. Nunca apague branches nem posts sem pedido do usuário.
