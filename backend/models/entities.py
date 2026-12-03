from datetime import date, datetime
from typing import Optional

from sqlalchemy import CheckConstraint, ForeignKey, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from config.database import db


class Usuario(db.Model):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(String(255), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    perfil: Mapped[str] = mapped_column(String(20))
    status: Mapped[str] = mapped_column(String(20), default="ativo")

    aluno_id: Mapped[Optional[int]] = mapped_column(ForeignKey("alunos.id"), unique=True, nullable=True)
    professor_id: Mapped[Optional[int]] = mapped_column(ForeignKey("professores.id"), unique=True, nullable=True)


class Aluno(db.Model):
    __tablename__ = "alunos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(120))
    cpf: Mapped[str] = mapped_column(String(14), unique=True)
    data_nascimento: Mapped[date] = mapped_column()
    email: Mapped[str] = mapped_column(String(255), unique=True)
    telefone: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    endereco: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    data_cadastro: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    status: Mapped[str] = mapped_column(String(20), default="ativo")

    matriculas: Mapped[list["Matricula"]] = relationship(back_populates="aluno")
    notas: Mapped[list["Nota"]] = relationship(back_populates="aluno")
    frequencias: Mapped[list["Frequencia"]] = relationship(back_populates="aluno")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "cpf": self.cpf,
            "data_nascimento": self.data_nascimento.isoformat(),
            "email": self.email,
            "telefone": self.telefone,
            "endereco": self.endereco,
            "data_cadastro": self.data_cadastro.isoformat(),
            "status": self.status,
        }


class Professor(db.Model):
    __tablename__ = "professores"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(120))
    cpf: Mapped[str] = mapped_column(String(14), unique=True)
    email: Mapped[str] = mapped_column(String(255), unique=True)
    telefone: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    formacao: Mapped[str] = mapped_column(String(255))
    data_cadastro: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    status: Mapped[str] = mapped_column(String(20), default="ativo")

    turma_disciplinas: Mapped[list["TurmaDisciplina"]] = relationship(back_populates="professor")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "cpf": self.cpf,
            "email": self.email,
            "telefone": self.telefone,
            "formacao": self.formacao,
            "data_cadastro": self.data_cadastro.isoformat(),
            "status": self.status,
        }


class Turma(db.Model):
    __tablename__ = "turmas"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(100))
    serie: Mapped[str] = mapped_column(String(50))
    turno: Mapped[str] = mapped_column(String(20))
    capacidade_maxima: Mapped[int] = mapped_column()
    status: Mapped[str] = mapped_column(String(20), default="ativo")

    matriculas: Mapped[list["Matricula"]] = relationship(back_populates="turma")
    turma_disciplinas: Mapped[list["TurmaDisciplina"]] = relationship(back_populates="turma")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "serie": self.serie,
            "turno": self.turno,
            "capacidade_maxima": self.capacidade_maxima,
            "status": self.status,
        }


class Disciplina(db.Model):
    __tablename__ = "disciplinas"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(120))
    descricao: Mapped[Optional[str]] = mapped_column(String(200),nullable=True)
    carga_horaria: Mapped[int] = mapped_column()
    status: Mapped[str] = mapped_column(String(20), default="ativo")

    turma_disciplinas: Mapped[list["TurmaDisciplina"]] = relationship(back_populates="disciplina")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "descricao": self.descricao,
            "carga_horaria": self.carga_horaria,
            "status": self.status,
        }


class PeriodoLetivo(db.Model):
    __tablename__ = "periodos_letivos"

    id: Mapped[int] = mapped_column(primary_key=True)
    ano: Mapped[int] = mapped_column()
    data_inicio: Mapped[date] = mapped_column()
    data_fim: Mapped[date] = mapped_column()
    status: Mapped[str] = mapped_column(String(20), default="ativo")

    matriculas: Mapped[list["Matricula"]] = relationship(back_populates="periodo_letivo")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "ano": self.ano,
            "data_inicio": self.data_inicio.isoformat(),
            "data_fim": self.data_fim.isoformat(),
            "status": self.status,
        }


