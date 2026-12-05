"""
Servidor Flask do Jogo dos Quadrantes.

O modelo do Teachable Machine (TensorFlow.js) roda no NAVEGADOR.
Este servidor apenas entrega a página e os arquivos do modelo
que ficam em static/model/ (model.json, metadata.json, weights.bin).
"""
import os
from flask import Flask, render_template, jsonify

app = Flask(__name__)

MODEL_DIR = os.path.join(app.static_folder, "model")
REQUIRED = ["model.json", "metadata.json", "weights.bin"]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/health")
def health():
    """Mostra se os arquivos do modelo estão no lugar certo."""
    found = {f: os.path.exists(os.path.join(MODEL_DIR, f)) for f in REQUIRED}
    return jsonify(ok=all(found.values()), files=found)


if __name__ == "__main__":
    missing = [f for f in REQUIRED if not os.path.exists(os.path.join(MODEL_DIR, f))]
    if missing:
        print(f"[AVISO] Faltam arquivos em static/model/: {', '.join(missing)}")
    app.run(host="127.0.0.1", port=5000, debug=True)
