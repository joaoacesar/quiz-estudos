# Quizito

## Rodar
python3 -m http.server 8000   # dentro desta pasta
Abra http://localhost:8000
(Também funciona no GitHub Pages. Não abra o index.html com duplo clique: o navegador bloqueia a leitura dos JSON.)

## Adicionar um tema novo
1. Crie topics/meu-tema.json:
{
  "title": "Planetas", "emoji": "🪐", "perRound": 10,
  "questions": [
    { "q": "Qual é o maior planeta?", "options": ["Terra","Júpiter","Marte"], "answer": 1,
      "explanation": "(opcional)", "image": "(opcional, URL ou caminho)" }
  ]
}
"answer" é a posição da resposta certa em "options", começando em 0.
2. Adicione uma linha em topics/index.json:
{ "id": "planetas", "title": "Planetas", "emoji": "🪐", "file": "topics/meu-tema.json" }

## Pontuação
Cada pergunta vale `maxPoints` (1000) no instante em que aparece e cai linearmente até `minPoints` (100) em `timeLimit` (20 s). Acerto = pontos do momento; erro ou tempo esgotado = 0. O relógio só começa depois que a foto carrega.
Ajuste em config.js ou, por tema, com "maxPoints", "minPoints" e "timeLimit" no JSON do tema.

## Ranking
- Padrão: salvo no navegador (localStorage), só neste aparelho.
- Compartilhado: crie um projeto no Supabase, rode tools/supabase_leaderboard.sql e preencha supabase.url e supabase.anonKey em config.js. A anon key é pública por natureza; a segurança vem das regras (RLS) do SQL.
- Limite: como o quiz roda no navegador, alguém técnico poderia enviar pontuações falsas.

## Dificuldade
Cada pergunta tem "difficulty": "facil", "media" ou "dificil". Ao escolher um tema, o jogador escolhe o nível e só recebe perguntas dele. Temas sem esse campo pulam o menu (nível "geral").
O ranking guarda o nível de cada pontuação e pode ser filtrado por nível. Se você já criou a tabela no Supabase, rode tools/supabase_add_difficulty.sql.

## Modo estudo
Cada tema pode ter uma lista "cards" no JSON, usada na tela "Estudar antes de jogar":
{ "title": "Fuji", "subtitle": "Japão", "image": "URL", "note": "💡 curiosidade (opcional)", "difficulty": "facil" }
O jogador vê foto, nome, país e curiosidade, pode esconder a resposta para testar a memória e embaralhar os cartões. Temas sem "cards" não mostram o botão.
