#!/usr/bin/env node
// Usage: node screenshot.js <url-or-file-path> [output.png] [--width=1280] [--height=900]

const { chromium } = require('playwright');
const path = require('path');

async function screenshot() {
  const args = process.argv.slice(2);
  if (!args[0]) {
    console.error('Usage: node screenshot.js <url-or-file-path> [output.png] [--width=1280] [--height=900]');
    process.exit(1);
  }

  let target = args[0];
  let output = args[1] && !args[1].startsWith('--') ? args[1] : 'screenshot.png';
  let width = 1280;
  let height = 900;

  let delay = 0;
  let noAnimations = false;
  for (const arg of args) {
    if (arg.startsWith('--width=')) width = parseInt(arg.split('=')[1]);
    if (arg.startsWith('--height=')) height = parseInt(arg.split('=')[1]);
    if (arg.startsWith('--delay=')) delay = parseInt(arg.split('=')[1]);
    if (arg === '--no-animations') noAnimations = true;
  }

  // Convert local file path to file:// URL
  if (!target.startsWith('http://') && !target.startsWith('https://') && !target.startsWith('file://')) {
    target = 'file:///' + path.resolve(target).replace(/\\/g, '/');
  }

  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setViewportSize({ width, height });

  console.log(`Opening: ${target}`);
  await page.goto(target, { waitUntil: 'networkidle' });
  if (noAnimations) {
    await page.addStyleTag({ content: '*, *::before, *::after { animation: none !important; transition: none !important; opacity: 1 !important; transform: none !important; }' });
  }
  if (delay > 0) await page.waitForTimeout(delay);

  const outputPath = path.resolve(output);
  await page.screenshot({ path: outputPath, fullPage: true });
  console.log(`Screenshot saved: ${outputPath}`);

  await browser.close();
}

screenshot().catch(err => {
  console.error(err);
  process.exit(1);
});
