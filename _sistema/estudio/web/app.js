// Estúdio de Recortes: interface. Conversa com servidor.py pela API local.
const P = {
  painel: '<rect x="3" y="3" width="7" height="9" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="16" width="7" height="5" rx="1.5"/>',
  mais: '<path d="M12 5v14M5 12h14"/>',
  camadas: '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
  fila: '<path d="M8 6h13M8 12h13M8 18h13"/><circle cx="4" cy="6" r="1"/><circle cx="4" cy="12" r="1"/><circle cx="4" cy="18" r="1"/>',
  filme: '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M7 3v18M17 3v18M3 8h4M3 16h4M17 8h4M17 16h4M3 12h18"/>',
  conversa: '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
  imagem: '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-5-5L5 21"/>',
  musica: '<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
  texto: '<path d="M4 7V5h16v2M9 19h6M12 5v14"/>',
  pasta: '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
  config: '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
  play: '<path d="M7 4v16l13-8z"/>',
  pause: '<path d="M8 5v14M16 5v14"/>',
  estrela: '<path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1 6.2L12 17.3 6.5 20.2l1-6.2L3 9.6l6.2-.9z"/>',
  x: '<path d="M18 6 6 18M6 6l12 12"/>',
  check: '<path d="M20 6 9 17l-5-5"/>',
  lixo: '<path d="M3 6h18M8 6V4h8v2M6 6l1 14h10l1-14"/>',
  abrir: '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v1M3 7v10a2 2 0 0 0 2 2h12l4-8H8l-3 8"/>',
  celular: '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
  refazer: '<path d="M3 12a9 9 0 0 1 15.5-6.3L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.5 6.3L3 16M3 21v-5h5"/>',
  baixar: '<path d="M12 3v12M7 10l5 5 5-5M5 21h14"/>',
  busca: '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
  seta: '<path d="m9 6 6 6-6 6"/>',
  esq: '<path d="m15 6-6 6 6 6"/>',
  relogio: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  ok: '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
  alerta: '<circle cx="12" cy="12" r="9"/><path d="M12 8v4M12 16h.01"/>',
  info: '<circle cx="12" cy="12" r="9"/><path d="M12 16v-4M12 8h.01"/>',
  monitor: '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
  link: '<path d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/>',
  perfil: '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-7 8-7s8 3 8 7"/>',
  tela: '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
  olho: '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
  largura: '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M3 12h18"/>',
  calendario: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
  embaralhar: '<path d="M16 3h5v5M4 20 21 3M21 16v5h-5M15 15l6 6M4 4l5 5"/>',
};
const ic = (n, c = "") => `<svg viewBox="0 0 24 24" class="i ${c}">${P[n] || ""}</svg>`;
const $ = s => document.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const js = v => esc(JSON.stringify(v ?? ""));  // valor seguro dentro de onclick="..."
const media = r => "/media/" + r.split("/").map(encodeURIComponent).join("/");
const thumb = (r, t = 1.5, w = 300, v = "") => `/api/thumb?f=${encodeURIComponent(r)}&t=${t}&w=${w}${v ? "&v=" + Math.round(v) : ""}`;
const nomeArq = r => r.split("/").pop().replace(/\.[^.]+$/, "");
const linhasLeg = l => (l || "").split("|").join("\n");
const durTxt = s => s ? `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, "0")}` : "";
function ha(t) {
  const s = Date.now() / 1000 - t;
  if (s < 60) return "Agora";
  if (s < 3600) return `Há ${Math.floor(s / 60)} min`;
  if (s < 86400) return `Há ${Math.floor(s / 3600)} h`;
  return `Há ${Math.floor(s / 86400)} d`;
}
// conexão com o servidor: se ele estiver reiniciando, espera e tenta de novo em vez de dar "Failed to fetch"
const espera = ms => new Promise(r => setTimeout(r, ms));
// imagem gerada pelo servidor (prévia): também tenta de novo se o servidor estiver religando
async function apiBlob(url, corpo) {
  for (let tent = 0; ; tent++) {
    try {
      const r = await fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corpo) });
      conexao(true);
      if (!r.ok) throw new Error("Não consegui gerar a prévia.");
      return await r.blob();
    } catch (e) {
      if (e instanceof TypeError && tent < 8) { conexao(false); await espera(800); continue; }
      throw e instanceof TypeError ? new Error("Sem conexão com o estúdio.") : e;
    }
  }
}
function conexao(ok) {
  document.body.classList.toggle("sem-conexao", !ok);
  const b = $("#reconectando"); if (b) b.classList.toggle("on", !ok);
}
async function api(url, corpo) {
  const post = corpo !== undefined;
  for (let tent = 0; ; tent++) {
    const t0 = Date.now();
    let r;
    try {
      r = await fetch(url, post ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corpo) } : {});
    } catch {
      // POST só é repetido se a conexão foi recusada na hora (servidor fora do ar), para nunca fazer a mesma ação duas vezes
      const recusada = Date.now() - t0 < 1500;
      if (tent < 12 && (!post || recusada)) { conexao(false); await espera(Math.min(400 + tent * 300, 1500)); continue; }
      conexao(false);
      throw new Error(post ? "O estúdio não respondeu. Confira se deu certo e tente de novo." : "Sem conexão com o estúdio. Ele está religando, tente de novo em alguns segundos.");
    }
    conexao(true);
    const j = await r.json().catch(() => ({}));
    if (!r.ok || j.erro) throw new Error(j.erro || `O estúdio deu um erro (${r.status}). Tente de novo.`);
    return j;
  }
}
// avisos (toasts): todos fecham no X; erros ficam até fechar, os outros somem sozinhos (pausa com o mouse em cima)
const AV_ICONES = {
  ok: '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
  erro: '<circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5M12 16.5v.01"/>',
  alerta: '<path d="M12 3.5L22 20H2z"/><path d="M12 10v4.5M12 17.5v.01"/>',
  "": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5.5M12 7.5v.01"/>'
};
const AV_TITULOS = { ok: "Pronto", erro: "Algo deu errado", alerta: "Atenção", "": "Aviso" };
function aviso(msg, tipo = "", ms) {
  tipo = tipo === "aviso" ? "alerta" : (tipo in AV_ICONES ? tipo : "");
  const box = $("#avisos");
  // mesma mensagem repetida: só conta, não empilha
  const igual = [...box.children].find(t => t.dataset.msg === msg && !t.classList.contains("sai"));
  if (igual) { const n = +(igual.dataset.n || 1) + 1; igual.dataset.n = n; igual.querySelector(".toast-n").textContent = "×" + n; igual.querySelector(".toast-n").hidden = false; igual._reinicia?.(); return igual; }
  const fixo = tipo === "erro" && ms === undefined;
  ms = ms ?? (tipo === "alerta" ? 7000 : 4200);
  const d = document.createElement("div");
  d.className = "toast " + tipo; d.dataset.msg = msg;
  d.setAttribute("role", tipo === "erro" ? "alert" : "status");
  d.innerHTML = `<svg viewBox="0 0 24 24" class="toast-ic">${AV_ICONES[tipo]}</svg>
    <div class="toast-corpo"><b>${AV_TITULOS[tipo]}<span class="toast-n" hidden></span></b><span></span></div>
    <button class="toast-x" title="Fechar" aria-label="Fechar aviso"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
    ${fixo ? "" : `<i class="toast-tempo" style="animation-duration:${ms}ms"></i>`}`;
  d.querySelector(".toast-corpo > span").textContent = msg;
  const fechar = () => { if (d.classList.contains("sai")) return; d.classList.add("sai"); setTimeout(() => d.remove(), 200); };
  d.querySelector(".toast-x").onclick = fechar;
  if (!fixo) {
    let tm, resta = ms, inicio;
    const corre = () => { inicio = Date.now(); tm = setTimeout(fechar, resta); };
    d.onmouseenter = () => { clearTimeout(tm); resta -= Date.now() - inicio; d.classList.add("pausa"); };
    d.onmouseleave = () => { d.classList.remove("pausa"); corre(); };
    d._reinicia = () => { clearTimeout(tm); resta = ms; const b = d.querySelector(".toast-tempo"); b.style.animation = "none"; b.offsetWidth; b.style.animation = ""; corre(); };
    corre();
  }
  box.appendChild(d);
  // no máximo 4 na tela: some o mais antigo que não é erro (ou o mais antigo de todos)
  const vivos = [...box.children].filter(t => !t.classList.contains("sai"));
  if (vivos.length > 4) { const velho = vivos.find(t => !t.classList.contains("erro")) || vivos[0]; velho.querySelector(".toast-x").click(); }
  return d;
}
async function tentar(fn, ok) {
  try { const r = await fn(); if (ok) aviso(ok, "ok"); return r; } catch (e) { aviso(e.message, "erro"); }
}

// ---------- estado ----------
const S = { estado: null, capas: [], conversas: [], musicas: [], videos: [], legendas: {}, bib: [], q: "", rota: "painel" };
async function carregar(...q) {
  const mapa = { capas: "/api/capas", conversas: "/api/conversas", musicas: "/api/musicas", videos: "/api/videos", legendas: "/api/legendas", bib: "/api/biblioteca" };
  await Promise.all(q.map(async k => { S[k] = await api(mapa[k]); }));
}
// Criar: uma capa + uma ou mais conversas. C.conversa = a conversa em foco (legenda/prévia); cada conversa guarda a sua legenda.
const C = { capa: null, conversa: null, conversas: [], legs: {}, musica_modo: "original", musica: "", estilos: null };
Object.defineProperty(C, "legenda", { get() { return C.legs[C.conversa || "_"] ?? ""; }, set(v) { C.legs[C.conversa || "_"] = v; } });
const L = { capas: new Set(), conversas: new Set(), legenda_modo: "auto", legenda: "", musica_modo: "original", musica: "", estilos: null };

const MENU = [
  ["Principal"],
  ["painel", "Painel", "painel"],
  ["criar", "Criar vídeo", "mais"],
  ["lote", "Criar em lote", "camadas"],
  ["fila", "Fila", "fila", () => S.estado ? S.estado.stats.rodando + S.estado.stats.na_fila || "" : ""],
  ["contas", "Contas", "perfil"],
  ["interacoes", "Interações", "conversa", () => { const n = S.estado?.stats.interacoes; return n ? `<b class="novo" title="${n} conversa(s) esperando resposta">${n}</b>` : ""; }],
  ["modelos", "Modelos", "imagem"],
  ["tiktok", "Bot TikTok", "celular"],
  ["ugc", "UGC · Atendente", "olho", () => { const n = (U.d?.projetos || []).filter(x => x.status === "aprovado").length; return n || ""; }],
  ["Biblioteca"],
  ["prontos", "Vídeos prontos", "filme", () => S.estado?.stats.videos ?? ""],
  ["separar", "Para postar", "baixar", () => S.estado?.stats.separados || ""],
  ["postados", "Postados", "ok", () => S.estado?.stats.postados || ""],
  ["agendados", "Agendados", "calendario", () => { const n = agNovos(); return n ? `<b class="novo" title="${n} novidade(s)">${n}</b>` : (S.estado?.agendados || []).filter(a => a.status === "agendado" && a.conta === contaAtual()).length || ""; }],
  ["conversas", "Conversas", "conversa", () => S.estado ? `${S.estado.stats.conversas}/${S.estado.stats.conversas_total}` : ""],
  ["aprovar", "Aprovar conversas", "ok", () => { const n = S.estado?.stats.aprovar; return n ? `<b class="novo" title="${n} esperando aprovação">${n}</b>` : ""; }],
  ["capas", "Capas", "imagem", () => S.estado?.stats.capas ?? ""],
  ["musicas", "Músicas", "musica", () => S.estado?.stats.musicas ?? ""],
  ["legendas", "Legendas", "texto"],
  ["biblioteca", "Organizador", "pasta"],
  ["Sistema"],
  ["config", "Configurações", "config"],
];
const TITULOS = Object.fromEntries(MENU.filter(m => m.length > 1).map(m => [m[0], m[1]]));

let menuAntes = "";
function menu() {
  const h = MENU.map(m => m.length === 1 ? `<div class="grupo">${m[0]}</div>` :
    `<a class="${S.rota === m[0] ? "ativo" : ""}" title="${m[1]}" onclick="ir('${m[0]}')">${ic(m[2])}<span>${m[1]}</span><span class="n">${m[3] ? m[3]() : ""}</span></a>`).join("");
  if (h !== menuAntes) { $("#menu").innerHTML = h; menuAntes = h; }
}
function barraTopo() {
  const st = S.estado?.stats; if (!st) return;
  const ativos = st.rodando + st.na_fila;
  $("#pilula").textContent = ativos ? `${st.rodando} montando · ${st.na_fila} na fila` : "Fila vazia";
  $("#pilula").classList.toggle("on", ativos > 0);
  $("#statusN").textContent = st.rodando;
  $("#statusTxt").textContent = st.na_fila ? `montando · ${st.na_fila} esperando` : "montando agora";
  $("#caixaStatus").classList.toggle("ativo", st.rodando > 0);
}

async function ir(rota) {
  const pl = $("#player"); if (pl) pl.pause(); tocando = null;
  if (legsSujas) salvarLegs(true);
  S.rota = rota; S.q = ""; $("#busca").value = "";
  const md = rota === "modelos"; $("#modelos").hidden = !md; $("#tela").hidden = md;
  location.hash = rota;
  $("#migalha").textContent = TITULOS[rota] || "";
  menu();
  $("#tela").innerHTML = `<div class="carregando"><i></i><i></i><i></i><span>Carregando…</span></div>`;
  await TELAS[rota]();
  $("#tela").scrollTop = 0;
}
function redesenhar() { TELAS[S.rota](true); }
const filtra = (lista, f) => !S.q ? lista : lista.filter(x => f(x).toLowerCase().includes(S.q.toLowerCase()));

// ---------- telas ----------
const TELAS = {};

TELAS.painel = async () => {
  await carregar("videos");
  const st = S.estado.stats;
  const recentes = S.videos.slice(0, 8);
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Painel</h1><p>Visão geral dos seus vídeos, conversas e músicas.</p></div></div>
  <div class="stats">
    ${stat("filme", st.videos, "Vídeos prontos", true)}
    ${stat("estrela", st.bons, "Aprovados")}
    ${stat("conversa", `${st.conversas}`, "Conversas ativas")}
    ${stat("musica", st.musicas, "Músicas")}
  </div>
  <div class="rapidas">
    ${rapida("mais", "Criar novo vídeo", "Uma capa + uma conversa", "criar")}
    ${rapida("camadas", "Criar em lote", "Várias capas × conversas", "lote")}
    ${rapida("imagem", "Adicionar capa", "Foto nova para a intro", "capas")}
    ${rapida("baixar", "Baixar música", "Pelo nome, do YouTube", "musicas")}
  </div>
  <div class="duas">
    <div class="card"><div class="card-cab"><h3>Vídeos recentes</h3><span class="lnk" onclick="ir('prontos')">Ver todos</span></div>
      ${recentes.length ? recentes.map(v => `
        <div class="linha" onclick="abrirVideo(${js(v.rel)})" style="cursor:pointer">
          <img class="mini" loading="lazy" src="${thumb(v.rel, 1.2, 120)}">
          <div class="meio"><b>${esc((v.legenda || "").split("|")[0].trim() || nomeBonito(v.nome))}</b><small>${v.pasta ? `<span class="chip">${esc(v.pasta)}</span>` : ""}${esc(nomeBonito(v.nome))}</small></div>
          ${v.marca ? `<span class="etiq ${v.marca}">${v.marca === "bom" ? "Aprovado" : "Reprovado"}</span>` : ""}
          <span class="quando">${ha(v.criado)}</span>
          <button class="btn peq" onclick="event.stopPropagation();abrirVideo(${js(v.rel)})">${ic("play")}Abrir</button>
        </div>`).join("") : `<div class="vazio">${ic("filme")}Nenhum vídeo ainda.</div>`}
    </div>
    <div class="card"><div class="card-cab"><h3>Atividade recente</h3></div>
      <div id="ativ">${atividadeHtml()}</div>
    </div>
  </div>`;
};
// "27_060_3mil_mariatestefidel_2026..." -> "#27 · 3mil · mariatestefidel"
function nomeBonito(n) {
  const m = String(n || "").match(/^(\d+)_\d+_([^_]+)_([^_]+)_/);
  return m ? `#${m[1]} · ${m[2]} · @${m[3]}` : String(n || "").replace(/_/g, " ");
}
const stat = (i, n, t, azul) => `<div class="card stat"><div class="ic ${azul ? "azul" : ""}">${ic(i)}</div><div><b>${n}</b><small>${t}</small></div></div>`;
const rapida = (i, t, s, r) => `<div class="card rapida" onclick="ir('${r}')"><div class="ic">${ic(i)}</div><div><b>${t}</b><small>${s}</small></div></div>`;
function atividadeHtml() {
  const a = S.estado.atividade;
  if (!a.length) return `<div class="vazio">Nada por aqui ainda.</div>`;
  return a.slice(0, 14).map(x => `<div class="ativ ${x.tipo}"><span class="ic">${ic(x.tipo === "ok" ? "ok" : x.tipo === "erro" ? "alerta" : "info")}</span><span>${esc(x.msg)}</span><time>${ha(x.t)}</time></div>`).join("");
}

