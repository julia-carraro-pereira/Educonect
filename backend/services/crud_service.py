from datetime import date
from typing import Type

from sqlalchemy.exc import IntegrityError

from config.database import db


class ValidationError(Exception):
    pass


class NotFoundError(Exception):
    pass


class CrudService:
    def __init__(self, model: Type):
        self.model = model

    def list(self, status=None):
        query = db.select(self.model)
        if status is not None and hasattr(self.model, "status"):
            query = query.where(self.model.status == status)
        return list(db.session.scalars(query).all())

    def get(self, item_id):
        item = db.session.get(self.model, item_id)
        if item is None:
            raise NotFoundError(f"{self.model.__name__} nao encontrado")
        return item

    def create(self, data, field_sets=None):
        values = self._prepare_values(data, field_sets)
        item = self.model(**values)
        db.session.add(item)
        try:
            db.session.commit()
        except IntegrityError as exc:
            db.session.rollback()
            raise ValidationError("Violacao de integridade ou registro duplicado") from exc
        db.session.refresh(item)
        return item

    def update(self, item_id, data, field_sets=None):
        item = self.get(item_id)
        values = self._prepare_values(data, field_sets, partial=True)
        for name, value in values.items():
            setattr(item, name, value)
        try:
            db.session.commit()
        except IntegrityError as exc:
            db.session.rollback()
            raise ValidationError("Violacao de integridade ou registro duplicado") from exc
        db.session.refresh(item)
        return item

    def delete(self, item_id):
        item = self.get(item_id)
        db.session.delete(item)
        try:
            db.session.commit()
        except IntegrityError as exc:
            db.session.rollback()
            raise ValidationError("Registro possui dependencias e nao pode ser excluido") from exc

    def inactivate(self, item_id):
        item = self.get(item_id)
        if hasattr(item, "status"):
            item.status = "inativo"
            db.session.commit()
            db.session.refresh(item)
            return item
        raise ValidationError("Esta entidade nao possui status")

    @staticmethod
    def _parse_date(value):
        if isinstance(value, date):
            return value
        if not isinstance(value, str):
            raise ValidationError("Data invalida")
        try:
            return date.fromisoformat(value)
        except ValueError as exc:
            raise ValidationError("Data invalida; use o formato AAAA-MM-DD") from exc

    def _prepare_values(self, data, field_sets=None, partial=False):
        if not isinstance(data, dict):
            raise ValidationError("Corpo da requisicao deve ser um objeto JSON")

        if field_sets:
            allowed = set(field_sets["fields"])
            unknown = set(data) - allowed
            if unknown:
                raise ValidationError(f"Campos nao permitidos: {', '.join(sorted(unknown))}")
        else:
            allowed = set(data)

        values = {}
        date_fields = {"data_nascimento", "data_matricula", "data_avaliacao", "data_inicio", "data_fim", "data"}
        for name, value in data.items():
            if name not in allowed:
                continue
            if value is not None and name in date_fields:
                value = self._parse_date(value)
            values[name] = value
        if not partial and field_sets:
            required = field_sets.get("required", set())
            missing = sorted(required - set(values))
            if missing:
                raise ValidationError(f"Campos obrigatorios ausentes: {', '.join(missing)}")
        return values
