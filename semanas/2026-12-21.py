# Semana de 21/12/2026: 1 quiz por dia às 19:00 (Brasília). Cada quiz: 5 perguntas na ordem FÁCIL, FÁCIL, MÉDIA, MÉDIA, DIFÍCIL.
# Pergunta: (nível, texto, [A, B, C, D], índice da certa 0–3, referência bíblica). Varie a letra certa entre as perguntas.

QUIZZES = [
    dict(slug='quiz-008', data='2026-12-21 19:00', titulo='Pouca gente acerta a QUINTA! 📖', perguntas=[
        ('FÁCIL', 'Quem era o pai de Isaque?', ['Jacó', 'Abraão', 'Moisés', 'Noé'], 1, 'Gênesis 21:3'),
        ('FÁCIL', 'Em que cidade Jesus cresceu?', ['Belém', 'Jericó', 'Nazaré', 'Roma'], 2, 'Lucas 2:39'),
        ('MÉDIA', 'Quantos filhos homens Jacó teve?', ['7', '10', '15', '12'], 3, 'Gênesis 35:22'),
        ('MÉDIA', 'Qual apóstolo só creu na ressurreição depois de ver Jesus?', ['Tomé', 'Pedro', 'Tiago', 'Filipe'], 0, 'João 20:25'),
        ('DIFÍCIL', 'Qual era o nome da esposa de Moisés?', ['Miriã', 'Zípora', 'Débora', 'Raabe'], 1, 'Êxodo 2:21'),
    ]),
    dict(slug='quiz-009', data='2026-12-22 19:00', titulo='Desafio: 5 perguntas, 5 SEGUNDOS cada! ⏱️', perguntas=[
        ('FÁCIL', 'Qual rei pediu sabedoria a Deus?', ['Saul', 'Davi', 'Salomão', 'Josias'], 2, '1 Reis 3:9'),
        ('FÁCIL', 'Quantos apóstolos Jesus escolheu?', ['7', '12', '3', '70'], 1, 'Lucas 6:13'),
        ('MÉDIA', 'Que animal falou com o profeta Balaão?', ['Uma jumenta', 'Uma serpente', 'Um corvo', 'Um leão'], 0, 'Números 22:28'),
        ('MÉDIA', 'Qual anjo anunciou a Maria que ela seria mãe de Jesus?', ['Miguel', 'Rafael', 'Uriel', 'Gabriel'], 3, 'Lucas 1:26'),
        ('DIFÍCIL', 'Qual era o nome do pai de Abraão?', ['Naor', 'Terá', 'Harã', 'Sem'], 1, 'Gênesis 11:26'),
    ]),
    dict(slug='quiz-010', data='2026-12-23 19:00', titulo='Você sabe MAIS que a média? 📖', perguntas=[
        ('FÁCIL', 'O que caiu do céu para alimentar o povo no deserto?', ['Pão de trigo', 'Maná', 'Frutas', 'Peixes'], 1, 'Êxodo 16:31'),
        ('FÁCIL', 'Em que dia da criação Deus descansou?', ['Primeiro dia', 'Terceiro dia', 'Sexto dia', 'Sétimo dia'], 3, 'Gênesis 2:2'),
        ('MÉDIA', 'Que rainha intercedeu pelo seu povo diante do rei Assuero?', ['Ester', 'Jezabel', 'Vasti', 'Rute'], 0, 'Ester 8:3'),
        ('MÉDIA', 'Qual profeta foi alimentado por corvos?', ['Eliseu', 'Elias', 'Samuel', 'Natã'], 1, '1 Reis 17:6'),
        ('DIFÍCIL', 'Em que monte Moisés recebeu as tábuas da lei?', ['Sião', 'Carmelo', 'Sinai', 'Oliveiras'], 2, 'Êxodo 31:18'),
    ]),
    dict(slug='quiz-004', data='2026-12-24 19:00', titulo='Quiz de NATAL: acerta as 5? 🎄', perguntas=[
        ('FÁCIL', 'Em que cidade Jesus nasceu?', ['Nazaré', 'Jerusalém', 'Belém', 'Jericó'], 2, 'Mateus 2:1'),
        ('FÁCIL', 'Qual era o nome da mãe de Jesus?', ['Maria', 'Marta', 'Isabel', 'Ana'], 0, 'Mateus 1:18'),
        ('MÉDIA', 'Onde Maria deitou o menino Jesus ao nascer?', ['Num berço', 'Numa manjedoura', 'Numa cesta', 'Numa cama'], 1, 'Lucas 2:7'),
        ('MÉDIA', 'Quem trouxe ouro, incenso e mirra ao menino Jesus?', ['Os pastores', 'Os anjos', 'Os magos', 'Os sacerdotes'], 2, 'Mateus 2:11'),
        ('DIFÍCIL', 'Quem era o rei da Judeia quando Jesus nasceu?', ['Pilatos', 'Acabe', 'Nabucodonosor', 'Herodes'], 3, 'Mateus 2:1'),
    ]),
    dict(slug='quiz-013', data='2026-12-25 19:00', titulo='Essa difícil ninguém ACERTA! 📖', perguntas=[
        ('FÁCIL', 'Qual era a profissão de Pedro antes de seguir Jesus?', ['Pescador', 'Carpinteiro', 'Soldado', 'Pastor'], 0, 'Mateus 4:18'),
        ('FÁCIL', 'Em que rio Jesus foi batizado?', ['Nilo', 'Jordão', 'Eufrates', 'Tigre'], 1, 'Mateus 3:13'),
        ('MÉDIA', 'O que João Batista comia no deserto?', ['Pão e peixe', 'Maná', 'Gafanhotos e mel', 'Figos e uvas'], 2, 'Mateus 3:4'),
        ('MÉDIA', 'Qual era o nome da mãe de João Batista?', ['Ana', 'Marta', 'Raquel', 'Isabel'], 3, 'Lucas 1:5'),
        ('DIFÍCIL', 'Que rei viu uma mão escrevendo na parede?', ['Nabucodonosor', 'Dario', 'Belsazar', 'Ciro'], 2, 'Daniel 5:1'),
    ]),
    dict(slug='quiz-014', data='2026-12-26 19:00', titulo='Valendo: quantas você ACERTA? 📖', perguntas=[
        ('FÁCIL', 'Qual era o nome do irmão de Abel?', ['Sete', 'Caim', 'Enoque', 'Noé'], 1, 'Gênesis 4:2'),
        ('FÁCIL', 'Que animais Davi pastoreava quando era jovem?', ['Ovelhas', 'Cabras', 'Bois', 'Camelos'], 0, '1 Samuel 16:11'),
        ('MÉDIA', 'Quem descobriu o segredo da força de Sansão?', ['Jezabel', 'Raabe', 'Dalila', 'Mical'], 2, 'Juízes 16:6'),
        ('MÉDIA', 'Qual era o nome do pai de João Batista?', ['José', 'Simeão', 'Eli', 'Zacarias'], 3, 'Lucas 1:13'),
        ('DIFÍCIL', 'Quantos anos Abraão tinha quando Isaque nasceu?', ['75 anos', '90 anos', '100 anos', '120 anos'], 2, 'Gênesis 21:5'),
    ]),
    dict(slug='quiz-015', data='2026-12-27 19:00', titulo='Será que você acerta TODAS? 📖', perguntas=[
        ('FÁCIL', 'Qual era a profissão de José, marido de Maria?', ['Pescador', 'Carpinteiro', 'Pastor', 'Ferreiro'], 1, 'Mateus 13:55'),
        ('FÁCIL', 'O que Deus criou no primeiro dia?', ['A luz', 'Os animais', 'O homem', 'As estrelas'], 0, 'Gênesis 1:3'),
        ('MÉDIA', 'Quem era a irmã de Moisés?', ['Ester', 'Débora', 'Miriã', 'Ana'], 2, 'Êxodo 15:20'),
        ('MÉDIA', 'Quantos dias Jonas ficou dentro do grande peixe?', ['1 dia', '7 dias', '40 dias', '3 dias'], 3, 'Jonas 1:17'),
        ('DIFÍCIL', 'Qual das esposas de Jacó ele amava mais?', ['Lia', 'Raquel', 'Zilpa', 'Bila'], 1, 'Gênesis 29:30'),
    ]),
]

# Legenda do TikTok: título + chamada pra comentar + até 5 hashtags.
LEGENDA = '{titulo}\nQuantas você acertou? Conta aqui nos comentários 👇\n#quizbiblico #biblia #jesus #fe #quiz'
