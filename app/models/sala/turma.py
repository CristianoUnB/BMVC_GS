import json

from .pessoas import Aluno, Professor

ARQUIVO = "app/controllers/db/turma.json"


class Turma:
    def __init__(self, nome, professor):
        self.nome = nome
        self.professor = professor
        self.alunos = []

    def buscar(self, matricula):
        for aluno in self.alunos:
            if aluno.matricula == matricula:
                return aluno
        return None

    def matricular(self, aluno):
        if self.buscar(aluno.matricula) is not None:
            raise ValueError(f"A matrícula {aluno.matricula} já está na turma.")
        self.alunos.append(aluno)

    def remover(self, aluno):
        if aluno not in self.alunos:
            raise ValueError(f"{aluno.nome} não está na turma.")
        self.alunos.remove(aluno)

    def apresentar_todos(self):
        pessoas = [self.professor] + self.alunos
        return [pessoa.apresentar() for pessoa in pessoas]

    def media_da_turma(self):
        if not self.alunos:
            return 0.0
        total = sum(aluno.media() for aluno in self.alunos)
        return round(total / len(self.alunos), 2)

    def salvar(self):
        dados = [aluno.para_dicionario() for aluno in self.alunos]
        with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=2)

    @staticmethod
    def carregar():
        turma = Turma("8º A", Professor("Carlos Souza", "Matemática"))
        try:
            with open(ARQUIVO, encoding="utf-8") as arquivo:
                for dados in json.load(arquivo):
                    turma.alunos.append(Aluno.de_dicionario(dados))
        except FileNotFoundError:
            pass
        return turma
