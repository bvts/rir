/* Optional development dependency: playwright, with Chromium installed. */
const { chromium } = require('playwright');
const fs = require('node:fs/promises');
const path = require('node:path');
const assert = require('node:assert/strict');
const base = process.env.RIR_TEST_URL || 'http://127.0.0.1:3017';
async function main() {
  const browser = await chromium.launch({ headless: true, ...(process.env.RIR_CHROMIUM_PATH ? { executablePath: process.env.RIR_CHROMIUM_PATH } : {}) });
  try {
    const context = await browser.newContext({ permissions: ['clipboard-read', 'clipboard-write'] });
    const page = await context.newPage();
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('response', response => { if (response.status() >= 400) errors.push(`${response.status()} ${response.url()}`); });
    await fs.mkdir(path.resolve(__dirname, '../.preview'), { recursive: true });
    for (const width of [1440, 1024, 768, 390, 320]) {
      await page.setViewportSize({ width, height: 900 });
      await page.goto(base, { waitUntil: 'networkidle' });
      assert.equal(await page.title(), 'RiR — New foundations. Same intent.');
      const state = await page.evaluate(() => ({
        overflow: document.documentElement.scrollWidth > window.innerWidth,
        broken: [...document.images].filter(image => !image.complete || !image.naturalWidth).map(image => image.src),
      }));
      assert.equal(state.overflow, false, `Horizontal overflow at ${width}`);
      assert.deepEqual(state.broken, [], `Broken images at ${width}`);
      if (width === 1440 || width === 390) await page.screenshot({ path: path.resolve(__dirname, `../.preview/site-${width}.png`), fullPage: true });
    }
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.getByRole('link', { name: 'Get the skill' }).click();
    assert.ok(page.url().endsWith('#start'));
    await page.getByRole('button', { name: 'Copy clone command' }).click();
    assert.equal(await page.evaluate(() => navigator.clipboard.readText()), 'git clone https://github.com/bvts/rir.git rir-skill');
    await page.getByRole('button', { name: 'Copy migration prompt' }).click();
    assert.ok((await page.evaluate(() => navigator.clipboard.readText())).includes('Preserve interfaces and data.'));
    const disclosure = page.locator('details').first();
    await disclosure.locator('summary').click();
    assert.equal(await disclosure.getAttribute('open'), '');
    await disclosure.locator('summary').click();
    await page.emulateMedia({ reducedMotion: 'reduce' });
    assert.equal(await page.evaluate(() => getComputedStyle(document.documentElement).scrollBehavior), 'auto');
    // Test clipboard-denied fallback, which must select the actual source text.
    await page.evaluate(() => { navigator.clipboard.writeText = async () => { throw new Error('denied'); }; });
    await page.getByRole('button', { name: 'Copy clone command' }).click();
    assert.equal(await page.evaluate(() => getSelection().toString()), 'git clone https://github.com/bvts/rir.git rir-skill');
    await page.goto(base);
    await page.keyboard.press('Tab');
    assert.equal(await page.evaluate(() => document.activeElement.textContent), 'Skip to content');
    await page.keyboard.press('Enter');
    assert.ok(page.url().endsWith('#main'));
    assert.deepEqual(errors, []);
    console.log('Passed: five viewport widths, images, overflow, navigation, clipboard, fallback, FAQ, keyboard skip, reduced motion, and browser error checks.');
  } finally {
    await browser.close();
  }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
