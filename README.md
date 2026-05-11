# Reserva de Laboratórios

Número da Lista: 35<br>
Conteúdo da Disciplina: Algoritmos Ambiciosos<br>

## Alunos
|Matrícula | Aluno |
| -- | -- |
| 21/1061860 | Henrique Martins Alencar |

## Vídeo de Apresentação

* https://youtu.be/pke_R6fZp-U

## Sobre 

Esse projeto tem como objetivo permitir reservar horários de utilização dos laboratórios, garantindo que o maior número de solicitações sejam encaixadas, sendo possível através da implementação do algoritmo ambicioso **Interval Scheduling**.

## Screenshots

### Página Inicial

![Home](./images/home.png)

### Grade com reservas

![Grade](./images/grade.png)

### Tabela de Conflitos

![Conflitos](./images/conflitos.png)

## Instalação 
Linguagem: Python, HTML, CSS<br>
Framework: Flask <br>

### Pré-requisitos:

* Python 3.x

* Pip.

### Instalação e execução:

* Clone este repositório:

```bash
git clone https://github.com/projeto-de-algoritmos-2026/G35_Greedy_PA-26.1
cd G35_Greedy_PA-26.1
```

* Instale o Flask:

```bash
pip install flask
```

* Execute o servidor local:

```bash
python app.py
```

## Uso 

* Acesse o endereço: http://127.0.0.1:5000
* Preencha o nome de quem quer reservar;
* Escolha os horários de início e fim;
* Clique em solicitar reserva;
* Se possível, a reserva será encaixada e exibida na grade, ou então aparecerá na tabela de conflitos.
