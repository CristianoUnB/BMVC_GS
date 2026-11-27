% rebase('app/views/html/layout', titulo='Alunos', turma=turma)
<div class="caixa">
    <h2>Alunos da turma</h2>
    % if mensagem:
        <p class="mensagem">{{mensagem}}</p>
    % end

    % if len(turma.alunos) == 0:
        <p>Nenhum aluno cadastrado. <a href="/alunos/novo">Cadastre o primeiro!</a></p>
    % else:
        <input type="text" id="busca" placeholder="Buscar por nome ou matrícula...">
        <table id="tabela-alunos">
            <thead>
                <tr>
                    <th>Matrícula</th>
                    <th>Nome</th>
                    <th>Média</th>
                    <th>Situação</th>
                    <th>Ações</th>
                </tr>
            </thead>
            <tbody>
                % for aluno in turma.alunos:
                    % situacao = aluno.boletim.situacao()
                    <tr>
                        <td>{{aluno.matricula}}</td>
                        <td>{{aluno.nome}}</td>
                        <td>{{aluno.media()}}</td>
                        <td class="{{situacao.lower().replace(' ', '-')}}">{{situacao}}</td>
                        <td>
                            <a class="botao" href="/alunos/{{aluno.matricula}}">Ver / Editar</a>
                            <form class="form-excluir" data-pergunta="Excluir o aluno {{aluno.nome}}?" method="post" action="/alunos/{{aluno.matricula}}/excluir">
                                <button class="perigo">Excluir</button>
                            </form>
                        </td>
                    </tr>
                % end
            </tbody>
        </table>
        <p id="contagem">Mostrando {{len(turma.alunos)}} de {{len(turma.alunos)}} alunos</p>
    % end
</div>
