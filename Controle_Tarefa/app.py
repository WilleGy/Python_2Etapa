import os
from dotenv import load_dotenv
from flask import Flask, request, redirect, url_for, session, render_template
from werkzeug.security import check_password_hash, generate_password_hash

load_dotenv()

from models import (
    db, Usuario, Tarefa
)

def criar_app():
    app = Flask(
        __name__,
        template_folder="templates",
        static_folder="static",
    )

    pasta = os.path.abspath(os.path.dirname(__file__))
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(
        pasta, "cinema.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "123456"

    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.route("/")
    def home():
        if "usuario_id" not in session:
            return redirect(url_for("cadastrar_usuario"))
        usuario_id = session["usuario_id"]
        tarefas = Tarefa.query.filter_by(usuario_id=usuario_id).all()
        concluidas = Tarefa.query.filter_by(usuario_id=usuario_id, status="Concluido").count()
        pendentes = Tarefa.query.filter_by(usuario_id=usuario_id, status="Pendente").count()
        return render_template("home.html", tarefas=tarefas, concluidas=concluidas, pendentes=pendentes)
        

    @app.route("/cadastrar", methods=["POST", "GET"])
    def cadastrar_usuario():
        if request.method == "POST":
            nome = request.form.get("nome")
            email = request.form.get("email")
            senha = request.form.get("senha")

            if not nome or not email or not senha:
                return redirect(url_for("cadastrar_usuario"))

            usuario_existente = Usuario.query.filter_by(email=email).first()
            if usuario_existente:
                return redirect(url_for("cadastrar_usuario"))

            senha_segura = generate_password_hash(senha)
            novo_usuario = Usuario(
                nome=nome,
                email=email,
                senha=senha_segura,
            )
            db.session.add(novo_usuario)
            db.session.commit()
            session["usuario_id"] = novo_usuario.id
            return redirect(url_for("home"))


        return render_template("cadastro.html")
        

    @app.route("/login", methods=["POST", "GET"])
    def verificar_usuario():
        if request.method == "POST":
            email = request.form.get("email")
            senha = request.form.get("senha")

            if not email or not senha:
                return redirect(url_for("login"))

            usuario = Usuario.query.filter_by(email=email).first()

            if usuario and check_password_hash(usuario.senha, senha):
                session["usuario_id"] = usuario.id
                return redirect(url_for("home"))
            
            else:
                return redirect(url_for("login"))

            
        return render_template("login.html")

    @app.route("/cadastro/tarefas", methods=["POST", "GET"])
    def criar_tarefas():
        if "usuario_id" not in session:
            return redirect(url_for("cadastrar_usuario"))

        if request.method == "POST":
            tarefa = Tarefa(
                titulo=str(request.form["titulo"]),
                descricao=str(request.form["descricao"]), 
                usuario_id=session["usuario_id"]          
            )
            db.session.add(tarefa)
            db.session.commit()
            return redirect(url_for("home"))


        return render_template("criar_tarefa.html")

    @app.route("/editar/tarefa/<int:id>", methods=["POST"])
    def editar_tarefa(id):
        tarefa = Tarefa.query.get(id)
        tarefa.titulo = request.form.get("titulo")
        tarefa.descricao = request.form.get("descricao")
        db.session.commit()
        return redirect(url_for("home"))

    @app.route("/deletar/tarefa/<int:id>", methods=["POST"])
    def deletar_tarefa(id):
        tarefa = Tarefa.query.get(id)
        db.session.delete(tarefa)
        db.session.commit()
        return redirect(url_for("home"))

    @app.route("/concluir/tarefa/<int:id>", methods=["POST"])
    def concluir_tarefa(id):
        tarefa = Tarefa.query.get_or_404(id)
        tarefa.status = "Concluido"
        db.session.commit()
        return redirect(url_for("home"))

    @app.route("/logout")
    def logout():
        session.pop("usuario_id", None)
        return redirect(url_for("cadastrar_usuario"))

    return app

app = criar_app()

if __name__ == "__main__":
    app.run(debug=True)