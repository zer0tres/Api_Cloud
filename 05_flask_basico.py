from flask import Flask

# Cria aplicação Flask
app = Flask(__name__)       # Flask(__name__) = inicia a aplicação

# Define rota inicial
@app.route("/")                #   @app.route("/")  = rota raiz da api
def home():
    return "Minha primeira API com Flask!"

# Executa servidor local
if __name__ == "__main__":
    app.run(debug=True)          #  app.run ( debug = true) = inicia o servidor local


