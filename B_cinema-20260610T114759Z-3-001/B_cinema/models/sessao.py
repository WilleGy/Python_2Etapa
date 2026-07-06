from . import db
from .base import ModeloBase


class Sessao(ModeloBase):
    __tablename__ = "sessoes"

    data_hora_comeco = db.Column(db.DateTime, nullable=False)
    data_hora_fim = db.Column(db.DateTime, nullable=False)
    preco = db.Column(db.Float, nullable=False)

    # Foreign keys:  Filme, Sala
    filme_id = db.Column(db.Integer, db.ForeignKey("filmes.id"), nullable=False)
    sala_id = db.Column(db.Integer, db.ForeignKey("salas.id"), nullable=False)

    # TODO ALUNO: relationship filme, sala, ingressos
    filme = db.Column("Filme", back_populates="sessoes")
    sala = db.Column("Sala", back_populates="sessoes")
    ingressos = db.Column("Ingresso", back_populates="sessoes")

    @classmethod
    def listar_com_detalhes(cls):
        return cls.query.order_by(cls.data_hora.desc()).all()
