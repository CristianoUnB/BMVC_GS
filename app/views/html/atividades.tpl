% rebase('app/views/html/layout', pagina='Atividades', quadro=quadro)
<div class="caixa">
    <h2>Atividades da turma</h2>
    % if mensagem:
        <p class="mensagem">{{mensagem}}</p>
    % end
    <p>
        Pendentes: <b class="pendente">{{quadro.contar('Pendente')}}</b> |
        Atrasadas: <b class="atrasada">{{quadro.contar('Atrasada')}}</b> |
        Concluídas: <b class="concluida">{{quadro.contar('Concluída')}}</b>
    </p>

    % if len(quadro.atividades) == 0:
        <p>Nenhuma atividade cadastrada. <a href="/atividades/nova">Cadastre a primeira!</a></p>
    % else:
        <input type="text" id="busca" placeholder="Buscar por título ou disciplina...">
        <select id="filtro-situacao">
            <option value="">Todas</option>
            <option value="Pendente">Pendentes</option>
            <option value="Atrasada">Atrasadas</option>
            <option value="Concluída">Concluídas</option>
        </select>
        <table id="tabela-atividades">
            <thead>
                <tr>
                    <th>Título</th>
                    <th>Disciplina</th>
                    <th>Prazo</th>
                    <th>Situação</th>
                    <th>Ações</th>
                </tr>
            </thead>
            <tbody>
                % for atividade in quadro.atividades:
                    % situacao = atividade.situacao()
                    <tr data-situacao="{{situacao}}">
                        <td>{{atividade.titulo}}</td>
                        <td>{{atividade.disciplina}}</td>
                        <td>{{atividade.prazo_formatado()}}</td>
                        <td class="{{situacao.lower().replace('í', 'i')}}">{{situacao}}</td>
                        <td>
                            <form method="post" action="/atividades/{{atividade.id}}/alternar">
                                <button class="verde pequeno">{{'Reabrir' if atividade.concluida else 'Concluir'}}</button>
                            </form>
                            <a class="botao pequeno" href="/atividades/{{atividade.id}}/editar">Editar</a>
                            <form class="form-excluir" data-pergunta="Excluir a atividade {{atividade.titulo}}?" method="post" action="/atividades/{{atividade.id}}/excluir">
                                <button class="perigo pequeno">Excluir</button>
                            </form>
                        </td>
                    </tr>
                % end
            </tbody>
        </table>
        <p id="contagem">Mostrando {{len(quadro.atividades)}} de {{len(quadro.atividades)}} atividades</p>
    % end
</div>