// ----- criar (um vídeo) -----
TELAS.criar = async (so) => {
  if (!so) await carregar("capas", "conversas", "musicas", "legendas");
  if (!C.estilos) C.estilos = [...S.estado.config.estilos];
  const capas = S.capas.filter(c => c.ativa);
  const convs = filtra(S.conversas, c => c.chave + c.pasta);
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Criar vídeo</h1><p>Escolha a capa, uma ou várias conversas, a legenda de cada uma e a música. A prévia mostra a intro como vai ficar.</p></div></div>
  <div class="passos">
    <div>
      ${passo(1, "Capa", "foto da intro (zoom in/out de 3 s)", `<div class="grade peq">${capas.map(c => cardCapa(c, C.capa === c.rel, `escolherCapa(${js(c.rel)})`)).join("")}</div>`)}
      ${passo(2, "Conversas", C.conversas.length ? `${C.conversas.length} escolhida(s) · clique de novo para tirar` : "clique em uma ou várias · passe o mouse para ver", `
        <div class="filtros">${chipsConversa()}</div>
        <div class="grade peq">${convs.filter(filtroConv).map(c => cardConversa(c, C.conversas.includes(c.rel), `escolherConversa(${js(c.rel)})`)).join("")}</div>`)}
      ${passo(3, C.conversas.length > 1 ? "Legendas" : "Legenda", C.conversas.length > 1 ? "uma para cada vídeo · clique na conversa para editar a dela" : "até 3 linhas, com emoji", `
        ${C.conversas.length > 1 ? `<div class="filtros">${C.conversas.map(r => { const c = S.conversas.find(x => x.rel === r); return `<span class="chip ${r === C.conversa ? "on" : ""}" onclick="focarConversa(${js(r)})">${esc(c?.chave || nomeArq(r))}${(C.legs[r] || "").trim() ? "" : ` <span class="falta">sem legenda</span>`}</span>`; }).join("")}</div>` : ""}
        <textarea class="inp" id="legC" placeholder="Testei a fidelidade ✨&#10;Do namorado da minha prima&#10;(olha no que deu) 👀">${esc(C.legenda)}</textarea>
        <div class="faixa" style="margin-top:8px"><button class="btn peq" onclick="sugerir()">${ic("embaralhar")}Sugerir outra</button>
        <span class="dica">Clique numa sugestão para usar. Sugestões da conversa escolhida aparecem primeiro.</span></div>
        <div class="sugs" id="sugs">${sugestoes(C.conversa)}</div>`)}
      ${passo(4, "Música", "", musicaForm(C, "C"))}
    </div>
    <div class="lado-fixo">
      <div class="card"><div class="card-cab"><h3>Prévia da intro</h3></div>
        <div class="previa"><div class="fone"><img id="previaImg" style="display:none"><div class="carreg" id="previaTxt">Escolha uma capa</div></div></div>
        <div class="resumo">
          <div class="r"><span>Capa</span><b>${esc(S.capas.find(c => c.rel === C.capa)?.nome || "—")}</b></div>
          <div class="r"><span>${C.conversas.length > 1 ? "Conversas" : "Conversa"}</span><b>${esc(C.conversas.map(r => S.conversas.find(c => c.rel === r)?.chave || nomeArq(r)).join(", ") || "—")}</b></div>
          <div class="r"><span>Música</span><b id="resMus">${esc(resumoMusica(C))}</b></div>
          <div class="r"><span>Salva em</span><b>${esc(S.estado.perfil.prontos)}/${esc(S.capas.find(c => c.rel === C.capa)?.nome || "…")}</b></div>
          <button class="btn pri" style="width:100%;margin-top:14px;height:42px" onclick="gerarUm()" ${C.capa && C.conversas.length ? "" : "disabled"}>${ic("play")}${C.conversas.length > 1 ? `Montar ${C.conversas.length} vídeos` : "Montar vídeo"}</button>
        </div>
      </div>
    </div>
  </div>`;
  $("#legC").oninput = e => { C.legenda = e.target.value; previa(); };
  ligarHover();
  previa();
};
const passo = (n, t, s, corpo) => `<div class="card passo"><div class="card-cab"><span class="num">${n}</span><h3>${t}</h3><small>${s}</small></div><div class="corpo">${corpo}</div></div>`;
function cardCapa(c, sel, clique) {
  return `<div class="item ${sel ? "sel" : ""}" onclick="${clique}"><div class="tela"><img loading="lazy" src="${thumb(c.rel, 0, 260)}"></div>
    <div class="canto"><span class="check">${ic("check")}</span></div><div class="rod"><b>${esc(c.nome)}</b><small>${esc(c.pasta)}</small></div></div>`;
}
let filtroC = "ativas";
const filtroConv = c => filtroC === "todas" || (filtroC === "ativas" ? c.ativa : c.pasta.startsWith(filtroC));
function chipsConversa() {
  const n = f => S.conversas.filter(c => f === "todas" || (f === "ativas" ? c.ativa : c.pasta.startsWith(f))).length;
  return [["ativas", "Ativas"], ["todas", "Todas"], ["1 - ", "Flavinha"], ["2 - ", "Outros perfis"]]
    .map(([k, t]) => `<span class="chip ${filtroC === k ? "on" : ""}" onclick="filtroC='${k}';redesenhar()">${t}<span class="n">${n(k)}</span></span>`).join("");
}
function cardConversa(c, sel, clique) {
  return `<div class="item ${sel ? "sel" : ""} ${c.ativa ? "" : "apagado"}" onclick="${clique}" data-video="${esc(c.rel)}">
    <div class="tela"><img loading="lazy" src="${thumb(c.rel, 3, 260)}"></div>
    <div class="canto"><span class="check">${ic("check")}</span></div>
    <span class="dur">${durTxt(c.dur)}</span>
    <div class="rod"><b>${esc(c.chave)}</b><small>${c.legendas} legenda(s) · ${esc(c.pasta.replace(/^\d - /, ""))}</small></div></div>`;
}
function ligarHover() {
  document.querySelectorAll("[data-video]").forEach(el => {
    let v;
    el.onmouseenter = () => { v = document.createElement("video"); v.muted = true; v.autoplay = true; v.loop = true; v.src = media(el.dataset.video); el.querySelector(".tela").appendChild(v); };
    el.onmouseleave = () => { v?.remove(); v = null; };
  });
}
function sugestoes(conv) {
  const k = S.conversas.find(c => c.rel === conv)?.chave;
  const lista = [...(S.legendas[k] || []), ...(S.legendas._geral || [])];
  return lista.map(l => `<button class="sug" onclick="usarLeg(this)" data-l="${esc(l)}">${esc(l.split("|").join(" / "))}</button>`).join("") || `<div class="dica">Sem sugestões ainda. Cadastre na tela Legendas.</div>`;
}
function usarLeg(b) { C.legenda = linhasLeg(b.dataset.l); $("#legC").value = C.legenda; previa(); }
function sugerir() {
  const k = S.conversas.find(c => c.rel === C.conversa)?.chave;
  const lista = [...(S.legendas[k] || []), ...(S.legendas._geral || [])];
  if (!lista.length) return aviso("Sem legendas cadastradas.");
  const atual = C.legenda.split("\n").join("|");
  const op = lista.filter(l => l !== atual);
  C.legenda = linhasLeg(op[Math.floor(Math.random() * op.length)] || lista[0]);
  $("#legC").value = C.legenda; previa();
}
function escolherCapa(r) { C.capa = r; redesenhar(); }
function addConversa(r) {
  if (!C.conversas.includes(r)) C.conversas.push(r);
  C.conversa = r;
  const k = S.conversas.find(c => c.rel === r)?.chave;
  if (C.legs[r] === undefined) {
    // primeira legenda da conversa; se a tela tinha uma legenda digitada antes de escolher, aproveita
    if (C.legs._ && C.conversas.length === 1) { C.legs[r] = C.legs._; delete C.legs._; }
    else C.legs[r] = S.legendas[k]?.length ? linhasLeg(S.legendas[k][0]) : "";
  }
}
function escolherConversa(r) {
  if (C.conversas.includes(r)) {
    C.conversas = C.conversas.filter(x => x !== r);
    if (C.conversa === r) C.conversa = C.conversas[C.conversas.length - 1] || null;
  } else addConversa(r);
  redesenhar();
}
function focarConversa(r) { C.conversa = r; redesenhar(); }
let tPrev, urlPrev;
function previa() {
  clearTimeout(tPrev);
  if (!C.capa) return;
  tPrev = setTimeout(async () => {
    $("#previaTxt").textContent = "Gerando prévia…";
    let blob; try { blob = await apiBlob("/api/previa", { capa: C.capa, legenda: C.legenda }); } catch { if ($("#previaTxt")) $("#previaTxt").textContent = "Não deu para gerar a prévia agora."; return; }
    if (urlPrev) URL.revokeObjectURL(urlPrev);
    urlPrev = URL.createObjectURL(blob);
    const img = $("#previaImg"); if (!img) return;
    img.src = urlPrev; img.style.display = "block"; $("#previaTxt").textContent = "";
  }, 350);
}

// formulário de música (usado em criar, lote e refazer)
function musicaForm(o, nome) {
  const modos = [["aleatoria", "Aleatória"], ["original", "Original da conversa"], ["arquivo", "Da pasta"], ["nome", "Pelo nome"]];
  const estilos = ["funk", "sertanejo", "outro"];
  return `<div class="seg">${modos.map(([k, t]) => `<button class="${o.musica_modo === k ? "on" : ""}" onclick="${nome}.musica_modo='${k}';${nome}.musica='';redesenhar()">${t}</button>`).join("")}</div>
  <div style="margin-top:12px">
  ${o.musica_modo === "aleatoria" ? `<div class="faixa">${estilos.map(e => `<span class="chip ${o.estilos.includes(e) ? "on" : ""}" onclick="alternaEstilo(${nome},'${e}')">${e}</span>`).join("")}
     <span class="dica">Sorteia entre as músicas ativas desses estilos (${S.musicas.filter(m => m.ativa && o.estilos.includes(m.estilo)).length}).</span></div>` : ""}
  ${o.musica_modo === "original" ? `<div class="dica">Usa a mesma música do vídeo original, no mesmo ponto da conversa.</div>` : ""}
  ${o.musica_modo === "arquivo" ? `<select class="inp" onchange="${nome}.musica=this.value;atualizaRes()"><option value="">Escolha…</option>${S.musicas.map(m => `<option value="${esc(m.rel)}" ${o.musica === m.rel ? "selected" : ""}>${esc(m.nome)} · ${m.estilo}</option>`).join("")}</select>` : ""}
  ${o.musica_modo === "nome" ? `<input class="inp" placeholder="Ex.: MC Ryan SP Tubarão Te Amo" value="${esc(o.musica)}" oninput="${nome}.musica=this.value;atualizaRes()"><div class="dica">Baixa do YouTube na hora de montar e guarda na pasta Músicas.</div>` : ""}
  </div>`;
}
function alternaEstilo(o, e) { o.estilos = o.estilos.includes(e) ? o.estilos.filter(x => x !== e) : [...o.estilos, e]; redesenhar(); }
function resumoMusica(o) {
  if (o.musica_modo === "aleatoria") return "Aleatória · " + (o.estilos.join(", ") || "todas");
  if (o.musica_modo === "original") return "Original da conversa";
  if (o.musica_modo === "arquivo") return S.musicas.find(m => m.rel === o.musica)?.nome || "—";
  return o.musica || "—";
}
function atualizaRes() { const r = $("#resMus"); if (r) r.textContent = resumoMusica(S.rota === "lote" ? L : C); }
function corpoMusica(o) { return { musica_modo: o.musica_modo, musica: o.musica, estilos: o.estilos }; }
async function gerarUm() {
  const n = C.conversas.length;
  const sem = C.conversas.filter(r => !(C.legs[r] || "").trim()).map(r => S.conversas.find(c => c.rel === r)?.chave || nomeArq(r));
  if (sem.length && !await dialogo({ titulo: n > 1 ? `${sem.length} vídeo(s) sem legenda` : "Montar sem legenda?",
    texto: n > 1 ? `As conversas ${sem.join(", ")} estão sem legenda e a intro delas vai sair só com a foto.` : "A intro vai sair só com a foto, sem texto.", ok: "Montar assim" })) return;
  // um pedido por conversa, cada um com a legenda dela
  let ok = 0;
  for (const conv of C.conversas) {
    if (await tentar(() => api("/api/gerar", { capas: [C.capa], conversas: [conv], legenda_modo: "fixa", legenda: C.legs[conv] || "", ...corpoMusica(C) }))) ok++;
  }
  if (!ok) return;
  aviso(ok > 1 ? `${ok} vídeos na fila. Acompanhe em Fila.` : "Vídeo na fila. Acompanhe em Fila.", "ok");
  C.conversas = []; C.conversa = null; C.legs = {}; redesenhar(); atualizar();
}

// ----- lote -----
TELAS.lote = async (so) => {
  if (!so) await carregar("capas", "conversas", "musicas", "legendas");
  if (!L.estilos) L.estilos = [...S.estado.config.estilos];
  const capas = S.capas.filter(c => c.ativa);
  const convs = filtra(S.conversas, c => c.chave).filter(filtroConv);
  const total = L.capas.size * L.conversas.size;
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Criar em lote</h1><p>Cada capa escolhida é montada com cada conversa escolhida. Cada capa ganha sua própria pasta.</p></div></div>
  <div class="passos">
    <div>
      ${passo(1, "Capas", `${L.capas.size} escolhida(s)`, `<div class="faixa" style="margin-bottom:10px"><button class="btn peq" onclick="${capas.map(c => `L.capas.add(${js(c.rel)})`).join(";")};redesenhar()">Marcar todas</button><button class="btn peq fant" onclick="L.capas.clear();redesenhar()">Limpar</button></div>
        <div class="grade peq">${capas.map(c => cardCapa(c, L.capas.has(c.rel), `alterna(L.capas,${js(c.rel)})`)).join("")}</div>`)}
      ${passo(2, "Conversas", `${L.conversas.size} escolhida(s)`, `
        <div class="filtros">${chipsConversa()}<span style="flex:1"></span><button class="btn peq" onclick="${convs.map(c => `L.conversas.add(${js(c.rel)})`).join(";")};redesenhar()">Marcar as visíveis</button><button class="btn peq fant" onclick="L.conversas.clear();redesenhar()">Limpar</button></div>
        <div class="grade peq">${convs.map(c => cardConversa(c, L.conversas.has(c.rel), `alterna(L.conversas,${js(c.rel)})`)).join("")}</div>`)}
      ${passo(3, "Legendas", "", `<div class="seg"><button class="${L.legenda_modo === "auto" ? "on" : ""}" onclick="L.legenda_modo='auto';redesenhar()">Automáticas</button><button class="${L.legenda_modo === "fixa" ? "on" : ""}" onclick="L.legenda_modo='fixa';redesenhar()">A mesma para todos</button></div>
        ${L.legenda_modo === "auto" ? `<div class="dica">Cada conversa usa as legendas cadastradas para ela (uma diferente por capa). Sem legenda cadastrada, usa as gerais.</div>` :
          `<textarea class="inp" style="margin-top:12px" oninput="L.legenda=this.value">${esc(L.legenda)}</textarea>`}`)}
      ${passo(4, "Música", "", musicaForm(L, "L"))}
    </div>
    <div class="lado-fixo"><div class="card"><div class="card-cab"><h3>Resumo</h3></div>
      <div class="resumo">
        <div class="r"><span>Capas</span><b>${L.capas.size}</b></div>
        <div class="r"><span>Conversas</span><b>${L.conversas.size}</b></div>
        <div class="r"><span>Legendas</span><b>${L.legenda_modo === "auto" ? "Automáticas" : "Uma só"}</b></div>
        <div class="r"><span>Música</span><b id="resMus">${esc(resumoMusica(L))}</b></div>
        <div class="r"><span>Ao mesmo tempo</span><b>${S.estado.config.paralelo}</b></div>
        <button class="btn pri" style="width:100%;margin-top:14px;height:42px" onclick="gerarLote()" ${total ? "" : "disabled"}>${ic("camadas")}Montar ${total} vídeo(s)</button>
        <div class="dica">Cada vídeo leva uns 20 a 40 segundos.</div>
      </div></div></div>
  </div>`;
  ligarHover();
};
function alterna(set, r) { set.has(r) ? set.delete(r) : set.add(r); redesenhar(); }
async function gerarLote() {
  const ordem = r => S.conversas.findIndex(c => c.rel === r);
  const r = await tentar(() => api("/api/gerar", { capas: [...L.capas], conversas: [...L.conversas].sort((a, b) => ordem(a) - ordem(b)), legenda_modo: L.legenda_modo, legenda: L.legenda, ...corpoMusica(L) }));
  if (r) { aviso(`${r.n} vídeo(s) na fila.`, "ok"); atualizar(); ir("fila"); }
}

// ----- fila -----
TELAS.fila = async () => {
  const f = [...S.estado.fila].reverse();
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Fila</h1><p>O que está sendo montado agora e o que já terminou.</p></div>
    <div class="acoes"><button class="btn" onclick="tentar(()=>api('/api/fila/limpar',{})).then(atualizar)">${ic("check")}Limpar concluídos</button></div></div>
  <div class="card">${f.length ? `<table><tr><th>Trabalho</th><th>Situação</th><th>Etapa</th><th>Progresso</th><th></th></tr>
    ${f.map(t => `<tr><td><b>${esc(t.titulo)}</b>${t.legenda ? `<div class="dica" style="margin:2px 0 0">${esc(t.legenda.split("|").join(" / "))}</div>` : ""}${t.erro ? `<div class="dica" style="color:#fca5a5">${esc(t.erro)}</div>` : ""}</td>
      <td><span class="st ${t.status}">${{ fila: "Na fila", rodando: "Montando", ok: "Pronto", erro: "Erro", cancelado: "Cancelado" }[t.status]}</span></td>
      <td class="dica">${esc(t.etapa)}</td><td><div class="barra"><i style="width:${t.progresso}%"></i></div></td>
      <td style="text-align:right">${t.status === "ok" && t.saida_rel ? `<button class="btn peq" onclick="abrirVideo(${js(t.saida_rel)})">${ic("play")}Ver</button>` : ""}
        ${["fila", "rodando"].includes(t.status) ? `<button class="btn peq perigo" onclick="tentar(()=>api('/api/fila/cancelar',{id:${t.id}})).then(atualizar)">${ic("x")}Cancelar</button>` : ""}</td></tr>`).join("")}</table>`
    : `<div class="vazio">${ic("fila")}Nada na fila. Crie um vídeo ou um lote.</div>`}</div>`;
};

// ----- vídeos prontos -----
let filtroP = "", marcaP = "", legLote = "nova", ordemP = false;
const SEL = new Set();
TELAS.prontos = async (so) => {
  if (!so) await carregar("videos", "musicas", "capas", "conversas");
  const pastas = [...new Set(S.videos.map(v => v.pasta))].sort();
  const job = trabalhosVideo(), recente = v => v.refeito && Date.now() / 1000 - v.refeito < 86400;
  const nRefazendo = S.videos.filter(v => job[v.rel]).length, nRefeitos = S.videos.filter(recente).length;
  if (marcaP === "refazendo" && !nRefazendo) marcaP = nRefeitos ? "refeito" : "";
  const passa = v => !marcaP || (marcaP === "sem" ? !v.marca : marcaP === "refazendo" ? job[v.rel] : marcaP === "refeito" ? recente(v) : v.marca === marcaP);
  let vs = S.videos.filter(v => (!filtroP || v.pasta === (filtroP === "__soltos" ? "" : filtroP)) && passa(v));
  if (marcaP === "refeito") vs = [...vs].sort((a, b) => b.refeito - a.refeito);
  vs = filtra(vs, v => v.nome + v.pasta + v.legenda + v.musica);
  const temOrdem = S.videos.some(v => v.ordem);
  if (!temOrdem) ordemP = false;
  if (ordemP) vs = [...vs].sort((a, b) => (a.ordem || 1e9) - (b.ordem || 1e9));
  S.listaAtual = vs.map(v => v.rel);
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Vídeos prontos</h1><p>Clique para assistir, aprovar, trocar legenda ou música e refazer.${ordemP ? " Mostrando na ordem de postar: poste do #1 em diante." : ""}</p></div>
    <div class="acoes"><button class="btn pri" onclick="embaralhar()" title="Monta a melhor ordem para postar">${ic("embaralhar")}Embaralhar para postar</button>
      <button class="btn" onclick="tentar(()=>api('/api/abrir',{rel:S.estado.perfil.prontos}))">${ic("abrir")}Abrir pasta</button></div></div>
  <div class="filtros">
    <span class="chip ${!filtroP ? "on" : ""}" onclick="filtroP='';redesenhar()">Todas<span class="n">${S.videos.length}</span></span>
    ${pastas.map(p => `<span class="chip ${filtroP === (p || "__soltos") ? "on" : ""}" onclick="filtroP=${js(p || "__soltos")};redesenhar()">${esc(p || "Soltos")}<span class="n">${S.videos.filter(v => v.pasta === p).length}</span></span>`).join("")}
  </div>
  <div class="filtros">
    <span class="rot">Mostrar</span>
    ${temOrdem ? `<span class="chip ${ordemP ? "on" : ""}" onclick="ordemP=!ordemP;redesenhar()">${ic("embaralhar")}Ordem de postar</span>` : ""}
    ${nRefazendo ? `<span class="chip ${marcaP === "refazendo" ? "on" : ""}" onclick="marcaP='refazendo';redesenhar()">${ic("refazer")}Refazendo<span class="n">${nRefazendo}</span></span>` : ""}
    ${nRefeitos ? `<span class="chip ${marcaP === "refeito" ? "on" : ""}" onclick="marcaP='refeito';redesenhar()">${ic("check")}Refeitos (24 h)<span class="n">${nRefeitos}</span></span>` : ""}
    ${[["", "Qualquer"], ["bom", "Aprovados"], ["ruim", "Reprovados"], ["sem", "Sem marca"]].map(([k, t]) => `<span class="chip ${marcaP === k ? "on" : ""}" onclick="marcaP='${k}';redesenhar()">${t}</span>`).join("")}
  </div>
  ${faixaTrabalho(job)}
  <div class="barra-sel ${SEL.size ? "on" : ""}">
    <span class="sel-n">${SEL.size ? `<b>${SEL.size}</b> selecionado(s)` : "Clique no círculo dos vídeos para selecionar"}</span>
    <button class="btn peq" onclick="selTodos()">${ic("check")}Selecionar ${vs.length} desta tela</button>
    ${SEL.size ? `<button class="btn peq fant" onclick="SEL.clear();redesenhar()">${ic("x")}Limpar</button>` : ""}
    <span style="flex:1"></span>
    ${SEL.size ? `<button class="btn perigo" onclick="apagarSel()">${ic("lixo")}Apagar ${SEL.size}</button>
    <button class="btn" onclick="postar([...SEL],true)">${ic("ok")}Já postei ${SEL.size}</button>
    <button class="btn pri" onclick="separar([...SEL],true).then(()=>ir('separar'))">${ic("baixar")}Mudar ${SEL.size} para Para postar</button>` : ""}
  </div>
  <div class="grade">${vs.map(v => `
    <div class="item ${SEL.has(v.rel) ? "sel" : ""} ${job[v.rel] ? "trabalhando" : ""}" onclick="abrirVideo(${js(v.rel)})"><div class="tela"><img loading="lazy" src="${thumb(v.rel, 1.2, 320, v.criado)}">
      ${job[v.rel] ? `<div class="faixa-job"><span>${job[v.rel].status === "fila" ? "Na fila para refazer" : `${esc(job[v.rel].etapa)} · ${job[v.rel].progresso}%`}</span><i style="width:${job[v.rel].progresso}%"></i></div>` : ""}</div>
      <span class="marcador" title="Selecionar" onclick="event.stopPropagation();selUm(${js(v.rel)})">${ic("check")}</span>
      <span class="apagar-card" title="Apagar este vídeo" onclick="event.stopPropagation();removerVideo(${js(v.rel)})">${ic("lixo")}</span>
      ${ordemP && v.ordem ? `<span class="num-ordem">#${v.ordem}</span>` : ""}
      <div class="canto">${v.separado ? `<span class="etiq bom">Para postar</span>` : ""}${recente(v) && !job[v.rel] ? `<span class="etiq azul">Refeito ${horaTxt(v.refeito)}</span>` : ""}${v.marca ? `<span class="etiq ${v.marca}">${v.marca === "bom" ? "Aprovado" : "Reprovado"}</span>` : ""}</div>
      <span class="dur">${durTxt(v.dur)}</span>
      <div class="rod"><b>${esc(v.nome)}</b><small>${esc(v.pasta || "soltos")} · ${esc(nomeArq(v.musica || "") || "—")}</small></div></div>`).join("") || `<div class="vazio">${ic("filme")}Nenhum vídeo com esse filtro.</div>`}</div>`;
};

