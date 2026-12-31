// Configuração do quiz
window.QUIZ_CONFIG = {
  maxPoints: 1000,      // pontos de quem acerta na hora em que a pergunta aparece
  minPoints: 100,       // pontos mínimos de quem acerta antes do tempo acabar
  timeLimit: 20,        // segundos por pergunta (a pontuação cai de maxPoints até minPoints)
  leaderboardSize: 10,  // quantos nomes aparecem no ranking
  // Ranking compartilhado (opcional). Deixe vazio para ranking local, só neste aparelho.
  supabase: { url: "", anonKey: "", table: "leaderboard" }
};
