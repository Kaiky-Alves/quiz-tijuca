from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

perguntas = [
    {'texto': 'Quem escreveu o romance Girândola de Amores?', 'opcoes': ['Machado de Assis', 'Aluísio Azevedo', 'José de Alencar', 'Raul Pompeia'], 'correta': 1},
    {'texto': 'Qual é o nome da noiva que espera o casamento no começo do livro?', 'opcoes': ['Júlia', 'Clorinda', 'Olímpia', 'Teresa'], 'correta': 1},
    {'texto': 'Qual é o nome do noivo?', 'opcoes': ['Jacó', 'Portela', 'Gregório', 'Ludgero'], 'correta': 2},
    {'texto': 'Em que cidade se passa a história?', 'opcoes': ['São Paulo', 'Lisboa', 'Porto Alegre', 'Rio de Janeiro'], 'correta': 3},
    {'texto': 'O que acontece com o noivo no dia do casamento?', 'opcoes': ['É raptado', 'Viaja de navio', 'Desiste por carta', 'Fica doente em casa'], 'correta': 0},
    {'texto': 'Em que bairro Gregório acorda depois de ser levado inconsciente?', 'opcoes': ['Catumbi', 'Rio Comprido', 'Tijuca', 'Botafogo'], 'correta': 2},
    {'texto': 'Quem é a viúva da Tijuca que ama Gregório?', 'opcoes': ['Olímpia', 'Clorinda', 'Júlia Guterres', 'Matilde'], 'correta': 2},
    {'texto': 'Qual é o título do vaidoso Portela, que adora falar de si?', 'opcoes': ['Conde', 'Barão', 'Doutor', 'Comendador'], 'correta': 3},
    {'texto': 'Qual é o apelido do velho marinheiro leal ao capitão?', 'opcoes': ['Tubarão', 'Baleia', 'Golfinho', 'Polvo'], 'correta': 0},
    {'texto': 'Qual é o nome do criado fiel de Gregório?', 'opcoes': ['Antônio', 'Figueiredo', 'Jacó', 'Beleza'], 'correta': 2},
]

respostas = []


@app.route('/')
def index():
    acertos = 0
    for i in range(len(respostas)):
        if respostas[i] == perguntas[i]['correta']:
            acertos += 1

    atual = len(respostas)
    if atual < len(perguntas):
        return render_template('index.html', pergunta=perguntas[atual], numero=atual + 1, total=len(perguntas), acertos=acertos)

    return render_template('index.html', total=len(perguntas), acertos=acertos)


@app.route('/responder', methods=['post'])
def responder():
    if len(respostas) < len(perguntas):
        resposta = int(request.form['resposta'])
        respostas.append(resposta)
    return redirect(url_for('index'))


@app.route('/reiniciar')
def reiniciar():
    respostas.clear()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
