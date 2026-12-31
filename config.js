// Configuração do quiz
window.QUIZ_CONFIG = {
  maxPoints: 1000,      // pontos de quem acerta na hora em que a pergunta aparece
  minPoints: 100,       // pontos mínimos de quem acerta antes do tempo acabar
  timeLimit: 20,        // segundos por pergunta (a pontuação cai de maxPoints até minPoints)
  leaderboardSize: 10,  // quantos nomes aparecem no ranking
  // Ranking compartilhado (opcional). Deixe vazio para ranking local, só neste aparelho.
  // url: https://SEU_PROJETO.supabase.co | anonKey: chave publishable (sb_publishable_...) ou anon legada (eyJ...)
  supabase: {
	  url: "https://joovnnjcuuvfvanehwhu.supabase.co",
	  anonKey: "sb_publishable_p5n-lJ4xKX80pujBY8RA0w_ZYQspMGa",
	  table: "leaderboard"
	}
};
