// Renders docs/assembly.html into an MP4, frame by frame (deterministic, not screen capture).
// Run: node drawings/record.js [zh|en] [out.mp4] [--fps 25] [--from S --to S]
// Needs Playwright (or playwright-core with CHROME=/path/to/chrome) and ffmpeg with libx264.
let pw; try { pw = require('playwright'); } catch (e) { pw = require('playwright-core'); }
const { spawn } = require('child_process');
const path = require('path');

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const pos = args.filter((a, i) => !a.startsWith('--') && !(i > 0 && args[i - 1].startsWith('--')));
const lang = pos[0] || 'zh';
const out = path.resolve(pos[1] || `docs/video/A1-enclosure-assembly-${lang}.mp4`);
const FPS = +opt('--fps', 25), W = +opt('--w', 1280), H = +opt('--h', 720);
const HOLD_START = 2, HOLD_STEP = 1.5, HOLD_END = 3;

(async () => {
  const browser = await pw.chromium.launch({
    executablePath: process.env.CHROME || undefined,
    args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
  });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1, colorScheme: 'light' });
  const url = 'file://' + path.resolve(__dirname, '../docs/assembly.html') + `?record&lang=${lang}`;
  await page.goto(url);
  await page.waitForFunction(() => window.__rec, null, { timeout: 60000 });
  await page.evaluate(() => document.fonts.ready);
  const info = await page.evaluate(() => ({ steps: window.__rec.STEP_T, total: window.__rec.TOTAL }));

  // frame schedule: hold the first frame, play each step, hold its last frame, hold the very end
  const from = +opt('--from', 0), to = +opt('--to', info.total);
  const dt = 1 / FPS, times = [];
  const push = (T, n) => { for (let i = 0; i < n; i++) times.push(T); };
  if (from === 0) push(0, Math.round(HOLD_START * FPS));
  info.steps.forEach((s, i) => {
    for (let T = Math.max(s.t0, from); T < Math.min(s.t1, to); T += dt) times.push(T);
    if (s.t1 <= to && s.t1 > from) push(s.t1 - 0.005, Math.round((i === info.steps.length - 1 ? HOLD_END : HOLD_STEP) * FPS));
  });

  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '24', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => ff.on('close', c => (c ? rej(new Error('ffmpeg exit ' + c)) : res())));

  // warm up the camera on the first frame
  await page.evaluate(([T]) => { for (let i = 0; i < 60; i++) window.__rec.frame(T, 0.05); }, [times[0]]);
  const t0 = Date.now();
  for (let i = 0; i < times.length; i++) {
    await page.evaluate(([T, d]) => window.__rec.frame(T, d), [times[i], dt]);
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % (FPS * 10) === 0) {
      const el = (Date.now() - t0) / 1000;
      process.stdout.write(`frame ${i}/${times.length}  T=${times[i].toFixed(1)}s  ${el.toFixed(0)}s elapsed, ~${(el / (i + 1) * (times.length - i - 1) / 60).toFixed(1)} min left\n`);
    }
  }
  ff.stdin.end();
  await done;
  await browser.close();
  console.log('wrote', out, `(${(times.length / FPS / 60).toFixed(1)} min)`);
})().catch(e => { console.error(e); process.exit(1); });
