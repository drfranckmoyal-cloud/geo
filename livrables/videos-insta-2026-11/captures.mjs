// Captures des entrées vidéo de « Médias et interviews » et des deux pages vidéo (29/11/2026). Maquette servie sur le port 4330.
import { chromium } from "playwright-core";
const OUT = "livrables/videos-insta-2026-11/";
const B = "http://localhost:4330/docs/refonte/maquettes/site/";
const browser = await chromium.launch({ executablePath: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", headless: true, args: ["--disable-features=MacAppCodeSignClone"] });
const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, reducedMotion: "reduce", locale: "fr-FR" });
const p = await ctx.newPage();
await p.goto(B + "medias-interviews.html", { waitUntil: "networkidle" });
await p.evaluate(() => document.fonts.ready);
await p.addStyleTag({ content: ".entete{position:static !important} .barre-mobile{display:none !important}" });
for (const [nom, texte] of [["01a-medias-gc", "Interview GC"], ["01b-medias-upcare", "Interview Upcare"]]) {
  await p.locator("section", { hasText: texte }).first().screenshot({ path: OUT + nom + ".jpg", type: "jpeg", quality: 82 });
}
for (const [nom, f] of [["02-video-gc", "video-adf-2026-fibre-de-verre-everstick.html"], ["03-video-upcare", "video-upcare-sante-mentale-tca.html"]]) {
  const q = await ctx.newPage();
  await q.goto(B + f, { waitUntil: "networkidle" });
  await q.evaluate(() => document.fonts.ready);
  await q.addStyleTag({ content: ".entete{position:static !important} .barre-mobile{display:none !important}" });
  await q.screenshot({ path: OUT + nom + ".jpg", type: "jpeg", quality: 80, fullPage: true });
  await q.close();
}
await browser.close(); console.log("ok");
