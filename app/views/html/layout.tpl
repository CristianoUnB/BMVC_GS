<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{pagina}} - Gerenciador de Sala</title>
    <link rel="stylesheet" type="text/css" href="/static/css/atividades.css?v=1">
</head>
<body>

    <div class="caixa">
        <h1>Gerenciador de Sala</h1>
        <p class="turma">Atividades da turma {{quadro.turma}}</p>
        <nav>
            <a href="/menu">Menu</a>
            <a href="/atividades">Atividades</a>
            <a href="/atividades/nova">Nova atividade</a>
        </nav>
    </div>

    {{!base}}

    <script src="/static/js/atividades.js?v=1"></script>
</body>
</html>
