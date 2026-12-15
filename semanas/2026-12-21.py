# Semana de 21/12/2026 (modelo). Cada quiz: 5 perguntas na ordem FÁCIL, FÁCIL, MÉDIA, MÉDIA, DIFÍCIL.
# Pergunta: (nível, texto, [A, B, C, D], índice da certa 0–3, referência bíblica). Varie a letra certa entre as perguntas.
# data: dia e hora de publicação (horário de Brasília) — None enquanto a agenda não estiver definida.

QUIZZES = [
    dict(slug='quiz-001', data=None, titulo='Só quem lê a Bíblia acerta as 5! 📖', perguntas=[
        ('FÁCIL', 'Quem construiu a arca para escapar do dilúvio?', ['Moisés', 'Noé', 'Abraão', 'Davi'], 1, 'Gênesis 6:14'),
        ('FÁCIL', 'Quantos dias Jesus jejuou no deserto?', ['7 dias', '12 dias', '40 dias', '3 dias'], 2, 'Mateus 4:2'),
        ('MÉDIA', 'Qual era a profissão de Mateus antes de seguir Jesus?', ['Cobrador de impostos', 'Pescador', 'Carpinteiro', 'Pastor de ovelhas'], 0, 'Mateus 9:9'),
        ('MÉDIA', 'Quem foi jogado na cova dos leões?', ['Jonas', 'Elias', 'José', 'Daniel'], 3, 'Daniel 6:16'),
        ('DIFÍCIL', 'Quantos anos viveu Matusalém?', ['969 anos', '930 anos', '777 anos', '950 anos'], 0, 'Gênesis 5:27'),
    ]),
    dict(slug='quiz-002', data=None, titulo='A última pergunta derruba quase todo mundo! 📖', perguntas=[
        ('FÁCIL', 'Qual é o primeiro livro da Bíblia?', ['Êxodo', 'Salmos', 'Gênesis', 'Mateus'], 2, 'Gênesis 1:1'),
        ('FÁCIL', 'Quem foi engolido por um grande peixe?', ['Jonas', 'Pedro', 'Paulo', 'Elias'], 0, 'Jonas 1:17'),
        ('MÉDIA', 'Por quantas moedas de prata Judas traiu Jesus?', ['10 moedas', '50 moedas', '100 moedas', '30 moedas'], 3, 'Mateus 26:15'),
        ('MÉDIA', 'Qual era o nome da mãe do profeta Samuel?', ['Raquel', 'Ana', 'Sara', 'Rute'], 1, '1 Samuel 1:20'),
        ('DIFÍCIL', 'Como se chamava o sogro de Moisés?', ['Labão', 'Arão', 'Jetro', 'Calebe'], 2, 'Êxodo 3:1'),
    ]),
]

# Legenda do TikTok: título + chamada pra comentar + até 5 hashtags.
LEGENDA = '{titulo}\nQuantas você acertou? Conta aqui nos comentários 👇\n#quizbiblico #biblia #jesus #fe #quiz'
