# Semana de 21/12/2026: 1 quiz por dia às 19:00 (Brasília). Cada quiz: 5 perguntas na ordem FÁCIL, FÁCIL, MÉDIA, MÉDIA, DIFÍCIL.
# Pergunta: (nível, texto, [A, B, C, D], índice da certa 0–3, referência bíblica). Varie a letra certa entre as perguntas.

QUIZZES = [
    dict(slug='quiz-001', data='2026-12-21 19:00', titulo='Só quem lê a Bíblia acerta as 5! 📖', perguntas=[
        ('FÁCIL', 'Quem construiu a arca para escapar do dilúvio?', ['Moisés', 'Noé', 'Abraão', 'Davi'], 1, 'Gênesis 6:14'),
        ('FÁCIL', 'Quantos dias Jesus jejuou no deserto?', ['7 dias', '12 dias', '40 dias', '3 dias'], 2, 'Mateus 4:2'),
        ('MÉDIA', 'Qual era a profissão de Mateus antes de seguir Jesus?', ['Cobrador de impostos', 'Pescador', 'Carpinteiro', 'Pastor de ovelhas'], 0, 'Mateus 9:9'),
        ('MÉDIA', 'Quem foi jogado na cova dos leões?', ['Jonas', 'Elias', 'José', 'Daniel'], 3, 'Daniel 6:16'),
        ('DIFÍCIL', 'Quantos anos viveu Matusalém?', ['969 anos', '930 anos', '777 anos', '950 anos'], 0, 'Gênesis 5:27'),
    ]),
    dict(slug='quiz-002', data='2026-12-22 19:00', titulo='A última pergunta derruba quase todo mundo! 📖', perguntas=[
        ('FÁCIL', 'Qual é o primeiro livro da Bíblia?', ['Êxodo', 'Salmos', 'Gênesis', 'Mateus'], 2, 'Gênesis 1:1'),
        ('FÁCIL', 'Quem foi engolido por um grande peixe?', ['Jonas', 'Pedro', 'Paulo', 'Elias'], 0, 'Jonas 1:17'),
        ('MÉDIA', 'Por quantas moedas de prata Judas traiu Jesus?', ['10 moedas', '50 moedas', '100 moedas', '30 moedas'], 3, 'Mateus 26:15'),
        ('MÉDIA', 'Qual era o nome da mãe do profeta Samuel?', ['Raquel', 'Ana', 'Sara', 'Rute'], 1, '1 Samuel 1:20'),
        ('DIFÍCIL', 'Como se chamava o sogro de Moisés?', ['Labão', 'Arão', 'Jetro', 'Calebe'], 2, 'Êxodo 3:1'),
    ]),
    dict(slug='quiz-003', data='2026-12-23 19:00', titulo='Você conhece os REIS da Bíblia? 👑', perguntas=[
        ('FÁCIL', 'Quem venceu o gigante Golias?', ['Saul', 'Sansão', 'Davi', 'Josué'], 2, '1 Samuel 17:50'),
        ('FÁCIL', 'Qual era o nome da esposa de Abraão?', ['Sara', 'Rebeca', 'Lia', 'Miriã'], 0, 'Gênesis 17:15'),
        ('MÉDIA', 'Qual mar o povo de Israel atravessou a pé enxuto?', ['Mar Morto', 'Mar da Galileia', 'Mediterrâneo', 'Mar Vermelho'], 3, 'Hebreus 11:29'),
        ('MÉDIA', 'Quem foi o primeiro rei de Israel?', ['Davi', 'Saul', 'Salomão', 'Samuel'], 1, '1 Samuel 10:1'),
        ('DIFÍCIL', 'Qual era o nome do pai do rei Davi?', ['Obede', 'Boaz', 'Jessé', 'Eli'], 2, '1 Samuel 16:1'),
    ]),
    dict(slug='quiz-004', data='2026-12-24 19:00', titulo='Quiz de NATAL: acerta as 5? 🎄', perguntas=[
        ('FÁCIL', 'Em que cidade Jesus nasceu?', ['Nazaré', 'Jerusalém', 'Belém', 'Jericó'], 2, 'Mateus 2:1'),
        ('FÁCIL', 'Qual era o nome da mãe de Jesus?', ['Maria', 'Marta', 'Isabel', 'Ana'], 0, 'Mateus 1:18'),
        ('MÉDIA', 'Onde Maria deitou o menino Jesus ao nascer?', ['Num berço', 'Numa manjedoura', 'Numa cesta', 'Numa cama'], 1, 'Lucas 2:7'),
        ('MÉDIA', 'Quem trouxe ouro, incenso e mirra ao menino Jesus?', ['Os pastores', 'Os anjos', 'Os magos', 'Os sacerdotes'], 2, 'Mateus 2:11'),
        ('DIFÍCIL', 'Quem era o rei da Judeia quando Jesus nasceu?', ['Pilatos', 'Acabe', 'Nabucodonosor', 'Herodes'], 3, 'Mateus 2:1'),
    ]),
    dict(slug='quiz-005', data='2026-12-25 19:00', titulo='Duvido você acertar a ÚLTIMA! 📖', perguntas=[
        ('FÁCIL', 'O que Jesus transformou em vinho em Caná?', ['Leite', 'Água', 'Azeite', 'Vinagre'], 1, 'João 2:9'),
        ('FÁCIL', 'Quantos mandamentos Deus deu a Moisés?', ['5', '7', '10', '12'], 2, 'Deuteronômio 4:13'),
        ('MÉDIA', 'Quem era o irmão de Moisés?', ['Arão', 'Josué', 'Calebe', 'Levi'], 0, 'Êxodo 4:14'),
        ('MÉDIA', 'Que profeta subiu ao céu num redemoinho?', ['Eliseu', 'Isaías', 'Elias', 'Jeremias'], 2, '2 Reis 2:11'),
        ('DIFÍCIL', 'Como se chamava o lugar onde Jesus orou antes de ser preso?', ['Éden', 'Getsêmani', 'Gólgota', 'Betânia'], 1, 'Mateus 26:36'),
    ]),
    dict(slug='quiz-006', data='2026-12-26 19:00', titulo='Só 1 em cada 10 acerta TUDO! 📖', perguntas=[
        ('FÁCIL', 'Quem foi o primeiro homem criado por Deus?', ['Abel', 'Adão', 'Caim', 'Sete'], 1, 'Gênesis 2:20'),
        ('FÁCIL', 'Que animal enganou Eva no jardim do Éden?', ['Leão', 'Lobo', 'Serpente', 'Corvo'], 2, 'Gênesis 3:1'),
        ('MÉDIA', 'Quem foi vendido como escravo pelos próprios irmãos?', ['José', 'Benjamim', 'Rúben', 'Isaque'], 0, 'Gênesis 37:28'),
        ('MÉDIA', 'Qual discípulo negou Jesus três vezes?', ['João', 'Tomé', 'André', 'Pedro'], 3, 'Mateus 26:75'),
        ('DIFÍCIL', 'Qual era o nome da esposa de Isaque?', ['Raquel', 'Rebeca', 'Lia', 'Débora'], 1, 'Gênesis 24:67'),
    ]),
    dict(slug='quiz-007', data='2026-12-27 19:00', titulo='Teste rápido: quanto você sabe da BÍBLIA? 📖', perguntas=[
        ('FÁCIL', 'Quem foi a primeira mulher?', ['Sara', 'Eva', 'Maria', 'Rute'], 1, 'Gênesis 3:20'),
        ('FÁCIL', 'Qual livro da Bíblia tem 150 cânticos?', ['Provérbios', 'Cantares', 'Jó', 'Salmos'], 3, 'Salmos 150:6'),
        ('MÉDIA', 'Quem tinha uma força enorme guardada no cabelo?', ['Sansão', 'Golias', 'Davi', 'Gideão'], 0, 'Juízes 16:17'),
        ('MÉDIA', 'Quantos pães Jesus usou para alimentar a multidão de 5 mil?', ['2 pães', '5 pães', '7 pães', '12 pães'], 1, 'Mateus 14:17'),
        ('DIFÍCIL', 'Como se chamava a sogra de Rute?', ['Orfa', 'Débora', 'Noemi', 'Ester'], 2, 'Rute 1:22'),
    ]),
]

# Legenda do TikTok: título + chamada pra comentar + até 5 hashtags.
LEGENDA = '{titulo}\nQuantas você acertou? Conta aqui nos comentários 👇\n#quizbiblico #biblia #jesus #fe #quiz'
