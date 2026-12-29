import { mkdirSync, readdirSync, rmSync } from 'node:fs';
import { join } from 'node:path';

const resultsDirectory = 'allure-results';
mkdirSync(resultsDirectory, { recursive: true });
for (const entry of readdirSync(resultsDirectory, { withFileTypes: true })) {
  if (entry.name !== 'history') {
    rmSync(join(resultsDirectory, entry.name), {
      recursive: true,
      force: true,
    });
  }
}
