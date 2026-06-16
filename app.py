from flask import Flask, render_template, request, redirect
from database import conectar


app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/produtos")
def listar_produtos():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT id, nome, valor_sugerido FROM produtos ORDER BY id")
    produtos = cursor.fetchall()

    cursor.close()
    conexao.close()

    return render_template("produtos.html", produtos=produtos)


@app.route("/produtos/cadastrar", methods=["POST"])
def cadastrar_produto():
    nome = request.form["nome"]
    valor_sugerido = request.form["valor_sugerido"]

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO produtos (nome, valor_sugerido) VALUES (%s, %s)",
        (nome, valor_sugerido)
    )

    conexao.commit()

    cursor.close()
    conexao.close()

    return redirect("/produtos")

@app.route("/produtos/<int:id>/editar")
def editar_produto(id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT id, nome, valor_sugerido FROM produtos WHERE id = %s",
        (id,)
    )

    produto = cursor.fetchone()

    cursor.close()
    conexao.close()

    return render_template("editar_produto.html", produto=produto)

@app.route("/produtos/<int:id>/atualizar", methods=["POST"])
def atualizar_produto(id):
    nome = request.form["nome"]
    valor_sugerido = request.form["valor_sugerido"]

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "UPDATE produtos SET nome = %s, valor_sugerido = %s WHERE id = %s",
        (nome, valor_sugerido, id)
    )

    conexao.commit()

    cursor.close()
    conexao.close()

    return redirect("/produtos")

@app.route("/produtos/<int:id>/excluir", methods=["POST"])
def excluir_produto(id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM produtos WHERE id = %s",
        (id,)
    )

    conexao.commit()

    cursor.close()
    conexao.close()

    return redirect("/produtos")

if __name__ == "__main__":
    app.run(debug=True)