# Quiz de Estudos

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
