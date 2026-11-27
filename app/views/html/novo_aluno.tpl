% rebase('app/views/html/layout', titulo='Novo aluno', turma=turma)
<div class="caixa">
    <h2>Matricular novo aluno</h2>
    % if erro:
        <p class="erro">{{erro}}</p>
    % end
    <form method="post" action="/alunos/novo">
        <input type="text" name="nome" placeholder="Nome do aluno" value="{{nome}}" required>
        <input type="text" name="matricula" placeholder="Matrícula" value="{{matricula}}" required>
        <br>
        <button>Matricular</button>
        <a class="botao cinza" href="/alunos">Cancelar</a>
    </form>
</div>
