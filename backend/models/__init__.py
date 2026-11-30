from config.database import db
from .entities import (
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
    Usuario,
)

__all__ = [
    "db",
    "Aluno",
    "Aula",
    "Avaliacao",
    "Disciplina",
    "Frequencia",
    "Matricula",
    "Nota",
    "PeriodoLetivo",
    "Professor",
    "Turma",
    "TurmaDisciplina",
    "Usuario",
]