async function embaralhar() {
  const tinha = S.videos.some(v => v.ordem);
  if (tinha && !await dialogo({ titulo: "Embaralhar de novo?", texto: "A ordem de postar atual será trocada por uma nova.", ok: "Embaralhar" })) return;
  const r = await tentar(() => api("/api/videos/embaralhar", {}));
  if (!r) return;
  aviso(`Ordem de postar pronta: ${r.n} vídeo(s). Reprovados ficaram de fora.`, "ok");
  ordemP = true; filtroP = ""; marcaP = ""; await carregar("videos"); redesenhar();
}
async function apagarSel() {
  const n = SEL.size;
  if (!await dialogo({ titulo: `Apagar ${n} vídeo(s)?`, texto: "Eles saem dos prontos e vão para _arquivo/descartados/prontos (dá para recuperar).", ok: `Apagar ${n}`, perigo: true })) return;
  const r = await tentar(() => api("/api/videos/remover_lote", { rels: [...SEL] }));
  if (!r) return;
  aviso(`${r.n} vídeo(s) apagado(s).`, "ok");
  SEL.clear(); await carregar("videos"); redesenhar(); atualizar();
}
function selUm(r) { SEL.has(r) ? SEL.delete(r) : SEL.add(r); redesenhar(); }
function selTodos() { (S.listaAtual || []).forEach(r => SEL.add(r)); redesenhar(); }
async function refazerSel() {
  const n = SEL.size;
  if (!await dialogo({ titulo: `Refazer ${n} vídeo(s) no formato novo?`, ok: `Refazer ${n}`,
    texto: `Com o gancho final${legLote === "nova" ? " e uma legenda nova do banco" : ", mantendo a legenda atual"}. Capa, conversa e música continuam as mesmas. O vídeo novo substitui o atual no mesmo lugar e a marca de aprovado/reprovado é zerada. Eles vão para a aba Para postar.` })) return;
  const r = await tentar(() => api("/api/videos/refazer_lote", { rels: [...SEL], legenda: legLote }));
  if (!r) return;
  aviso(`${r.n} vídeo(s) na fila para refazer. Eles ficam marcados aqui e eu aviso quando terminar.` + (r.pulados.length ? ` Pulados: ${r.pulados.join(", ")}` : ""), "ok", 6000);
  SEL.clear(); marcaP = ""; await atualizar(); ir("separar");
}
async function abrirVideo(r) {
  if (!S.videos.length || !S.videos.find(v => v.rel === r)) await carregar("videos");
  if (!S.musicas.length) await carregar("musicas");
  const v = S.videos.find(x => x.rel === r);
  if (!v) return aviso("Vídeo não encontrado.", "erro");
  const R = { musica_modo: v.musica === "original" ? "original" : "arquivo", musica: v.musica === "original" ? "" : v.musica, estilos: [...S.estado.config.estilos] };
  window.R = R;
  const lista = S.listaAtual || [];
  const i = lista.indexOf(r);
  modal(`<div class="modal">
    <video src="${media(v.rel)}?v=${Math.round(v.criado)}" controls autoplay></video>
    <div class="info">
      <div class="faixa"><h2 style="flex:1">${esc(v.nome)}</h2>
        ${i > 0 ? `<button class="btn peq fant" onclick="abrirVideo(${js(lista[i - 1])})">${ic("esq")}</button>` : ""}
        ${i >= 0 && i < lista.length - 1 ? `<button class="btn peq fant" onclick="abrirVideo(${js(lista[i + 1])})">${ic("seta")}</button>` : ""}
        <button class="btn peq fant" onclick="fecharModal()">${ic("x")}</button></div>
      <div class="dica" style="margin:0">${esc(v.pasta || "soltos")} · ${durTxt(v.dur)} · ${v.mb} MB</div>
      <div class="dupla">
        <button class="btn bom ${v.marca === "bom" ? "on" : ""}" onclick="marcar(${js(v.rel)},'bom')">${ic("estrela")}Aprovar</button>
        <button class="btn ruim ${v.marca === "ruim" ? "on" : ""}" onclick="marcar(${js(v.rel)},'ruim')">${ic("x")}Reprovar</button>
      </div>
      <label class="campo"><span>Nota</span><input class="inp" value="${esc(v.nota)}" placeholder="Ex.: trocar música" onchange="api('/api/videos/marcar',{rel:${js(v.rel)},nota:this.value});S.videos.find(x=>x.rel===${js(v.rel)}).nota=this.value"></label>
      ${v.capa ? `
      <div class="card" style="padding:12px">
        <div class="dica" style="margin:0 0 8px">Montado com: <b>${esc(S.capas.find(c => c.rel === v.capa)?.nome || nomeArq(v.capa))}</b> + conversa <b>${esc(S.conversas.find(c => c.rel === v.conversa)?.chave || nomeArq(v.conversa))}</b></div>
        <label class="campo"><span>Legenda</span><textarea class="inp" id="refLeg">${esc(linhasLeg(v.legenda))}</textarea></label>
        <label class="campo"><span>Música</span><div id="refMus">${musicaRef(R)}</div></label>
        <button class="btn pri" style="width:100%" onclick="refazer(${js(v.rel)})">${ic("refazer")}Refazer com essas mudanças</button>
      </div>` : `<div class="dica">Esse vídeo foi feito fora do app, então não dá para refazer daqui.</div>`}
      <label class="campo"><span>Legenda do post</span><textarea class="inp" id="postTxt" style="min-height:110px">${esc(textoPost(v))}</textarea></label>
      <button class="btn" onclick="navigator.clipboard.writeText($('#postTxt').value);aviso('Legenda copiada.','ok')">${ic("check")}Copiar legenda do post</button>
      <div class="dupla">
        <button class="btn" onclick="tentar(()=>api('/api/abrir',{rel:${js(v.rel)}}))">${ic("abrir")}Mostrar na pasta</button>
        <button class="btn perigo" onclick="removerVideo(${js(v.rel)})">${ic("lixo")}Remover</button>
      </div>
      ${v.postado ? `<button class="btn" onclick="postar([${js(v.rel)}],false)">${ic("refazer")}Voltar para os prontos</button>`
        : `<div class="dupla"><button class="btn" onclick="separar([${js(v.rel)}],${!v.separado})">${ic("baixar")}${v.separado ? "Tirar de Para postar" : "Separar para postar"}</button>
           <button class="btn pri" onclick="postar([${js(v.rel)}],true)">${ic("ok")}Já postei este</button></div>`}
    </div></div>`);
}
function textoPost(v) {
  const c = S.estado.config, g = (v.legenda || "").split("|").join(" ");
  const corpo = (c.post_texto || "").replace(/\{gancho\}/g, g);
  return [corpo, c.post_hashtags || ""].filter(x => x.trim()).join("\n\n");
}
function musicaRef(R) {
  return `<select class="inp" onchange="R.musica=this.value==='original'?'':this.value;R.musica_modo=this.value==='original'?'original':'arquivo'">
    <option value="original" ${R.musica_modo === "original" ? "selected" : ""}>Original da conversa</option>
    ${["funk", "sertanejo", "outro"].map(e => `<optgroup label="${e}">${S.musicas.filter(m => m.estilo === e).map(m => `<option value="${esc(m.rel)}" ${R.musica === m.rel ? "selected" : ""}>${esc(m.nome)}</option>`).join("")}</optgroup>`).join("")}
  </select>`;
}
async function marcar(r, m) {
  const v = S.videos.find(x => x.rel === r);
  v.marca = v.marca === m ? "" : m;
  await api("/api/videos/marcar", { rel: r, marca: v.marca });
  document.querySelector(".btn.bom")?.classList.toggle("on", v.marca === "bom");
  document.querySelector(".btn.ruim")?.classList.toggle("on", v.marca === "ruim");
  atualizar();
}
async function refazer(r) {
  const R = window.R;
  const ok = await tentar(() => api("/api/videos/refazer", { rel: r, legenda: $("#refLeg").value, musica: R.musica_modo === "original" ? "original" : R.musica }), "Refazendo. O vídeo novo substitui este quando ficar pronto.");
  if (ok) { fecharModal(); atualizar(); }
}
async function removerVideo(r) {
  if (!await dialogo({ titulo: "Apagar este vídeo?", texto: `${nomeArq(r)} sai dos prontos e vai para _arquivo/descartados/prontos (dá para recuperar).`, ok: "Apagar", perigo: true })) return;
  if (!await tentar(() => api("/api/videos/remover", { rel: r }), "Vídeo removido.")) return;
  fecharModal(); SEL.delete(r); S.videos = S.videos.filter(v => v.rel !== r); atualizar(); if (S.rota === "prontos") redesenhar();
}

// trabalhos de video em andamento, por video de saida
function trabalhosVideo() {
  const m = {};
  for (const t of S.estado?.fila || []) if (t.saida_rel && ["fila", "rodando"].includes(t.status)) m[t.saida_rel] = t;
  return m;
}
const horaTxt = t => new Date(t * 1000).toLocaleTimeString("pt-BR", { hour: "2-digit", minute: "2-digit" });
function faixaTrabalho(job) {
  const ts = Object.values(job); if (!ts.length) return "";
  const rod = ts.filter(t => t.status === "rodando").length;
  const pc = Math.round(ts.reduce((s, t) => s + t.progresso, 0) / ts.length);
  return `<div class="faixa-trab">${ic("refazer", "gira")}<b>Refazendo ${ts.length} vídeo(s)</b><span>${rod} montando agora · ${ts.length - rod} esperando</span>
    <div class="barra"><i style="width:${pc}%"></i></div><a onclick="ir('fila')">Ver fila</a></div>`;
}

// ----- para postar (separados) -----
async function separar(rels, sim) {
  const r = await tentar(() => api("/api/separados/marcar", { rels, separado: sim }));
  if (!r) return;
  aviso(sim ? `${r.n} vídeo(s) separado(s) em Para postar.` : `${r.n} vídeo(s) tirado(s) de Para postar.`, "ok");
  rels.forEach(x => SEL.delete(x)); fecharModal();
  await TELAS[S.rota](); atualizar();
}
TELAS.separar = async (so) => {
  if (!so) await carregar("videos", "capas", "conversas", "musicas");
  const job = trabalhosVideo();
  let vs = S.videos.filter(v => v.separado).sort((a, b) => (a.ordem || 1e9) - (b.ordem || 1e9) || a.separado - b.separado);
  vs = filtra(vs, v => v.nome + v.pasta + v.legenda);
  S.listaAtual = vs.map(v => v.rel);
  const conta = S.estado.perfil.nome, pasta = `Para postar/${conta}`;
  const esperando = vs.filter(v => job[v.rel]).length;
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Para postar · ${esc(conta)}</h1><p>Só os vídeos que você escolheu. Quando estiverem prontos, clique em <b>Atualizar pasta</b>: a pasta <b>${esc(pasta)}</b> fica só com eles, numerados na ordem, com a legenda do post.</p></div>
    <div class="acoes">
      <button class="btn pri" ${!vs.length || esperando ? "disabled" : ""} onclick="atualizarPasta()" title="${esperando ? "Espere terminar de refazer" : ""}">${ic("refazer")}Atualizar pasta</button>
      <button class="btn" onclick="abrirPastaPostar()">${ic("abrir")}Abrir pasta</button>
      ${vs.length ? `<button class="btn" onclick="jaPosteiTodos()">${ic("ok")}Já postei todos</button>` : ""}</div></div>
  ${faixaTrabalho(Object.fromEntries(Object.entries(job).filter(([r]) => vs.some(v => v.rel === r))))}
  <div class="grade">${vs.map((v, i) => `
    <div class="item ${job[v.rel] ? "trabalhando" : ""}" onclick="abrirVideo(${js(v.rel)})"><div class="tela"><img loading="lazy" src="${thumb(v.rel, 1.2, 320, v.criado)}">
      ${job[v.rel] ? `<div class="faixa-job"><span>${job[v.rel].status === "fila" ? "Na fila para refazer" : `${esc(job[v.rel].etapa)} · ${job[v.rel].progresso}%`}</span><i style="width:${job[v.rel].progresso}%"></i></div>` : ""}</div>
      <span class="num-ordem">#${i + 1}</span>
      <span class="apagar-card alto" title="Tirar de Para postar" onclick="event.stopPropagation();separar([${js(v.rel)}],false)">${ic("x")}</span>
      <div class="canto">${job[v.rel] ? "" : `<span class="etiq bom">Pronto</span>`}</div>
      <span class="dur">${durTxt(v.dur)}</span>
      <div class="rod"><b>${esc(v.nome)}</b><small>${esc(v.pasta || "soltos")} · ${esc(nomeArq(v.musica || "") || "—")}</small></div></div>`).join("") ||
      `<div class="vazio">${ic("baixar")}Nenhum vídeo separado. Em Vídeos prontos, selecione e clique em "Refazer no formato novo" ou "Separar para postar".</div>`}</div>`;
};
async function atualizarPasta() {
  const r = await tentar(() => api("/api/separados/pasta", {}));
  if (!r) return;
  aviso(`Pasta atualizada: ${r.n} vídeo(s) em ${r.pasta}.` + (r.antigos ? ` Os ${r.antigos} arquivo(s) que estavam lá foram para _arquivo/para postar antigos.` : ""), "ok", 8000);
  await atualizar();
  tentar(() => api("/api/abrir", { rel: r.pasta }));
}
async function abrirPastaPostar() {
  if (!S.estado.pasta_postar) return aviso("A pasta ainda não existe. Clique em Atualizar pasta primeiro.", "erro");
  tentar(() => api("/api/abrir", { rel: S.estado.pasta_postar }));
}
async function jaPosteiTodos() {
  const vs = S.videos.filter(v => v.separado);
  if (!await dialogo({ titulo: `Já postou os ${vs.length}?`, texto: "Eles saem de Para postar e dos prontos e vão para a aba Postados.", ok: "Já postei" })) return;
  postar(vs.map(v => v.rel), true);
}

// ----- postados -----
async function postar(rels, sim) {
  const r = await tentar(() => api("/api/videos/postar", { rels, postado: sim }));
  if (!r) return;
  aviso(sim ? `${r.n} vídeo(s) foram para Postados.` : `${r.n} vídeo(s) voltaram para os prontos.`, "ok");
  rels.forEach(x => SEL.delete(x)); fecharModal();
  await TELAS[S.rota](); atualizar();
}
const contaAtual = () => S.estado?.perfil?.nome || "";
let contaP = "";
TELAS.postados = async (so) => {
  if (!so) S.videos = await api("/api/postados");
  contaP = contaAtual();
  let vs = [...S.videos].filter(v => v.conta === contaP).sort((a, b) => (b.postado || 0) - (a.postado || 0));
  vs = filtra(vs, v => v.nome + v.pasta + v.legenda + v.musica);
  S.listaAtual = vs.map(v => v.rel);
  const dia = t => new Date(t * 1000).toLocaleDateString("pt-BR");
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Postados</h1> <p>Vídeos que @${esc(contaP)} já postou. Eles ficam fora dos prontos (e do embaralhar) até você devolver.</p></div>
    <div class="acoes">${vs.length ? `<button class="btn" onclick="devolverTodos()">${ic("refazer")}Devolver todos para os prontos</button>` : ""}</div></div>
  <div class="grade">${vs.map(v => `
    <div class="item" onclick="abrirVideo(${js(v.rel)})"><div class="tela"><img loading="lazy" src="${thumb(v.rel, 1.2, 320)}"></div>
      <div class="canto"><span class="etiq bom">Postado ${dia(v.postado)}</span></div>
      <span class="dur">${durTxt(v.dur)}</span>
      <div class="rod"><b>${esc(v.nome)}</b><small>${esc(v.conta)} · ${esc(v.pasta || "soltos")}</small></div></div>`).join("") || `<div class="vazio">${ic("ok")}Nenhum vídeo postado ainda. Abra um vídeo pronto e clique em "Já postei este".</div>`}</div>`;
};
async function devolverTodos() {
  const vs = S.videos.filter(v => v.conta === contaP);
  if (!await dialogo({ titulo: "Devolver para os prontos?", texto: `Os ${vs.length} vídeo(s) postados${contaP ? " de " + contaP : ""} voltam para os prontos e entram de novo no embaralhar.`, ok: "Devolver" })) return;
  postar(vs.map(v => v.rel), false);
}

