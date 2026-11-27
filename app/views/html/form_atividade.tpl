% rebase('app/views/html/layout', pagina=pagina, quadro=quadro)
<div class="caixa">
    <h2>{{pagina}}</h2>
    % if erro:
        <p class="erro">{{erro}}</p>
    % end
    <form id="form-atividade" method="post" action="{{acao}}">
        <input type="text" name="titulo" placeholder="Título da atividade" value="{{titulo}}" required>
        <input type="text" name="disciplina" list="disciplinas" placeholder="Disciplina" value="{{disciplina}}" required>
        <datalist id="disciplinas">
            <option value="Matemática">
            <option value="Física">
            <option value="Português">
            <option value="Ciências">
            <option value="História">
            <option value="Geografia">
        </datalist>
        <input type="date" id="prazo" name="prazo" value="{{prazo}}" required>
        <br>
        <button>Salvar</button>
        <a class="botao cinza" href="/atividades">Cancelar</a>
    </form>
</div>
