from flask import Flask,request,jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

base_dados= []

@app.route('/leitura', methods=['POST'])
def recebe_leitura():
    dados = request.json
    base_dados.append(dados)
    print ("dados recebidos!",dados)
    return jsonify({"messagem": "Dados recebidos com sucesso!"})

@app.route("/listar", methods=['GET'])
def visualização():
    return jsonify(base_dados)

app.run(host="0.0.0.0", port=8000)