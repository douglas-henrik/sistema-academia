from flask import Flask
from routes.planos import planos_rotas
from routes.usuarios import usuarios_rotas

app = Flask(__name__)
app.register_blueprint(planos_rotas)
app.register_blueprint(usuarios_rotas)

if __name__ == "__main__":
    app.run()