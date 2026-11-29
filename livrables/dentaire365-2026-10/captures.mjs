// Captures de l'entrée Dentaire365 (page Médias et interviews) et de l'article qui la prolonge, 29/11/2026.
// La maquette doit être servie en local (port 4330).   node livrables/dentaire365-2026-10/captures.mjs
import { chromium } from "playwright-core";
const BASE = "http://localhost:4330/docs/refonte/maquettes/site/";
const OUT = "livrables/dentaire365-2026-10/";
const browser = await chromium.launch({ executablePath: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  headless: true, args: ["--disable-features=MacAppCodeSignClone"] });
const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, reducedMotion: "reduce", locale: "fr-FR" });
for (const [nom, fichier, cible] of [["01-medias-interviews", "medias-interviews.html", "Entretien Dentaire365"],
                                     ["02-article", "article-usures-erosions-la-cause-d-abord.html", null]]) {
  const page = await ctx.newPage();
  await page.goto(BASE + fichier, { waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);
  await page.addStyleTag({ content: ".entete{position:static !important} .barre-mobile{display:none !important}" });
  if (cible) {
    const sec = page.locator("section", { hasText: cible }).first();
    await sec.screenshot({ path: `${OUT}${nom}.jpg`, type: "jpeg", quality: 85 });
  } else {
    await page.screenshot({ path: `${OUT}${nom}.jpg`, fullPage: true, type: "jpeg", quality: 82 });
  }
  console.log(nom, "ok");
  await page.close();
}
await browser.close();
