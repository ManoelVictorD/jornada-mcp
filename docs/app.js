"use strict";
/* Explorador da base — roda no navegador sobre docs/data/snapshot.json.
   Só itens da pauta aparecem; a_verificar fora. Sem innerHTML com dado
   da base: tudo via textContent/createElement. */
const FERRAMENTAS = [
  ["jornada_buscar_regra", "Busca regra na base, com fonte, data e vigência por item."],
  ["jornada_regra_na_data", "Qual regra vale numa data: antes e depois da vigência separados."],
  ["jornada_prazos", "Calendário de marcos de dez/2026 a jan/2027, com contagem de dias."],
  ["jornada_calendario", "Marcos dentro de um período de até 366 dias."],
  ["jornada_comparar_vigencia", "Antes e depois de um tema, lado a lado."],
  ["jornada_checklist", "Checklist por perfil: trabalhador, PME, RH/DP."],
  ["jornada_estimativa_semana", "Estimativa aritmética da semana contra 42h e 2 folgas."],
  ["jornada_base_info", "Versão, fontes, diff e itens a_verificar (rotulados, não são fato)."],
];
const TEMAS = {
  jornada_42h: { rotulo: "Jornada de 42 horas semanais", vigencia: "2026-12-16", antes: "Regra anterior à mudança (valor não registrado nesta base).", depois: "42 horas semanais." },
  folgas_2: { rotulo: "2 folgas", vigencia: "2026-12-16", antes: "Regra anterior à mudança (distribuição não registrada nesta base).", depois: "2 folgas." },
  licenca_paternidade: { rotulo: "Licença-paternidade de 10 dias", vigencia: "2027-01-01", antes: "Regra anterior à mudança (duração não registrada nesta base).", depois: "10 dias." },
  ferias_coletivas: { rotulo: "Férias coletivas em dezembro", vigencia: null, antes: "A pauta não registra regra anterior nem prazos.", depois: "Tema de dezembro; prazos a verificar na fonte oficial." },
  esocial: { rotulo: "eSocial em dezembro", vigencia: null, antes: "A pauta não registra regra anterior nem eventos.", depois: "Tema de dezembro; eventos e prazos a verificar na fonte oficial." },
};
let base = null;
function el(tag, texto, classe) {
  const n = document.createElement(tag);
  if (classe) n.className = classe;
  if (texto != null) n.textContent = texto;
  return n;
}
function norm(s) {
  return s.toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "");
}
function confirmados() {
  return base.registros.filter((r) => r.status === "confirmada_na_pauta");
}
function mostrar(itens, vazio) {
  const box = document.getElementById("resultado");
  box.replaceChildren();
  if (!itens.length) {
    const p = el("p", vazio, "dica");
    p.dataset.estado = "vazio";
    box.appendChild(p);
    return;
  }
  for (const r of itens) {
    const card = el("article", null, "item");
    card.appendChild(el("h4", r.titulo));
    card.appendChild(el("p", r.resumo));
    if (r.vigencia_inicio) card.appendChild(el("p", "Vigência a partir de " + r.vigencia_inicio + " · antes: " + (r.antes || "-") + " · depois: " + (r.depois || "-"), "fonte"));
    card.appendChild(el("p", "Fonte: " + r.fonte_nome + " · " + r.fonte_data + " · base " + r.versao + " · estimativa a confirmar na fonte oficial", "fonte"));
    box.appendChild(card);
  }
}
function mostrarTexto(titulo, linhas, estado) {
  const box = document.getElementById("resultado");
  box.replaceChildren();
  const card = el("article", null, "item");
  if (estado) { card.dataset.estado = estado; card.setAttribute("role", "alert"); }
  card.appendChild(el("h4", titulo));
  for (const linha of linhas) card.appendChild(el("p", linha));
  card.appendChild(el("p", "Fonte: pauta aprovada do lote 15/12/2026 · 2026-12-13 · estimativa a confirmar na fonte oficial", "fonte"));
  box.appendChild(card);
}
function buscar() {
  const termo = norm(document.getElementById("busca").value.trim());
  if (!termo || !base) return;
  const achados = confirmados().filter((r) =>
    norm(r.titulo + " " + r.resumo + " " + (r.temas || []).join(" ")).includes(termo)
  );
  mostrar(achados.slice(0, 10), "Nenhuma regra encontrada para esse termo na base atual. Tente outro termo, como 42 horas ou folgas.");
}
function regraNaData() {
  const tema = TEMAS[document.getElementById("tema").value];
  const data = document.getElementById("data-fato").value;
  if (!tema || !data) return;
  let fase, vigente;
  if (!tema.vigencia) { fase = "sem dia exato na pauta"; vigente = tema.depois; }
  else if (data < tema.vigencia) { fase = "antes da vigência (" + tema.vigencia + ")"; vigente = tema.antes; }
  else { fase = "a partir da vigência (" + tema.vigencia + ")"; vigente = tema.depois; }
  mostrarTexto(tema.rotulo + " em " + data, ["Fase: " + fase + ".", "Regra estimada na data: " + vigente, "Antes: " + tema.antes + " Depois: " + tema.depois]);
}
function estimativa() {
  const horas = Number(document.getElementById("horas").value);
  const folgas = Number(document.getElementById("folgas").value);
  const data = document.getElementById("data-semana").value;
  if (!data || Number.isNaN(horas) || Number.isNaN(folgas)) return;
  if (horas < 0 || horas > 168 || !Number.isInteger(folgas) || folgas < 0 || folgas > 7) {
    mostrarTexto("Erro de entrada", ["Valores fora da faixa: horas semanais de 0 a 168 e folgas inteiras de 0 a 7. Corrija os campos e estime de novo."], "erro");
    return;
  }
  if (data < "2026-12-16") {
    mostrarTexto("Estimativa da semana de " + data, ["A referência de 42h/2 folgas ainda não vale na pauta nessa data (vigência 16/12/2026); nenhum excedente é afirmado."]);
    return;
  }
  const excedente = Math.max(horas - 42, 0);
  const deficit = Math.max(2 - folgas, 0);
  mostrarTexto("Estimativa da semana de " + data, [
    "Horas informadas: " + horas + " · referência 42h · excedente estimado: " + excedente + "h.",
    "Folgas informadas: " + folgas + " · referência 2 · déficit estimado: " + deficit + ".",
    "Aritmética simples para revisar a escala, não afirma hora extra nem direito.",
  ]);
}
function prazos() {
  if (!base) return;
  mostrar(confirmados().filter((r) => ["jornada-42h-2026-12-16", "licenca-paternidade-10-dias-2027", "ferias-coletivas-dezembro", "esocial-dezembro"].includes(r.id)), "Sem marcos na base.");
}
const TITULOS_ABA = {
  busca: "Buscar regra trabalhista · jornada-mcp",
  data: "Regra na data do fato · jornada-mcp",
  estimativa: "Estimativa da semana de 42 horas · jornada-mcp",
  prazos: "Prazos e marcos da jornada · jornada-mcp",
};