class Matricula(db.Model):
    __tablename__ = "matriculas"
    __table_args__ = (UniqueConstraint("aluno_id", "turma_id", "periodo_letivo_id", name="uq_matricula"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    aluno_id: Mapped[int] = mapped_column(ForeignKey("alunos.id"))
    turma_id: Mapped[int] = mapped_column(ForeignKey("turmas.id"))
    periodo_letivo_id: Mapped[int] = mapped_column(ForeignKey("periodos_letivos.id"))
    data_matricula: Mapped[date] = mapped_column()
    status: Mapped[str] = mapped_column(String(20), default="ativo")

    aluno: Mapped["Aluno"] = relationship(back_populates="matriculas")
    turma: Mapped["Turma"] = relationship(back_populates="matriculas")
    periodo_letivo: Mapped["PeriodoLetivo"] = relationship(back_populates="matriculas")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "aluno_id": self.aluno_id,
            "turma_id": self.turma_id,
            "periodo_letivo_id": self.periodo_letivo_id,
            "data_matricula": self.data_matricula.isoformat(),
            "status": self.status,
        }


class TurmaDisciplina(db.Model):
    __tablename__ = "turma_disciplinas"
    __table_args__ = (UniqueConstraint("turma_id", "disciplina_id", name="uq_turma_disciplina"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    turma_id: Mapped[int] = mapped_column(ForeignKey("turmas.id"))
    disciplina_id: Mapped[int] = mapped_column(ForeignKey("disciplinas.id"))
    professor_id: Mapped[int] = mapped_column(ForeignKey("professores.id"))

    turma: Mapped["Turma"] = relationship(back_populates="turma_disciplinas")
    disciplina: Mapped["Disciplina"] = relationship(back_populates="turma_disciplinas")
    professor: Mapped["Professor"] = relationship(back_populates="turma_disciplinas")
    avaliacoes: Mapped[list["Avaliacao"]] = relationship(back_populates="turma_disciplina")
    aulas: Mapped[list["Aula"]] = relationship(back_populates="turma_disciplina")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "turma_id": self.turma_id,
            "disciplina_id": self.disciplina_id,
            "professor_id": self.professor_id,
            "label": f"{self.turma.nome} - {self.disciplina.nome} ({self.professor.nome})",
        }


class Avaliacao(db.Model):
    __tablename__ = "avaliacoes"

    id: Mapped[int] = mapped_column(primary_key=True)
    turma_disciplina_id: Mapped[int] = mapped_column(ForeignKey("turma_disciplinas.id"))
    titulo: Mapped[str] = mapped_column(String(120))
    descricao: Mapped[Optional[str]] = mapped_column(String(200),nullable=True)
    data_avaliacao: Mapped[date] = mapped_column()
    valor_maximo: Mapped[float] = mapped_column(Numeric(5, 2))

    turma_disciplina: Mapped["TurmaDisciplina"] = relationship(back_populates="avaliacoes")
    notas: Mapped[list["Nota"]] = relationship(back_populates="avaliacao")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "turma_disciplina_id": self.turma_disciplina_id,
            "titulo": self.titulo,
            "descricao": self.descricao,
            "data_avaliacao": self.data_avaliacao.isoformat(),
            "valor_maximo": float(self.valor_maximo),
            "label": (
                f"{self.titulo} - {self.turma_disciplina.turma.nome} - "
                f"{self.turma_disciplina.disciplina.nome}"
            ),
        }


class Nota(db.Model):
    __tablename__ = "notas"
    __table_args__ = (
        UniqueConstraint("avaliacao_id", "aluno_id", name="uq_nota"),
        CheckConstraint("valor_obtido >= 0", name="ck_nota_valor"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    avaliacao_id: Mapped[int] = mapped_column(ForeignKey("avaliacoes.id"))
    aluno_id: Mapped[int] = mapped_column(ForeignKey("alunos.id"))
    valor_obtido: Mapped[float] = mapped_column(Numeric(5, 2))
    observacao: Mapped[Optional[str]] = mapped_column(String(200),nullable=True)

    avaliacao: Mapped["Avaliacao"] = relationship(back_populates="notas")
    aluno: Mapped["Aluno"] = relationship(back_populates="notas")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "avaliacao_id": self.avaliacao_id,
            "aluno_id": self.aluno_id,
            "valor_obtido": float(self.valor_obtido),
            "observacao": self.observacao,
            "label": f"{self.avaliacao.titulo} - {self.aluno.nome}",
        }


class Aula(db.Model):
    __tablename__ = "aulas"

    id: Mapped[int] = mapped_column(primary_key=True)
    turma_disciplina_id: Mapped[int] = mapped_column(ForeignKey("turma_disciplinas.id"))
    data: Mapped[date] = mapped_column()
    conteudo: Mapped[Optional[str]] = mapped_column(String(200),nullable=True)
    quantidade_aulas: Mapped[int] = mapped_column()

    turma_disciplina: Mapped["TurmaDisciplina"] = relationship(back_populates="aulas")
    frequencias: Mapped[list["Frequencia"]] = relationship(back_populates="aula")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "turma_disciplina_id": self.turma_disciplina_id,
            "data": self.data.isoformat(),
            "conteudo": self.conteudo,
            "quantidade_aulas": self.quantidade_aulas,
            "label": (
                f"{self.data.isoformat()} - {self.turma_disciplina.turma.nome} - "
                f"{self.turma_disciplina.disciplina.nome}"
            ),
        }


class Frequencia(db.Model):
    __tablename__ = "frequencias"
    __table_args__ = (
        UniqueConstraint("aula_id", "aluno_id", name="uq_frequencia"),
        CheckConstraint("situacao in ('presente', 'ausente')", name="ck_frequencia_situacao"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    aula_id: Mapped[int] = mapped_column(ForeignKey("aulas.id"))
    aluno_id: Mapped[int] = mapped_column(ForeignKey("alunos.id"))
    situacao: Mapped[str] = mapped_column(String(10))

    aula: Mapped["Aula"] = relationship(back_populates="frequencias")
    aluno: Mapped["Aluno"] = relationship(back_populates="frequencias")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "aula_id": self.aula_id,
            "aluno_id": self.aluno_id,
            "situacao": self.situacao,
        }
