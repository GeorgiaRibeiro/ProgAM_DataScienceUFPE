# Jogo dos Quadrantes (Teachable Machine + Flask)

## Como rodar
1. Copie `model.json`, `metadata.json` e `weights.bin` para `static/model/`.
2. Instale e execute:
   ```
   pip install -r requirements.txt
   python server.py
   ```
3. Abra http://127.0.0.1:5000 no Chrome e permita a câmera.
   (Precisa de internet para carregar o TensorFlow.js pelo CDN.)

Verifique se o modelo está no lugar: http://127.0.0.1:5000/health

## Classes esperadas
`left`, `right`, `up`, `down` e `human`
(para mudar, edite `DIRS` e `HUMAN` em `templates/index.html`)
