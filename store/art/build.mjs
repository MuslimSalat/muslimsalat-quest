#!/usr/bin/env node
// Makes the covers (2560x1440 landscape, 1440x1440 square, 1008x1440 portrait) and hero (3000x900) from the app's logo, with headless Google Chrome.
//   node store/art/build.mjs        (Node 22+; CHROME_PATH if Chrome is elsewhere)
import { spawn } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync, writeFileSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const res = path.join(here, '..', '..', 'app', 'src', 'main', 'res');
const chrome = process.env.CHROME_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const url = (p) => pathToFileURL(path.join(res, p)).href;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const page = (w, h, big, col) => `<!doctype html><meta charset=utf-8><style>
@font-face{font-family:F;src:url(${url('font/fraunces.ttf')});font-weight:100 900}
@font-face{font-family:I;src:url(${url('font/inter.ttf')});font-weight:100 900}
@font-face{font-family:A;src:url(${url('font/amiri_bold.ttf')})}
*{margin:0;box-sizing:border-box}
body{width:${w}px;height:${h}px;overflow:hidden;background:radial-gradient(ellipse at 28% 50%,#1d2a55 0,#10172E 55%,#0a0f20 100%);color:#F3F1EA;font-family:I;display:flex;align-items:center;justify-content:center;gap:${col ? 70 : big ? 150 : 110}px;flex-direction:${col ? 'column' : 'row'};text-align:${col ? 'center' : 'left'}}
img{border-radius:22%;height:${col ? Math.round(w * 0.56) : big ? 1000 : 640}px;width:${col ? Math.round(w * 0.56) : big ? 1000 : 640}px;filter:drop-shadow(0 30px 60px #0008)}
h1{margin-bottom:34px;font-family:F;font-weight:700;font-size:${col ? Math.round(w * 0.115) : big ? 190 : 150}px;line-height:1;color:#F2C44C;letter-spacing:-2px}
.ar{font-family:A;font-size:${big ? 150 : 110}px;margin:${big ? 30 : 20}px 0;color:#F3F1EA}
p{font-size:${col ? Math.round(w * 0.04) : big ? 66 : 52}px;line-height:1.35;color:#AEB6C8;max-width:${col ? Math.round(w * 0.82) : big ? 1100 : 1000}px}
</style><img src="${url('drawable-nodpi/logo.png')}"><div><h1>MuslimSalat</h1><p>Prayer times that follow local mosques, with adhan and Ramadan, on a wall.</p></div>`;

const shots = [['cover-landscape-2560x1440.png', 2560, 1440, true, false], ['cover-square-1440x1440.png', 1440, 1440, true, true],
  ['cover-portrait-1008x1440.png', 1008, 1440, true, true], ['hero-3000x900.png', 3000, 900, false, false]];
const profile = mkdtempSync(path.join(tmpdir(), 'ms-art-'));
const proc = spawn(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
  '--remote-debugging-port=0', `--user-data-dir=${profile}`, 'about:blank'], { stdio: 'ignore' });
try {
  const portFile = path.join(profile, 'DevToolsActivePort');
  for (let i = 0; i < 1800 && !existsSync(portFile); i++) await sleep(100);
  await sleep(200);
  const port = readFileSync(portFile, 'utf8').split('\n')[0];
  const tab = (await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()).find((t) => t.type === 'page');
  const ws = new WebSocket(tab.webSocketDebuggerUrl);
  await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
  let next = 0; const waiting = new Map();
  ws.onmessage = (e) => { const m = JSON.parse(e.data); const w = waiting.get(m.id); if (!w) return; waiting.delete(m.id); m.error ? w[1](new Error(m.error.message)) : w[0](m.result); };
  const send = (method, params = {}) => new Promise((r, j) => { waiting.set(++next, [r, j]); ws.send(JSON.stringify({ id: next, method, params })); });
  await send('Page.enable');
  for (const [name, w, h, big, col] of shots) {
    const file = path.join(profile, `${name}.html`);
    writeFileSync(file, page(w, h, big, col));
    await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: false });
    await send('Page.navigate', { url: pathToFileURL(file).href });
    await sleep(800);
    await send('Runtime.evaluate', { expression: 'document.fonts.ready.then(()=>new Promise(r=>setTimeout(r,300)))', awaitPromise: true });
    const shot = await send('Page.captureScreenshot', { format: 'png', clip: { x: 0, y: 0, width: w, height: h, scale: 1 } });
    writeFileSync(path.join(here, name), Buffer.from(shot.data, 'base64'));
  }
  console.log('done'); ws.close();
} finally { proc.kill(); await sleep(500); rmSync(profile, { recursive: true, force: true }); }
