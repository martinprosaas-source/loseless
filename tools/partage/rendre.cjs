// Rend les images d'aperçu de partage (1200×630) dans assets/partage/.
// Usage : node tools/partage/rendre.cjs [theme]   (serveur du site lancé sur le port 8250 ; theme = clair par défaut)
const path = require('path');
const { chromium } = require(process.env.PLAYWRIGHT || '/Users/martinchevalier/.claude/skills/motion-design/tools/node_modules/playwright');
const SORTIE = path.join(__dirname, '..', '..', 'assets', 'partage');
const theme = process.argv[2] || 'clair';
(async () => {
  require('fs').mkdirSync(SORTIE, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  for (const lang of ['fr', 'en']) {
    await p.goto(`http://localhost:8250/tools/partage/carte.html?lang=${lang}&theme=${theme}`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const fichier = path.join(SORTIE, `loseless-${lang}${theme === 'clair' ? '' : '-' + theme}.png`);
    await p.screenshot({ path: fichier });
    console.log('OK :', path.relative(process.cwd(), fichier));
  }
  await b.close();
})();
