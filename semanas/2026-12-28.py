# Semana de 28/12/2026: 1 quiz por dia às 19:00 (Brasília). Cada quiz: 5 perguntas na ordem FÁCIL, FÁCIL, MÉDIA, MÉDIA, DIFÍCIL.
# Pergunta: (nível, texto, [A, B, C, D], índice da certa 0–3, referência bíblica). Varie a letra certa entre as perguntas.

QUIZZES = [
    dict(slug='quiz-016', data='2026-12-28 19:00', titulo='Só os FORTES na fé acertam! 💪', perguntas=[
        ('FÁCIL', 'Qual livro vem logo depois de Gênesis?', ['Levítico', 'Êxodo', 'Números', 'Josué'], 1, 'Êxodo 1:1'),
        ('FÁCIL', 'Em que lugar Jesus foi crucificado?', ['Getsêmani', 'Betânia', 'Gólgota', 'Nazaré'], 2, 'Mateus 27:33'),
        ('MÉDIA', 'Quantos amigos de Daniel foram lançados na fornalha?', ['3 amigos', '2 amigos', '4 amigos', '7 amigos'], 0, 'Daniel 3:23'),
        ('MÉDIA', 'Quem era o pai do rei Salomão?', ['Saul', 'Jessé', 'Natã', 'Davi'], 3, '2 Samuel 12:24'),
        ('DIFÍCIL', 'Que juiz venceu os midianitas com só 300 homens?', ['Sansão', 'Gideão', 'Jefté', 'Baraque'], 1, 'Juízes 7:7'),
    ]),
    dict(slug='quiz-017', data='2026-12-29 19:00', titulo='Tem 5 SEGUNDOS pra responder! ⏱️', perguntas=[
        ('FÁCIL', 'Que ave voltou para a arca com uma folha de oliveira?', ['Corvo', 'Águia', 'Pomba', 'Pardal'], 2, 'Gênesis 8:11'),
        ('FÁCIL', 'Qual era o nome do marido de Maria, mãe de Jesus?', ['José', 'Zacarias', 'Simeão', 'Pedro'], 0, 'Mateus 1:16'),
        ('MÉDIA', 'Quantas vezes Naamã mergulhou no rio Jordão?', ['3 vezes', '5 vezes', '12 vezes', '7 vezes'], 3, '2 Reis 5:14'),
        ('MÉDIA', 'Qual era a profissão de Lucas?', ['Pescador', 'Médico', 'Soldado', 'Escriba'], 1, 'Colossenses 4:14'),
        ('DIFÍCIL', 'Qual era o nome da mãe de Timóteo?', ['Lóide', 'Eunice', 'Lídia', 'Priscila'], 1, '2 Timóteo 1:5'),
    ]),
    dict(slug='quiz-018', data='2026-12-30 19:00', titulo='Prove que você conhece a BÍBLIA! 📖', perguntas=[
        ('FÁCIL', 'Qual é o primeiro livro do Novo Testamento?', ['Marcos', 'Lucas', 'Mateus', 'João'], 2, 'Mateus 1:1'),
        ('FÁCIL', 'Quem era o pai de Jacó?', ['Abraão', 'Isaque', 'Labão', 'Ló'], 1, 'Gênesis 25:26'),
        ('MÉDIA', 'Qual era o nome do irmão gêmeo de Jacó?', ['Esaú', 'Benjamim', 'Rúben', 'Judá'], 0, 'Gênesis 25:25'),
        ('MÉDIA', 'Paulo viu uma luz do céu a caminho de que cidade?', ['Roma', 'Antioquia', 'Jerusalém', 'Damasco'], 3, 'Atos 9:3'),
        ('DIFÍCIL', 'Qual profeta ungiu Davi como rei?', ['Natã', 'Samuel', 'Elias', 'Gade'], 1, '1 Samuel 16:13'),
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
    dict(slug='quiz-019', data='2027-01-02 19:00', titulo='Começou 2027: quantas você ACERTA? 📖', perguntas=[
        ('FÁCIL', 'De que parte de Adão Deus formou a mulher?', ['Do braço', 'De uma costela', 'Da cabeça', 'Do pé'], 1, 'Gênesis 2:22'),
        ('FÁCIL', 'Quem tocava harpa para acalmar o rei Saul?', ['Davi', 'Salomão', 'Ezequias', 'Josias'], 0, '1 Samuel 16:23'),
        ('MÉDIA', 'Quem escreveu o livro do Apocalipse?', ['Paulo', 'Pedro', 'João', 'Lucas'], 2, 'Apocalipse 1:1'),
        ('MÉDIA', 'Quem virou uma estátua de sal?', ['Sara', 'Raquel', 'A mulher de Noé', 'A mulher de Ló'], 3, 'Gênesis 19:26'),
        ('DIFÍCIL', 'De que cidade Abraão saiu com o pai, Terá?', ['Babilônia', 'Ur dos caldeus', 'Nínive', 'Jericó'], 1, 'Gênesis 11:31'),
    ]),
    dict(slug='quiz-020', data='2027-01-03 19:00', titulo='A ÚLTIMA vai te surpreender! 📖', perguntas=[
        ('FÁCIL', 'Que torre os homens tentaram erguer até o céu?', ['Torre de Babel', 'Torre de Davi', 'Torre de Sião', 'Torre de Jericó'], 0, 'Gênesis 11:9'),
        ('FÁCIL', 'Quem disse: "Eis aqui a serva do Senhor"?', ['Marta', 'Isabel', 'Maria', 'Ana'], 2, 'Lucas 1:38'),
        ('MÉDIA', 'Com cerca de quantos anos Jesus começou seu ministério?', ['12 anos', '20 anos', '40 anos', '30 anos'], 3, 'Lucas 3:23'),
        ('MÉDIA', 'Em que jardim Deus colocou Adão e Eva?', ['Getsêmani', 'Éden', 'Babilônia', 'Sião'], 1, 'Gênesis 2:8'),
        ('DIFÍCIL', 'Além de pregar, qual era o ofício de Paulo?', ['Pescador', 'Carpinteiro', 'Fazedor de tendas', 'Médico'], 2, 'Atos 18:3'),
    ]),
]

# Legenda do TikTok: título + chamada pra comentar + até 5 hashtags.
LEGENDA = '{titulo}\nQuantas você acertou? Conta aqui nos comentários 👇\n#quizbiblico #biblia #jesus #fe #quiz'