function ativarAba(nome) {
  // ESP-16 (2026-12-29): cada consulta tem titulo proprio, para a aba
  // do navegador e o leitor de tela dizerem onde a pessoa esta.
  document.title = TITULOS_ABA[nome] || document.title;
  for (const n of ["busca", "data", "estimativa", "prazos"]) {
    document.getElementById("aba-" + n).classList.toggle("ativa", n === nome);
    document.getElementById("aba-" + n).setAttribute("aria-selected", n === nome ? "true" : "false");
    document.getElementById("painel-" + n).classList.toggle("oculto", n !== nome);
  }
}
async function iniciar() {
  const grade = document.getElementById("grade-ferramentas");
  // Grade pre-renderizada no HTML (CLS AUD-04): so monta se vier vazia.
  for (const [nome, desc] of grade.children.length ? [] : FERRAMENTAS) {
    const card = el("div", null, "cartao-tool");
    card.appendChild(el("code", nome));
    card.appendChild(el("p", desc));
    grade.appendChild(card);
  }
  for (const n of ["busca", "data", "estimativa", "prazos"]) {
    document.getElementById("aba-" + n).addEventListener("click", () => ativarAba(n));
  }
  document.getElementById("btn-busca").addEventListener("click", buscar);
  document.getElementById("busca").addEventListener("input", buscar);
  document.getElementById("btn-data").addEventListener("click", regraNaData);
  document.getElementById("btn-estimativa").addEventListener("click", estimativa);
  document.getElementById("btn-prazos").addEventListener("click", prazos);
  const resp = await fetch("data/snapshot.json");
  if (!resp.ok) throw new Error("snapshot indisponível: " + resp.status);
  base = await resp.json();
  document.getElementById("num-confirmados").textContent = String(confirmados().length);
  document.getElementById("num-versao").textContent = base.versao;
  document.getElementById("rodape-versao").textContent = base.versao;
  const dias = Math.ceil((new Date("2026-12-16T00:00:00-03:00") - new Date()) / 86400000);
  document.getElementById("num-dias").textContent = dias >= 0 ? String(dias) : "vigente";
  document.getElementById("busca").value = "42 horas";
  buscar();
}
iniciar().catch(() => mostrarTexto("Base indisponível", ["Não foi possível carregar a base da demonstração. Tente recarregar a página."], "erro"));
