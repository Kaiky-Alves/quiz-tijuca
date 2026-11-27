from flask import Flask, render_template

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


@app.route('/')
def index():
    return render_template('index.html', perguntas=perguntas)


if __name__ == '__main__':
    app.run(debug=True)