// ----- agendados (Instagram, pelo Meta Business Suite) -----
// Lê _sistema/agendamentos.json a cada abertura: outra sessão do Claude escreve nele enquanto agenda.
const AG = { lista: [], conta: "", status: "" };
const AG_ST = { agendado: ["azul", "relogio", "Agendado"], postado: ["bom", "ok", "Postado"], erro: ["ruim", "alerta", "Erro"] };
function diaAg(d) {
  if (!d) return "Sem data";
  const hoje = new Date(), dt = new Date(d + "T12:00:00");
  const iso = x => `${x.getFullYear()}-${String(x.getMonth() + 1).padStart(2, "0")}-${String(x.getDate()).padStart(2, "0")}`;
  const amanha = new Date(hoje); amanha.setDate(hoje.getDate() + 1);
  const ontem = new Date(hoje); ontem.setDate(hoje.getDate() - 1);
  const pre = d === iso(hoje) ? "Hoje · " : d === iso(amanha) ? "Amanhã · " : d === iso(ontem) ? "Ontem · " : "";
  if (isNaN(dt)) return esc(d);
  return pre + dt.toLocaleDateString("pt-BR", { weekday: "long", day: "2-digit", month: "2-digit" });
}
const legCurta = l => (l || "").split("\n").map(x => x.trim()).filter(x => x && !x.startsWith("#")).join(" ") || (l || "").trim();
// novidades: item novo ou que mudou de status desde a última vez que a aba foi aberta (fica no localStorage)
const agChave = a => [a.conta, a.arquivo, a.data, a.hora].join("|");
const agLer = k => { try { return JSON.parse(localStorage[k] || "null"); } catch { return null; } };
function agNovos() {
  const visto = agLer("agVisto"); if (!visto) return 0;
  return (S.estado?.agendados || []).filter(a => a.conta === contaAtual() && visto[agChave(a)] !== a.status).length;
}
function agMarcarVisto() {
  localStorage.agVisto = JSON.stringify(Object.fromEntries((S.estado?.agendados || []).map(a => [agChave(a), a.status])));
}
function agAvisar() {
  const ag = S.estado?.agendados; if (!ag) return;
  let ja = agLer("agAvisados");
  if (!ja) { ja = ag.filter(a => a.status === "postado").map(agChave); localStorage.agAvisados = JSON.stringify(ja); }
  if (!agLer("agVisto")) agMarcarVisto();
  const novos = ag.filter(a => a.status === "postado" && !ja.includes(agChave(a)));
  if (!novos.length) return;
  const porConta = {};
  novos.forEach(a => (porConta[a.conta] = porConta[a.conta] || []).push(a.hora));
  Object.entries(porConta).forEach(([c, hs]) => aviso(`Instagram @${c}: ${hs.length === 1 ? `o reel das ${hs[0]} foi postado` : `${hs.length} reels postados (${hs.sort().join(", ")})`}. Marquei como postado no app.`, "ok", 9000));
  localStorage.agAvisados = JSON.stringify([...ja, ...novos.map(agChave)].slice(-500));
  if (S.rota === "agendados") TELAS.agendados();
}
TELAS.agendados = async (so) => {
  if (!so) { AG.lista = await api("/api/agendados"); agMarcarVisto(); menu(); }
  AG.conta = contaAtual();
  const contas = [AG.conta];
  let vs = AG.lista.filter(a => a.conta === AG.conta && (!AG.status || a.status === AG.status));
  vs = filtra(vs, a => a.arquivo + a.legenda + a.conta + a.obs);
  const nSt = s => AG.lista.filter(a => a.conta === AG.conta && a.status === s).length;
  const linha = a => {
    const [cls, ico, txt] = AG_ST[a.status] || ["", "info", a.status];
    return `<div class="linha" style="cursor:pointer" title="${esc(a.legenda)}" onclick="abrirAgendado(${a.i})">
      <b class="ag-hora">${esc(a.hora || "--:--")}</b>
      ${a.rel ? `<img class="mini" loading="lazy" src="${thumb(a.rel, 1.2, 120)}">` : `<div class="mini ag-sem">${ic("filme")}</div>`}
      <div class="meio"><b>${esc(a.arquivo.replace(/\.mp4$/i, ""))}</b><small>${esc(legCurta(a.legenda))}${a.obs ? ` · <span class="ag-obs">${esc(a.obs)}</span>` : ""}</small></div>
      <span class="etiq ${cls}">${ic(ico)}${txt}</span></div>`;
  };
  const blocos = contas.filter(c => vs.some(a => a.conta === c)).map(c => {
    const daConta = vs.filter(a => a.conta === c);
    const dias = [...new Set(daConta.map(a => a.data || ""))].sort();
    return `<div class="ag-conta"><h2>${ic("calendario")}@${esc(c)}<span class="n">${daConta.length} post(s)</span></h2>
      ${dias.map(d => {
        const doDia = daConta.filter(a => (a.data || "") === d).sort((x, y) => String(x.hora).localeCompare(String(y.hora)));
        return `<div class="card ag-dia"><div class="card-cab"><h3>${diaAg(d)}</h3><span class="lnk" style="cursor:default">${doDia.length} reel(s)</span></div>${doDia.map(linha).join("")}</div>`;
      }).join("")}</div>`;
  }).join("");
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Agendados</h1><p>Reels de @${esc(AG.conta)} agendados no Instagram pelo Meta Business Suite, por dia. Passou do horário, conta como postado.</p></div>
    <div class="acoes"><button class="btn" onclick="TELAS.agendados()">${ic("refazer")}Atualizar</button></div></div>
  <div id="autoCard">${autoCard()}</div>
  <div class="filtros">
    ${["agendado", "postado", "erro"].map(s => `<span class="chip ${AG.status === s ? "on" : ""}" onclick="AG.status=AG.status===${js(s)}?'':${js(s)};redesenhar()">${AG_ST[s][2]}<span class="n">${nSt(s)}</span></span>`).join("")}
  </div>
  ${blocos || `<div class="vazio">${ic("calendario")}${AG.lista.some(a => a.conta === AG.conta) ? "Nada com esse filtro." : "Nenhum post agendado ainda nesta conta. Quando o Claude agendar reels no Meta Business Suite, eles aparecem aqui."}</div>`}`;
};
// ----- automações (tarefas agendadas do Claude, em _sistema/automacoes.json) -----
const AUTO_ST = { ok: ["bom", "OK"], erro: ["ruim", "Erro"], rodando: ["amar", "Rodando"], "nunca rodou": ["", "Nunca rodou"] };
const AUTO_ATRASO = 26 * 3600 * 1000;
function autoProxima(t) {
  if (t.resultado === "rodando") return "rodando agora";
  const [h, m] = String(t.horario || "").split(":").map(Number);
  if (isNaN(h)) return "—";
  const agora = new Date(), prox = new Date(); prox.setHours(h, m || 0, 0, 0);
  const hm = `${String(h).padStart(2, "0")}:${String(m || 0).padStart(2, "0")}`;
  return prox > agora ? `hoje ${hm}` : `amanhã ${hm}`;
}
const autoQuando = t => t.ultima_execucao ? new Date(t.ultima_execucao) : null;
const autoAtrasada = t => { const d = autoQuando(t); return !!d && !isNaN(d) && Date.now() - d > AUTO_ATRASO && t.resultado !== "rodando"; };
function autoProblemas() {
  return (S.estado?.automacoes || []).filter(t => t.resultado === "erro" || autoAtrasada(t));
}
function autoCard() {
  const ts = S.estado?.automacoes || [];
  if (!ts.length) return "";
  return `<div class="card auto-card"><div class="card-cab"><h3>${ic("relogio")}Automações</h3><span class="lnk" style="cursor:default">Rodam sozinhas com o app do Claude aberto e o PC ligado</span></div>
    ${ts.map(t => {
      const [cls, txt] = AUTO_ST[t.resultado] || ["", t.resultado || "—"];
      const d = autoQuando(t);
      const ult = d && !isNaN(d) ? `${ha(d / 1000)} · ${d.toLocaleString("pt-BR", { day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit" })}` : "nunca";
      return `<div class="linha auto-linha">
        <b class="ag-hora">${esc(t.horario || "")}</b>
        <div class="meio"><b>${esc(t.titulo || t.id)} <small class="auto-dias">${esc(t.dias || "")}</small></b><small>${esc(t.o_que_faz || "")}</small></div>
        <div class="auto-tempo"><span>Próxima: <b>${esc(autoProxima(t))}</b></span><span class="${autoAtrasada(t) ? "auto-atraso" : ""}">Última: ${esc(ult)}</span></div>
        <span class="etiq ${cls}" style="cursor:${t.detalhe ? "pointer" : "default"}" title="${esc(t.detalhe || "Sem detalhe")}" onclick="${t.detalhe ? `dialogo({titulo:${js(t.titulo || t.id)},texto:${js(t.detalhe)},ok:'Fechar'})` : ""}">${txt}</span>
      </div>`;
    }).join("")}</div>`;
}
let autoChave = "";
function autoAlertaFechar() { localStorage.autoAlertaFechado = autoChave; autoAlerta(); }
function autoAlerta() {
  const el = $("#alertaAuto"); if (!el) return;
  const ps = autoProblemas();
  const chave = autoChave = ps.map(t => t.id + (t.resultado || "")).join("|");
  const h = ps.length && localStorage.autoAlertaFechado !== chave ? `<div class="auto-alerta">${ic("alerta")}<div><b>${ps.length === 1 ? "Uma automação falhou" : `${ps.length} automações falharam`}</b>
    ${ps.map(t => `<span>${esc(t.titulo || t.id)}: ${t.resultado === "erro" ? `deu erro${t.detalhe ? " (" + esc(t.detalhe) + ")" : ""}` : `não roda há mais de 26 h (última ${esc(ha(autoQuando(t) / 1000).toLowerCase())})`}</span>`).join("")}
    <small>Para as automações rodarem, o app do Claude precisa ficar aberto e o PC ligado.</small></div>
    <a onclick="ir('agendados')">Ver automações</a>
    <button class="toast-x" title="Fechar (volta se aparecer outro problema)" aria-label="Fechar alerta" onclick="autoAlertaFechar()"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>` : "";
  if (el.innerHTML !== h) el.innerHTML = h;
}

function abrirAgendado(i) {
  const a = AG.lista.find(x => x.i === i); if (!a) return;
  const [cls, ico, txt] = AG_ST[a.status] || ["", "info", a.status];
  modal(`<div class="modal">
    ${a.rel ? `<video src="${media(a.rel)}" controls autoplay></video>` : `<div class="vazio" style="align-self:center">${ic("filme")}O arquivo não está mais na pasta.</div>`}
    <div class="info">
      <div class="faixa"><h2 style="flex:1">${esc(a.arquivo.replace(/\.mp4$/i, ""))}</h2><button class="btn peq fant" onclick="fecharModal()">${ic("x")}</button></div>
      <div class="dica" style="margin:0">@${esc(a.conta)} · ${diaAg(a.data)} às ${esc(a.hora)}</div>
      <div><span class="etiq ${cls}">${ic(ico)}${txt}</span></div>
      ${a.obs ? `<div class="dica" style="margin:0"><b>Obs.:</b> ${esc(a.obs)}</div>` : ""}
      <label class="campo"><span>Legenda do post</span><textarea class="inp" id="agTxt" style="min-height:140px" readonly>${esc(a.legenda)}</textarea></label>
      <button class="btn" onclick="navigator.clipboard.writeText($('#agTxt').value);aviso('Legenda copiada.','ok')">${ic("check")}Copiar legenda</button>
      ${a.rel ? `<button class="btn" onclick="tentar(()=>api('/api/abrir',{rel:${js(a.rel)}}))">${ic("abrir")}Mostrar na pasta</button>` : ""}
      ${a.criado_em ? `<div class="dica" style="margin:0">Agendado em ${esc(new Date(a.criado_em).toLocaleString("pt-BR"))}</div>` : ""}
    </div></div>`);
}

// ----- conversas -----
// ----- contas: cada uma abre o Instagram num Chrome só dela (login separado) -----
// ----- modelos: Pinterest dentro do app (login fica salvo na sessão persist:pinterest) -----
TELAS.modelos = async () => {
  $("#tela").innerHTML = "";
  mdCapasLigar(); mdCapasTick();
  if ($("#mdWeb wv, #mdWeb webview")) return;
  if (!window.estudio && !navigator.userAgent.includes("Electron")) {
    $("#mdWeb").innerHTML = `<div class="vazio" style="padding:40px">O Pinterest só aparece aqui dentro abrindo pelo app FIDE Stu. <a href="https://br.pinterest.com" target="_blank">Abrir no navegador</a></div>`; return;
  }
  const w = document.createElement("webview");
  w.setAttribute("partition", "persist:pinterest");
  w.setAttribute("allowpopups", "");
  w.setAttribute("useragent", navigator.userAgent.replace(/\s*Electron\/\S+/, "").replace(/\s*fide-stu\/\S+/i, ""));
  w.src = "https://br.pinterest.com/";
  $("#mdWeb").appendChild(w);
};
// Painel da direita: perfil -> foto da modelo -> botão Gerar capas -> status ao vivo -> capas prontas
const CP = { perfil: "", foto: null, timer: 0, st: {}, lista: { ref: "", capas: [] }, perfilGerando: "" };
const MOTORES = { gemini: "Gemini", gpt: "ChatGPT" };
function mdTempo(seg) { seg = Math.max(0, Math.round(seg)); return seg < 60 ? `${seg}s` : `${Math.floor(seg / 60)}min ${String(seg % 60).padStart(2, "0")}s`; }
function mdStatusHtml() {
  const st = CP.st || {};
  if (!st.inicio && !st.rodando) return "";
  const n = st.total || 8, f = st.feitas || 0, dec = (Date.now() / 1000) - (st.inicio || Date.now() / 1000);
  const quem = (S.estado?.perfis || []).find(p => p.id === CP.perfilGerando)?.nome;
  const mot = st.motores || {};
  const linhas = Object.keys(MOTORES).map(k => `<div class="md-mot"><span class="md-dot ${/Parou|Falta/.test(mot[k] || "") ? "ruim" : /Terminou/.test(mot[k] || "") ? "ok" : st.rodando ? "vai" : ""}"></span>
      <b>${MOTORES[k]}</b><span>${esc(mot[k] || (st.rodando ? "Esperando…" : "—"))}</span></div>`).join("");
  const rec = (st.recusadas || []).length ? `<div class="md-st" style="color:#fbbf24">A IA recusou ${st.recusadas.length}: ${esc(st.recusadas.join(", "))}. Fotos/roupas mais comportadas costumam passar.</div>` : "";
  if (st.rodando) return `<div class="md-card vai">
      <div class="md-card-top"><b>Gerando capas${quem ? ` de ${esc(quem)}` : ""}</b><span>${f} de ${n} · ${mdTempo(dec)}</span></div>
      <div class="md-barra-p"><i style="width:${Math.max(3, (f / n) * 100)}%"></i></div>${linhas}
      ${rec}<button class="md-bt2 parar" onclick="mdParar()">Parar</button></div>`;
  if (st.falha === "login") return `<div class="md-card ruim"><div class="md-card-top"><b>Não gerou: falta logar</b></div>
      <div class="md-st">Falta login no ${(st.falta_login || ["Gemini", "ChatGPT"]).join(" e no ")}. Clique abaixo, entre na conta, feche a janela e clique em Gerar capas de novo.</div>
      <button class="md-bt2" onclick="mdLogin()">Abrir pra logar</button></div>`;
  if (st.falha && !f) return `<div class="md-card ruim"><div class="md-card-top"><b>Não gerou nenhuma capa</b></div><div class="md-st">${esc(st.falha)}</div>${linhas}${rec}</div>`;
  return `<div class="md-card ok"><div class="md-card-top"><b>${f} de ${n} capas prontas${quem ? ` · ${esc(quem)}` : ""}</b></div>
      ${st.falha ? `<div class="md-st">Algumas não saíram: ${esc(st.falha)}</div>` : ""}${rec}</div>`;
}
function mdCapasRender() {
  const box = $("#mdCapas"); if (!box) return;
  const ps = S.estado?.perfis || [], st = CP.st || {}, L = CP.lista;
  if (!CP.perfil) CP.perfil = S.estado?.perfil?.id || ps[0]?.id || "";
  const nome = ps.find(p => p.id === CP.perfil)?.nome || "";
  const foto = CP.foto?.ver || (L.ref ? `/media/${encodeURI(L.ref)}` : "");
  const pode = !!(CP.foto || L.ref) && !st.rodando;
  box.innerHTML = `
    <div><h3>Capas da modelo</h3><div class="md-sub">1. Escolha a conta · 2. Arraste a foto da modelo do Pinterest · 3. Gerar capas</div></div>
    <div class="md-perfis">${ps.map(p => `<button class="${p.id === CP.perfil ? "on" : ""}" onclick="mdPerfil('${esc(p.id)}')">${esc(p.nome)}</button>`).join("")}</div>
    <div class="md-solta" id="mdSolta">
      ${foto ? `<img src="${esc(foto)}">` : `<div class="md-seta">⤓</div>`}
      <div>${CP.foto ? "<b>Foto nova</b> · ainda não gerou" : foto ? "Modelo atual · arraste outra foto pra trocar" : `Arraste aqui a foto da modelo de <b>${esc(nome)}</b>`}</div>
    </div>
    <button class="md-gerar" ${pode ? "" : "disabled"} onclick="mdGerar()">${st.rodando ? "Gerando…" : `Gerar capas de ${esc(nome)}`}</button>
    ${mdStatusHtml()}
    <div class="md-tit2">Capas de ${esc(nome)} <small>${L.capas.length}</small></div>
    ${L.capas.length ? `<div class="md-grade">${L.capas.map(r => `<div class="md-c ${(st.arquivos || []).some(a => r.endsWith(a)) ? "nova" : ""}" onclick="window.open('/media/${encodeURI(r)}')">
        <img loading="lazy" src="${thumb(r, 0, 220)}"><button class="md-x" title="Remover capa" onclick="event.stopPropagation();mdTirar('${esc(r)}')">✕</button></div>`).join("")}</div>`
      : `<div class="md-vazio">Nenhuma capa ainda.</div>`}`;
  const z = $("#mdSolta");
  z.addEventListener("dragover", e => { e.preventDefault(); z.classList.add("sobre"); });
  z.addEventListener("dragleave", () => z.classList.remove("sobre"));
  z.addEventListener("drop", mdCapasSoltar);
}
async function mdLista() {
  try { CP.lista = await api("/api/capas/modelo?perfil=" + encodeURIComponent(CP.perfil)); } catch { CP.lista = { ref: "", capas: [] }; }
}
async function mdCapasTick() {
  const antes = CP.st?.rodando;
  try { CP.st = await api("/api/capas/status"); } catch { CP.st = {}; }
  if (antes && !CP.st.rodando) aviso(CP.st.feitas ? `${CP.st.feitas} capas prontas` : "A geração parou sem capas", CP.st.feitas ? "ok" : "erro", 4000);
  await mdLista(); mdCapasRender();
  clearTimeout(CP.timer);
  if (CP.st.rodando && $("#modelos") && !$("#modelos").hidden) CP.timer = setTimeout(mdCapasTick, 2000);
}
async function mdPerfil(id) { CP.perfil = id; CP.foto = null; await mdLista(); mdCapasRender(); }
async function mdTirar(r) {
  if (await tentar(() => api("/api/capas/remover", { rel: r }), "Capa removida")) { await mdLista(); mdCapasRender(); }
}
async function mdCapasSoltar(ev) {
  ev.preventDefault(); $("#mdSolta")?.classList.remove("sobre");
  const dt = ev.dataTransfer;
  const arq = [...(dt.files || [])].find(f => f.type.startsWith("image/"));
  if (arq) {
    const b64 = await new Promise(r => { const fr = new FileReader(); fr.onload = () => r(fr.result); fr.readAsDataURL(arq); });
    CP.foto = { b64, ver: b64 };
  } else {
    const html = dt.getData("text/html") || "";
    let url = (html.match(/<img[^>]+src="([^"]+)"/i) || [])[1] || dt.getData("text/uri-list") || dt.getData("text/plain") || "";
    url = url.split("\n")[0].trim().replace(/&amp;/g, "&");
    if (!/^https?:/.test(url)) return aviso("Não deu pra pegar essa imagem. Arraste a foto em si.", "erro", 3500);
    url = url.replace(/\/(236x|474x|564x|736x)\//, "/originals/");  // Pinterest: pega a foto grande
    CP.foto = { url, ver: url };
  }
  mdCapasRender();
}
async function mdGerar() {
  const corpo = { perfil: CP.perfil };
  if (CP.foto?.b64) corpo.b64 = CP.foto.b64; else if (CP.foto?.url) corpo.url = CP.foto.url; else corpo.rel = CP.lista.ref;
  const nome = (S.estado?.perfis || []).find(p => p.id === CP.perfil)?.nome || "";
  if (await tentar(() => api("/api/capas/gerar", corpo), `Começou: capas de ${nome}`)) {
    CP.foto = null; CP.perfilGerando = CP.perfil; localStorage.capasPerfil = CP.perfil; mdCapasTick();
  }
}
async function mdParar() { if (await tentar(() => api("/api/capas/parar", {}), "Geração parada")) mdCapasTick(); }
async function mdLogin() { await tentar(() => api("/api/capas/login", {}), "Abrindo o Chrome das capas pra logar…"); }
function mdCapasLigar() { if (!CP.perfilGerando) CP.perfilGerando = localStorage.capasPerfil || ""; }

function mdW() { return $("#mdWeb webview"); }
function mdBuscar() {
  const q = $("#mdQ").value.trim(); if (!q || !mdW()) return;
  mdW().loadURL("https://br.pinterest.com/search/pins/?q=" + encodeURIComponent(q));
}
function mdNav(a) {
  const w = mdW(); if (!w) return;
  if (a === "voltar" && w.canGoBack()) w.goBack();
  if (a === "avancar" && w.canGoForward()) w.goForward();
  if (a === "recarregar") w.reload();
  if (a === "inicio") w.loadURL("https://br.pinterest.com/");
}

// ----- Bot TikTok: rola o feed no S20 por um tempo por dia em cada conta -----
const TT = { timer: 0 };
TELAS.tiktok = async () => {
  let d; try { d = await api("/api/tiktok"); } catch { return; }
  const c = d.config, e = d.estado, ag = e.agora;
  const corSt = { esperando: "", rodando: "azul", feito: "verde", erro: "vermelho" };
  const nomeSt = { esperando: "Esperando", rodando: "Rodando", feito: "Feito", erro: "Deu erro" };
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Bot TikTok</h1><p>No S20: entra em cada conta e rola o feed por um tempo, como uma pessoa. Curte poucos vídeos e faz no máximo 1 comentário por dia. Nunca manda DM.</p></div>
    <div class="tt-liga"><label class="tt-sw"><input type="checkbox" ${c.ligado ? "checked" : ""} onchange="ttSalvar({ligado:this.checked})"><i></i></label>
      <b>${c.ligado ? "Ligado" : "Desligado"}</b></div></div>
  <div class="tt-grade">
    <div class="card tt-box">
      <h3>Agora</h3>
      ${d.rodando && ag ? `<div class="tt-agora"><span class="md-dot vai"></span><div><b>@${esc(ag.conta)}</b> · ${esc(ag.fase || "")}
          <small>${ag.videos || 0} vídeos · ${ag.curtidas || 0} curtidas · ${Math.round((Date.now() / 1000 - (ag.inicio || 0)) / 60)} de ${ag.minutos} min</small></div></div>
          <button class="md-bt2 parar" onclick="ttParar()">Parar</button>`
        : `<div class="tt-vazio">Parado. ${c.ligado ? "Roda sozinho nos horários abaixo." : "Ligue no botão acima pra rodar sozinho todo dia."}</div>`}
      <h3 style="margin-top:18px">Hoje</h3>
      ${e.plano.length ? `<div class="tt-plano">${e.plano.map(s => `<div class="tt-linha"><span class="tt-h">${esc(s.hora)}</span>
          <span class="tt-c">@${esc(s.conta)}</span><span class="tt-m">${s.min} min</span>
          <span class="etiq ${corSt[s.status] || ""}">${nomeSt[s.status] || esc(s.status)}</span></div>`).join("")}</div>`
        : `<div class="tt-vazio">Nenhuma sessão planejada pra hoje.</div>`}
      <button class="md-bt2" style="margin-top:10px" onclick="ttSalvar({replanejar:true})">Sortear horários de novo</button>
    </div>
    <div class="card tt-box">
      <h3>Aquecendo</h3><p class="tt-sub">Estas rodam todo dia. Quando uma já estiver aquecida, clique em <b>✕ Já aquecida</b> e ela sai do bot. Use o mesmo @ que está logado no TikTok do celular.</p>
      <div class="tt-contas">${ttLinhas(c, e, d, true) || `<div class="tt-vazio">Nenhuma conta aquecendo.</div>`}</div>
      ${c.contas.some(x => x.ativa === false) ? `<h3 style="margin-top:18px">Já aquecidas</h3><p class="tt-sub">O bot pula estas.</p>
      <div class="tt-contas">${ttLinhas(c, e, d, false)}</div>` : ""}
      <button class="md-bt2" style="margin-top:10px" onclick="ttNova()">+ Adicionar conta</button>
      <h3 style="margin-top:18px">Ajustes</h3>
      <div class="tt-aj">
        <label>Minutos por sessão <span><input type="number" min="2" max="60" value="${c.min_minutos}" onchange="ttSalvar({min_minutos:+this.value})"> a
          <input type="number" min="2" max="90" value="${c.max_minutos}" onchange="ttSalvar({max_minutos:+this.value})"></span></label>
        <label>Sessões por dia em cada conta <span><input type="number" min="1" max="4" value="${c.sessoes_por_dia[0]}" onchange="ttSalvar({sessoes_por_dia:[+this.value, ${c.sessoes_por_dia[1]}]})"> a
          <input type="number" min="1" max="4" value="${c.sessoes_por_dia[1]}" onchange="ttSalvar({sessoes_por_dia:[${c.sessoes_por_dia[0]}, +this.value]})"></span></label>
        <label>Horário <span>das <input type="number" min="0" max="23" value="${c.janela[0]}" onchange="ttSalvar({janela:[+this.value, ${c.janela[1]}]})"> às
          <input type="number" min="1" max="24" value="${c.janela[1]}" onchange="ttSalvar({janela:[${c.janela[0]}, +this.value]})"></span></label>
        <label>Curtidas por sessão <span><input type="number" min="0" max="20" value="${c.curtidas[0]}" onchange="ttSalvar({curtidas:[+this.value, ${c.curtidas[1]}]})"> a
          <input type="number" min="0" max="20" value="${c.curtidas[1]}" onchange="ttSalvar({curtidas:[${c.curtidas[0]}, +this.value]})"></span></label>
        <label>Chance de comentar 1 vez no dia <span><input type="number" min="0" max="100" value="${Math.round(c.chance_comentar * 100)}" onchange="ttSalvar({chance_comentar:this.value/100})"> %</span></label>
      </div>
      <h3 style="margin-top:18px">Comentários</h3><p class="tt-sub">Um por linha. Sem acento e sem emoji (o celular só digita letras simples).</p>
      <textarea class="tt-com" onchange="ttSalvar({comentarios:this.value.split('\n').map(x=>x.trim()).filter(Boolean)})">${esc(c.comentarios.join("\n"))}</textarea>
    </div>
  </div>
  <div class="card tt-box"><h3>Histórico</h3><div class="tt-log">${e.log.slice().reverse().map(l => `<div>${esc(l)}</div>`).join("") || "Nada ainda."}</div></div>`;
  clearTimeout(TT.timer);
  TT.timer = setTimeout(() => { if (S.rota === "tiktok") TELAS.tiktok(); }, d.rodando ? 4000 : 20000);
};
function ttLinhas(c, e, d, ativas) {
  return c.contas.map((ct, i) => ({ ct, i })).filter(({ ct }) => (ct.ativa !== false) === ativas).map(({ ct, i }) => {
    const t = (e.total || {})[ct.nome] || {}, hoje = e.plano.filter(s => s.conta === ct.nome);
    const info = t.sessoes ? `${(t.dias || []).length} dia(s) · ${t.sessoes} sessões · ${t.minutos} min` : "Ainda não rodou";
    const hj = ativas && hoje.length ? ` · hoje ${hoje.map(s => s.hora).join(", ")}` : "";
    return `<div class="tt-ct ${ativas ? "" : "tt-ok"}">
      <div class="tt-ctn"><input class="tt-in" value="${esc(ct.nome)}" onchange="ttConta(${i},'nome',this.value.trim().replace(/^@/,''))">
        <small>${ativas ? "" : "✓ Aquecida · "}${info}${hj}</small></div>
      ${ativas ? `<button class="md-bt2" onclick="ttRodar('${esc(ct.nome)}')" ${d.rodando ? "disabled" : ""}>Rodar agora</button>
        <button class="md-bt2 tt-x" title="Já está aquecida: o bot para de rodar nela" onclick="ttConta(${i},'ativa',false)">✕ Já aquecida</button>`
      : `<button class="md-bt2" onclick="ttConta(${i},'ativa',true)">Voltar a aquecer</button>`}
      <button class="md-bt2 tt-lixo" title="Tirar da lista" onclick="ttTirar(${i})">🗑</button></div>`;
  }).join("");
}
async function ttNova() {
  const nome = (prompt("@ da conta no TikTok:") || "").trim().replace(/^@/, ""); if (!nome) return;
  const d = await api("/api/tiktok"); d.config.contas.push({ nome, ativa: true }); ttSalvar({ contas: d.config.contas });
}
async function ttTirar(i) {
  const d = await api("/api/tiktok"); const ct = d.config.contas[i];
  if (!confirm(`Tirar @${ct.nome} da lista do bot? (não mexe na conta do TikTok)`)) return;
  d.config.contas.splice(i, 1); ttSalvar({ contas: d.config.contas });
}
async function ttSalvar(x) { if (await tentar(() => api("/api/tiktok/config", x), "Salvo")) TELAS.tiktok(); }
async function ttConta(i, k, v) {
  const d = await api("/api/tiktok"); d.config.contas[i][k] = v;
  ttSalvar({ contas: d.config.contas });
}
async function ttRodar(conta) { if (await tentar(() => api("/api/tiktok/rodar", { conta }), `Rodando @${conta}`)) setTimeout(TELAS.tiktok, 1500); }
async function ttParar() { if (await tentar(() => api("/api/tiktok/parar", {}), "Bot parado")) TELAS.tiktok(); }

