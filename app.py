from flask import Flask, render_template, request
from interval import Solicitacao, agendar_intervalos

app = Flask(__name__)

banco_de_pedidos = []

@app.route('/', methods=['GET', 'POST'])
def index():

    if request.method == 'POST':
        nome = request.form.get('nome')
        inicio = request.form.get('inicio')
        fim = request.form.get('fim')

        if nome and inicio and fim:
            nova_solicitacao = Solicitacao(nome=nome, inicio=inicio, fim=fim)
            banco_de_pedidos.append(nova_solicitacao)

    horarios_aprovados = agendar_intervalos(banco_de_pedidos)

    return render_template('index.html', 
                           todos_pedidos=banco_de_pedidos, 
                           aprovados=horarios_aprovados)

if __name__ == '__main__':

    app.run(debug=True)