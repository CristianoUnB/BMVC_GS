% rebase('app/views/html/layout', titulo='Aluno', turma=turma)
% situacao = aluno.boletim.situacao()
<div class="caixa">
    <h2>{{aluno.nome}}</h2>
    % if mensagem:
        <p class="mensagem">{{mensagem}}</p>
    % end
    % if erro:
        <p class="erro">{{erro}}</p>
    % end
    <p>Matrícula: <b>{{aluno.matricula}}</b></p>
    <p>Média: <b>{{aluno.media()}}</b> -
        <b class="{{situacao.lower().replace(' ', '-')}}">{{situacao}}</b></p>
</div>

<div class="caixa">
    <h3>Editar nome</h3>
    <form method="post" action="/alunos/{{aluno.matricula}}/editar">
        <input type="text" name="nome" value="{{aluno.nome}}" required>
        <button>Salvar</button>
    </form>
</div>

<div class="caixa">
    <h3>Notas</h3>
    % if aluno.boletim.notas:
        <ul>
            % for posicao, nota in enumerate(aluno.boletim.notas):
                <li>
                    Nota {{nota}}
                    <form class="form-excluir" data-pergunta="Remover a nota {{nota}}?" method="post" action="/alunos/{{aluno.matricula}}/notas/{{posicao}}/excluir">
                        <button class="perigo pequeno">Remover</button>
                    </form>
                </li>
            % end
        </ul>
    % else:
        <p>Nenhuma nota lançada.</p>
    % end

    <form id="form-nota" method="post" action="/alunos/{{aluno.matricula}}/notas">
        <input type="number" id="nota" name="nota" placeholder="Nota de 0 a 10" step="any" required>
        <button>Lançar nota</button>
    </form>
    <p class="erro" id="aviso-nota"></p>
</div>

<div class="caixa">
    <form class="form-excluir" data-pergunta="Excluir o aluno {{aluno.nome}}?" method="post" action="/alunos/{{aluno.matricula}}/excluir">
        <button class="perigo">Excluir aluno</button>
    </form>
    <a class="botao cinza" href="/alunos">Voltar</a>
</div>
