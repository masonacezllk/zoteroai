const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('electronAPI', {
  selectPdf: () => ipcRenderer.invoke('select-pdf'),
  readPdfFile: (filePath) => ipcRenderer.invoke('read-pdf-file', filePath),
  saveMetadata: (metadata) => ipcRenderer.invoke('save-metadata', metadata),
  getUserDataPath: () => ipcRenderer.invoke('get-user-data-path')
});
