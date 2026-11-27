from app.controllers.application import Application
from bottle import Bottle, route, run, request, static_file
from bottle import redirect, template, response


app = Bottle()
ctl = Application()


#-----------------------------------------------------------------------------
# Rotas:

@app.route('/static/<filepath:path>')
def serve_static(filepath):
    return static_file(filepath, root='./app/static')

@app.route('/helper')
def helper(info= None):
    return ctl.render('helper')


#-----------------------------------------------------------------------------
# Suas rotas aqui:

@app.route('/')
@app.route('/menu')
def menu():
    return ctl.render('menu')

@app.route('/atividades')
def atividades():
    return ctl.render('atividades')

@app.route('/atividades/nova')
def nova_atividade():
    return ctl.render('nova_atividade')

@app.route('/atividades/nova', method='POST')
def cadastrar_atividade():
    return ctl.cadastrar_atividade()

@app.route('/atividades/<id:int>/editar')
def editar_atividade(id):
    return ctl.render('editar_atividade', id)

@app.route('/atividades/<id:int>/editar', method='POST')
def salvar_edicao(id):
    return ctl.salvar_edicao(id)

@app.route('/atividades/<id:int>/alternar', method='POST')
def alternar_atividade(id):
    return ctl.alternar_atividade(id)

@app.route('/atividades/<id:int>/excluir', method='POST')
def excluir_atividade(id):
    return ctl.excluir_atividade(id)



#-----------------------------------------------------------------------------


if __name__ == '__main__':

    run(app, host='0.0.0.0', port=8080, debug=True)
