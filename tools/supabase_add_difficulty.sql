-- Para quem JÁ criou a tabela leaderboard: adiciona a coluna de dificuldade.
alter table public.leaderboard
  add column if not exists difficulty text not null default 'geral'
  check (difficulty in ('facil','media','dificil','geral'));
create index if not exists leaderboard_topic_diff_score on public.leaderboard (topic, difficulty, score desc);
-- Pontuações antigas ficam como 'geral'.
