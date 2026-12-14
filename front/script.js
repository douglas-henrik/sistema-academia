// Endereço da API Flask (python main.py)
const API = "http://127.0.0.1:5000";
let editandoId = null;

const $ = (id) => document.getElementById(id);

function aviso(texto, ok) {
    const el = $("aviso");
    el.textContent = texto;
    el.className = ok ? "ok" : "erro";
    clearTimeout(aviso.t);
    aviso.t = setTimeout(() => { el.className = ""; }, 4000);
}

// Faz a requisição e devolve {status, dados}
async function chamar(rota, metodo = "GET", corpo) {
    try {
        const resp = await fetch(API + rota, {
            method: metodo,
            headers: { "Content-Type": "application/json" },
            body: corpo ? JSON.stringify(corpo) : undefined,
        });
        const dados = await resp.json().catch(() => ({}));
        return { status: resp.status, dados };
    } catch (e) {
        aviso("Não consultar sua API. O servidor está rodando?", false);
        return null;
    }
}

function mensagem(r, padrao) {
    return r.dados.Erro || r.dados.Mensagem || padrao;
}

async function carregar() {
    const r = await chamar("/planos");
    const lista = $("lista");
    lista.innerHTML = "";
    if (!r) { lista.innerHTML = '<div class="vazio">API fora do ar.</div>'; return; }
    if (r.status !== 200) { lista.innerHTML = '<div class="vazio">' + r.status + ' - ' + mensagem(r, "Erro") + '</div>'; return; }
    $("titulo-lista").textContent = "Planos (" + r.dados.length + ")";
    if (r.dados.length === 0) { lista.innerHTML = '<div class="vazio">Nenhum plano cadastrado.</div>'; return; }

    r.dados.forEach((p) => {
        const linha = document.createElement("div");
        linha.className = "linha";

        const esq = document.createElement("div");
        const nome = document.createElement("div");
        nome.className = "nome"; nome.textContent = p.nome;
        const meta = document.createElement("div");
        meta.className = "meta";
        meta.textContent = p.modalidade + " – a partir de " + p.idade_minima + " anos";
        esq.append(nome, meta);

        const preco = document.createElement("div");
        preco.className = "preco";
        preco.textContent = "R$ " + Number(p.preco).toFixed(2).replace(".", ",");

        const acoes = document.createElement("div");
        acoes.className = "acoes";
        const bEd = document.createElement("button");
        bEd.className = "mini"; bEd.textContent = "Editar";
        bEd.onclick = () => iniciarEdicao(p);
        const bEx = document.createElement("button");
        bEx.className = "mini perigo"; bEx.textContent = "Excluir";
        bEx.onclick = () => excluir(p);
        acoes.append(bEd, bEx);

        linha.append(esq, preco, acoes);
        lista.append(linha);
    });
}

function iniciarEdicao(p) {
    editandoId = p.id;
    $("p-nome").value = p.nome;
    $("p-preco").value = p.preco;
    $("p-idade").value = p.idade_minima;
    $("p-modalidade").value = p.modalidade;
    $("titulo-form").textContent = "Editando plano " + p.id;
    $("btn-cancelar").style.display = "";
    $("p-nome").focus();
}

function limparFormulario() {
    editandoId = null;
    ["p-nome", "p-preco", "p-idade"].forEach((id) => { $(id).value = ""; });
    $("p-modalidade").selectedIndex = 0;
    $("titulo-form").textContent = "Novo plano";
    $("btn-cancelar").style.display = "none";
}

async function salvar() {
    const corpo = {
        nome: $("p-nome").value,
        preco: $("p-preco").value === "" ? null : Number($("p-preco").value),
        idade_minima: $("p-idade").value === "" ? null : Number($("p-idade").value),
        modalidade: $("p-modalidade").value,
    };
    const r = editandoId
        ? await chamar("/planos/" + editandoId, "PUT", corpo)
        : await chamar("/planos", "POST", corpo);
    if (!r) return;
    if (r.status === 200 || r.status === 201) {
        aviso(mensagem(r, "Salvo."), true);
        limparFormulario();
        carregar();
    } else {
        aviso(r.status + " - " + mensagem(r, "Erro ao salvar"), false);
    }
}

async function excluir(p) {
    if (!confirm("Excluir o plano " + p.nome + "?")) return;
    const r = await chamar("/planos/" + p.id, "DELETE");
    if (!r) return;
    if (r.status === 200 || r.status === 204) { aviso("Plano excluído.", true); carregar(); }
    else aviso(r.status + " - " + mensagem(r, "Erro ao excluir"), false);
}

async function login() {
    const r = await chamar("/login", "POST", { email: $("u-email").value, senha: $("u-senha").value });
    if (!r) return;
    if (r.status === 200) aviso("Bem-vindo, " + r.dados.Conta + "!", true);
    else aviso(r.status + " - " + mensagem(r, "Erro no login"), false);
}

async function cadastrar() {
    const r = await chamar("/usuarios", "POST", {
        nome: $("u-nome").value, email: $("u-email").value, senha: $("u-senha").value,
    });
    if (!r) return;
    if (r.status === 201) aviso(mensagem(r, "Usuário cadastrado."), true);
    else aviso(r.status + " - " + mensagem(r, "Erro no cadastro"), false);
}

$("btn-salvar").onclick = salvar;
$("btn-cancelar").onclick = limparFormulario;
$("btn-login").onclick = login;
$("btn-cadastrar").onclick = cadastrar;
carregar();