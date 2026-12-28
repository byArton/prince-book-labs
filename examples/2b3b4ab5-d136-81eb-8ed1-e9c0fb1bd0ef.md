# ElectronのBrowserWindowでローカルのメモ画面を開く

[教材の説明と前提条件](https://seino-prince.com/book/getting-started-with-electron-building-desktop-apps-for-web-developers/chapter/2b3b4ab5-d136-81c4-a12e-ee05a7835294/section/2b3b4ab5-d136-81eb-8ed1-e9c0fb1bd0ef)

本文に登場するコードの抜粋です。設定例や疑似コード、ほかのファイルを前提にした断片も含みます。操作対象を確認し、練習環境で必要な部分だけを試してください。

~~~~javascript
const { app, BrowserWindow } = require('electron');
const path = require('node:path');

/** Create a notes window and resolve when the local page loads. */
async function openNotes() {
  const win = new BrowserWindow({
    width: 640,
    height: 480,
    webPreferences: {
      sandbox: true,
      contextIsolation: true,
      nodeIntegration: false
    }
  });
  win.webContents.setWindowOpenHandler(() => ({ action: 'deny' }));
  win.webContents.on('will-navigate', event => event.preventDefault());
  await win.loadFile(path.join(__dirname, 'index.html'));
}

app.whenReady().then(openNotes).catch(error => {
  console.error(error);
  app.quit();
});
~~~~

~~~~html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta http-equiv="Content-Security-Policy"
        content="default-src 'none'; script-src 'self'; style-src 'self'">
  <title>Desk Notes</title>
</head>
<body>
  <label for="note">Note</label>
  <textarea id="note" rows="8"></textarea>
</body>
</html>
~~~~
