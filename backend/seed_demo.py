from datetime import date

from sqlalchemy import select

from app import app
from config.database import db
from models.entities import (
    Aluno,
    Aula,
    Avaliacao,
    Disciplina,
    Frequencia,
    Matricula,
    Nota,
    PeriodoLetivo,
    Professor,
    Turma,
    TurmaDisciplina,
)


STUDENT_NAMES = [
    "Ana Beatriz Lima",
    "Bruno Henrique Souza",
    "Camila Alves Rocha",
    "Daniel Pereira Santos",
    "Eduarda Nascimento",
    "Felipe Costa Martins",
    "Gabriela Ramos Vieira",
    "Heitor Oliveira",
    "Isabela Ferreira",
    "Joao Pedro Cardoso",
    "Larissa Almeida",
    "Mateus Ribeiro",
    "Nina Carvalho",
    "Otavio Goncalves",
    "Rafaela Mendes",
]

PROFESSOR_NAMES = [
    "Marcos Andrade",
    "Sandra Queiroz",
    "Ricardo Mendes",
    "Patricia Lima",
    "Andre Carvalho",
    "Juliana Torres",
    "Fabio Neves",
    "Renata Duarte",
    "Claudio Pires",
    "Monica Castro",
]


def get_or_create(model, filters, **values):
    item = db.session.scalar(select(model).filter_by(**filters))
    if item is None:
        item = model(**filters, **values)
        db.session.add(item)
        db.session.flush()
    return item


with app.app_context():
    db.create_all()

    turmas = [
        get_or_create(Turma, {"nome": "Turma 1A"}, serie="1 Ano", turno="Matutino", capacidade_maxima=35, status="ativo"),
        get_or_create(Turma, {"nome": "Turma 1B"}, serie="1 Ano", turno="Vespertino", capacidade_maxima=35, status="ativo"),
        get_or_create(Turma, {"nome": "Turma 2A"}, serie="2 Ano", turno="Matutino", capacidade_maxima=32, status="ativo"),
        get_or_create(Turma, {"nome": "Turma 3A"}, serie="3 Ano", turno="Matutino", capacidade_maxima=30, status="ativo"),
        get_or_create(Turma, {"nome": "Turma 3B"}, serie="3 Ano", turno="Vespertino", capacidade_maxima=30, status="ativo"),
    ]

    disciplinas = [
        get_or_create(Disciplina, {"nome": "Matematica"}, descricao="Numeros, algebra e geometria", carga_horaria=120, status="ativo"),
        get_or_create(Disciplina, {"nome": "Portugues"}, descricao="Lingua portuguesa e literatura", carga_horaria=120, status="ativo"),
        get_or_create(Disciplina, {"nome": "Ciencias"}, descricao="Conhecimentos cientificos", carga_horaria=80, status="ativo"),
        get_or_create(Disciplina, {"nome": "Historia"}, descricao="Historia geral e brasileira", carga_horaria=80, status="ativo"),
        get_or_create(Disciplina, {"nome": "Geografia"}, descricao="Espaco e sociedade", carga_horaria=80, status="ativo"),
        get_or_create(Disciplina, {"nome": "Ingles"}, descricao="Comunicacao em lingua inglesa", carga_horaria=60, status="ativo"),
    ]

    professores = []
    for index, name in enumerate(PROFESSOR_NAMES, start=1):
        professor = get_or_create(
            Professor,
            {"email": f"professor{index}@educonnect.demo"},
            nome=name,
            cpf=f"700.000.{index:03d}-{index:02d}",
            telefone=f"(11) 9900{index:04d}",
            formacao="Licenciatura e pos-graduacao",
            status="ativo",
        )
        professores.append(professor)

    periodo = get_or_create(
        PeriodoLetivo,
        {"ano": 2026},
        data_inicio=date(2026, 2, 2),
        data_fim=date(2026, 12, 15),
        status="ativo",
    )

    alunos = []
    for index, name in enumerate(STUDENT_NAMES, start=1):
        aluno = get_or_create(
            Aluno,
            {"email": f"aluno{index}@educonnect.demo"},
            nome=name,
            cpf=f"600.000.{index:03d}-{index:02d}",
            data_nascimento=date(2010 + ((index - 1) % 4), 1 + (index % 10), 1 + (index % 27)),
            telefone=f"(11) 9800{index:04d}",
            endereco=f"Rua Demonstracao, {100 + index}",
            status="ativo",
        )
        alunos.append(aluno)

    for index, aluno in enumerate(alunos):
        turma = turmas[index % len(turmas)]
        get_or_create(
            Matricula,
            {"aluno_id": aluno.id, "turma_id": turma.id, "periodo_letivo_id": periodo.id},
            data_matricula=date(2026, 2, 1),
            status="ativo",
        )

    turma_disciplinas = []
    for turma_index, turma in enumerate(turmas):
        for disciplina_index in range(3):
            disciplina = disciplinas[(turma_index + disciplina_index) % len(disciplinas)]
            professor = professores[(turma_index * 2 + disciplina_index) % len(professores)]
            turma_disciplina = get_or_create(
                TurmaDisciplina,
                {"turma_id": turma.id, "disciplina_id": disciplina.id},
                professor_id=professor.id,
            )
            turma_disciplinas.append(turma_disciplina)

    avaliacoes = []
    for index, turma_disciplina in enumerate(turma_disciplinas[:15]):
        avaliacao = get_or_create(
            Avaliacao,
            {
                "turma_disciplina_id": turma_disciplina.id,
                "titulo": f"Avaliacao {index + 1}",
            },
            descricao="Atividade avaliativa de demonstracao",
            data_avaliacao=date(2026, 3 + (index % 8), 5 + (index % 20)),
            valor_maximo=10.0,
        )
        avaliacoes.append(avaliacao)

    for aluno_index, aluno in enumerate(alunos):
        avaliacao = avaliacoes[aluno_index % len(avaliacoes)]
        valor = 6.5 + ((aluno_index * 0.7) % 3.5)
        get_or_create(
            Nota,
            {"avaliacao_id": avaliacao.id, "aluno_id": aluno.id},
            valor_obtido=round(valor, 2),
            observacao="Resultado de demonstracao",
        )

    aulas = []
    for index, turma_disciplina in enumerate(turma_disciplinas[:15]):
        aula = get_or_create(
            Aula,
            {
                "turma_disciplina_id": turma_disciplina.id,
                "data": date(2026, 3, 1 + (index % 28)),
            },
            conteudo=f"Conteudo programatico da aula {index + 1}",
            quantidade_aulas=1 + (index % 2),
        )
        aulas.append(aula)

    for aluno_index, aluno in enumerate(alunos):
        for aula_index in range(4):
            aula = aulas[(aluno_index + aula_index) % len(aulas)]
            get_or_create(
                Frequencia,
                {"aula_id": aula.id, "aluno_id": aluno.id},
                situacao="presente" if (aluno_index + aula_index) % 5 else "ausente",
            )

    db.session.commit()
    print("Dados de demonstracao inseridos ou atualizados.")
