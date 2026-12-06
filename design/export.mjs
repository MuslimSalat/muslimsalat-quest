#!/usr/bin/env node
// Exports one PNG per design board into docs/design/, with headless Google Chrome.
//
//   python3 design/build.py && node design/export.mjs
//
// Needs Node 22 or later (global WebSocket). CHROME_PATH points elsewhere if needed.
import { spawn, execFileSync } from 'node:child_process';
import { mkdtempSync, mkdirSync, readFileSync, rmSync, writeFileSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const out = path.join(here, '..', 'docs', 'design');
const chrome = process.env.CHROME_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const boards = JSON.parse(execFileSync('python3', ['-c',
  'import json,boards; print(json.dumps([[s[0], b["id"], b["w"], b["h"]] for s in boards.sections() for b in s[3]]))'],
  { cwd: here, env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } }));

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const profile = mkdtempSync(path.join(tmpdir(), 'ms-boards-'));
const proc = spawn(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run',
  '--remote-debugging-port=0', `--user-data-dir=${profile}`, 'about:blank'], { stdio: 'ignore' });

try {
  const portFile = path.join(profile, 'DevToolsActivePort');
  for (let i = 0; i < 200 && !existsSync(portFile); i++) await sleep(100);
  await sleep(200);
  const port = readFileSync(portFile, 'utf8').split('\n')[0];
  const tab = (await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()).find((t) => t.type === 'page');
  const ws = new WebSocket(tab.webSocketDebuggerUrl);
  await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
  let next = 0;
  const waiting = new Map();
  ws.onmessage = (e) => {
    const m = JSON.parse(e.data);
    const w = waiting.get(m.id);
    if (!w) return;
    waiting.delete(m.id);
    m.error ? w[1](new Error(m.error.message)) : w[0](m.result);
  };
  const send = (method, params = {}) => new Promise((r, j) => {
    waiting.set(++next, [r, j]);
    ws.send(JSON.stringify({ id: next, method, params }));
  });

  mkdirSync(out, { recursive: true });
  await send('Page.enable');
  await send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
  const page = pathToFileURL(path.join(here, 'index.html')).href;
  let n = 0;
  for (const [, id, w, h] of boards) {
    n++;
    await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: false });
    await send('Page.navigate', { url: `${page}?n=${n}#shot-${id}` });
    for (let i = 0; i < 100; i++) {
      const r = await send('Runtime.evaluate', { expression: `document.readyState==='complete' && !!document.querySelector('body.shot #b-${id}')`, returnByValue: true });
      if (r.result.value) break;
      await sleep(100);
    }
    await send('Runtime.evaluate', { expression: 'document.fonts.ready.then(()=>new Promise(r=>setTimeout(r,250)))', awaitPromise: true });
    const shot = await send('Page.captureScreenshot', { format: 'png', clip: { x: 0, y: 0, width: w, height: h, scale: 1 } });
    const name = `${String(n).padStart(2, '0')}-${id}.png`;
    writeFileSync(path.join(out, name), Buffer.from(shot.data, 'base64'));
  }
  console.log(`${n} boards -> ${out}`);
  ws.close();
} finally {
  proc.kill();
  await sleep(500);
  rmSync(profile, { recursive: true, force: true });
}
