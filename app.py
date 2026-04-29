from flask import Flask, request, render_template

# Criando a aplicação Flask
app = Flask(__name__)

# Definindo uma rota básica que responde a requisições GET
@app.route('/')
def root():
    return 'Olá mundo!'

@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        # Pega os dados do formulário enviados via POST
        data = request.form['name']
        return f'Você enviou: {data}'
        # return render_template('index.html', name=data)
    return '''
        <form method='POST'>
            Nome: <input type="text" name="name">
            <input type="submit" value="Enviar">
        </form>
    '''

@app.route('/template')
def template():
    return render_template('index.html', name='Stefany')

# Executando o servidor
if __name__ == '__main__':
    app.run(debug=True, port=5152)