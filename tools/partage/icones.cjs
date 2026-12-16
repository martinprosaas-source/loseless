// Rend les icônes PNG à partir de favicon.svg : favicon-48.png (onglet, résultats Google),
// apple-touch-icon.png (écran d'accueil iPhone) et assets/logo/loseless-symbole-512.png (logo pour Google).
// Usage : node tools/partage/icones.cjs
const fs = require('fs'), path = require('path');
const { chromium } = require(process.env.PLAYWRIGHT || '/Users/martinchevalier/.claude/skills/motion-design/tools/node_modules/playwright');
const RACINE = path.join(__dirname, '..', '..');
const svg = fs.readFileSync(path.join(RACINE, 'favicon.svg'), 'utf8');
const SORTIES = [
  ['favicon-48.png', 48, null, 0],
  ['apple-touch-icon.png', 180, '#F4F2EE', .16],
  ['assets/logo/loseless-symbole-512.png', 512, '#F4F2EE', .16],
];
(async () => {
  const b = await chromium.launch();
  for (const [fichier, taille, fond, marge] of SORTIES) {
    const p = await b.newPage({ viewport: { width: taille, height: taille } });
    const m = Math.round(taille * marge);
    await p.setContent(`<html><body style="margin:0;background:${fond || 'transparent'}"><div style="width:${taille}px;height:${taille}px;box-sizing:border-box;padding:${m}px">${svg.replace('<svg ', '<svg width="100%" height="100%" ')}</div></body></html>`);
    await p.screenshot({ path: path.join(RACINE, fichier), omitBackground: !fond });
    console.log('OK :', fichier);
    await p.close();
  }
  await b.close();
})();