TELAS.contas = async () => {
  const cs = filtra(await api("/api/contas"), c => c.conta);
  const cores = ["#3b82f6", "#a855f7", "#ec4899", "#14b8a6", "#f59e0b"];
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Contas</h1><p>Cada conta abre num Chrome só dela, com login próprio. As contas nunca se misturam.</p></div></div>
  ${[["Contas antigas", cs.slice(0, 4), 0], ["Contas novas", cs.slice(4), 4]].filter(g => g[1].length).map(([tit, grupo, off]) => `
  <h3 class="ct-grupo">${tit} <small>${grupo.length}</small></h3>
  <div class="ct-grade">${grupo.map((c, j) => { const i = j + off; return `
    <div class="card ct-card">
      <div class="ct-topo">
        <div class="ct-av" style="--c:${cores[i % cores.length]}">${esc(c.conta[0].toUpperCase())}</div>
        <div class="ct-nome"><b>@${esc(c.conta)}</b>
          <small>${c.logado ? `<span class="ct-st ok"></span>Logada · login salvo` : `<span class="ct-st"></span>Não logada: entre uma vez e fica salvo`}</small></div>
        ${c.ativo ? `<span class="etiq azul">Perfil em uso</span>` : ""}
      </div>
      <div class="ct-nums">
        <div><b>${c.videos}</b><small>Prontos</small></div>
        <div><b>${c.agendados}</b><small>Agendados</small></div>
        <div><b>${c.postados}</b><small>Postados</small></div>
        ${c.erros ? `<div class="erro"><b>${c.erros}</b><small>Com erro</small></div>` : ""}
      </div>
      <div class="ct-acoes">
        <button class="btn pri" onclick="abrirConta(${js(c.conta)},'perfil')" ${c.chrome ? "" : "disabled"}>${ic("tela")}Abrir no Chrome</button>
        <button class="btn fant" title="Abrir as mensagens (Direct)" onclick="abrirConta(${js(c.conta)},'dm')">${ic("conversa")}Direct</button>
        <button class="btn fant" title="Abrir o Meta Business Suite" onclick="abrirConta(${js(c.conta)},'business')">${ic("calendario")}Business</button>
      </div>
      <small class="ct-pe">${c.usado ? `Aberta ${ha(c.usado).toLowerCase()}` : "Ainda não foi aberta aqui"}</small>
    </div>`; }).join("")}</div>`).join("")}
  ${cs.length ? "" : `<div class="vazio">${ic("perfil")}Nenhuma conta. Crie um perfil para cada conta.</div>`}`;
};
// ----- interações: comentários "teste" + mensagens da DM, todas as contas juntas (bot_dm/interacoes.json) -----
const IT = { d: null, aba: "mensagens", st: "", conta: "", perfil: "" };
const IT_CORES = ["#3b82f6", "#a855f7", "#ec4899", "#14b8a6", "#f59e0b", "#22c55e", "#ef4444", "#eab308"];
const itCor = c => IT_CORES[[...String(c)].reduce((a, ch) => a + ch.charCodeAt(0), 0) % IT_CORES.length];
const itAv = u => `<div class="it-av" style="--c:${itCor(u)}">${esc((u || "?")[0].toUpperCase())}</div>`;
const itData = t => t ? new Date(t * 1000).toLocaleString("pt-BR", { day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit" }) : "";
const IT_CST = { respondido: ["bom", "ok", "DM enviada"], pendente: ["amar", "relogio", "Sem resposta"], falhou: ["ruim", "x", "DM falhou"] };
// botão "Rodar bot agora": manda DM em todas as contas, pausas curtas; timer = fim previsto
const BOT = { t: null };
const mmss = s => { s = Math.max(0, Math.round(s)); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`; };
async function botRodar() {
    const r = await api("/api/bot/rodar", {});
  if (r?.erro) return alert(r.erro);
  botTick();
}
async function botTick() {
  clearTimeout(BOT.t);
  const b = await api("/api/bot"), el = $("#bot-timer"), bt = $("#bot-rodar");
  if (!el) return;
  if (b.rodando) {
    const falta = (b.fim_previsto || b.agora) - b.agora;
    el.style.display = ""; bt.disabled = true;
    el.textContent = `Rodando${b.conta ? " @" + b.conta : ""} · ${b.contas_feitas || 0}/${b.contas_total || "?"} contas · falta ~${mmss(falta)}`;
    BOT.t = setTimeout(botTick, 1000);
  } else {
    bt.disabled = false;
    if (b.acabou && b.agora - b.acabou < 600) { el.style.display = ""; el.textContent = `Bot terminou · ${new Date(b.acabou*1000).toLocaleTimeString('pt-BR',{hour:'2-digit',minute:'2-digit'})}`; }
    else el.style.display = "none";
    if (BOT.rodava) TELAS.interacoes();
  }
  BOT.rodava = b.rodando;
}
TELAS.interacoes = async (so) => {
  if (!so) IT.d = await api("/api/interacoes");
  setTimeout(botTick, 0);
  const d = IT.d, TODAS = "__todas";
  const contas = (S.estado?.perfis || []).map(p => p.nome);
  [...d.comentarios, ...d.mensagens].forEach(x => { if (!contas.includes(x.conta)) contas.push(x.conta); });
  if (!IT.conta || (IT.conta !== TODAS && !contas.includes(IT.conta))) IT.conta = TODAS;
  if (!IT.aba || IT.aba === "comentarios" && IT.primeira === undefined) { IT.aba = "mensagens"; IT.primeira = 1; }
  const stC = c => c.status || "pendente";
  const stM = m => m.de_mim ? "respondido" : "aguardando";
  const daConta = l => IT.conta === TODAS ? l : l.filter(x => x.conta === IT.conta);
  const coms = daConta(d.comentarios), msgs = daConta(d.mensagens);
  const esperandoDe = c => d.mensagens.filter(m => m.conta === c && !m.de_mim).length;
  const comsDe = c => d.comentarios.filter(x => x.conta === c).length;
  const info = c => (d.contas || {})[c] || null;
  const totEsp = d.mensagens.filter(m => !m.de_mim).length, totNaoLida = d.mensagens.filter(m => m.nao_lida).length;
  const totCom = d.comentarios.length, totComPend = d.comentarios.filter(c => stC(c) === "pendente").length;
  const lidas = contas.filter(c => info(c)?.ok).length, comErro = contas.filter(c => info(c) && !info(c).ok);
  const nunca = contas.filter(c => !info(c));
  let lista = IT.aba === "comentarios"
    ? filtra(coms.filter(c => !IT.st || stC(c) === IT.st), c => c.usuario + c.texto + c.conta)
    : filtra(msgs.filter(m => !IT.st || stM(m) === IT.st), m => m.usuario + m.nome + m.ultima + m.conta);
  if (IT.aba === "mensagens") lista.sort((x, y) => (x.de_mim - y.de_mim) || ((y.quando || 0) - (x.quando || 0)));
  const tagConta = c => IT.conta === TODAS ? `<span class="it-tag" style="--c:${itCor(c)}">@${esc(c)}</span>` : "";
  const linhaC = c => {
    const [cls, ico, txt] = IT_CST[stC(c)] || ["", "info", stC(c)];
    const dm = c.dm ? (c.dm.de_mim ? `<span class="etiq cinza">DM: você falou por último</span>`
                                   : `<span class="etiq azul" title="${esc(c.dm.ultima)}">${ic("conversa")}Respondeu na DM</span>`) : "";
    return `<div class="it-item">${itAv(c.usuario)}
      <div class="it-corpo"><div class="it-topo"><a class="it-u" onclick="itPerfil(${js(c.usuario)})">@${esc(c.usuario)}</a><span class="it-em">comentou</span>${tagConta(c.conta)}<span class="it-hora">${itData(c.quando || c.visto_em)}</span></div>
        <div class="it-bolha">“${esc(c.texto)}”</div>${c.obs ? `<small class="it-obs">${esc(c.obs)}</small>` : ""}</div>
      <div class="it-lado">${dm}<span class="etiq ${cls}">${ic(ico)}${txt}</span>
        <div class="it-bts">${c.reel ? `<button class="btn fant mini-btn" title="Abrir o reel" onclick="itLink(${js(c.reel)})">${ic("filme")}</button>` : ""}
        <button class="btn fant mini-btn" title="Abrir a DM de @${esc(c.conta)}" onclick="abrirConta(${js(c.conta)},'dm')">${ic("conversa")}</button></div></div></div>`;
  };
  const linhaM = m => `<div class="it-item${m.nao_lida ? " it-nova" : ""}${m.de_mim ? " it-ok" : ""}">${itAv(m.usuario)}
      <div class="it-corpo"><div class="it-topo"><a class="it-u" onclick="itPerfil(${js(m.usuario)})">@${esc(m.usuario)}</a>${m.nome ? `<span class="it-em">${esc(m.nome)}</span>` : ""}${m.pasta === "pedido" ? `<span class="etiq cinza">Pedido</span>` : ""}${tagConta(m.conta)}<span class="it-hora">${itData(m.quando)}</span></div>
        <div class="it-bolha ${m.de_mim ? "eu" : ""}">${m.de_mim ? "<i>Você:</i> " : ""}${esc(m.ultima)}</div></div>
      <div class="it-lado">${m.nao_lida ? `<span class="etiq azul">Não lida</span>` : ""}
        <span class="etiq ${m.de_mim ? "bom" : "amar"}">${ic(m.de_mim ? "ok" : "relogio")}${m.de_mim ? "Respondida" : "Esperando você"}</span>
        <div class="it-bts"><button class="btn prim mini-btn" title="Abrir a DM de @${esc(m.conta)} no Chrome" onclick="abrirConta(${js(m.conta)},'dm')">${ic("conversa")}Responder</button></div></div></div>`;
  const nC = s => coms.filter(c => stC(c) === s).length, nM = s => msgs.filter(m => stM(m) === s).length;
  const filtrosSt = IT.aba === "comentarios"
    ? [["pendente", "Sem resposta", nC("pendente")], ["respondido", "DM enviada", nC("respondido")], ["falhou", "DM falhou", nC("falhou")]]
    : [["aguardando", "Esperando você", nM("aguardando")], ["respondido", "Respondidas", nM("respondido")]];
  const estConta = c => { const i = info(c); return !i ? ["cinza", "Ainda não lida"] : i.ok ? ["ok", `Lida ${ha(i.em).toLowerCase()}`] : ["erro", i.erro || "Erro"]; };
  const btConta = (c, rot, sub, esp, ncom, st) => `<button class="it-cb ${IT.conta === c ? "on" : ""}" onclick="IT.conta=${js(c)};IT.st='';redesenhar()">
      ${c === TODAS ? `<div class="it-av it-av-todas">${ic("conversa")}</div>` : itAv(c)}
      <span class="it-cbn"><b>${esc(rot)}</b><small>${st ? `<i class="it-dot ${st}"></i>` : ""}${esc(sub)}</small></span>
      <span class="it-cbx">${esp ? `<b class="novo" title="${esp} esperando você">${esp}</b>` : ""}${ncom ? `<em title="comentaram teste">${ncom}</em>` : ""}</span></button>`;
  const kpi = (n, t, sub, cor, ico) => `<div class="it-kpi ${cor}"><div class="it-kpi-i">${ic(ico)}</div><div><b>${n}</b><span>${t}</span>${sub ? `<small>${sub}</small>` : ""}</div></div>`;
  const nomeSel = IT.conta === TODAS ? "Todas as contas" : "@" + IT.conta;
  const errSel = IT.conta !== TODAS && info(IT.conta) && !info(IT.conta).ok ? info(IT.conta) : null;
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Interações</h1><p>Mensagens e comentários “teste” das ${contas.length} contas. O bot só lê (não manda nada) e roda quando você clica em <b>Ler todas agora</b>${d.atualizado ? ` · última leitura ${ha(d.atualizado).toLowerCase()}` : ""}.</p></div>
    <div class="acoes"><span id="bot-timer" class="etiq azul" style="display:none"></span><button class="btn prim" id="bot-rodar" onclick="botRodar()">${ic("refazer")}Ler todas agora</button><button class="btn" onclick="TELAS.interacoes()">${ic("refazer")}Atualizar tela</button></div></div>
  <div class="it-kpis">
    ${kpi(totEsp, "esperando você", totNaoLida ? `${totNaoLida} não lida(s)` : "na DM de todas as contas", totEsp ? "amar" : "bom", "relogio")}
    ${kpi(d.mensagens.length, "conversas na DM", `${d.mensagens.length - totEsp} já respondidas`, "azul", "conversa")}
    ${kpi(totCom, "comentaram “teste”", totComPend ? `${totComPend} sem DM` : "últimos 3 dias", "roxo", "texto")}
    ${kpi(`${lidas}/${contas.length}`, "contas lidas", comErro.length ? `${comErro.length} com problema` : nunca.length ? `${nunca.length} nunca lida(s)` : "todas ok", comErro.length ? "ruim" : "bom", comErro.length ? "info" : "ok")}
  </div>
  <div class="it-grade">
    <aside class="card it-lista-contas">
      ${btConta(TODAS, "Todas as contas", `${contas.length} contas`, totEsp, totCom, "")}
      <div class="it-sep"></div>
      ${contas.map(c => { const [st, sub] = estConta(c); return btConta(c, "@" + c, sub, esperandoDe(c), comsDe(c), st); }).join("")}
    </aside>
    <section>
      <div class="it-cab"><h2>${esc(nomeSel)}</h2>${IT.conta !== TODAS ? `<button class="btn fant mini-btn" onclick="abrirConta(${js(IT.conta)},'dm')">${ic("conversa")}Abrir DM no Chrome</button>` : ""}</div>
      ${errSel ? `<div class="it-aviso">${ic("info")}@${esc(IT.conta)}: ${esc(errSel.erro || "erro")}${errSel.erro === "deslogada" ? " · entre de novo nessa conta no Chrome dela" : ""}</div>` : ""}
      ${IT.conta === TODAS && comErro.length ? `<div class="it-aviso">${ic("info")}${comErro.map(c => `@${esc(c)}: ${esc(info(c).erro || "erro")}`).join(" · ")}</div>` : ""}
      <div class="it-abas">
        <button class="${IT.aba === "mensagens" ? "on" : ""}" onclick="IT.aba='mensagens';IT.st='';redesenhar()">${ic("conversa")}Mensagens<span class="n">${msgs.length}</span>${nM("aguardando") ? `<b class="novo">${nM("aguardando")}</b>` : ""}</button>
        <button class="${IT.aba === "comentarios" ? "on" : ""}" onclick="IT.aba='comentarios';IT.st='';redesenhar()">${ic("texto")}Comentaram “teste”<span class="n">${coms.length}</span></button>
        <div class="filtros it-filtros">${filtrosSt.map(([s, t, n]) => `<span class="chip ${IT.st === s ? "on" : ""}" onclick="IT.st=IT.st===${js(s)}?'':${js(s)};redesenhar()">${t}<span class="n">${n}</span></span>`).join("")}</div>
      </div>
      <div class="card it-itens">${lista.map(IT.aba === "comentarios" ? linhaC : linhaM).join("") ||
        `<div class="vazio">${ic(IT.aba === "comentarios" ? "texto" : "conversa")}${IT.aba === "comentarios" ? `Ninguém comentou “teste” ${IT.conta === TODAS ? "em nenhuma conta" : "em " + esc(nomeSel)} nos últimos dias.` : `Nenhuma mensagem ${IT.conta === TODAS ? "em nenhuma conta" : "em " + esc(nomeSel)}${IT.st ? " com esse filtro" : ""}.`}</div>`}</div>
    </section>
  </div>`;
};
function itLink(u) { window.open(u, "_blank"); }
function itPerfil(u) { window.open("https://www.instagram.com/" + encodeURIComponent(u) + "/", "_blank"); }

async function abrirConta(conta, onde) {
  if (await tentar(() => api("/api/contas/abrir", { conta, onde }))) aviso(`Abrindo @${conta} no Chrome…`, "ok", 2500);
}

// ----- aprovar conversas novas (vídeos baixados em "Para aprovar") -----
const AP = { lista: [], saindo: new Set() };
TELAS.aprovar = async (so) => {
  if (!so) AP.lista = await api("/api/aprovar");
  const l = filtra(AP.lista, x => x.perfil + x.views + x.id);
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Aprovar conversas</h1><p>Vídeos novos baixados da internet. Aprovados entram em <b>Conversas</b> (pasta "2 - Recortes mesmo formato") e passam a ser usados nos recortes. Rejeitados vão para <b>_arquivo/rejeitados</b>.</p></div>
    ${AP.lista.length > 1 ? `<div class="faixa"><button class="btn fant" onclick="apDecidir(AP.lista.map(x=>x.arquivo),false)">${ic("x")}Rejeitar todos</button><button class="btn pri" onclick="apDecidir(AP.lista.map(x=>x.arquivo),true)">${ic("ok")}Aprovar todos (${AP.lista.length})</button></div>` : ""}</div>
  ${l.length ? `<div class="ap-grade">${l.map(x => `
    <div class="card ap-card ${AP.saindo.has(x.arquivo) ? "saindo" : ""}" data-arq="${esc(x.arquivo)}">
      <video src="${media(x.rel)}" preload="metadata" controls playsinline></video>
      <div class="ap-info">
        <div class="ap-linha"><span class="ap-views">${ic("olho")}${esc(x.views || "?")}</span><span class="ap-dur">${fmtDur(x.dur)}</span></div>
        <b title="${esc(x.arquivo)}">@${esc(x.perfil || "desconhecido")}</b>
        <small>${x.mb} MB · baixado ${ha(x.t).toLowerCase()}</small>
      </div>
      <div class="ap-botoes">
        <button class="btn ruim" onclick="apDecidir([${js(x.arquivo)}],false)">${ic("x")}Rejeitar</button>
        <button class="btn bom on" onclick="apDecidir([${js(x.arquivo)}],true)">${ic("ok")}Aprovar</button>
      </div>
    </div>`).join("")}</div>`
    : `<div class="vazio">${ic("ok")}${AP.lista.length ? "Nada com essa busca." : "Nenhuma conversa nova esperando aprovação. Quando o Claude baixar vídeos novos para a pasta <b>Para aprovar</b>, eles aparecem aqui."}</div>`}`;
};
function fmtDur(s) { s = Math.round(s || 0); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`; }
async function apDecidir(nomes, sim) {
  if (!nomes.length) return;
  if (nomes.length > 1 && !(await dialogo({ titulo: sim ? `Aprovar ${nomes.length} conversas?` : `Rejeitar ${nomes.length} conversas?`,
    texto: sim ? "Todas entram nas Conversas e passam a ser usadas nos recortes." : "Todas vão para _arquivo/rejeitados (dá para recuperar de lá).", ok: sim ? "Aprovar todas" : "Rejeitar todas", perigo: !sim }))) return;
  document.querySelectorAll(".ap-card video").forEach(v => v.pause());
  nomes.forEach(n => { AP.saindo.add(n); const c = [...document.querySelectorAll(".ap-card")].find(e => e.dataset.arq === n); if (c) c.classList.add("saindo"); });
  const r = await tentar(() => api(sim ? "/api/aprovar" : "/api/rejeitar", { nomes }));
  nomes.forEach(n => AP.saindo.delete(n));
  if (r) {
    aviso(sim ? `${r.n} conversa(s) aprovada(s). Já estão em Conversas.` : `${r.n} conversa(s) rejeitada(s).`, "ok");
    if (sim) await carregar("conversas").catch(() => {});
    await atualizar();
  }
  if (S.rota === "aprovar") await TELAS.aprovar();
}

TELAS.conversas = async (so) => {
  if (!so) await carregar("conversas");
  const cs = filtra(S.conversas, c => c.chave + c.nota).filter(filtroConv);
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Conversas</h1><p>As ativas aparecem primeiro na hora de criar. Clique para assistir e anotar.</p></div></div>
  ${S.estado?.stats.aprovar ? `<div class="faixa-trab" style="cursor:pointer" onclick="ir('aprovar')">${ic("ok")}<b>${S.estado.stats.aprovar} conversa(s) nova(s) esperando aprovação</b><span>Escolha quais entram nos recortes.</span><a>Ver agora</a></div>` : ""}
  <div class="filtros">${chipsConversa()}</div>
  <div class="grade">${cs.map(c => `
    <div class="item ${c.ativa ? "" : "apagado"}" data-video="${esc(c.rel)}" onclick="abrirConversa(${js(c.rel)})">
      <div class="tela"><img loading="lazy" src="${thumb(c.rel, 3, 320)}"></div>
      <div class="canto"><span class="etiq ${c.ativa ? "bom" : ""}">${c.ativa ? "Ativa" : "Desativada"}</span></div>
      <span class="dur">${durTxt(c.dur)}</span>
      <div class="rod"><b>${esc(c.chave)}</b><small>${esc(c.nota || c.pasta.replace(/^\d - /, ""))}</small></div></div>`).join("")}</div>`;
  ligarHover();
};
function abrirConversa(r) {
  const c = S.conversas.find(x => x.rel === r);
  modal(`<div class="modal"><video src="${media(r)}" controls autoplay></video><div class="info">
    <div class="faixa"><h2 style="flex:1">Conversa ${esc(c.chave)}</h2><button class="btn peq fant" onclick="fecharModal()">${ic("x")}</button></div>
    <div class="dica" style="margin:0">${esc(c.pasta)} · ${durTxt(c.dur)}</div>
    <label class="faixa" style="cursor:pointer"><input type="checkbox" ${c.ativa ? "checked" : ""} onchange="salvarConv(${js(r)},{ativa:this.checked})"> Ativa (boa para usar)</label>
    <label class="campo"><span>Nota</span><input class="inp" value="${esc(c.nota)}" placeholder="Ex.: tem foto, tema claro…" onchange="salvarConv(${js(r)},{nota:this.value})"></label>
    <div class="dica">${c.legendas} legenda(s) cadastrada(s) para ela.</div>
    <div class="dupla"><button class="btn" onclick="fecharModal();legSel=${js(c.chave)};ir('legendas')">${ic("texto")}Editar legendas</button>
    <button class="btn pri" onclick="fecharModal();addConversa(${js(r)});ir('criar')">${ic("mais")}Usar num vídeo</button></div>
    <button class="btn perigo" onclick="removerConv(${js(r)})">${ic("lixo")}Remover conversa</button>
  </div></div>`);
}
async function removerConv(r) {
  if (!await dialogo({ titulo: "Remover esta conversa?", texto: "Ela vai para _arquivo/conversas_removidas (dá para recuperar). Os vídeos já feitos com ela continuam.", ok: "Remover", perigo: true })) return;
  if (!await tentar(() => api("/api/conversas/remover", { rel: r }), "Conversa removida.")) return;
  fecharModal(); await carregar("conversas"); atualizar(); redesenhar();
}
async function salvarConv(r, d) {
  await tentar(() => api("/api/conversas/salvar", { rel: r, ...d }));
  Object.assign(S.conversas.find(x => x.rel === r), d); atualizar(); redesenhar();
}

