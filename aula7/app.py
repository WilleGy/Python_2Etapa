from flask import Flask, request, render_template
from calculadora import calcular

app = Flask(__name__)

@app.route('/', methods=['POST', 'GET'])
def index():
    if request.method == 'POST':
        return calcular()
        
    return render_template('calculadora.html', etapas=' ', resultados=' ')

if __name__ == '__main__':
    app.run(debug=True)