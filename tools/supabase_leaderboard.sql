-- Supabase: ranking compartilhado (rode no SQL Editor)
create table if not exists public.leaderboard (
  id bigint generated always as identity primary key,
  topic text not null check (char_length(topic) between 1 and 40),
  name text not null check (char_length(name) between 1 and 20),
  difficulty text not null default 'geral' check (difficulty in ('facil','media','dificil','geral')),
  score int not null check (score between 0 and 100000),
  correct int not null check (correct >= 0),
  total int not null check (total > 0 and correct <= total),
  created_at timestamptz not null default now()
);
create index if not exists leaderboard_topic_score on public.leaderboard (topic, score desc);
alter table public.leaderboard enable row level security;
grant select, insert on public.leaderboard to anon;
create policy "ler ranking" on public.leaderboard for select to anon using (true);
create policy "enviar pontuacao" on public.leaderboard for insert to anon with check (true);
-- Sem policy de update/delete: o público não consegue alterar nem apagar entradas.
