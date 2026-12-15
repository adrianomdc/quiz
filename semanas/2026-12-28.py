# Semana de 28/12/2026: 1 quiz por dia às 19:00 (Brasília). Cada quiz: 5 perguntas na ordem FÁCIL, FÁCIL, MÉDIA, MÉDIA, DIFÍCIL.
# Pergunta: (nível, texto, [A, B, C, D], índice da certa 0–3, referência bíblica). Varie a letra certa entre as perguntas.

QUIZZES = [
    dict(slug='quiz-008', data='2026-12-28 19:00', titulo='Pouca gente acerta a QUINTA! 📖', perguntas=[
        ('FÁCIL', 'Quem era o pai de Isaque?', ['Jacó', 'Abraão', 'Moisés', 'Noé'], 1, 'Gênesis 21:3'),
        ('FÁCIL', 'Em que cidade Jesus cresceu?', ['Belém', 'Jericó', 'Nazaré', 'Roma'], 2, 'Lucas 2:39'),
        ('MÉDIA', 'Quantos filhos homens Jacó teve?', ['7', '10', '15', '12'], 3, 'Gênesis 35:22'),
        ('MÉDIA', 'Qual apóstolo só creu na ressurreição depois de ver Jesus?', ['Tomé', 'Pedro', 'Tiago', 'Filipe'], 0, 'João 20:25'),
        ('DIFÍCIL', 'Qual era o nome da esposa de Moisés?', ['Miriã', 'Zípora', 'Débora', 'Raabe'], 1, 'Êxodo 2:21'),
    ]),
    dict(slug='quiz-009', data='2026-12-29 19:00', titulo='Desafio: 5 perguntas, 5 SEGUNDOS cada! ⏱️', perguntas=[
        ('FÁCIL', 'Qual rei pediu sabedoria a Deus?', ['Saul', 'Davi', 'Salomão', 'Josias'], 2, '1 Reis 3:9'),
        ('FÁCIL', 'Quantos apóstolos Jesus escolheu?', ['7', '12', '3', '70'], 1, 'Lucas 6:13'),
        ('MÉDIA', 'Que animal falou com o profeta Balaão?', ['Uma jumenta', 'Uma serpente', 'Um corvo', 'Um leão'], 0, 'Números 22:28'),
        ('MÉDIA', 'Qual anjo anunciou a Maria que ela seria mãe de Jesus?', ['Miguel', 'Rafael', 'Uriel', 'Gabriel'], 3, 'Lucas 1:26'),
        ('DIFÍCIL', 'Qual era o nome do pai de Abraão?', ['Naor', 'Terá', 'Harã', 'Sem'], 1, 'Gênesis 11:26'),
    ]),
    dict(slug='quiz-010', data='2026-12-30 19:00', titulo='Você sabe MAIS que a média? 📖', perguntas=[
        ('FÁCIL', 'O que caiu do céu para alimentar o povo no deserto?', ['Pão de trigo', 'Maná', 'Frutas', 'Peixes'], 1, 'Êxodo 16:31'),
        ('FÁCIL', 'Em que dia da criação Deus descansou?', ['Primeiro dia', 'Terceiro dia', 'Sexto dia', 'Sétimo dia'], 3, 'Gênesis 2:2'),
        ('MÉDIA', 'Que rainha intercedeu pelo seu povo diante do rei Assuero?', ['Ester', 'Jezabel', 'Vasti', 'Rute'], 0, 'Ester 8:3'),
        ('MÉDIA', 'Qual profeta foi alimentado por corvos?', ['Eliseu', 'Elias', 'Samuel', 'Natã'], 1, '1 Reis 17:6'),
        ('DIFÍCIL', 'Em que monte Moisés recebeu as tábuas da lei?', ['Sião', 'Carmelo', 'Sinai', 'Oliveiras'], 2, 'Êxodo 31:18'),
    ]),
    dict(slug='quiz-011', data='2026-12-31 19:00', titulo='Último quiz do ANO: acerta as 5? 🎉', perguntas=[
        ('FÁCIL', 'Quem tirou o povo hebreu do Egito?', ['Moisés', 'Josué', 'Arão', 'Davi'], 0, 'Êxodo 3:10'),
        ('FÁCIL', 'Que sinal Deus pôs nas nuvens depois do dilúvio?', ['Uma estrela', 'O arco-íris', 'A lua', 'Um cometa'], 1, 'Gênesis 9:13'),
        ('MÉDIA', 'Quem assumiu a liderança do povo depois de Moisés?', ['Calebe', 'Arão', 'Josué', 'Gideão'], 2, 'Josué 1:2'),
        ('MÉDIA', 'Que cidade teve as muralhas derrubadas?', ['Jerusalém', 'Babilônia', 'Nínive', 'Jericó'], 3, 'Josué 6:20'),
        ('DIFÍCIL', 'Qual era o outro nome do apóstolo Paulo?', ['Saulo', 'Simão', 'Silas', 'Samuel'], 0, 'Atos 13:9'),
    ]),
    dict(slug='quiz-012', data='2027-01-01 19:00', titulo='Comece 2027 acertando TUDO! ✨', perguntas=[
        ('FÁCIL', 'Qual é o último livro da Bíblia?', ['Malaquias', 'Judas', 'Apocalipse', 'Atos'], 2, 'Apocalipse 22:21'),
        ('FÁCIL', 'Qual discípulo andou sobre as águas até Jesus?', ['João', 'Pedro', 'André', 'Tiago'], 1, 'Mateus 14:29'),
        ('MÉDIA', 'Quantas pessoas se salvaram na arca de Noé?', ['2 pessoas', '4 pessoas', '12 pessoas', '8 pessoas'], 3, '1 Pedro 3:20'),
        ('MÉDIA', 'Qual irmão de Marta e Maria Jesus ressuscitou?', ['Lázaro', 'Tiago', 'Nicodemos', 'Bartimeu'], 0, 'João 11:43'),
        ('DIFÍCIL', 'Quem subiu numa árvore para conseguir ver Jesus?', ['Bartimeu', 'Nicodemos', 'Zaqueu', 'Mateus'], 2, 'Lucas 19:4'),
    ]),
    dict(slug='quiz-013', data='2027-01-02 19:00', titulo='Essa difícil ninguém ACERTA! 📖', perguntas=[
        ('FÁCIL', 'Qual era a profissão de Pedro antes de seguir Jesus?', ['Pescador', 'Carpinteiro', 'Soldado', 'Pastor'], 0, 'Mateus 4:18'),
        ('FÁCIL', 'Em que rio Jesus foi batizado?', ['Nilo', 'Jordão', 'Eufrates', 'Tigre'], 1, 'Mateus 3:13'),
        ('MÉDIA', 'O que João Batista comia no deserto?', ['Pão e peixe', 'Maná', 'Gafanhotos e mel', 'Figos e uvas'], 2, 'Mateus 3:4'),
        ('MÉDIA', 'Qual era o nome da mãe de João Batista?', ['Ana', 'Marta', 'Raquel', 'Isabel'], 3, 'Lucas 1:5'),
        ('DIFÍCIL', 'Que rei viu uma mão escrevendo na parede?', ['Nabucodonosor', 'Dario', 'Belsazar', 'Ciro'], 2, 'Daniel 5:1'),
    ]),
    dict(slug='quiz-014', data='2027-01-03 19:00', titulo='Valendo: quantas você ACERTA? 📖', perguntas=[
        ('FÁCIL', 'Qual era o nome do irmão de Abel?', ['Sete', 'Caim', 'Enoque', 'Noé'], 1, 'Gênesis 4:2'),
        ('FÁCIL', 'Que animais Davi pastoreava quando era jovem?', ['Ovelhas', 'Cabras', 'Bois', 'Camelos'], 0, '1 Samuel 16:11'),
        ('MÉDIA', 'Quem descobriu o segredo da força de Sansão?', ['Jezabel', 'Raabe', 'Dalila', 'Mical'], 2, 'Juízes 16:6'),
        ('MÉDIA', 'Qual era o nome do pai de João Batista?', ['José', 'Simeão', 'Eli', 'Zacarias'], 3, 'Lucas 1:13'),
        ('DIFÍCIL', 'Quantos anos Abraão tinha quando Isaque nasceu?', ['75 anos', '90 anos', '100 anos', '120 anos'], 2, 'Gênesis 21:5'),
    ]),
]

# Legenda do TikTok: título + chamada pra comentar + até 5 hashtags.
LEGENDA = '{titulo}\nQuantas você acertou? Conta aqui nos comentários 👇\n#quizbiblico #biblia #jesus #fe #quiz'
