// alunos.js

// ---------- Pergunta antes de excluir (aluno ou nota) ----------

let formsExcluir = document.querySelectorAll(".form-excluir");

for (let i = 0; i < formsExcluir.length; i++) {
    formsExcluir[i].onsubmit = function () {
        let pergunta = formsExcluir[i].getAttribute("data-pergunta");
        return confirm(pergunta);
    };
}


// ---------- Busca na tabela de alunos ----------

let busca = document.getElementById("busca");

if (busca != null) {
    busca.oninput = function () {
        let texto = busca.value.toLowerCase();
        let linhas = document.querySelectorAll("#tabela-alunos tbody tr");
        let visiveis = 0;

        for (let i = 0; i < linhas.length; i++) {
            let matricula = linhas[i].children[0].innerText.toLowerCase();
            let nome = linhas[i].children[1].innerText.toLowerCase();

            if (nome.includes(texto) || matricula.includes(texto)) {
                linhas[i].style.display = "";
                visiveis = visiveis + 1;
            } else {
                linhas[i].style.display = "none";
            }
        }

        document.getElementById("contagem").innerText =
            "Mostrando " + visiveis + " de " + linhas.length + " alunos";
    };
}


// ---------- Confere a nota antes de enviar ----------

let formNota = document.getElementById("form-nota");

if (formNota != null) {
    formNota.onsubmit = function () {
        let nota = Number(document.getElementById("nota").value);
        let aviso = document.getElementById("aviso-nota");

        if (nota < 0 || nota > 10) {
            aviso.innerText = "A nota deve estar entre 0 e 10.";
            return false;
        }
        aviso.innerText = "";
        return true;
    };
}
