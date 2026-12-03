from flask import Blueprint, g, jsonify, request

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
from services.academic_service import AcademicService
from services.crud_service import CrudService, NotFoundError, ValidationError
from routes.auth import require_auth


FIELD_SETS = {
    "alunos": {
        "fields": {"nome", "cpf", "data_nascimento", "email", "telefone", "endereco", "status"},
        "required": {"nome", "cpf", "data_nascimento", "email"},
    },
    "professores": {
        "fields": {"nome", "cpf", "email", "telefone", "formacao", "status"},
        "required": {"nome", "cpf", "email", "formacao"},
    },
    "turmas": {
        "fields": {"nome", "serie", "turno", "capacidade_maxima", "status"},
        "required": {"nome", "serie", "turno", "capacidade_maxima"},
    },
    "disciplinas": {
        "fields": {"nome", "descricao", "carga_horaria", "status"},
        "required": {"nome", "carga_horaria"},
    },
    "periodos-letivos": {
        "fields": {"ano", "data_inicio", "data_fim", "status"},
        "required": {"ano", "data_inicio", "data_fim"},
    },
    "matriculas": {
        "fields": {"aluno_id", "turma_id", "periodo_letivo_id", "data_matricula", "status"},
        "required": {"aluno_id", "turma_id", "periodo_letivo_id", "data_matricula"},
    },
    "turma-disciplinas": {
        "fields": {"turma_id", "disciplina_id", "professor_id"},
        "required": {"turma_id", "disciplina_id", "professor_id"},
    },
    "avaliacoes": {
        "fields": {"turma_disciplina_id", "titulo", "descricao", "data_avaliacao", "valor_maximo"},
        "required": {"turma_disciplina_id", "titulo", "data_avaliacao", "valor_maximo"},
    },
    "notas": {
        "fields": {"avaliacao_id", "aluno_id", "valor_obtido", "observacao"},
        "required": {"avaliacao_id", "aluno_id", "valor_obtido"},
    },
    "aulas": {
        "fields": {"turma_disciplina_id", "data", "conteudo", "quantidade_aulas"},
        "required": {"turma_disciplina_id", "data", "quantidade_aulas"},
    },
    "frequencias": {
        "fields": {"aula_id", "aluno_id", "situacao"},
        "required": {"aula_id", "aluno_id", "situacao"},
    },
}


MODEL_MAP = {
    "alunos": Aluno,
    "professores": Professor,
    "turmas": Turma,
    "disciplinas": Disciplina,
    "periodos-letivos": PeriodoLetivo,
    "matriculas": Matricula,
    "turma-disciplinas": TurmaDisciplina,
    "avaliacoes": Avaliacao,
    "notas": Nota,
    "aulas": Aula,
    "frequencias": Frequencia,
}


def create_crud_blueprint(name, model):
    blueprint = Blueprint(name, __name__, url_prefix=f"/api/{name}")
    service = CrudService(model)
    config = FIELD_SETS[name]

    @blueprint.get("")
    @require_auth()
    def list_items():
        if g.current_user.perfil == "aluno":
            return jsonify({"error": "Permissao insuficiente"}), 403
        status = request.args.get("status")
        items = service.list(status=status)
        return jsonify([item.to_dict() for item in items])

    @blueprint.get("/<int:item_id>")
    @require_auth()
    def get_item(item_id):
        if g.current_user.perfil == "aluno":
            return jsonify({"error": "Permissao insuficiente"}), 403
        try:
            return jsonify(service.get(item_id).to_dict())
        except NotFoundError as exc:
            return jsonify({"error": str(exc)}), 404

    @blueprint.post("")
    @require_auth("administrador", "professor")
    def create_item():
        data = request.get_json(silent=True)
        try:
            if g.current_user.perfil == "professor" and name not in {"avaliacoes", "notas", "aulas", "frequencias"}:
                return jsonify({"error": "Permissao insuficiente"}), 403
            if name == "notas":
                data = AcademicService.validate_note(data or {})
            item = service.create(data, config)
            return jsonify(item.to_dict()), 201
        except ValidationError as exc:
            return jsonify({"error": str(exc)}), 400

    @blueprint.put("/<int:item_id>")
    @require_auth("administrador", "professor")
    def update_item(item_id):
        data = request.get_json(silent=True)
        try:
            if g.current_user.perfil == "professor" and name not in {"avaliacoes", "notas", "aulas", "frequencias"}:
                return jsonify({"error": "Permissao insuficiente"}), 403
            if name == "notas":
                data = AcademicService.validate_note(data or {})
            item = service.update(item_id, data, config)
            return jsonify(item.to_dict())
        except NotFoundError as exc:
            return jsonify({"error": str(exc)}), 404
        except ValidationError as exc:
            return jsonify({"error": str(exc)}), 400

    @blueprint.patch("/<int:item_id>")
    @require_auth("administrador", "professor")
    def patch_item(item_id):
        data = request.get_json(silent=True)
        try:
            if g.current_user.perfil == "professor" and name not in {"avaliacoes", "notas", "aulas", "frequencias"}:
                return jsonify({"error": "Permissao insuficiente"}), 403
            if name == "notas":
                data = AcademicService.validate_note(data or {})
            item = service.update(item_id, data, config)
            return jsonify(item.to_dict())
        except NotFoundError as exc:
            return jsonify({"error": str(exc)}), 404
        except ValidationError as exc:
            return jsonify({"error": str(exc)}), 400

    @blueprint.delete("/<int:item_id>")
    @require_auth("administrador")
    def delete_item(item_id):
        try:
            service.delete(item_id)
            return "", 204
        except NotFoundError as exc:
            return jsonify({"error": str(exc)}), 404
        except ValidationError as exc:
            return jsonify({"error": str(exc)}), 409

    @blueprint.patch("/<int:item_id>/inactivate")
    @require_auth("administrador")
    def inactivate_item(item_id):
        try:
            item = service.inactivate(item_id)
            return jsonify(item.to_dict())
        except NotFoundError as exc:
            return jsonify({"error": str(exc)}), 404
        except ValidationError as exc:
            return jsonify({"error": str(exc)}), 400

    return blueprint


api = Blueprint("api", __name__)


@api.get("/api/health")
@api.get("/")
def health():
    return jsonify({"status": "ok"})


@api.get("/api/dashboard")
@require_auth("administrador", "professor")
def dashboard():
    return jsonify(AcademicService.dashboard())


@api.get("/api/alunos/<int:aluno_id>/notas")
@require_auth("administrador", "professor", "aluno")
def student_grades(aluno_id):
    if g.current_user.perfil == "aluno" and g.current_user.aluno_id != aluno_id:
        return jsonify({"error": "Acesso permitido apenas aos proprios dados"}), 403
    try:
        return jsonify(AcademicService.student_grades(aluno_id))
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 404


@api.get("/api/alunos/<int:aluno_id>/frequencia")
@require_auth("administrador", "professor", "aluno")
def student_frequency(aluno_id):
    if g.current_user.perfil == "aluno" and g.current_user.aluno_id != aluno_id:
        return jsonify({"error": "Acesso permitido apenas aos proprios dados"}), 403
    try:
        return jsonify(AcademicService.student_frequency(aluno_id))
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 404


@api.get("/api/relatorios/<report_type>")
@require_auth("administrador", "professor")
def academic_report(report_type):
    try:
        return jsonify(AcademicService.report(report_type))
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 400


def register_blueprints(app):
    app.register_blueprint(api)
    from routes.auth import auth
    app.register_blueprint(auth)
    for name, model in MODEL_MAP.items():
        app.register_blueprint(create_crud_blueprint(name, model))
