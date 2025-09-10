from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/alunos")
def get_alunos():
    return jsonify([
        {"nome": "João", "curso": "ADS"},
        {"nome": "Maria", "curso": "CC"}
    ])

@app.route("/saudacao/<nome>")
def saudacao(nome):
    return jsonify({"mensagem": f"Olá, {nome}! Seja bem-vindo à API."})

if __name__ == "__main__":
    app.run(debug=True)
