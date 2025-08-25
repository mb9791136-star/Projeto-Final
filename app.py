from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('teste.html')

@app.route('/tipo')
def tipo():
    return render_template('Tipo_de_cafe.html')


if __name__ == '__main__':
    app.run(debug=True)