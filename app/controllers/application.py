from urllib.parse import quote

from bottle import redirect, request, template

from app.models.atividade import Quadro


class Application():

    def __init__(self):
        self.pages = {
            'menu': self.menu,
            'atividades': self.atividades,
            'nova_atividade': self.nova_atividade,
            'editar_atividade': self.editar_atividade
        }
        self.quadro = Quadro.carregar()


    def render(self,page,*args):
       content = self.pages.get(page, self.helper)
       return content(*args)


    def helper(self):
        return template('app/views/html/helper')


    def menu(self):
        return template('app/views/html/menu')


    # ---------- Páginas (Read) ----------

    def atividades(self):
        return template('app/views/html/atividades', quadro=self.quadro,
                        mensagem=request.query.msg)


    def nova_atividade(self):
        return template('app/views/html/form_atividade', quadro=self.quadro,
                        pagina='Nova atividade', acao='/atividades/nova',
                        erro='', titulo='', disciplina='', prazo='')


    def editar_atividade(self, id):
        atividade = self.quadro.buscar(id)
        if atividade is None:
            redirect('/atividades?msg=' + quote('Atividade não encontrada.'))
        return template('app/views/html/form_atividade', quadro=self.quadro,
                        pagina='Editar atividade',
                        acao='/atividades/' + str(id) + '/editar', erro='',
                        titulo=atividade.titulo, disciplina=atividade.disciplina,
                        prazo=atividade.prazo)


    # ---------- Ações dos formulários (Create, Update, Delete) ----------

    def cadastrar_atividade(self):
        titulo = request.forms.titulo
        disciplina = request.forms.disciplina
        prazo = request.forms.prazo
        try:
            atividade = self.quadro.adicionar(titulo, disciplina, prazo)
        except ValueError as erro:
            return template('app/views/html/form_atividade', quadro=self.quadro,
                            pagina='Nova atividade', acao='/atividades/nova',
                            erro=str(erro), titulo=titulo,
                            disciplina=disciplina, prazo=prazo)
        self.quadro.salvar()
        redirect('/atividades?msg=' + quote('Atividade "' + atividade.titulo + '" cadastrada!'))


    def salvar_edicao(self, id):
        atividade = self.quadro.buscar(id)
        if atividade is None:
            redirect('/atividades?msg=' + quote('Atividade não encontrada.'))
        titulo = request.forms.titulo
        disciplina = request.forms.disciplina
        prazo = request.forms.prazo
        try:
            atividade.editar(titulo, disciplina, prazo)
        except ValueError as erro:
            return template('app/views/html/form_atividade', quadro=self.quadro,
                            pagina='Editar atividade',
                            acao='/atividades/' + str(id) + '/editar',
                            erro=str(erro), titulo=titulo,
                            disciplina=disciplina, prazo=prazo)
        self.quadro.salvar()
        redirect('/atividades?msg=' + quote('Atividade atualizada!'))


    def alternar_atividade(self, id):
        atividade = self.quadro.buscar(id)
        if atividade is None:
            redirect('/atividades?msg=' + quote('Atividade não encontrada.'))
        atividade.alternar()
        self.quadro.salvar()
        if atividade.concluida:
            redirect('/atividades?msg=' + quote('Atividade concluída!'))
        redirect('/atividades?msg=' + quote('Atividade reaberta.'))


    def excluir_atividade(self, id):
        atividade = self.quadro.buscar(id)
        if atividade is None:
            redirect('/atividades?msg=' + quote('Atividade não encontrada.'))
        self.quadro.remover(atividade)
        self.quadro.salvar()
        redirect('/atividades?msg=' + quote('Atividade "' + atividade.titulo + '" excluída.'))
