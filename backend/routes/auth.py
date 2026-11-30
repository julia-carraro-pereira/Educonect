from functools import wraps

from flask import Blueprint, g, jsonify, request

from services.auth_service import AuthService
from services.crud_service import NotFoundError, ValidationError


auth = Blueprint("auth", __name__, url_prefix="/api/auth")


def require_auth(*roles):
    def decorator(function):
        @wraps(function)
        def wrapped(*args, **kwargs):
            authorization = request.headers.get("Authorization", "")
            if not authorization.startswith("Bearer "):
                return jsonify({"error": "Autenticacao obrigatoria"}), 401
            try:
                user = AuthService.get_user_from_token(authorization.removeprefix("Bearer ").strip())
            except NotFoundError as exc:
                return jsonify({"error": str(exc)}), 401
            if roles and user.perfil not in roles:
                return jsonify({"error": "Permissao insuficiente"}), 403
            g.current_user = user
            return function(*args, **kwargs)
        return wrapped
    return decorator


@auth.post("/bootstrap")
def bootstrap():
    try:
        user = AuthService.bootstrap_admin(request.get_json(silent=True))
        return jsonify({"id": user.id, "nome": user.nome, "email": user.email, "perfil": user.perfil}), 201
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 400


@auth.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    email = data.get("email")
    password = data.get("password")
    if not email or not password:
        return jsonify({"error": "Email e senha sao obrigatorios"}), 400
    try:
        user, token = AuthService.authenticate(email, password)
        return jsonify({
            "token": token,
            "usuario": {
                "id": user.id,
                "nome": user.nome,
                "email": user.email,
                "perfil": user.perfil,
                "aluno_id": user.aluno_id,
                "professor_id": user.professor_id,
            },
        })
    except NotFoundError as exc:
        return jsonify({"error": str(exc)}), 401


@auth.get("/me")
@require_auth()
def me():
    user = g.current_user
    return jsonify({
        "id": user.id,
        "nome": user.nome,
        "email": user.email,
        "perfil": user.perfil,
        "aluno_id": user.aluno_id,
        "professor_id": user.professor_id,
    })
