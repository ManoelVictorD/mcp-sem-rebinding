"use strict";
/* Simulador da porta: mesmas regras e mesma ordem do servidor.
   Texto entra sempre por textContent, nunca como HTML. */
const RE_HOST = /^(127\.0\.0\.1|localhost|\[::1\])(?::([0-9]{1,5}))?$/;
const RE_ORIGIN = /^(https?):\/\/(127\.0\.0\.1|localhost|\[::1\])(?::([0-9]{1,5}))?$/;
const PORTA = 8765;
const CORPO_MAXIMO = 65536;

function portaConfere(texto) {
  if (texto === undefined) return true;
  const porta = Number(texto);
  return porta >= 1 && porta <= 65535 && porta === PORTA;
}

function conferir(pedido) {
  const passos = [];
  function passo(nome, ok, detalhe, codigo) {
    passos.push({ nome, ok, detalhe, codigo });
    return ok;
  }
  if (pedido.metodo === "OPTIONS") {
    passo("Método e CORS", false, "preflight recusado: sem Access-Control-Allow-Origin para origem alguma", 403);
    return { permitido: false, codigo: 403, passos };
  }
  if (!["GET", "POST", "DELETE"].includes(pedido.metodo)) {
    passo("Método e CORS", false, "método não aceito neste transporte", 405);
    return { permitido: false, codigo: 405, passos };
  }
  passo("Método e CORS", true, "método aceito, nenhuma concessão CORS", 200);

  const host = pedido.host.trim();
  const achadoHost = RE_HOST.exec(host);
  if (!host || !achadoHost || !portaConfere(achadoHost[2])) {
    passo("Host", false, "Host fora do loopback ou forjado: possível DNS rebinding, morre aqui", 421);
    return { permitido: false, codigo: 421, passos };
  }
  passo("Host", true, "Host de loopback exato conferido", 200);

  const origin = pedido.origin.trim();
  if (origin === "") {
    passo("Origin", true, "ausente: cliente sem navegador, Host e token decidem", 200);
  } else {
    const achadoOrigin = RE_ORIGIN.exec(origin);
    if (!achadoOrigin || !portaConfere(achadoOrigin[3])) {
      passo("Origin", false, "Origin externa: página de outra origem não fala com este servidor", 403);
      return { permitido: false, codigo: 403, passos };
    }
    passo("Origin", true, "Origin de loopback conferida", 200);
  }

  if (!pedido.tokenValido) {
    passo("Token do dono", false, "token ausente ou errado: comparação em tempo constante reprova", 401);
    return { permitido: false, codigo: 401, passos };
  }
  passo("Token do dono", true, "token conferido em tempo constante", 200);

  if (!Number.isFinite(pedido.corpoBytes) || pedido.corpoBytes < 0 || pedido.corpoBytes > CORPO_MAXIMO) {
    passo("Corpo", false, "corpo acima do teto de 65.536 bytes, cortado na leitura", 413);
    return { permitido: false, codigo: 413, passos };
  }
  passo("Corpo", true, "tamanho dentro do teto, timeout aplicado", 200);
  return { permitido: true, codigo: 200, passos };
}

const PRESETS = {
  rebinding: { metodo: "POST", host: "banco.example", origin: "https://banco.example", tokenValido: true, corpoBytes: 128 },
  "origin-externa": { metodo: "POST", host: "127.0.0.1:8765", origin: "https://evil.example", tokenValido: true, corpoBytes: 128 },
  "sem-token": { metodo: "POST", host: "127.0.0.1:8765", origin: "", tokenValido: false, corpoBytes: 128 },
  preflight: { metodo: "OPTIONS", host: "127.0.0.1:8765", origin: "https://evil.example", tokenValido: false, corpoBytes: 0 },
  legitima: { metodo: "POST", host: "127.0.0.1:8765", origin: "", tokenValido: true, corpoBytes: 128 },
};

function elemento(id) { return document.getElementById(id); }

function mostrar(resultado) {
  const caixa = elemento("veredito");
  caixa.className = "veredito " + (resultado.permitido ? "permitido" : "bloqueado");
  elemento("veredito-titulo").textContent = resultado.permitido
    ? "Permitido: a porta abriu para o dono"
    : "Bloqueado com HTTP " + resultado.codigo;
  const ultimo = resultado.passos[resultado.passos.length - 1];
  elemento("veredito-texto").textContent = ultimo.detalhe + ".";
  const lista = elemento("passos");
  lista.replaceChildren();
  resultado.passos.forEach(function (passo) {
    const item = document.createElement("li");
    item.className = passo.ok ? "ok" : "falha";
    item.textContent = (passo.ok ? "Conferido: " : "Recusado: ") + passo.nome + ", " + passo.detalhe;
    lista.appendChild(item);
  });
}

function lerFormulario() {
  return {
    metodo: elemento("campo-metodo").value,
    host: elemento("campo-host").value,
    origin: elemento("campo-origin").value,
    tokenValido: elemento("campo-token").checked,
    corpoBytes: Number(elemento("campo-corpo").value),
  };
}

function preencher(pedido) {
  elemento("campo-metodo").value = pedido.metodo;
  elemento("campo-host").value = pedido.host;
  elemento("campo-origin").value = pedido.origin;
  elemento("campo-token").checked = pedido.tokenValido;
  elemento("campo-corpo").value = String(pedido.corpoBytes);
}

document.querySelectorAll("[data-preset]").forEach(function (botao) {
  botao.addEventListener("click", function () {
    const pedido = PRESETS[botao.getAttribute("data-preset")];
    preencher(pedido);
    mostrar(conferir(pedido));
  });
});

elemento("formulario").addEventListener("submit", function (evento) {
  evento.preventDefault();
  mostrar(conferir(lerFormulario()));
});

function carregarCaso() {
  const texto = elemento("estado-dados-texto");
  const botao = elemento("botao-recarregar");
  texto.textContent = "Carregando a base versionada do caso.";
  botao.hidden = true;
  fetch("data/caso.json")
    .then(function (resposta) {
      if (!resposta.ok) throw new Error("resposta " + resposta.status);
      return resposta.json();
    })
    .then(function (caso) {
      const partes = caso.validade_ate.split("-");
      const validade = partes[2] + "/" + partes[1] + "/" + partes[0];
      texto.textContent =
        "Base do caso " + caso.versao + " carregada: " + caso.cve.id + " (" + caso.cve.produto +
        "), válida até " + validade + ". O que a fonte não informa fica declarado como não informado.";
      elemento("caso-linha").textContent =
        "Caso de referência: " + caso.cve.id + ", " + caso.cve.produto +
        ". Base versionada " + caso.versao + ", válida até " + validade + ".";
    })
    .catch(function () {
      texto.textContent = "Não foi possível carregar a base do caso agora. A simulação continua funcionando.";
      botao.hidden = false;
    });
}

elemento("botao-recarregar").addEventListener("click", carregarCaso);
carregarCaso();
