from flask import Flask, request, jsonify

app = Flask(__name__)

# Rota para exibir uma mensagem simples
@app.route('/', methods=['GET'])
def home():
    return "Servidor Flask está no ar!"

# Rota para receber dados via POST
@app.route('/dados', methods=['POST'])
def recebe_dados():
    dados = request.get_json()
    print('Dados recebidos:', dados)
    return jsonify({'status': 'sucesso', 'dados_recebidos': dados})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)