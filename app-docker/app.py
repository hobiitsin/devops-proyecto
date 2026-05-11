from flask import Flask

app = Flask(__name__)

@app.route('/')
def inicio():
    return '<h1>Hola soy javier y estoy usando Docker y Flask!</h1><p>Proyecto DevOps - Javier</p>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
