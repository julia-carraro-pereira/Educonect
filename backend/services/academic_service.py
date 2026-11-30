from sqlalchemy import func

from config.database import db
from models.entities import (
    Aluno,
    Avaliacao,
    Aula,
    Disciplina,
    Frequencia,
    Matricula,
    Nota,
    Professor,
    Turma,
    TurmaDisciplina,
)
from .crud_service import ValidationError


class AcademicService:
    @staticmethod
    def dashboard():
        def count(model, status=None):
            query = db.select(func.count()).select_from(model)
            if status is not None and hasattr(model, "status"):
                query = query.where(model.status == status)
            return db.session.scalar(query)

        return {
            "alunos": count(Aluno, "ativo"),
            "professores": count(Professor, "ativo"),
            "turmas": count(Turma, "ativo"),
            "matriculas_ativas": count(Matricula, "ativo"),
        }

    @staticmethod
    def student_grades(student_id):
        aluno = db.session.get(Aluno, student_id)
        if aluno is None:
            raise ValidationError("Aluno nao encontrado")
        notas = db.session.scalars(db.select(Nota).where(Nota.aluno_id == student_id)).all()
        return [nota.to_dict() for nota in notas]

    @staticmethod
    def student_frequency(student_id):
        aluno = db.session.get(Aluno, student_id)
        if aluno is None:
            raise ValidationError("Aluno nao encontrado")
        registros = db.session.scalars(db.select(Frequencia).where(Frequencia.aluno_id == student_id)).all()
        presentes = sum(1 for item in registros if item.situacao == "presente")
        total = len(registros)
        percentual = round((presentes / total) * 100, 2) if total else 0.0
        return {
            "aluno_id": student_id,
            "total": total,
            "presentes": presentes,
            "ausencias": total - presentes,
            "percentual": percentual,
        }

    @staticmethod
    def validate_note(data):
        avaliacao = db.session.get(Avaliacao, data.get("avaliacao_id"))
        if avaliacao is None:
            raise ValidationError("Avaliacao nao encontrada")
        try:
            value = float(data.get("valor_obtido"))
        except (TypeError, ValueError) as exc:
            raise ValidationError("valor_obtido deve ser numerico") from exc
        if value < 0 or value > float(avaliacao.valor_maximo):
            raise ValidationError("valor_obtido esta fora do limite da avaliacao")
        data["valor_obtido"] = value
        return data

    @staticmethod
    def report(report_type):
        if report_type == "alunos-matriculados":
            matriculas = db.session.scalars(db.select(Matricula)).all()
            rows = []
            for matricula in matriculas:
                rows.append({
                    "aluno": matricula.aluno.nome,
                    "turma": matricula.turma.nome,
                    "periodo": str(matricula.periodo_letivo.ano),
                    "data": matricula.data_matricula.isoformat(),
                    "status": matricula.status,
                })
            return {
                "title": "Alunos matriculados",
                "columns": [
                    {"key": "aluno", "label": "Aluno"},
                    {"key": "turma", "label": "Turma"},
                    {"key": "periodo", "label": "Periodo letivo"},
                    {"key": "data", "label": "Data"},
                    {"key": "status", "label": "Status"},
                ],
                "rows": rows,
            }

        if report_type == "alunos-por-turma":
            turmas = db.session.scalars(db.select(Turma).order_by(Turma.nome)).all()
            rows = []
            for turma in turmas:
                matriculas = db.session.scalars(
                    db.select(Matricula).where(Matricula.turma_id == turma.id)
                ).all()
                alunos = {matricula.aluno_id for matricula in matriculas if matricula.status == "ativo"}
                rows.append({
                    "turma": turma.nome,
                    "serie": turma.serie,
                    "turno": turma.turno,
                    "matriculados": len(alunos),
                    "capacidade": turma.capacidade_maxima,
                })
            return {
                "title": "Alunos por turma",
                "columns": [
                    {"key": "turma", "label": "Turma"},
                    {"key": "serie", "label": "Serie/Ano"},
                    {"key": "turno", "label": "Turno"},
                    {"key": "matriculados", "label": "Alunos matriculados"},
                    {"key": "capacidade", "label": "Capacidade"},
                ],
                "rows": rows,
            }

        if report_type == "notas-por-disciplina":
            disciplinas = db.session.scalars(db.select(Disciplina).order_by(Disciplina.nome)).all()
            rows = []
            for disciplina in disciplinas:
                turma_disciplinas = db.session.scalars(
                    db.select(TurmaDisciplina).where(TurmaDisciplina.disciplina_id == disciplina.id)
                ).all()
                notas = []
                avaliacoes = 0
                for turma_disciplina in turma_disciplinas:
                    avaliacoes_items = db.session.scalars(
                        db.select(Avaliacao).where(Avaliacao.turma_disciplina_id == turma_disciplina.id)
                    ).all()
                    avaliacoes += len(avaliacoes_items)
                    for avaliacao in avaliacoes_items:
                        notas.extend(
                            db.session.scalars(db.select(Nota).where(Nota.avaliacao_id == avaliacao.id)).all()
                        )
                valores = [float(nota.valor_obtido) for nota in notas]
                media = round(sum(valores) / len(valores), 2) if valores else 0
                rows.append({
                    "disciplina": disciplina.nome,
                    "avaliacoes": avaliacoes,
                    "notas": len(notas),
                    "media": media,
                })
            return {
                "title": "Notas por disciplina",
                "columns": [
                    {"key": "disciplina", "label": "Disciplina"},
                    {"key": "avaliacoes", "label": "Avaliacoes"},
                    {"key": "notas", "label": "Notas lancadas"},
                    {"key": "media", "label": "Media"},
                ],
                "rows": rows,
            }

        if report_type == "frequencia":
            alunos = db.session.scalars(db.select(Aluno).where(Aluno.status == "ativo").order_by(Aluno.nome)).all()
            rows = []
            for aluno in alunos:
                registros = db.session.scalars(
                    db.select(Frequencia).where(Frequencia.aluno_id == aluno.id)
                ).all()
                total = len(registros)
                presentes = sum(1 for registro in registros if registro.situacao == "presente")
                percentual = round((presentes / total) * 100, 2) if total else 0
                rows.append({
                    "aluno": aluno.nome,
                    "registros": total,
                    "presentes": presentes,
                    "ausencias": total - presentes,
                    "percentual": f"{percentual:.2f}%".replace(".", ","),
                })
            return {
                "title": "Frequencia dos alunos",
                "columns": [
                    {"key": "aluno", "label": "Aluno"},
                    {"key": "registros", "label": "Registros"},
                    {"key": "presentes", "label": "Presencas"},
                    {"key": "ausencias", "label": "Ausencias"},
                    {"key": "percentual", "label": "Frequencia"},
                ],
                "rows": rows,
            }

        if report_type == "desempenho-academico":
            alunos = db.session.scalars(db.select(Aluno).where(Aluno.status == "ativo").order_by(Aluno.nome)).all()
            rows = []
            for aluno in alunos:
                notas = db.session.scalars(db.select(Nota).where(Nota.aluno_id == aluno.id)).all()
                valores = [float(nota.valor_obtido) for nota in notas]
                media = round(sum(valores) / len(valores), 2) if valores else 0
                frequencias = db.session.scalars(
                    db.select(Frequencia).where(Frequencia.aluno_id == aluno.id)
                ).all()
                total = len(frequencias)
                presentes = sum(1 for registro in frequencias if registro.situacao == "presente")
                frequencia = round((presentes / total) * 100, 2) if total else 0
                rows.append({
                    "aluno": aluno.nome,
                    "notas": len(notas),
                    "media": media,
                    "frequencia": f"{frequencia:.2f}%".replace(".", ","),
                })
            return {
                "title": "Desempenho academico",
                "columns": [
                    {"key": "aluno", "label": "Aluno"},
                    {"key": "notas", "label": "Notas lancadas"},
                    {"key": "media", "label": "Media geral"},
                    {"key": "frequencia", "label": "Frequencia"},
                ],
                "rows": rows,
            }

        raise ValidationError("Tipo de relatorio invalido")
