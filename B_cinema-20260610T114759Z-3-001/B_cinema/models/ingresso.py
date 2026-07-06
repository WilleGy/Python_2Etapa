from . import db
from .base import ModeloBase


class Ingresso(ModeloBase):
    """Opcional — vale ponto extra se implementar compra de ingresso."""

    __tablename__ = "ingressos"

    # TODO ALUNO: FK sessao_id → sessoes.id
    assento = db.Column(db.String(10), nullable=False)
    nome_comprador = db.Column(db.String(120), nullable=False)
    tipo_ingresso = db.Column(db.String(7), nullable=False)
    valor_pago = db.Column(db.Float, nullable=False)

    lugar = db.relationship('Secao', back_populates='ingressos')

    # TODO ALUNO: relationship sessao
