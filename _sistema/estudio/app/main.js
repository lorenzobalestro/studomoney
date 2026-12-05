// Estudio de Recortes: janela nativa (Electron). Liga o servidor Python e mostra a interface.
const { app, BrowserWindow, ipcMain, dialog, shell } = require("electron");
const { spawn } = require("child_process");
const path = require("path");
const http = require("http");

const ESTUDIO = path.join(__dirname, "..");
const URL = "http://127.0.0.1:8765/";
let servidor = null, janela = null;

const get = u => new Promise(res => {
  http.get(URL + u, r => { let d = ""; r.on("data", c => d += c); r.on("end", () => res(d)); }).on("error", () => res(null));
});
const espera = ms => new Promise(r => setTimeout(r, ms));

async function ligarServidor() {
  if ((await get("api/ping"))?.includes("estudio")) return;
  servidor = spawn("python", ["rodar_servidor.py"], { cwd: ESTUDIO, windowsHide: true, stdio: "ignore" });
  for (let i = 0; i < 60; i++) { if ((await get("api/ping"))?.includes("estudio")) return; await espera(250); }
  dialog.showErrorBox("Estúdio de Recortes", "Não consegui ligar o servidor (python rodar_servidor.py).");
  app.quit();
}

function criarJanela() {
  janela = new BrowserWindow({
    width: 1440, height: 920, minWidth: 1100, minHeight: 700, frame: false, show: false,
    backgroundColor: "#0a0d14", icon: path.join(ESTUDIO, "icone.ico"), title: "Estúdio de Recortes",
    webPreferences: { preload: path.join(__dirname, "preload.js") },
  });
  janela.webContents.setWindowOpenHandler(({ url }) => { shell.openExternal(url); return { action: "deny" }; });
  janela.loadURL(URL);
  janela.once("ready-to-show", () => janela.show());
  janela.on("maximize", () => janela.webContents.send("max", true));
  janela.on("close", async e => {
    if (janela.forcarFechar) return;
    e.preventDefault();
    const st = JSON.parse((await get("api/estado")) || "{}").stats || {};
    if (st.rodando + st.na_fila > 0) {
      const r = await dialog.showMessageBox(janela, { type: "question", buttons: ["Continuar aberto", "Fechar mesmo assim"], defaultId: 0,
        message: `Ainda tem ${st.rodando + st.na_fila} vídeo(s) sendo montado(s).`, detail: "Se fechar agora, eles param." });
      if (r.response === 0) return;
    }
    janela.forcarFechar = true; janela.close();
  });
}

ipcMain.on("janela", (_, acao) => {
  if (!janela) return;
  if (acao === "min") janela.minimize();
  if (acao === "max") janela.isMaximized() ? janela.unmaximize() : janela.maximize();
  if (acao === "fechar") janela.close();
});

if (!app.requestSingleInstanceLock()) app.quit();
app.on("second-instance", () => { if (janela) { if (janela.isMinimized()) janela.restore(); janela.focus(); } });
app.setAppUserModelId("Estudio.Recortes");
app.whenReady().then(async () => { await ligarServidor(); criarJanela(); });
app.on("window-all-closed", () => { if (servidor) servidor.kill(); app.quit(); });
