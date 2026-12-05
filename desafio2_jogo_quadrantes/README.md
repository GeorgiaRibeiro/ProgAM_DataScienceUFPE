# Jogo dos Quadrantes (Teachable Machine + Flask)

## Como rodar (localmente)
2. Instale e execute:
   ```
   pip install -r requirements.txt
   python server.py
   ```
3. Abra http://127.0.0.1:5000 no navegador e permita a câmera.
   (Precisa de internet para carregar o TensorFlow.js pelo CDN.)

Verifique se o modelo está no lugar: http://127.0.0.1:5000/health

## Classes esperadas (treinadas na Teachable Machine)
`left`, `right`, `up`, `down` e `human`
(para mudar, edite `DIRS` e `HUMAN` em `templates/index.html`)
