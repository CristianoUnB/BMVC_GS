from .boletim import Boletim


class Pessoa:
    def __init__(self, nome):
        self.alterar_nome(nome)

    def alterar_nome(self, nome):
        if not nome.strip():
            raise ValueError("O nome não pode ser vazio.")
        self.nome = nome.strip()

    def apresentar(self):
        return f"Pessoa: {self.nome}"


class Aluno(Pessoa):
    def __init__(self, nome, matricula):
        super().__init__(nome)
        if not matricula.isalnum():
            raise ValueError("A matrícula deve ter só letras e números.")
        self.matricula = matricula
        self.boletim = Boletim()

    def apresentar(self):
        return f"Aluno: {self.nome} (matrícula {self.matricula})"

    def adicionar_nota(self, nota):
        self.boletim.adicionar(nota)

    def remover_nota(self, posicao):
        self.boletim.remover(posicao)

    def media(self):
        return self.boletim.media()

    def para_dicionario(self):
        return {"nome": self.nome, "matricula": self.matricula,
                "notas": self.boletim.notas}

    @staticmethod
    def de_dicionario(dados):
        aluno = Aluno(dados["nome"], dados["matricula"])
        for nota in dados["notas"]:
            aluno.adicionar_nota(nota)
        return aluno


class Professor(Pessoa):
    def __init__(self, nome, disciplina):
        super().__init__(nome)
        self.disciplina = disciplina

    def apresentar(self):
        return f"Professor: {self.nome} (disciplina {self.disciplina})"
