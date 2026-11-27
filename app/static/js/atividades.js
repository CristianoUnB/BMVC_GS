// atividades.js

// ---------- Pergunta antes de excluir ----------

let formsExcluir = document.querySelectorAll(".form-excluir");

for (let i = 0; i < formsExcluir.length; i++) {
    formsExcluir[i].onsubmit = function () {
        let pergunta = formsExcluir[i].getAttribute("data-pergunta");
        return confirm(pergunta);
    };
}


// ---------- Busca e filtro na tabela de atividades ----------

let busca = document.getElementById("busca");
let filtro = document.getElementById("filtro-situacao");

function filtrar() {
    let texto = busca.value.toLowerCase();
    let situacao = filtro.value;
    let linhas = document.querySelectorAll("#tabela-atividades tbody tr");
    let visiveis = 0;

    for (let i = 0; i < linhas.length; i++) {
        let titulo = linhas[i].children[0].innerText.toLowerCase();
        let disciplina = linhas[i].children[1].innerText.toLowerCase();
        let achouTexto = titulo.includes(texto) || disciplina.includes(texto);
        let achouSituacao = situacao == "" || linhas[i].getAttribute("data-situacao") == situacao;

        if (achouTexto && achouSituacao) {
            linhas[i].style.display = "";
            visiveis = visiveis + 1;
        } else {
            linhas[i].style.display = "none";
        }
    }

    document.getElementById("contagem").innerText =
        "Mostrando " + visiveis + " de " + linhas.length + " atividades";
}

if (busca != null) {
    busca.oninput = filtrar;
    filtro.onchange = filtrar;
}


// ---------- Avisa quando o prazo já passou ----------

let formAtividade = document.getElementById("form-atividade");

if (formAtividade != null) {
    formAtividade.onsubmit = function () {
        let prazo = document.getElementById("prazo").value;

        let agora = new Date();
        let mes = String(agora.getMonth() + 1).padStart(2, "0");
        let dia = String(agora.getDate()).padStart(2, "0");
        let hoje = agora.getFullYear() + "-" + mes + "-" + dia;

        if (prazo < hoje) {
            return confirm("O prazo já passou. Salvar mesmo assim?");
        }
        return true;
    };
}