// ----- capas -----
TELAS.capas = async (so) => {
  if (!so) await carregar("capas");
  const cs = filtra(S.capas, c => c.nome + c.arquivo);
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Capas</h1><p>Fotos usadas na intro. O nome da capa vira o nome da pasta dos vídeos.</p></div>
    <button class="btn ${CS.on ? "pri" : ""}" onclick="CS.on=!CS.on;CS.sel.clear();redesenhar()">${ic("check")}${CS.on ? "Sair da seleção" : "Selecionar"}</button></div>
  ${CS.on ? `<div class="cs-barra"><b>${CS.sel.size} selecionada(s)</b>
    <button class="btn peq" onclick="csTodas()">Selecionar todas</button>
    <button class="btn peq" onclick="CS.sel.clear();redesenhar()">Limpar</button>
    <button class="btn peq perigo" ${CS.sel.size ? "" : "disabled"} onclick="csRemover()">${ic("lixo")}Remover ${CS.sel.size || ""}</button>
    <span class="cs-dica">Clique nas fotos pra marcar. Removidas vão para _arquivo/capas_removidas (dá pra recuperar).</span></div>` : ""}
  <div class="solta" id="solta" onclick="$('#arqCapa').click()">${ic("imagem")} Arraste fotos aqui ou clique para escolher (jpg, png, webp)
    <input type="file" id="arqCapa" accept="image/*" multiple hidden></div>
  <div style="height:16px"></div>
  <div class="grade">${cs.map(c => `
    <div class="item ${c.ativa ? "" : "apagado"} ${CS.on ? "cs-modo" : ""} ${CS.sel.has(c.rel) ? "cs-sel" : ""}" onclick="${CS.on ? `csMarcar(${js(c.rel)})` : `abrirCapa(${js(c.rel)})`}"><div class="tela"><img loading="lazy" src="${thumb(c.rel, 0, 320)}"></div>
      <div class="canto"><span class="etiq azul">${esc(c.pasta)}</span></div>
      ${CS.on ? `<div class="cs-box">${CS.sel.has(c.rel) ? "✓" : ""}</div>` : ""}
      <div class="rod"><b>${esc(c.nome)}</b><small>${esc(c.arquivo)}</small></div></div>`).join("")}</div>`;
  const z = $("#solta"), inp = $("#arqCapa");
  inp.onchange = () => enviarCapas(inp.files);
  z.ondragover = e => { e.preventDefault(); z.classList.add("on"); };
  z.ondragleave = () => z.classList.remove("on");
  z.ondrop = e => { e.preventDefault(); z.classList.remove("on"); enviarCapas(e.dataTransfer.files); };
};
// seleção de várias capas pra remover de uma vez
const CS = { on: false, sel: new Set() };
function csMarcar(r) { CS.sel.has(r) ? CS.sel.delete(r) : CS.sel.add(r); redesenhar(); }
function csTodas() { filtra(S.capas, c => c.nome + c.arquivo).forEach(c => CS.sel.add(c.rel)); redesenhar(); }
async function csRemover() {
  const n = CS.sel.size; if (!n) return;
  if (!await dialogo({ titulo: `Remover ${n} capa(s)?`, texto: "Elas vão para _arquivo/capas_removidas (dá para recuperar).", ok: `Remover ${n}`, perigo: true })) return;
  let ok = 0;
  for (const r of [...CS.sel]) { try { await api("/api/capas/remover", { rel: r }); ok++; CS.sel.delete(r); } catch {} }
  aviso(`${ok} capa(s) removida(s)`, "ok", 3000);
  await carregar("capas"); atualizar(); redesenhar();
}
async function enviarCapas(files) {
  for (const f of files) {
    const dados = await new Promise(res => { const r = new FileReader(); r.onload = () => res(r.result); r.readAsDataURL(f); });
    await tentar(() => api("/api/capas/enviar", { nome: f.name, dados }), `Capa adicionada: ${f.name}`);
  }
  await carregar("capas"); atualizar(); redesenhar();
}
function abrirCapa(r) {
  const c = S.capas.find(x => x.rel === r);
  modal(`<div class="modal"><img src="${media(r)}" style="height:min(86vh,900px);aspect-ratio:9/16;object-fit:cover;display:block"><div class="info">
    <div class="faixa"><h2 style="flex:1">${esc(c.nome)}</h2><button class="btn peq fant" onclick="fecharModal()">${ic("x")}</button></div>
    <label class="campo"><span>Nome (também é o nome da pasta dos vídeos)</span><input class="inp" id="nomeCapa" value="${esc(c.nome)}"></label>
    <label class="faixa" style="cursor:pointer"><input type="checkbox" id="ativaCapa" ${c.ativa ? "checked" : ""}> Mostrar na hora de criar</label>
    <button class="btn pri" onclick="salvarCapa(${js(r)})">${ic("check")}Salvar</button>
    <button class="btn" onclick="fecharModal();C.capa=${js(r)};ir('criar')">${ic("mais")}Usar num vídeo</button>
    <button class="btn perigo" onclick="removerCapa(${js(r)})">${ic("lixo")}Remover capa</button>
  </div></div>`);
}
async function salvarCapa(r) {
  await tentar(() => api("/api/capas/salvar", { rel: r, nome: $("#nomeCapa").value.trim(), ativa: $("#ativaCapa").checked }), "Capa salva.");
  fecharModal(); await carregar("capas"); redesenhar();
}
async function removerCapa(r) {
  if (!await dialogo({ titulo: "Remover esta capa?", texto: "Ela vai para _arquivo/capas_removidas (dá para recuperar).", ok: "Remover", perigo: true })) return;
  if (!await tentar(() => api("/api/capas/remover", { rel: r }), "Capa removida.")) return;
  fecharModal(); await carregar("capas"); atualizar(); redesenhar();
}

// ----- músicas -----
let tocando = null;
TELAS.musicas = async (so) => {
  if (!so) await carregar("musicas");
  const ms = filtra(S.musicas, m => m.nome + m.estilo);
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Músicas</h1><p>As ativas entram no sorteio da música aleatória. O app usa o trecho mais animado de cada uma.</p></div>
    <div class="acoes"><button class="btn" onclick="tentar(()=>api('/api/abrir',{rel:'Músicas'}))">${ic("abrir")}Abrir pasta</button></div></div>
  <div class="card" style="padding:14px 16px;margin-bottom:14px"><div class="faixa">
    <input class="inp" id="nomeMus" placeholder="Nome da música e artista, ex.: Pedro Sampaio Jetski" style="flex:1;min-width:260px">
    <select class="inp" id="estMus" style="width:140px"><option>funk</option><option>sertanejo</option><option>outro</option></select>
    <button class="btn pri" onclick="baixarMus()">${ic("baixar")}Baixar</button></div></div>
  <div class="card"><table><tr><th style="width:52px"></th><th>Música</th><th>Estilo</th><th>Duração</th><th>No sorteio</th><th></th></tr>
    ${ms.map(m => `<tr><td><button class="btn peq" onclick="tocar(this,${js(m.rel)})">${ic(tocando === m.rel ? "pause" : "play")}</button></td>
      <td><b>${esc(m.nome)}</b></td>
      <td><select class="inp" style="width:130px;height:32px" onchange="salvarMus(${js(m.rel)},{estilo:this.value})">${["funk", "sertanejo", "outro"].map(e => `<option ${m.estilo === e ? "selected" : ""}>${e}</option>`).join("")}</select></td>
      <td class="dica">${durTxt(m.dur)}</td>
      <td><input type="checkbox" ${m.ativa ? "checked" : ""} onchange="salvarMus(${js(m.rel)},{ativa:this.checked})"></td>
      <td style="text-align:right"><button class="btn peq perigo" onclick="removerMus(${js(m.rel)})">${ic("lixo")}</button></td></tr>`).join("")}
  </table></div><audio id="player"></audio>`;
};
function tocar(b, r) {
  const a = $("#player");
  if (tocando === r) { a.pause(); tocando = null; b.innerHTML = ic("play"); return; }
  document.querySelectorAll("td .btn.peq").forEach(x => { if (x.innerHTML.includes("M8 5v14")) x.innerHTML = ic("play"); });
  a.src = media(r); a.currentTime = 0; a.play(); tocando = r; b.innerHTML = ic("pause");
  a.onended = () => { tocando = null; b.innerHTML = ic("play"); };
}
async function baixarMus() {
  const nome = $("#nomeMus").value.trim();
  if (!nome) return aviso("Escreva o nome da música.", "erro");
  await tentar(() => api("/api/musicas/baixar", { nome, estilo: $("#estMus").value }), "Baixando… ela aparece aqui quando terminar.");
  $("#nomeMus").value = ""; atualizar();
}
async function salvarMus(r, d) { await tentar(() => api("/api/musicas/salvar", { rel: r, ...d })); Object.assign(S.musicas.find(m => m.rel === r), d); }
async function removerMus(r) {
  if (!await dialogo({ titulo: "Remover esta música?", texto: "Ela vai para _arquivo/musicas_removidas (dá para recuperar).", ok: "Remover", perigo: true })) return;
  if (!await tentar(() => api("/api/musicas/remover", { rel: r }), "Música removida.")) return;
  await carregar("musicas"); atualizar(); redesenhar();
}

// ----- legendas -----
let legSel = "_geral";
TELAS.legendas = async (so) => {
  if (!so) await carregar("legendas", "conversas", "capas");
  const convs = filtra(S.conversas, c => c.chave);
  const lista = S.legendas[legSel] || [];
  const capaPrev = S.capas.find(c => c.ativa)?.rel;
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Legendas</h1><p>Banco de legendas. No lote, cada conversa usa as dela; sem nenhuma, usa as gerais. Uma linha por linha da legenda. Salva sozinho enquanto você digita.</p></div>
    <div class="acoes"><button class="btn pri" onclick="salvarLegs()">${ic("check")}Salvar</button></div></div>
  <div class="leg-grid">
    <div class="card leg-lista">
      <a class="${legSel === "_geral" ? "on" : ""}" onclick="legSel='_geral';redesenhar()"><span>${ic("texto")}</span><span>Gerais</span><small>${(S.legendas._geral || []).length}</small></a>
      ${convs.map(c => `<a class="${legSel === c.chave ? "on" : ""}" onclick="legSel=${js(c.chave)};redesenhar()"><img loading="lazy" src="${thumb(c.rel, 3, 80)}"><span>${esc(c.chave)}${c.ativa ? "" : ' <small>(desativada)</small>'}</span><small>${(S.legendas[c.chave] || []).length}</small></a>`).join("")}
    </div>
    <div class="card" style="padding:16px">
      <div class="faixa" style="margin-bottom:14px"><h3 style="margin:0;flex:1">${legSel === "_geral" ? "Legendas gerais" : "Conversa " + esc(legSel)}</h3>
        <button class="btn" onclick="(S.legendas[legSel]=S.legendas[legSel]||[]).push('');redesenhar()">${ic("mais")}Nova legenda</button></div>
      ${lista.map((l, i) => `<div class="leg-item"><textarea class="inp" oninput="S.legendas[legSel][${i}]=this.value.split('\\n').join('|');mudouLegs()">${esc(linhasLeg(l))}</textarea>
        <div style="display:flex;flex-direction:column;gap:6px">
          ${capaPrev ? `<button class="btn peq" title="Ver na capa" onclick="verLeg(${i})">${ic("olho")}</button>` : ""}
          <button class="btn peq perigo" title="Apagar" onclick="S.legendas[legSel].splice(${i},1);mudouLegs();redesenhar()">${ic("lixo")}</button></div></div>`).join("") || `<div class="vazio">Nenhuma legenda aqui ainda.</div>`}
    </div>
  </div>`;
};
async function salvarLegs(silencioso) {
  clearTimeout(tLegs); legsSujas = false;
  await tentar(() => api("/api/legendas", S.legendas), silencioso ? "" : "Legendas salvas."); await carregar("conversas");
}
let tLegs, legsSujas = false;
function mudouLegs() { legsSujas = true; clearTimeout(tLegs); tLegs = setTimeout(() => salvarLegs(true), 1200); }
async function verLeg(i) {
  const capa = (S.capas.find(c => c.rel === C.capa) || S.capas.find(c => c.ativa)).rel;
  let blob; try { blob = await apiBlob("/api/previa", { capa, legenda: S.legendas[legSel][i] }); } catch (e) { return aviso(e.message, "erro"); }
  modal(`<div class="modal simples" style="width:auto;padding:12px"><img src="${URL.createObjectURL(blob)}" style="height:min(84vh,860px);border-radius:12px;display:block"></div>`);
}

// ----- organizador (todas as pastas) -----
let bibSel = 0, bibFiltro = "todos";
const MARCAS = [["fav", "estrela", "Favorito", "F"], ["usado", "check", "Usado", "U"], ["lixo", "x", "Lixo", "D"]];
TELAS.biblioteca = async (so) => {
  if (!so) await carregar("bib");
  const sec = S.bib[bibSel];
  const passa = x => bibFiltro === "todos" ? !x.lixo : bibFiltro === "sem" ? !x.fav && !x.usado && !x.lixo : x[bibFiltro];
  const itens = filtra(sec.itens, x => x.nome + x.nota).filter(passa);
  S.listaBib = itens;
  const n = f => sec.itens.filter(x => f === "todos" ? !x.lixo : f === "sem" ? !x.fav && !x.usado && !x.lixo : x[f]).length;
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Organizador</h1><p>Todas as pastas do projeto. Marque ⭐ favorito, ✓ usado ou ✗ lixo (teclas F, U, D no vídeo aberto).</p></div>
    <div class="acoes"><button class="btn" onclick="tentar(()=>api('/api/abrir',{rel:${js(sec.pasta)}}))">${ic("abrir")}Abrir pasta</button></div></div>
  <div class="filtros">${S.bib.map((s, i) => `<span class="chip ${i === bibSel ? "on" : ""}" onclick="bibSel=${i};redesenhar()">${esc(s.titulo)}<span class="n">${s.itens.length}</span></span>`).join("")}</div>
  <div class="filtros">${[["todos", "Todos"], ["fav", "⭐ Favoritos"], ["usado", "✓ Usados"], ["lixo", "✗ Lixo"], ["sem", "Sem marca"]].map(([k, t]) => `<span class="chip ${bibFiltro === k ? "on" : ""}" onclick="bibFiltro='${k}';redesenhar()">${t}<span class="n">${n(k)}</span></span>`).join("")}</div>
  <div class="grade">${itens.map((x, i) => `<div class="item ${x.lixo ? "apagado" : ""}" data-video="${esc(x.rel)}" onclick="abrirBib(${i})"><div class="tela"><img loading="lazy" src="${thumb(x.rel, 1, 300)}"></div>
    <div class="canto">${x.fav ? '<span class="etiq sertanejo">⭐</span>' : ""}${x.usado ? '<span class="etiq bom">✓ usado</span>' : ""}${x.lixo ? '<span class="etiq ruim">✗ lixo</span>' : ""}</div>
    <div class="rod"><b>${esc(x.nome)}</b><small>${esc(x.nota || x.mb + " MB")}</small></div></div>`).join("") || `<div class="vazio">${ic("pasta")}Nada aqui com esse filtro.</div>`}</div>`;
  ligarHover();
};
let bibAberto = -1;
function abrirBib(i) {
  const x = S.listaBib[i]; bibAberto = i;
  modal(`<div class="modal"><video src="${media(x.rel)}" controls autoplay></video><div class="info">
    <div class="faixa"><h2 style="flex:1;word-break:break-all">${esc(x.nome)}</h2>
      ${i > 0 ? `<button class="btn peq fant" onclick="abrirBib(${i - 1})">${ic("esq")}</button>` : ""}
      ${i < S.listaBib.length - 1 ? `<button class="btn peq fant" onclick="abrirBib(${i + 1})">${ic("seta")}</button>` : ""}
      <button class="btn peq fant" onclick="fecharModal()">${ic("x")}</button></div>
    <div class="dica" style="margin:0">${esc(S.bib[bibSel].titulo)} · ${x.mb} MB · ${i + 1} de ${S.listaBib.length}</div>
    <div class="dupla" id="bibMarcas">${botoesMarca(x)}</div>
    <label class="campo"><span>Nota</span><input class="inp" value="${esc(x.nota)}" placeholder="Ex.: boa pra capa de cabelo" onchange="marcarBib(${i},{nota:this.value})"></label>
    ${x.link ? `<a class="btn" href="${esc(x.link)}" target="_blank">${ic("link")}Ver post original</a>` : ""}
    <button class="btn" onclick="tentar(()=>api('/api/abrir',{rel:${js(x.rel)}}))">${ic("abrir")}Mostrar na pasta</button>
    <div class="dica">Setas ← → passam de vídeo. F, U e D marcam.</div>
  </div></div>`);
}
const botoesMarca = x => MARCAS.map(([k, i, t, tecla]) => `<button class="btn ${k === "lixo" ? "ruim" : "bom"} ${x[k] ? "on" : ""}" onclick="marcarBib(bibAberto,{${k}:!S.listaBib[bibAberto].${k}})">${ic(i)}${t} <span class="dica" style="margin:0">${tecla}</span></button>`).join("");
async function marcarBib(i, d) {
  const x = S.listaBib[i];
  await tentar(() => api("/api/videos/marcar", { rel: x.rel, ...d }));
  Object.assign(x, d);
  const el = $("#bibMarcas"); if (el) el.innerHTML = botoesMarca(x);
}
document.addEventListener("keydown", e => {
  if (!$("#fundo").classList.contains("on") || bibAberto < 0 || S.rota !== "biblioteca" || e.target.tagName === "INPUT") return;
  const k = e.key.toLowerCase(), x = S.listaBib[bibAberto];
  if (k === "arrowright" && bibAberto < S.listaBib.length - 1) abrirBib(bibAberto + 1);
  if (k === "arrowleft" && bibAberto > 0) abrirBib(bibAberto - 1);
  const m = { f: "fav", u: "usado", d: "lixo" }[k];
  if (m) marcarBib(bibAberto, { [m]: !x[m] });
});

