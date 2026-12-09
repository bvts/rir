/* Optional development dependency: npm install --no-save sharp */
const fs = require('node:fs/promises');
const path = require('node:path');
const sharp = require('sharp');
const root = path.resolve(__dirname, '..');
const folder = path.join(root, 'branding', 'logo');
async function main() {
  for (const name of await fs.readdir(folder)) {
    if (!name.endsWith('.svg')) continue;
    const width = name.includes('wordmark') ? 1400 : name.includes('proof') ? 1800 : 1024;
    await sharp(path.join(folder, name)).resize({ width }).png().toFile(path.join(folder, name.replace('.svg', '.png')));
  }
  for (const size of [16, 24, 32, 48, 64, 180, 256, 512]) {
    await sharp(path.join(folder, 'rir-app-icon-light.svg')).resize(size, size).png().toFile(path.join(folder, `rir-app-icon-light-${size}.png`));
  }
  await fs.copyFile(path.join(folder, 'rir-app-icon-light-180.png'), path.join(root, 'docs', 'assets', 'rir-app-icon-light-180.png'));
  await sharp(path.join(root, 'docs', 'assets', 'social.svg')).resize(1200, 630).png().toFile(path.join(root, 'docs', 'assets', 'social.png'));
  // Assert successful decoding, dimensions, and alpha for transparent symbol/wordmark previews.
  for (const name of await fs.readdir(folder)) {
    if (!name.endsWith('.png')) continue;
    const meta = await sharp(path.join(folder, name)).metadata();
    if (!meta.width || !meta.height) throw new Error(`Invalid image ${name}`);
    if ((name.includes('symbol') || name.includes('wordmark')) && !meta.hasAlpha) throw new Error(`Missing alpha ${name}`);
  }
  console.log('Rendered SVGs, transparent PNG previews, app sizes, and social card.');
}
main().catch(error => { console.error(error); process.exitCode = 1; });
