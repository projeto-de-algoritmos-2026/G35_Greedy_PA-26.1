from flask import Flask, render_template, request
from interval import Solicitacao, agendar_intervalos

app = Flask(__name__)

banco_de_pedidos = []

MAQUINAS = [
    "Leg Press 45º", 
    "Cadeira Adutora", 
    "Cadeira Abdutora", 
    "Supino Reto", 
    "Crucifixo", 
    "Mesa Flexora"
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
        maquina = request.form.get('maquina')
        
        if nome and inicio and fim and maquina:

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
                    nome=nome, inicio=inicio, fim=fim, maquina=maquina,
                    css_left=css_left, css_width=css_width
                )
                banco_de_pedidos.append(nova_solicitacao)

    grade_por_maquina = {}
    todos_rejeitados = []

    for maq in MAQUINAS:
        pedidos_maq = [p for p in banco_de_pedidos if p.maquina == maq]

        aprovados, rejeitados = agendar_intervalos(pedidos_maq)
        
        grade_por_maquina[maq] = aprovados
        todos_rejeitados.extend(rejeitados)

    horas_regua = list(range(6, 23))

    return render_template('index.html', 
                           maquinas=MAQUINAS, 
                           grade_por_maquina=grade_por_maquina, 
                           todos_rejeitados=todos_rejeitados,
                           horas_regua=horas_regua,
                           erro=erro)

if __name__ == '__main__':
    app.run(debug=True)