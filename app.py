from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')    # Rota para a página inicial
def index():
    return render_template('index.html')

@app.route('/sobre')  # Rota para a página "Sobre"
def sobre():
    return render_template('sobre.html')

if __name__ == '__main__':
    app.run(debug=True)