// ----- configurações -----
TELAS.config = async () => {
  const c = S.estado.config;
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>Configurações</h1><p>Padrões usados em todas as montagens.</p></div></div>
  <div class="card" style="padding:18px;max-width:720px">
    <label class="campo"><span>Duração da intro: <b id="vDur">${c.dur}s</b></span><input type="range" min="1.5" max="5" step="0.5" value="${c.dur}" oninput="$('#vDur').textContent=this.value+'s'" onchange="cfg({dur:+this.value})"></label>
    <label class="campo"><span>Força do zoom in/out: <b id="vZoom">${Math.round(c.zoom * 1000) / 10}%</b></span><input type="range" min="0" max="0.1" step="0.005" value="${c.zoom}" oninput="$('#vZoom').textContent=Math.round(this.value*1000)/10+'%'" onchange="cfg({zoom:+this.value})"></label>
    <label class="campo"><span>Vídeos montados ao mesmo tempo</span><div class="seg">${[1, 2, 3, 4].map(n => `<button class="${c.paralelo === n ? "on" : ""}" onclick="cfg({paralelo:${n}}).then(()=>ir('config'))">${n}</button>`).join("")}</div>
      <div class="dica">Mais ao mesmo tempo é mais rápido, mas deixa o PC pesado.</div></label>
    <label class="campo"><span>Estilos padrão da música aleatória</span><div class="faixa">${["funk", "sertanejo", "outro"].map(e => `<span class="chip ${c.estilos.includes(e) ? "on" : ""}" onclick="cfg({estilos:${JSON.stringify(c.estilos)}.includes('${e}')?${JSON.stringify(c.estilos)}.filter(x=>x!=='${e}'):[...${JSON.stringify(c.estilos)},'${e}']}).then(()=>ir('config'))">${e}</span>`).join("")}</div></label>
    <div class="faixa" style="margin-top:8px"><button class="btn" onclick="tentar(()=>api('/api/abrir',{}))">${ic("abrir")}Abrir pasta do projeto</button></div>
  </div>
  <div class="card" style="padding:18px;max-width:720px;margin-top:14px">
    <h3 style="margin:0 0 12px">Gancho final</h3>
    <label class="campo"><span>Texto que aparece no fim do vídeo (vazio = sem gancho)</span><input class="inp" value="${esc(c.fim)}" onchange="cfg({fim:this.value})"></label>
    <label class="campo"><span>Duração do gancho: <b id="vFim">${c.fim_dur}s</b></span><input type="range" min="0.5" max="3" step="0.1" value="${c.fim_dur}" oninput="$('#vFim').textContent=this.value+'s'" onchange="cfg({fim_dur:+this.value})"></label>
  </div>
  <div class="card" style="padding:18px;max-width:720px;margin-top:14px">
    <h3 style="margin:0 0 4px">Legenda do post</h3><div class="dica" style="margin:0 0 12px">Vai junto em todo vídeo na hora de postar. Use {gancho} para colocar a legenda da intro no texto.</div>
    <label class="campo"><span>Texto padrão</span><textarea class="inp" style="min-height:120px" onchange="cfg({post_texto:this.value})">${esc(c.post_texto)}</textarea></label>
    <label class="campo"><span>Hashtags</span><textarea class="inp" onchange="cfg({post_hashtags:this.value})">${esc(c.post_hashtags)}</textarea></label>
  </div>`;
};
async function cfg(d) { await tentar(() => api("/api/config", d)); await atualizar(); }

// ---------- perfis ----------
let perfilAntes = "", perfilVisto = "", perfilEditando = "";
function seletorPerfil() {
  const p = S.estado.perfil;
  const h = `<div class="perfil-av">${esc(p.nome.slice(0, 1).toUpperCase())}</div><div class="perfil-txt"><small>Perfil</small><b>${esc(p.nome)}</b></div>${ic("seta")}`;
  if (h !== perfilAntes) { $("#perfil").innerHTML = h; perfilAntes = h; }
  const trocou = perfilVisto && perfilVisto !== p.id;
  perfilVisto = p.id;
  if (trocou) trocouPerfil();
}
function abrirPerfis() {
  const ps = S.estado.perfis, at = S.estado.perfil.id;
  modal(`<div class="modal simples modal-perfis"><div class="mp-cab"><h3>Perfis</h3><button class="btn peq fant" onclick="fecharModal()">${ic("x")}</button></div>
    <p class="dica" style="margin:0 0 14px">Cada perfil tem as próprias capas/modelos e vídeos prontos. Conversas, músicas e legendas são de todos.</p>
    <div class="lista-perfis">${ps.map(p => perfilEditando === p.id ? `
      <div class="lp on">
        <div class="perfil-av">${esc(p.nome.slice(0, 1).toUpperCase())}</div>
        <input class="inp" id="nomePerfil" value="${esc(p.nome)}" onkeydown="if(event.key==='Enter')salvarNomePerfil(${js(p.id)});if(event.key==='Escape'){event.stopPropagation();perfilEditando='';abrirPerfis()}">
        <button class="btn peq pri" onclick="salvarNomePerfil(${js(p.id)})">${ic("check")}Salvar</button>
        <button class="btn peq fant" onclick="perfilEditando='';abrirPerfis()">Cancelar</button>
      </div>` : `
      <div class="lp ${p.id === at ? "on" : ""}">
        <div class="perfil-av">${esc(p.nome.slice(0, 1).toUpperCase())}</div>
        <div class="perfil-txt"><b>${esc(p.nome)}</b><small>${esc(p.prontos)}</small></div>
        <button class="btn peq" onclick="perfilEditando=${js(p.id)};abrirPerfis()">Renomear</button>
        ${p.id === at ? `<span class="etiq azul">Em uso</span>` : `<button class="btn peq pri" onclick="trocarPerfil(${js(p.id)})">Usar</button>`}
        ${p.id !== at && p.id !== "p1" ? `<button class="btn peq perigo" title="Tirar da lista" onclick="removerPerfil(${js(p.id)})">${ic("lixo")}</button>` : ""}
      </div>`).join("")}</div>
    <div class="faixa" style="margin-top:16px;flex-wrap:nowrap"><input class="inp" id="novoPerfil" placeholder="Nome do novo perfil" onkeydown="if(event.key==='Enter')criarPerfil()">
      <button class="btn pri" style="flex:none" onclick="criarPerfil()">${ic("mais")}Criar perfil</button></div></div>`);
  setTimeout(() => { const i = $(perfilEditando ? "#nomePerfil" : "#novoPerfil"); if (i) { i.focus(); if (perfilEditando) i.select(); } }, 50);
}
async function trocarPerfil(id) {
  if (!await tentar(() => api("/api/perfis/trocar", { id }))) return;
  fecharModal(); await atualizar();
}
async function criarPerfil() {
  const nome = $("#novoPerfil").value.trim();
  if (!nome) return aviso("Escreva o nome do perfil.", "erro");
  if (await tentar(() => api("/api/perfis/criar", { nome }), `Perfil criado: ${nome}`)) { fecharModal(); await atualizar(); }
}
async function salvarNomePerfil(id) {
  const nome = $("#nomePerfil").value.trim();
  if (!nome) return aviso("Escreva o nome do perfil.", "erro");
  if (!await tentar(() => api("/api/perfis/renomear", { id, nome }), "Nome do perfil salvo.")) return;
  perfilEditando = ""; await atualizar(); abrirPerfis();
}
async function removerPerfil(id) {
  const p = S.estado.perfis.find(x => x.id === id);
  const pasta = p.prontos.split("/").slice(0, -1).join("/") || p.prontos;
  if (!await dialogo({ titulo: `Tirar o perfil "${p.nome}" da lista?`, texto: `Nenhum arquivo é apagado: as fotos e vídeos continuam na pasta ${pasta}.`, ok: "Tirar da lista", perigo: true })) return;
  if (await tentar(() => api("/api/perfis/remover", { id }), "Perfil tirado da lista.")) { await atualizar(); abrirPerfis(); }
}
function trocouPerfil() {
  C.capa = null; L.capas.clear(); SEL.clear(); filtroP = ""; marcaP = "";
  aviso(`Perfil em uso: ${S.estado.perfil.nome}`, "ok");
  ir(S.rota);
}

// ---------- diálogo (no lugar de confirm/prompt, que não abrem em todas as janelas) ----------
let fimDialogo = null;
function dialogo({ titulo, texto = "", ok = "Confirmar", perigo = false }) {
  if (fimDialogo) fecharDialogo(false);
  $("#dialogo").innerHTML = `<div class="modal simples dlg"><h3>${esc(titulo)}</h3>${texto ? `<p>${esc(texto)}</p>` : ""}
    <div class="faixa" style="justify-content:flex-end"><button class="btn fant" onclick="fecharDialogo(false)">Cancelar</button>
    <button class="btn ${perigo ? "perigo-cheio" : "pri"}" id="dlgOk" onclick="fecharDialogo(true)">${esc(ok)}</button></div></div>`;
  $("#fundo2").classList.add("on");
  setTimeout(() => $("#dlgOk")?.focus(), 30);
  return new Promise(res => { fimDialogo = res; });
}
function fecharDialogo(v) {
  $("#fundo2").classList.remove("on"); $("#dialogo").innerHTML = "";
  const f = fimDialogo; fimDialogo = null; if (f) f(v);
}

// ---------- modal ----------
function modal(html) { $("#modal").innerHTML = html; $("#fundo").classList.add("on"); }
function fecharModal() { perfilEditando = ""; $("#fundo").classList.remove("on"); $("#modal").innerHTML = ""; if (S.rota === "biblioteca" && bibAberto >= 0) { bibAberto = -1; redesenhar(); } }

// ---------- chat com o Claude ----------
const CH = { aberto: false, ocupado: false, assin: "", desde: 0, ultimoTxt: "" };
// markdown do Claude: títulos, negrito, itálico, código, blocos de código, listas, links e tabelas simples
function mdInline(t) {
  return t.replace(/`([^`]+)`/g, (_, c) => `<code>${c}</code>`)
    .replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/(^|[\s(])\*([^*\n]+)\*(?=[\s).,!?:;]|$)/g, "$1<i>$2</i>")
    .replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>')
    .replace(/(^|[\s(])(https?:\/\/[^\s<)]+)/g, '$1<a href="$2" target="_blank" rel="noopener">$2</a>');
}
function mdSimples(t) {
  const blocos = esc(t || "").split(/```[^\n]*\n?/);
  let h = "";
  blocos.forEach((bl, i) => {
    if (i % 2) { h += `<pre><code>${bl.replace(/\n$/, "")}</code></pre>`; return; }
    let lista = "", tab = [];
    const fechaLista = () => { if (lista) { h += `</${lista}>`; lista = ""; } };
    const fechaTab = () => {
      if (!tab.length) return;
      const lin = tab.filter(l => !/^\|?\s*:?-{2,}/.test(l)).map(l => l.replace(/^\||\|$/g, "").split("|").map(c => mdInline(c.trim())));
      h += `<div class="tab-md"><table>${lin.map((c, j) => `<tr>${c.map(x => j ? `<td>${x}</td>` : `<th>${x}</th>`).join("")}</tr>`).join("")}</table></div>`;
      tab = [];
    };
    for (const l of bl.split("\n")) {
      if (/^\s*\|.*\|\s*$/.test(l)) { fechaLista(); tab.push(l.trim()); continue; }
      fechaTab();
      let m;
      if ((m = l.match(/^\s*[-*•] (.*)/))) { if (lista !== "ul") { fechaLista(); h += "<ul>"; lista = "ul"; } h += `<li>${mdInline(m[1])}</li>`; continue; }
      if ((m = l.match(/^\s*\d+[.)] (.*)/))) { if (lista !== "ol") { fechaLista(); h += "<ol>"; lista = "ol"; } h += `<li>${mdInline(m[1])}</li>`; continue; }
      fechaLista();
      if ((m = l.match(/^#{1,4} (.*)/))) { h += `<div class="tit-md">${mdInline(m[1])}</div>`; continue; }
      if (/^\s*(-{3,}|\*{3,})\s*$/.test(l)) { h += "<hr>"; continue; }
      h += l.trim() ? `<p>${mdInline(l)}</p>` : "";
    }
    fechaLista(); fechaTab();
  });
  return h;
}
function chatHora(t) { return t ? new Date(t * 1000).toLocaleTimeString("pt-BR", { hour: "2-digit", minute: "2-digit" }) : ""; }
function chatCopiar(i, b) {
  navigator.clipboard.writeText(CH.msgs[i]?.texto || "").then(() => { b.textContent = "Copiado"; setTimeout(() => b.textContent = "Copiar", 1200); });
}
function chatRepetir() {
  const ult = [...(CH.msgs || [])].reverse().find(m => m.quem === "voce");
  if (!ult || CH.ocupado) return;
  $("#chatTxt").value = ult.texto; chatEnviar();
}
function chatDescer() { const b = $("#chatMsgs"); b.scrollTo({ top: b.scrollHeight, behavior: "smooth" }); }
function chatSugestao(t) { $("#chatTxt").value = t; chatAutoAltura(); $("#chatTxt").focus(); }
function chatAutoAltura() { const t = $("#chatTxt"); t.style.height = "auto"; t.style.height = Math.min(t.scrollHeight, 200) + "px"; $("#chatEnviar").classList.toggle("ativo", !!t.value.trim() || CH.ocupado); }
// chat encaixado do lado direito: o app encolhe em vez de ficar por baixo
function chatMostrar(on) {
  CH.aberto = on;
  $("#chat").classList.toggle("on", on); $("#chatBtn").classList.toggle("on", on);
  document.body.classList.toggle("chat-on", on);
  localStorage.chatAberto = on ? "1" : "";
  ajustarEspaco();
  if (on) { CH.assin = ""; chatAtualizar(); contaAtualizar(); setTimeout(() => $("#chatTxt").focus(), 220); }
}
// ---------- conta do Claude: cada PC entra com a propria conta ----------
async function contaAtualizar() {
  let c; try { c = await api("/api/chat/conta"); } catch { return; }
  CH.conta = c;
  $("#chatConta").textContent = c.logado ? "Sair" : "Entrar";
  $("#chatConta").title = c.logado ? `Conectado como ${c.email}${c.plano ? " (" + c.plano + ")" : ""}. Clique para sair.` : "Entrar com a sua conta do Claude";
  $("#chatLogin").innerHTML = !c.instalado
    ? `<div class="m erro">Claude Code não está instalado neste PC. Rode <b>instalar.ps1</b> na pasta do projeto.</div>`
    : c.logado ? `<small class="conta-ok">Conta: ${esc(c.email)}</small>`
    : `<div class="dica"><b>Entre com a sua conta do Claude</b> para usar o chat.<br>Vai abrir uma janela e o navegador: faça o login lá e volte aqui.<br><button class="btn pri peq" onclick="chatConta()" style="margin-top:8px">Entrar com minha conta</button></div>`;
  $("#chatTxt").disabled = !c.logado;
}
async function chatConta() {
  if (CH.conta?.logado) {
    if (!confirm(`Sair da conta ${CH.conta.email}?`)) return;
    await tentar(() => api("/api/chat/sair", {}));
    return contaAtualizar();
  }
  if (!(await tentar(() => api("/api/chat/entrar", {})))) return;
  aviso("Faça o login na janela que abriu", "ok", 6000);
  // espera o login terminar (ate 5 min)
  for (let i = 0; i < 100; i++) {
    await new Promise(r => setTimeout(r, 3000));
    await contaAtualizar();
    if (CH.conta?.logado) return aviso(`Conectado como ${CH.conta.email}`, "ok");
  }
}
// ---------- celular (scrcpy) ----------
async function celularAbrir() {
  if (await tentar(() => api("/api/celular/abrir", {}))) aviso("Abrindo o celular numa janela", "ok");
}
function chatAbrir() { chatMostrar(!CH.aberto); }
function chatFechar() { chatMostrar(false); }
// espaco livre para o app (tirando o chat): decide se o menu lateral fica so com icones
function ajustarEspaco() {
  const livre = window.innerWidth - (CH.aberto && window.innerWidth > 1000 ? (+localStorage.chatW || 420) : 0);
  document.body.classList.toggle("compacto", livre < 1150);
  document.body.classList.toggle("apertado", livre < 1300);
}
addEventListener("resize", ajustarEspaco);
function chatLargura(w) {
  w = Math.round(Math.max(320, Math.min(w, window.innerWidth * 0.6)));
  document.documentElement.style.setProperty("--chatw", w + "px");
  localStorage.chatW = w;
  ajustarEspaco();
}
function chatLargo() { chatLargura((+localStorage.chatW || 420) > 520 ? 420 : 640); }
(() => {
  const alca = $("#chatAlca");
  alca.addEventListener("mousedown", e => {
    e.preventDefault(); document.body.classList.add("arrastando");
    const mover = ev => chatLargura(window.innerWidth - ev.clientX);
    const soltar = () => { document.body.classList.remove("arrastando"); removeEventListener("mousemove", mover); removeEventListener("mouseup", soltar); };
    addEventListener("mousemove", mover); addEventListener("mouseup", soltar);
  });
  alca.addEventListener("dblclick", () => chatLargura(420));
  if (localStorage.chatW) chatLargura(+localStorage.chatW);
})();
const CH_ENV = '<svg viewBox="0 0 24 24"><path d="M12 19V5M5.5 11.5 12 5l6.5 6.5"/></svg>';
const CH_PARAR = '<svg viewBox="0 0 24 24"><rect x="7" y="7" width="10" height="10" rx="2" fill="currentColor" stroke="none"/></svg>';
function chatMsgHtml(m, i, ult, ocupado) {
  if (m.quem === "voce") return `<div class="m voce"><div class="bolha">${esc(m.texto)}</div>
    <div class="m-acoes"><time>${chatHora(m.t)}</time><button onclick="chatEditar(${i})">Editar</button><button onclick="chatCopiar(${i},this)">Copiar</button></div></div>`;
  if (m.quem === "erro") {
    const parado = m.texto === "Parado";
    return `<div class="m erro"><div class="m-cab"><span class="av av-erro">!</span><b>${parado ? "Resposta interrompida" : "O Claude não conseguiu responder"}</b><time>${chatHora(m.t)}</time></div>
      ${parado ? "" : `<details class="err-txt"><summary>Ver detalhes</summary><pre>${esc(m.texto)}</pre></details>`}
      ${ult && !ocupado ? `<button class="btn peq" onclick="chatRepetir()">${ic("refazer")}Tentar de novo</button>` : ""}</div>`;
  }
  return `<div class="m claude"><div class="m-cab"><img class="av" src="/web/logo.svg" alt=""><b>Claude</b><time>${chatHora(m.t)}</time></div>
    <div class="m-corpo">${mdSimples(m.texto)}</div>
    <div class="m-acoes">${m.passos?.length ? `<details><summary>${m.passos.length} passo(s) feitos</summary>${m.passos.map(p => `<div>✓ ${esc(p)}</div>`).join("")}</details>` : ""}
      <button onclick="chatCopiar(${i},this)">Copiar</button>${ult && !ocupado ? `<button onclick="chatRepetir()">Refazer</button>` : ""}</div></div>`;
}
async function chatAtualizar() {
  if ((!CH.aberto && !CH.ocupado) || CH.puxando) return;
  let r;
  CH.puxando = true;
  try { r = await api("/api/chat"); CH.offline = false; }
  catch { if (!CH.offline && CH.aberto) { CH.offline = true; $("#chatSub").textContent = "Sem conexão com o estúdio"; $("#chat").classList.add("offline"); } return; }
  finally { CH.puxando = false; }
  $("#chat").classList.remove("offline");
  const terminou = CH.ocupado && !r.ocupado;
  CH.ocupado = r.ocupado; CH.msgs = r.msgs; CH.antigas = r.antigas || []; CH.id = r.id;
  $("#chatBtn").classList.toggle("pensando", r.ocupado);
  $("#chat").classList.toggle("ocupado", r.ocupado);
  const env = $("#chatEnviar");
  if (env.dataset.modo !== String(r.ocupado)) { env.dataset.modo = r.ocupado; env.innerHTML = r.ocupado ? CH_PARAR : CH_ENV; env.title = r.ocupado ? "Parar a resposta" : "Enviar (Enter)"; }
  env.classList.toggle("parar", r.ocupado);
  const seg = Math.max(0, Math.round(Date.now() / 1000 - r.inicio));
  $("#chatSub").textContent = r.ocupado ? `Trabalhando · ${seg < 60 ? seg + " s" : Math.floor(seg / 60) + " min " + (seg % 60) + " s"}` : "Pronto";
  $("#chatHistBtn").classList.toggle("tem", CH.antigas.length > 0);
  if (CH.histAberto) chatHistDesenhar();
  const assin = JSON.stringify([r.id, r.msgs.length, r.ocupado, r.passos, r.texto]);
  if (assin !== CH.assin && CH.aberto) {
    CH.assin = assin;
    const box = $("#chatMsgs"), noFim = box.scrollHeight - box.scrollTop - box.clientHeight < 80;
    const ultErro = r.msgs.length && r.msgs.at(-1).quem === "erro";
    let h = r.msgs.map((m, i) => chatMsgHtml(m, i, i === r.msgs.length - 1, r.ocupado)).join("");
    if (r.ocupado) h += `<div class="m claude vivo"><div class="m-cab"><img class="av" src="/web/logo.svg" alt=""><b>Claude</b><span class="digitando"><i></i><i></i><i></i></span></div>
      ${r.texto ? `<div class="m-corpo rascunho">${mdSimples(r.texto)}</div>` : ""}
      <div class="passos-vivo">${r.passos.slice(-4, -1).map(p => `<span>✓ ${esc(p)}</span>`).join("")}<span class="ult">${esc(r.passos.at(-1) || "Pensando…")}</span></div></div>`;
    if (!h) h = `<div class="dica"><img src="/web/logo.svg" alt=""><b>Como posso ajudar?</b>
      <span>Eu vejo seus vídeos, perfis e agendamentos e faço as coisas direto no estúdio.</span>
      <div class="sugs">${[["filme", "Separa mais 5 vídeos de cada conta para postar"], ["calendario", "Quantos vídeos estão agendados essa semana?"], ["refazer", "Refaz as legendas dos vídeos reprovados"], ["mais", "Monta 10 vídeos novos no perfil atual"]].map(([i, t]) => `<button onclick="chatSugestao(this.innerText)">${ic(i)}<span>${t}</span></button>`).join("")}</div></div>`;
    box.innerHTML = h;
    if (noFim || terminou || !CH.desenhado) box.scrollTop = box.scrollHeight;
    CH.desenhado = true;
    chatBotaoDescer();
    if (ultErro && terminou) aviso("O Claude não conseguiu responder. Veja no chat.", "erro", 6000);
  }
  if (terminou) {
    if (!CH.aberto) aviso("O Claude respondeu. Abra o chat (Ctrl+J) para ver.", "ok", 7000);
    await carregar("videos", "capas", "conversas", "musicas", "legendas").catch(() => {});
    if (!$("#fundo").classList.contains("on")) redesenhar();
  }
}
// conversas anteriores
function chatHistorico() { CH.histAberto = !CH.histAberto; $("#chatHist").classList.toggle("on", CH.histAberto); $("#chatHistBtn").classList.toggle("on", CH.histAberto); chatHistDesenhar(); }
function chatHistDesenhar() {
  const l = CH.antigas || [], atual = (CH.msgs || []).length;
  const h = `<div class="hist-cab"><b>Conversas</b><button class="btn peq pri" onclick="chatNova()">${ic("mais")}Nova</button></div>
    ${atual ? `<div class="hist-it atual"><div><b>${esc((CH.msgs.find(m => m.quem === "voce")?.texto || "Conversa atual").slice(0, 60))}</b><small>Aberta agora · ${atual} mensagens</small></div></div>` : ""}
    ${l.map(c => `<div class="hist-it" onclick="chatAbrirConversa('${c.id}')"><div><b>${esc(c.titulo)}</b><small>${ha(c.t)} · ${c.n} mensagens</small></div>
      <button class="hist-x" title="Apagar" onclick="event.stopPropagation();chatApagarConversa('${c.id}')">${ic("lixo")}</button></div>`).join("")}
    ${!l.length && !atual ? `<div class="hist-vazio">Nenhuma conversa ainda.</div>` : ""}`;
  if ($("#chatHist").innerHTML !== h) $("#chatHist").innerHTML = h;
}
async function chatAbrirConversa(id) {
  if (!(await tentar(() => api("/api/chat/abrir", { id })))) return;
  CH.histAberto = true; chatHistorico(); CH.assin = ""; CH.desenhado = false; chatAtualizar();
}
async function chatApagarConversa(id) {
  if (!(await dialogo({ titulo: "Apagar esta conversa?", texto: "Ela sai do histórico. O que o Claude já fez continua feito.", ok: "Apagar", perigo: true }))) return;
  await tentar(() => api("/api/chat/apagar", { id })); CH.assin = ""; chatAtualizar();
}
function chatEditar(i) { const m = CH.msgs?.[i]; if (!m) return; $("#chatTxt").value = m.texto; chatAutoAltura(); $("#chatTxt").focus(); }
function chatBotaoDescer() { const b = $("#chatMsgs"); $("#chatDesce").classList.toggle("on", b.scrollHeight - b.scrollTop - b.clientHeight > 160); }
$("#chatMsgs").addEventListener("scroll", chatBotaoDescer);
async function chatEnviar() {
  if (CH.ocupado) return tentar(() => api("/api/chat/parar", {}));
  const t = $("#chatTxt").value.trim(); if (!t) return;
  $("#chatTxt").value = ""; chatAutoAltura();
  const ok = await tentar(async () => { await api("/api/chat", { msg: t }); CH.ocupado = true; return true; });
  if (!ok) { $("#chatTxt").value = t; chatAutoAltura(); return; }
  CH.assin = ""; chatAtualizar();
  setTimeout(chatDescer, 60);
}
async function chatNova() {
  if (!(CH.msgs || []).length) { $("#chatTxt").focus(); return; }
  if (!(await tentar(() => api("/api/chat/nova", {})))) return;
  if (CH.histAberto) chatHistorico();
  CH.assin = ""; CH.desenhado = false; await chatAtualizar(); $("#chatTxt").focus();
  aviso("Conversa nova. A anterior ficou no histórico.", "ok", 2500);
}
$("#chatTxt").addEventListener("keydown", e => {
  if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); chatEnviar(); }
  if (e.key === "ArrowUp" && !e.target.value) { const u = [...(CH.msgs || [])].reverse().find(m => m.quem === "voce"); if (u) { e.preventDefault(); e.target.value = u.texto; chatAutoAltura(); } }
  if (e.key === "Escape" && CH.ocupado) { e.stopPropagation(); tentar(() => api("/api/chat/parar", {})); }
});
$("#chatTxt").addEventListener("input", chatAutoAltura);

// ---------- ciclo ----------
let antes = "", versaoApp = "", refeitosAgora = 0;
let cicloRodando = false;
async function atualizar() {
  if (cicloRodando) return;
  cicloRodando = true;
  try { await atualizarCiclo(); } finally { cicloRodando = false; }
}
async function atualizarCiclo() {
  try {
    let pg;
    try { pg = await (await fetch("/api/ping")).json(); conexao(true); }
    catch { conexao(false); return; }
    // servidor ou interface atualizados: recarrega sozinho (espera se tiver janela aberta ou texto no chat)
    if (pg.versao && versaoApp && pg.versao !== versaoApp && !$("#fundo").classList.contains("on") && !$("#chatTxt").value.trim()) {
      sessionStorage.chatAberto = $("#chat").classList.contains("on") ? "1" : "";
      return location.reload();
    }
    versaoApp = versaoApp || pg.versao;
    S.estado = await api("/api/estado");
  } catch { return; }
  if (S.rota === "agendados") { agMarcarVisto(); const ac = $("#autoCard"); if (ac && ac.innerHTML !== autoCard()) ac.innerHTML = autoCard(); }
  agAvisar(); autoAlerta();
  barraTopo(); menu(); seletorPerfil();
  const assin = S.estado.fila.map(t => t.id + t.status + t.progresso).join();
  const terminou = antes && S.estado.fila.some(t => t.status === "ok" && !antes.includes(t.id + "ok"));
  if (assin !== antes) {
    if (S.rota === "fila") TELAS.fila();
    const novos = antes ? S.estado.fila.filter(t => t.status === "ok" && t.refazer && !antes.includes(t.id + "ok")) : [];
    const aindaRefaz = S.estado.fila.some(t => t.refazer && ["fila", "rodando"].includes(t.status));
    if (novos.length) refeitosAgora += novos.length;
    if (refeitosAgora && !aindaRefaz) {
      aviso(`Pronto! ${refeitosAgora} vídeo(s) refeito(s). Estão marcados com "Refeito" nos Vídeos prontos.`, "ok", 9000);
      refeitosAgora = 0;
      if (S.rota === "prontos" && marcaP === "refazendo") marcaP = "refeito";
      if (S.rota === "separar") TELAS.separar();
    }
    if (S.rota === "prontos" && !terminou) TELAS.prontos(true);
    if (S.rota === "separar" && !terminou) TELAS.separar(true);
    if (terminou) {
      if (S.estado.fila.some(t => t.tipo === "musica" && t.status === "ok")) await carregar("musicas");
      if (S.rota === "prontos") TELAS.prontos();
      if (S.rota === "separar") TELAS.separar();
      if (S.rota === "musicas") TELAS.musicas(true);
    }
    antes = assin;
  }
  if (S.rota === "painel" && $("#ativ")) $("#ativ").innerHTML = atividadeHtml();
  autoRecarregar();
}

// ---------- atualizar a tela ----------
// Muda sozinho quando algo muda por fora (Claude, automações, outro perfil); o botão Atualizar e o F5 forçam.
const TELAS_AUTO = ["painel", "prontos", "separar", "postados", "agendados", "interacoes", "conversas", "capas", "musicas", "biblioteca"];
let dadosAntes = "";
function assinDados() {
  const e = S.estado, st = e.stats;
  return [e.perfil.id, st.videos, st.separados, st.postados, st.bons, st.ruins, st.capas, st.conversas, st.conversas_total, st.musicas,
    e.atividade[0]?.t || "", e.agendados.length, e.agendados.filter(a => a.status === "postado").length].join("|");
}
async function redesenharMantendo() {
  const t = $("#tela"), y = t.scrollTop;
  await TELAS[S.rota]();
  t.scrollTop = y;
}
async function autoRecarregar() {
  const a = assinDados();
  if (!dadosAntes) { dadosAntes = a; return; }
  if (a === dadosAntes) return;
  dadosAntes = a;
  const digitando = document.activeElement && ["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement.tagName) && document.activeElement.id !== "busca";
  if (!TELAS_AUTO.includes(S.rota) || $("#fundo").classList.contains("on") || digitando || tocando) return;
  if (S.rota === "prontos" || S.rota === "separar") { const q = S.q; await redesenharMantendo(); S.q = q; return; }
  await redesenharMantendo();
}
let atualizando = false;
async function atualizarTela() {
  if (atualizando) return;
  atualizando = true;
  const btn = $("#btnAtualizar"); btn.classList.add("girando"); btn.disabled = true;
  try {
    while (cicloRodando) await espera(100);
    await atualizar();
    if (!S.estado) throw new Error("Sem conexão com o estúdio. Ele está religando, tente de novo em alguns segundos.");
    await carregar("capas", "conversas", "musicas", "videos", "legendas");
    const q = S.q;
    if ($("#fundo").classList.contains("on")) { /* janela aberta: não mexe na tela de trás */ }
    else await redesenharMantendo();
    if (q) { S.q = q; $("#busca").value = q; redesenhar(); }
    dadosAntes = assinDados();
    btn.classList.add("feito"); setTimeout(() => btn.classList.remove("feito"), 1200);
  } catch (e) { aviso(e.message, "erro", 6000); }
  finally { atualizando = false; btn.classList.remove("girando"); btn.disabled = false; }
}

document.addEventListener("keydown", e => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); $("#busca").focus(); }
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "j") { e.preventDefault(); chatAbrir(); }
  if (e.key === "F5" || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "r")) { e.preventDefault(); atualizarTela(); }
  if (e.key === "Escape") { if (fimDialogo) fecharDialogo(false); else fecharModal(); }
});
$("#busca").oninput = e => { S.q = e.target.value; if (!["painel", "fila", "config"].includes(S.rota)) redesenhar(); };

(async () => {
  $("#seta").innerHTML = ic("seta"); $("#lupa").innerHTML = ic("busca"); $("#maisTopo").innerHTML = ic("mais"); $("#atuIc").innerHTML = ic("refazer");
  if (window.janela) {
    document.body.classList.add("nativo");
    $("#ctl").innerHTML = `<button title="Minimizar" onclick="janela.min()"><svg viewBox="0 0 24 24" class="i"><path d="M5 12h14"/></svg></button>
      <button title="Maximizar" onclick="janela.max()"><svg viewBox="0 0 24 24" class="i"><rect x="5" y="5" width="14" height="14" rx="2"/></svg></button>
      <button class="fechar" title="Fechar" onclick="janela.fechar()">${ic("x")}</button>`;
  }
  $("#engrenagem").innerHTML = ic("config"); $("#statusIc").innerHTML = ic("monitor");
  $("#chatIc").innerHTML = ic("conversa"); $("#chatX").innerHTML = ic("x"); $("#chatLarg").innerHTML = ic("largura");
  $("#chatHistBtn").innerHTML = ic("relogio"); $("#chatNovaBtn").innerHTML = ic("mais"); $("#chatEnviar").innerHTML = CH_ENV;
  api("/api/chat").then(r => { CH.ocupado = r.ocupado; }).catch(() => {});
  setInterval(chatAtualizar, 1000);

  // servidor ainda subindo: tenta de novo em vez de ficar com a tela em branco
  for (let n = 0; !S.estado; n++) {
    await atualizar();
    if (S.estado) break;
    if (n === 3) $("#bootMsg").textContent = "Esperando o servidor do estúdio responder…";
    await new Promise(r => setTimeout(r, 1500));
  }
  const r = location.hash.slice(1);
  await ir(TELAS[r] ? r : "painel");
  // primeira tela desenhada: tira a tela de carregamento
  $("#boot").classList.add("sai"); setTimeout(() => $("#boot").remove(), 400);
  window.janela?.pronto?.();
  setInterval(atualizar, 1500);
  if (sessionStorage.chatAberto || localStorage.chatAberto) { sessionStorage.chatAberto = ""; chatMostrar(true); }
  ajustarEspaco();
})();


// ----- UGC: vídeos da "atendente" feita no Muse. Cada projeto tem chat próprio com o Claude -----
const U = { d: null, id: null, poll: null };
const UGC_ST = { roteiro: ["Roteiro", "cinza"], gerar: ["Gerar no Muse", "azul"], revisar: ["Revisar vídeo", "amarelo"], aprovado: ["Aprovado", "verde"], agendado: ["Agendado", "verde"] };
async function ugcCarregar() { U.d = await api("/api/ugc"); if (!U.id && U.d.projetos.length) U.id = U.d.projetos[0].id; }
TELAS.ugc = async () => { await ugcCarregar(); ugcDesenhar(); ugcVigia(); };
function ugcProj() { return (U.d?.projetos || []).find(x => x.id === U.id); }
function ugcDesenhar() {
  const d = U.d, pr = ugcProj();
  const contas = (S.estado?.perfis || []).map(x => x.nome);
  const roda = d.ocupado && pr && d.ocupado_id === pr.id;
  const ordem = ["roteiro", "gerar", "revisar", "aprovado"];
  const at = pr ? Math.max(0, ordem.indexOf(pr.status === "agendado" ? "aprovado" : pr.status)) : 0;
  const passo = (n, t, sub, corpo) => `<section class="ug-passo ${n - 1 < at ? "feito" : n - 1 === at ? "agora" : ""}">
      <header><span class="ug-n">${n - 1 < at ? ic("check") : n}</span><div><b>${t}</b><small>${sub}</small></div></header>
      <div class="ug-corpo">${corpo}</div></section>`;
  $("#tela").innerHTML = `
  <div class="tit"><div><h1>UGC · Atendente</h1><p>Fale a ideia, o Claude escreve. Você gera no Muse, sobe e aprova.</p></div>
    <div class="acoes"><button class="btn" onclick="ugcAtendente()">${ic("olho")}Atendente</button>
      <button class="btn pri" onclick="ugcNovo()">${ic("mais")}Novo vídeo</button></div></div>
  ${!pr ? `<div class="card ug-vazio">${ic("olho")}<b>Nenhum vídeo ainda</b><p>Clique em <b>Novo vídeo</b> e conte a ideia pro Claude.</p></div>` : `
  <div class="ug-topo">
    <select class="ug-sel" onchange="U.id=this.value;ugcDesenhar()">${d.projetos.map(x => `<option value="${esc(x.id)}" ${x.id === U.id ? "selected" : ""}>${esc(x.titulo)} · ${UGC_ST[x.status]?.[0] || x.status}</option>`).join("")}</select>
    <button class="btn fant peq" onclick="ugcRenomear()">Renomear</button>
    <button class="btn fant peq perigo" onclick="ugcApagar()">${ic("lixo")}Apagar</button>
  </div>
  <div class="ug-grade">
    <div class="card ug-chat">
      <div class="ug-chat-tit">${ic("conversa")}<b>Conversa com o Claude</b>${roda ? `<span class="ug-pensa">pensando…</span>` : ""}</div>
      <div class="ug-msgs" id="ugcMsgs">${pr.msgs.map(m => `<div class="ug-m ${m.quem}">${esc(m.texto).replace(/\n/g, "<br>")}</div>`).join("") || `<div class="ug-dica">Diga o que quer no vídeo, do seu jeito.<br><i>Ex.: "ela avisando que os testes voltaram e pra chamar no direct"</i></div>`}
        ${roda ? `<div class="ug-m claude escrevendo">${esc(d.texto || "…").replace(/\n/g, "<br>")}</div>` : ""}</div>
      <div class="ug-env"><textarea id="ugcTxt" rows="1" placeholder="Escreva aqui…" onkeydown="if(event.key==='Enter'&&!event.shiftKey){event.preventDefault();ugcEnviar()}"></textarea>
        ${roda ? `<button class="btn" onclick="api('/api/ugc/parar',{})">Parar</button>` : `<button class="btn pri" onclick="ugcEnviar()">Enviar</button>`}</div>
    </div>
    <div class="ug-passos">
      ${passo(1, "Roteiro", "O que ela fala", pr.roteiro ? `<p class="ug-fala">“${esc(pr.roteiro)}”</p>` : `<p class="ug-falta">O Claude preenche quando vocês fecharem a ideia.</p>`)}
      ${passo(2, "Gerar no Muse", "Copie o prompt e cole lá", pr.prompt_muse ? `<div class="ug-acoes">
          <button class="btn pri" onclick="ugcMuse()">${ic("tela")}Copiar e abrir Muse</button>
          <select id="ugcContaMuse" class="ug-mini" title="Abrir no Chrome de">${contas.map(c => `<option>${esc(c)}</option>`).join("")}</select></div>
          <details><summary>Ver prompt</summary><p class="ug-prompt">${esc(pr.prompt_muse)}</p></details>` : `<p class="ug-falta">Aparece aqui quando o roteiro estiver pronto.</p>`)}
      ${passo(3, "Vídeo", "Suba o vídeo que o Muse gerou", `${pr.video ? `<video src="${media(pr.video)}" controls playsinline class="ug-video"></video>` : ""}
          <label class="btn ${!pr.video && at === 1 ? "pri" : ""} ug-subir">${ic("mais")}${pr.video ? "Trocar vídeo" : "Subir vídeo"}<input type="file" accept="video/*" hidden onchange="ugcSubir(this.files[0])"></label>`)}
      ${passo(4, "Postar", pr.status === "aprovado" || pr.status === "agendado" ? "Aprovado" : "Onde e quando", `
          <div class="ug-chips">${contas.map(c => `<button class="ug-chip ${pr.contas?.includes(c) ? "on" : ""}" onclick="ugcConta(${js(c)},${!pr.contas?.includes(c)})">@${esc(c)}</button>`).join("")}</div>
          <div class="ug-quando"><input type="date" value="${esc(pr.data)}" onchange="ugcSalvar({data:this.value})"><input type="time" value="${esc(pr.hora)}" onchange="ugcSalvar({hora:this.value})"></div>
          ${pr.status === "aprovado" || pr.status === "agendado" ? `<div class="ug-ok">${ic("check")}Aprovado</div>` : `<button class="btn ${pr.video ? "pri" : ""} ug-largo" onclick="ugcAprovar()">${ic("check")}Aprovar</button>`}`)}
    </div>
  </div>`}`;
  const ms = $("#ugcMsgs"); if (ms) ms.scrollTop = ms.scrollHeight;
}
function ugcAtendente() {
  modal(`<div class="modal simples" style="width:560px"><div class="ug-acoes" style="justify-content:space-between"><h2 style="margin:0">A atendente</h2><button class="btn fant peq" onclick="fecharModal()">${ic("x")}</button></div>
    <p class="ug-falta">Descrição fixa dela. Vai junto em todo prompt pra ser sempre a mesma pessoa.</p>
    <textarea id="ugcModelo" class="ug-modelo" rows="9">${esc(U.d.modelo || "")}</textarea>
    <div class="ug-acoes" style="justify-content:flex-end"><button class="btn" onclick="fecharModal()">Cancelar</button>
      <button class="btn pri" onclick="ugcSalvar({modelo:$('#ugcModelo').value,id:''}).then(()=>{fecharModal();aviso('Atendente salva','ok',2000)})">Salvar</button></div></div>`);
}
async function ugcRenomear() {
  const t = prompt("Nome do vídeo", ugcProj()?.titulo || ""); if (!t) return;
  await ugcSalvar({ titulo: t }); ugcDesenhar();
}
function ugcVigia() {
  clearInterval(U.poll);
  U.poll = setInterval(async () => {
    if (S.rota !== "ugc") return clearInterval(U.poll);
    const foco = document.activeElement; if (foco && /TEXTAREA|INPUT|SELECT/.test(foco.tagName) && foco.id !== "ugcTxt") return;
    const antes = JSON.stringify(U.d); const txt = $("#ugcTxt")?.value || "";
    await ugcCarregar();
    if (JSON.stringify(U.d) !== antes) { ugcDesenhar(); if ($("#ugcTxt")) { $("#ugcTxt").value = txt; if (foco?.id === "ugcTxt") $("#ugcTxt").focus(); } }
  }, 2000);
}
async function ugcNovo() { const r = await tentar(() => api("/api/ugc/novo", {})); if (r) { U.id = r.id; await ugcCarregar(); ugcDesenhar(); } }
async function ugcSalvar(campos) { await tentar(() => api("/api/ugc/salvar", { id: U.id, ...campos })); await ugcCarregar(); }
async function ugcEnviar() {
  const t = $("#ugcTxt").value.trim(); if (!t) return;
  if (await tentar(() => api("/api/ugc/chat", { id: U.id, msg: t }))) { $("#ugcTxt").value = ""; await ugcCarregar(); ugcDesenhar(); }
}
async function ugcConta(c, on) {
  const pr = ugcProj(); const l = new Set(pr.contas || []); on ? l.add(c) : l.delete(c);
  await ugcSalvar({ contas: [...l] }); ugcDesenhar();
}
async function ugcCopiar() {
  const t = ugcProj()?.prompt_muse || ""; if (!t) return aviso("O prompt ainda está vazio", "alerta");
  const modelo = U.d.modelo ? `A atendente: ${U.d.modelo}\n\n` : "";
  await navigator.clipboard.writeText(modelo + t); aviso("Prompt copiado. Cole no Muse.", "ok", 2500);
}
async function ugcMuse() {
  await ugcCopiar().catch(() => {});
  const conta = $("#ugcContaMuse").value;
  const p = ugcProj()?.prompt_muse || "", texto = p ? (U.d.modelo ? `A atendente: ${U.d.modelo}

` : "") + p : "";
  if (await tentar(() => api("/api/contas/abrir", { conta, onde: "muse", texto }))) aviso(`Abrindo o Muse no Chrome de @${conta} com o prompt já escrito…`, "ok", 3000);
}
async function ugcSubir(f) {
  if (!f) return;
  if (f.size > 200 * 1024 * 1024) return aviso("Vídeo grande demais (máx. 200 MB)", "erro");
  aviso("Subindo o vídeo…", "", 2500);
  const b64 = await new Promise((ok, er) => { const r = new FileReader(); r.onload = () => ok(r.result); r.onerror = er; r.readAsDataURL(f); });
  if (await tentar(() => api("/api/ugc/video", { id: U.id, nome: f.name, b64 }), "Vídeo salvo")) { await ugcCarregar(); ugcDesenhar(); }
}
async function ugcAprovar() { if (await tentar(() => api("/api/ugc/aprovar", { id: U.id }), "Aprovado! Fica na fila para agendar.")) { await ugcCarregar(); ugcDesenhar(); menu(); } }
async function ugcApagar() {
  if (!confirm("Apagar este vídeo da atendente?")) return;
  if (await tentar(() => api("/api/ugc/apagar", { id: U.id }))) { U.id = null; await ugcCarregar(); ugcDesenhar(); }
}
