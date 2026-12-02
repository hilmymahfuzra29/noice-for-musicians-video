import { createRequire } from "module"; const require = createRequire("/home/claude/noice-live-demo/package.json"); const puppeteer = require("puppeteer-core");
import fs from "fs";
const meta = JSON.parse(fs.readFileSync("/home/claude/build/meta.json"));
const browser = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox", "--allow-file-access-from-files"] });
const page = await browser.newPage();
await page.setViewport({ width: 1280, height: 1300 });
const out = {};
for (const [sid, m] of Object.entries(meta)) {
  await page.goto(`file:///home/claude/noice-live-demo/film/_measure_${sid}.html`, { waitUntil: "networkidle0" });
  await page.evaluate(() => document.fonts.ready);
  out[sid] = await page.evaluate((sid, m) => {
    const root = document.getElementById(sid + "-screen").getBoundingClientRect();
    const r = (el) => { const b = el.getBoundingClientRect(); return [Math.round(b.left - root.left), Math.round(b.top - root.top), Math.round(b.width), Math.round(b.height)]; };
    const res = { screen: [0, 0, Math.round(root.width), Math.round(root.height)] };
    for (const id of m.measure) { const el = document.querySelector(`[data-pencil-id="${id}"]`); res[id] = el ? r(el) : null; }
    for (const id of m.extras) res[id] = r(document.getElementById(id));
    res.fontsOk = document.fonts.check("12px 'Readex Pro'");
    return res;
  }, sid, m);
  await page.screenshot({ path: `/home/claude/build/${sid}-measure.png` });
}
fs.writeFileSync("/home/claude/build/rects.json", JSON.stringify(out, null, 1));
console.log(JSON.stringify(out));
await browser.close();
