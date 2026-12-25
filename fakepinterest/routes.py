#criar as rotas do site
from flask import render_template,url_for
from fakepinterest import app

@app.route('/')
def homepage():
    return render_template('html/homepage.html')

@app.route('/perfil/<usuario>')
def perfil(usuario):
    return render_template('html/perfil.html',usuario = usuario)