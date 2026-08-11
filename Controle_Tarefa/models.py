from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class ModeloBase(db.Model):
    __abstract__ = True

    id = db.Column(db.Integer, primary_key=True)
    data_criacao = db.Column(db.DateTime, default=datetime.now, nullable=False)
    data_atualizacao = db.Column(
        db.DateTime,
        default=datetime.now,
        onupdate=datetime.now, 
        nullable=False,
    ) 

class Usuario(ModeloBase):
    __tablename__ = "usuario"

    nome = db.Column(db.String(40), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    senha = db.Column(db.String(20), nullable=False)

class Tarefa(ModeloBase):
    __tablename__ = "tarefa"

    titulo = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.String(255), nullable=True)
    status = db.Column(db.String(10), nullable=False, default="Pendente")

    usuario_id = db.Column(db.Integer, db.ForeignKey("usuario.id"), nullable=False)
    usuario = db.relationship('Usuario', backref='usuario', lazy=True)
