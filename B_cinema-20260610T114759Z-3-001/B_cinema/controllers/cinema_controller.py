from flask import Blueprint, redirect, render_template, request, url_for

from models import Filme, Sala, Sessao, db

# Blueprint = módulo de rotas do cinema (registrar no app.py com register_blueprint)
cinema_bp = Blueprint("cinema", __name__, url_prefix="/cinema")


@cinema_bp.route("/")
def index():
    # TODO ALUNO: sessoes = Sessao.listar_com_detalhes()

    sessoes = Sessao.listar_com_detalhes()
    return render_template("cinema/lista_sessoes.html", sessoes=[])


@cinema_bp.route("/sessao/cadastrar", methods=["GET", "POST"])
def cadastrar_sessao():
    filmes = Filme.listar()
    salas = Sala.listar()

    if request.method == "POST":
        # TODO ALUNO: criar Sessao com filme_id, sala_id, data_hora, preco

        filme_id = request.form.get("filme_id")
        sala_id = request.form.get("sala_id")
        preco = request.form.get("preco")
        if not filme_id and not sala_id:
            return render_template(
                "cinema/formulario_sessao.html",
                titulo = "Cadastrar cliente",
                erro = "Já existe sessão nessa sala",
                filme_id=filme_id,
                sala_id=sala_id,

            )

            Sessao.salvar(filme_id, sala_id, preco)
            return redirect(url_for("cinema/lista_sessao"))
        pass 
