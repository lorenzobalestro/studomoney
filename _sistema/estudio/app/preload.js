const { contextBridge, ipcRenderer } = require("electron");
contextBridge.exposeInMainWorld("janela", {
  min: () => ipcRenderer.send("janela", "min"),
  max: () => ipcRenderer.send("janela", "max"),
  fechar: () => ipcRenderer.send("janela", "fechar"),
  pronto: () => ipcRenderer.send("pronto"),
});
