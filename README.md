# Quizito

Quiz de estudos para crianças: perguntas com imagem, três níveis de dificuldade, pontuação por velocidade, modo estudo, ranking e temas configuráveis por arquivos JSON. É um site estático (HTML + JavaScript), sem servidor próprio, e funciona no GitHub Pages.

## Estrutura

```
index.html              a aplicação inteira (jogo, estudo, ranking, ajuda e sobre)
config.js               configuração (pontos, tempo, ranking online)
manifest.webmanifest    nome e ícones do app instalável
favicon.ico, icons/     ícones do site e do app
topics/index.json       lista dos temas mostrados na página inicial
topics/*.json           um arquivo por tema
tools/                  scripts e SQL de apoio
```

## Rodar no seu computador

O navegador bloqueia a leitura dos JSON quando o `index.html` é aberto com duplo clique. Sirva a pasta por um servidor local, dentro da pasta do projeto:

```
python -m http.server 8000      # Windows (ou: py -m http.server 8000)
python3 -m http.server 8000     # macOS / Linux
```

Depois abra http://localhost:8000. Se mudar um arquivo e a página não atualizar, use Ctrl+F5.

## Criar uma nova instância (seu próprio quiz)

1. No GitHub, faça um fork deste repositório (ou crie um repositório novo e copie os arquivos).
2. Em **Settings → Pages**, escolha **Deploy from a branch**, branch `main`, pasta `/ (root)`, e salve.
3. Aguarde 1 a 2 minutos. O site fica em `https://SEU_USUARIO.github.io/NOME_DO_REPOSITORIO/`.
4. Edite os arquivos (temas, `config.js`, textos de Ajuda e Sobre no `index.html`), faça commit e push. O GitHub Pages republica sozinho.
5. Opcional: configure o ranking compartilhado (veja abaixo). Sem isso, o ranking fica salvo só no aparelho de cada pessoa.

Todos os caminhos são relativos, então o site funciona em qualquer subpasta ou domínio.

## Configuração (config.js)

| Opção | O que faz | Padrão |
|---|---|---|
| `maxPoints` | Pontos de quem acerta no instante em que a pergunta aparece | 1000 |
| `minPoints` | Pontos de quem acerta no último momento | 100 |
| `timeLimit` | Segundos por pergunta | 20 |
| `leaderboardSize` | Quantos nomes aparecem no ranking | 10 |
| `supabase.url` | Endereço do projeto Supabase (vazio = ranking local) | vazio |
| `supabase.anonKey` | Chave pública do Supabase | vazio |
| `supabase.table` | Nome da tabela do ranking | `leaderboard` |

Cada tema pode substituir `maxPoints`, `minPoints`, `timeLimit` e `perRound` (perguntas por partida, padrão 10) no próprio JSON.

## Ranking compartilhado (Supabase)

Padrão: o ranking é salvo no navegador (localStorage), só neste aparelho. Para compartilhar entre aparelhos:

1. Crie um projeto grátis em supabase.com.
2. Abra **SQL Editor**, cole e rode o conteúdo de `tools/supabase_leaderboard.sql`. Ele cria a tabela `leaderboard` com regras de segurança (RLS): o público só consegue ler e inserir, não altera nem apaga.
3. Se a tabela já existia de uma versão antiga (sem dificuldade), rode também `tools/supabase_add_difficulty.sql`.
4. Em **Project Settings → API**, copie a **Project URL** e a chave **publishable** (ou a anon, que começa com `eyJ`).
5. Preencha `supabase.url` e `supabase.anonKey` em `config.js`, faça commit e push.

A chave pública é pública por natureza; a segurança vem das regras do SQL. Nunca coloque a chave `service_role` ou `secret` no site. Como o jogo roda no navegador, alguém técnico poderia enviar pontuações falsas. Se o Supabase ficar indisponível, o jogo salva a pontuação só no aparelho e avisa.

## Adicionar um tema novo

1. Crie `topics/meu-tema.json`:

```json
{
  "title": "Planetas", "emoji": "🪐", "perRound": 10,
  "questions": [
    { "q": "Qual é o maior planeta?", "options": ["Terra", "Júpiter", "Marte", "Vênus"], "answer": 1,
      "difficulty": "facil", "explanation": "(opcional)",
      "image": "(opcional: URL ou caminho)", "credit": "(opcional: crédito da imagem)" }
  ]
}
```

`answer` é a posição da resposta certa em `options`, começando em 0. As opções são embaralhadas a cada pergunta.

2. Acrescente uma linha em `topics/index.json`:

```json
{ "id": "planetas", "title": "Planetas", "emoji": "🪐", "file": "topics/meu-tema.json" }
```

O tema aparece sozinho na página inicial, sem mudar o `index.html`. O `id` também identifica o ranking do tema; não o altere depois que houver pontuações.

### Dificuldade

Cada pergunta pode ter `difficulty`: `facil`, `media` ou `dificil`. O jogador escolhe o nível e só recebe perguntas dele. Temas sem esse campo pulam o menu (nível geral). O ranking guarda o nível e pode ser filtrado por ele.

### Modo estudo

Cada tema pode ter uma lista `cards`, usada na tela Estudar antes de jogar:

```json
{ "title": "Fuji", "subtitle": "Japão", "image": "URL", "note": "💡 curiosidade (opcional)", "difficulty": "facil" }
```

O jogador vê foto, nome, país e curiosidade, pode esconder a resposta, embaralhar e ir direto para o jogo do nível. Temas sem `cards` não mostram o botão.

### Imagens

Use URL (por exemplo do Wikimedia Commons, com `?width=640`) ou um arquivo do repositório (SVG, PNG, JPG), com caminho relativo como `topics/meu-tema/figura.svg`. O relógio da pergunta só começa depois que a imagem carrega.

## Pontuação

Cada pergunta vale `maxPoints` (1000) no instante em que aparece e cai linearmente até `minPoints` (100) em `timeLimit` (20 s). Acerto = pontos do momento; erro ou tempo esgotado = 0. Uma partida tem 10 perguntas sorteadas, então o máximo é 10.000 pontos.

## Ícones e app no celular

- `favicon.ico` e `icons/` guardam os ícones do site e do app. Para trocar, substitua os arquivos mantendo os nomes e os tamanhos (180 px para `apple-touch-icon.png`, 192 e 512 px para o app).
- `manifest.webmanifest` define o nome do app. No iPhone: Safari → Compartilhar → Adicionar à Tela de Início.

## Problemas comuns

- **Tela sem temas ou erro de carregamento:** abra pelo servidor (`http.server` ou GitHub Pages), não com duplo clique no arquivo.
- **Mudança não aparece:** espere o GitHub Pages publicar e use Ctrl+F5. No iPhone, feche e abra o app de novo.
- **Ranking não salva online:** confira `url` e `anonKey` em `config.js`, se o SQL foi rodado e se há mensagens no Console do navegador (F12).
- **Botão Estudar não aparece:** o tema não tem a lista `cards`, ou o JSON está com erro de sintaxe.
- **Imagem não carrega:** o link pode ter mudado ou estar bloqueado. A pergunta continua funcionando, só sem imagem.
