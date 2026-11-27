import json
from datetime import datetime, date

ARQUIVO = "app/controllers/db/atividades.json"


class Atividade:
    def __init__(self, id, titulo, disciplina, prazo, concluida=False):
        self.id = id
        self.concluida = concluida
        self.editar(titulo, disciplina, prazo)

    def editar(self, titulo, disciplina, prazo):
        titulo = titulo.strip()
        disciplina = disciplina.strip()
        if not titulo:
            raise ValueError("O título não pode ser vazio.")
        if not disciplina:
            raise ValueError("A disciplina não pode ser vazia.")
        try:
            datetime.strptime(prazo, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Informe um prazo válido.")
        self.titulo = titulo
        self.disciplina = disciplina
        self.prazo = prazo

    def alternar(self):
        self.concluida = not self.concluida

    def prazo_formatado(self):
        ano, mes, dia = self.prazo.split("-")
        return f"{dia}/{mes}/{ano}"

    def situacao(self):
        if self.concluida:
            return "Concluída"
        if self.prazo < date.today().isoformat():
            return "Atrasada"
        return "Pendente"

    def para_dicionario(self):
        return {"id": self.id, "titulo": self.titulo,
                "disciplina": self.disciplina, "prazo": self.prazo,
                "concluida": self.concluida}


class Quadro:
    def __init__(self, turma):
        self.turma = turma
        self.atividades = []
        self.proximo_id = 1

    def adicionar(self, titulo, disciplina, prazo):
        atividade = Atividade(self.proximo_id, titulo, disciplina, prazo)
        self.atividades.append(atividade)
        self.proximo_id += 1
        return atividade

    def buscar(self, id):
        for atividade in self.atividades:
            if atividade.id == id:
                return atividade
        return None

    def remover(self, atividade):
        if atividade not in self.atividades:
            raise ValueError("Essa atividade não existe.")
        self.atividades.remove(atividade)

    def contar(self, situacao):
        total = 0
        for atividade in self.atividades:
            if atividade.situacao() == situacao:
                total += 1
        return total

    def salvar(self):
        dados = {"proximo_id": self.proximo_id,
                 "atividades": [a.para_dicionario() for a in self.atividades]}
        with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=2)

    @staticmethod
    def carregar():
        quadro = Quadro("8º A")
        try:
            with open(ARQUIVO, encoding="utf-8") as arquivo:
                dados = json.load(arquivo)
            quadro.proximo_id = dados["proximo_id"]
            for a in dados["atividades"]:
                quadro.atividades.append(Atividade(
                    a["id"], a["titulo"], a["disciplina"], a["prazo"], a["concluida"]))
        except FileNotFoundError:
            pass
        return quadro
