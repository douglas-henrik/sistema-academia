from flask import Flask, request
from flask_cors import CORS
from datetime import datetime
from routes.planos import planos_rotas
from routes.usuarios import usuarios_rotas

GRUPO = "Sistema Academia - Douglas, Rafael, Arthur, Miguel, Wesley"

app = Flask(__name__)
CORS(app)

@app.before_request
def log_global():
    data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    print(f"[{GRUPO}] {data_hora} - {request.method} {request.path}")

app.register_blueprint(planos_rotas)
app.register_blueprint(usuarios_rotas)

if __name__ == "__main__":
    app.run(host="127.0.0.1",port=5000)