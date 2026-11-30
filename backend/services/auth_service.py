from flask import current_app
from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer
from sqlalchemy import select
from werkzeug.security import check_password_hash, generate_password_hash

from config.database import db
from models.entities import Usuario
from .crud_service import ValidationError, NotFoundError


def serializer():
    return URLSafeTimedSerializer(current_app.config["SECRET_KEY"])


class AuthService:
    @staticmethod
    def bootstrap_admin(data):
        if db.session.scalar(select(Usuario).limit(1)) is not None:
            raise ValidationError("Ja existe um usuario cadastrado")
        return AuthService.create_user(data, "administrador")

    @staticmethod
    def create_user(data, perfil="aluno"):
        required = {"nome", "email", "password"}
        if not isinstance(data, dict) or not required.issubset(data):
            raise ValidationError("nome, email e password sao obrigatorios")
        if perfil not in {"administrador", "professor", "aluno"}:
            raise ValidationError("Perfil invalido")
        if len(str(data["password"])) < 8:
            raise ValidationError("A senha deve ter pelo menos 8 caracteres")

        user = Usuario(
            nome=data["nome"].strip(),
            email=data["email"].strip().lower(),
            password_hash=generate_password_hash(data["password"]),
            perfil=perfil,
            status="ativo",
            aluno_id=data.get("aluno_id"),
            professor_id=data.get("professor_id"),
        )
        db.session.add(user)
        try:
            db.session.commit()
        except Exception as exc:
            db.session.rollback()
            raise ValidationError("Email ja cadastrado") from exc
        db.session.refresh(user)
        return user

    @staticmethod
    def authenticate(email, password):
        user = db.session.scalar(select(Usuario).where(Usuario.email == email.strip().lower()))
        if user is None or user.status != "ativo" or not check_password_hash(user.password_hash, password):
            raise NotFoundError("Credenciais invalidas")
        token = serializer().dumps({"user_id": user.id, "perfil": user.perfil})
        return user, token

    @staticmethod
    def get_user_from_token(token):
        try:
            payload = serializer().loads(token, max_age=8 * 60 * 60)
        except (BadSignature, SignatureExpired) as exc:
            raise NotFoundError("Sessao invalida ou expirada") from exc
        user = db.session.get(Usuario, payload["user_id"])
        if user is None or user.status != "ativo" or payload["perfil"] != user.perfil:
            raise NotFoundError("Sessao invalida")
        return user
