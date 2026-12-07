// Estúdio da ponte, passo 2: monta o vídeo a partir da pasta preparada por preparar.py.
//   node estudio/montar.mjs trabalho/ponte-01 saida/ponte-01.mp4
//   node estudio/montar.mjs trabalho/ponte-01 pasta-quadros --quadros 2,5,9   (só quadros soltos, para conferir)
import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';

const { chromium } = createRequire(import.meta.url)('playwright');
const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [trabArg, saidaArg] = process.argv.slice(2);
const qi = process.argv.indexOf('--quadros');
if (!trabArg || !saidaArg) { console.log('uso: node estudio/montar.mjs <trabalho> <saida.mp4> [--quadros 2,5,9]'); process.exit(1); }
const trab = path.resolve(trabArg);
if (!trab.startsWith(raiz)) throw new Error('a pasta de trabalho precisa ficar dentro do repositório');
const FPS = 30;
const tipos = { '.html': 'text/html', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.json': 'application/json' };
const srv = http.createServer((q, r) => {
  const f = path.join(raiz, decodeURIComponent(q.url.split('?')[0]));
  if (!f.startsWith(raiz) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': tipos[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
}).listen(0);
const nav = await chromium.launch();
const pg = await nav.newPage({ viewport: { width: 1080, height: 1920 } });
const erros = []; pg.on('pageerror', (e) => erros.push(String(e))); pg.on('console', (m) => { if (m.type() === 'error') erros.push(m.text()); });
await pg.goto(`http://127.0.0.1:${srv.address().port}/estudio/motor.html?trabalho=${encodeURIComponent(path.relative(raiz, trab))}`);
await pg.waitForFunction(() => window.pronto, null, { timeout: 60000 });
await pg.evaluate(() => window.pronto);
if (erros.length) { console.log('ERROS DA PÁGINA', erros.slice(0, 5)); process.exit(3); }
const dur = await pg.evaluate(() => window.DURACAO);
const t0 = Date.now();
if (qi > 0) {
  fs.mkdirSync(saidaArg, { recursive: true });
  for (const t of process.argv[qi + 1].split(',').map(Number)) {
    await pg.evaluate((x) => window.desenharQuadro(x), t);
    await pg.screenshot({ path: path.join(saidaArg, `q_${t.toFixed(2).padStart(6, '0')}.png`) });
  }
} else {
  fs.mkdirSync(path.dirname(path.resolve(saidaArg)), { recursive: true });
  const d = dur.toFixed(2), narr = path.join(trab, 'narracao.mp3'), temNarr = fs.existsSync(narr);
  const audio = temNarr
    ? `[1:a]volume=0.55[m];[2:a]loudnorm=I=-16:TP=-2:LRA=9,asplit=2[n][k];[m][k]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=450[mb];[n][mb]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.9[a]`
    : `[1:a]loudnorm=I=-17:TP=-2:LRA=11[a]`;
  const enc = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
    '-i', path.join(trab, 'trilha.wav'), ...(temNarr ? ['-i', narr] : []),
    '-filter_complex', `[0:v]format=yuv420p[v];${audio}`, '-map', '[v]', '-map', '[a]',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-t', d, '-movflags', '+faststart', saidaArg], { stdio: ['pipe', 'inherit', 'inherit'] });
  const total = Math.round(dur * FPS);
  for (let f = 0; f < total; f++) {
    await pg.evaluate((t) => window.desenharQuadro(t), f / FPS);
    const buf = await pg.screenshot({ type: 'png' });
    if (!enc.stdin.write(buf)) await new Promise((r) => enc.stdin.once('drain', r));
    if (f % 300 === 0) console.log(`${f}/${total} quadros (${Math.round((Date.now() - t0) / 1000)} s)`);
  }
  enc.stdin.end();
  const st = await new Promise((r) => enc.on('close', r));
  if (st !== 0) throw new Error('ffmpeg falhou');
  console.log('pronto', saidaArg, `${dur.toFixed(1)} s de vídeo em ${Math.round((Date.now() - t0) / 1000)} s`);
}
if (erros.length) { console.log('ERROS DA PÁGINA', [...new Set(erros)].slice(0, 5)); process.exitCode = 3; }
await nav.close(); srv.close();
