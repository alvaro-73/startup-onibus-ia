from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os

app = Flask(__name__)

# libera acesso do frontend
CORS(app)

# Carrega o modelo treinado
modelo = joblib.load("modelo.pkl")


@app.route("/")
def home():
    return jsonify({
        "status": "online",
        "mensagem": "IA do ônibus funcionando!"
    })


@app.route("/prever", methods=["POST"])
def prever():
    try:
        dados = request.get_json()

        lat = float(dados["lat"])
        lng = float(dados["lng"])

        resultado = modelo.predict([
            [lat, lng]
        ])

        alerta = bool(resultado[0] == -1)

        return jsonify({
            "sucesso": True,
            "alerta": alerta,
            "lat": lat,
            "lng": lng
        })

    except Exception as erro:
        return jsonify({
            "sucesso": False,
            "erro": str(erro)
        }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )