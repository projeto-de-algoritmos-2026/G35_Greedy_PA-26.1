from flask import Flask, render_template, request, redirect, url_for
from interval import Solicitacao, agendar_intervalos

app = Flask(__name__)

banco_de_pedidos = []

LABORATORIOS = [
    "Lab. de Física", 
    "Lab. de Química", 
    "Lab. de Eletrônica", 
    "Lab. de Software e Simulação", 
    "Lab. de Eletricidade", 
    "Lab. de Termofluidos"
]

def calcular_posicao_css(hora_str):

    h, m = map(int, hora_str.split(':'))
    return h * 60 + m

@app.route('/', methods=['GET', 'POST'])
def index():
    erro = None
    if request.method == 'POST':
        nome = request.form.get('nome')
        inicio = request.form.get('inicio')
        fim = request.form.get('fim')
        laboratorio = request.form.get('laboratorio')
        
        if nome and inicio and fim and laboratorio:

            if fim <= inicio:
                erro = f"Erro ao agendar {nome}: O horário de término ({fim}) deve ser maior que o de início ({inicio})."
            else:
                inicio_min = calcular_posicao_css(inicio)
                fim_min = calcular_posicao_css(fim)
                
                inicio_min = max(360, min(inicio_min, 1320))
                fim_min = max(360, min(fim_min, 1320))
                
                css_left = ((inicio_min - 360) / 960) * 100
                css_width = ((fim_min - inicio_min) / 960) * 100
                
                nova_solicitacao = Solicitacao(
                    nome=nome, inicio=inicio, fim=fim, maquina=laboratorio,
                    css_left=css_left, css_width=css_width
                )
                banco_de_pedidos.append(nova_solicitacao)

                return redirect(url_for('index'))

    grade_por_lab = {}
    todos_rejeitados = []

    for lab in LABORATORIOS:
        pedidos_lab = [p for p in banco_de_pedidos if p.maquina == lab]
        aprovados, rejeitados = agendar_intervalos(pedidos_lab)
        grade_por_lab[lab] = aprovados
        todos_rejeitados.extend(rejeitados)

    horas_regua = list(range(6, 23))

    return render_template('index.html', 
                           laboratorios=LABORATORIOS, 
                           grade_por_lab=grade_por_lab, 
                           todos_rejeitados=todos_rejeitados,
                           horas_regua=horas_regua,
                           erro=erro)

@app.route('/deletar/<id_solicitacao>', methods=['POST'])
def deletar(id_solicitacao):
    global banco_de_pedidos
    banco_de_pedidos = [p for p in banco_de_pedidos if p.id != id_solicitacao]
    return redirect(url_for('index'))

@app.route('/limpar', methods=['POST'])
def limpar():
    global banco_de_pedidos
    banco_de_pedidos.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)