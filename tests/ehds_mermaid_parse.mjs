// Kontrollerer EHDS-diagrammene med den ekte Mermaid-parseren, også YAML-hodet med tittelen.
// Bruk: node tests/ehds_mermaid_parse.mjs <mappe med node_modules> <mappe med .mmd-filer>
import { readdirSync, readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const [modules, views] = process.argv.slice(2).map((p) => resolve(p));
const require = createRequire(join(modules, 'package.json'));
const { JSDOM } = require('jsdom');
const { window } = new JSDOM('<!DOCTYPE html><body></body>');
globalThis.window = window;
globalThis.document = window.document;
const { default: mermaid } = await import(
  pathToFileURL(join(modules, 'node_modules/mermaid/dist/mermaid.core.mjs')).href
);

const files = readdirSync(views).filter((f) => f.endsWith('.mmd'));
if (files.length === 0) throw new Error('Ingen .mmd-filer');
let failed = 0;
for (const file of files) {
  try {
    await mermaid.parse(readFileSync(join(views, file), 'utf8'));
    console.log(`OK    ${file}`);
  } catch (error) {
    failed += 1;
    console.log(`FEIL  ${file}: ${error.message}`);
  }
}
process.exit(failed ? 1 : 0);
