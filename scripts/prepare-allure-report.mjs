import { cpSync, existsSync, mkdirSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';

const resultDirectories = [
  'artifacts/allure-results',
  'artifacts/allure-results-playwright',
];

const categories = [
  {
    name: 'Product defects',
    matchedStatuses: ['failed'],
    messageRegex: '(AssertionError|expect\\(|Expected:|Received:)',
  },
  {
    name: 'Automation defects',
    matchedStatuses: ['failed', 'broken'],
    traceRegex: '(TypeError|ReferenceError|AttributeError|Playwright|pytest)',
  },
  {
    name: 'Infrastructure and dependency failures',
    matchedStatuses: ['failed', 'broken'],
    messageRegex:
      '(ECONNREFUSED|ENOTFOUND|ETIMEDOUT|TimeoutError|timed out|BrowserType|Docker|connection)',
  },
  {
    name: 'Skipped tests',
    matchedStatuses: ['skipped'],
  },
];

const build = process.env.GITHUB_RUN_NUMBER || process.env.BUILD_NUMBER || 'local';
const branch =
  process.env.GITHUB_HEAD_REF ||
  process.env.GITHUB_REF_NAME ||
  process.env.BUILD_BRANCH ||
  'local';
const commit =
  process.env.GITHUB_SHA || process.env.BUILD_COMMIT || 'unknown';
const runUrl =
  process.env.GITHUB_SERVER_URL &&
  process.env.GITHUB_REPOSITORY &&
  process.env.GITHUB_RUN_ID
    ? `${process.env.GITHUB_SERVER_URL}/${process.env.GITHUB_REPOSITORY}/actions/runs/${process.env.GITHUB_RUN_ID}`
    : 'local';

const environment = {
  'Environment': process.env.SSA_QA_ENVIRONMENT || 'local',
  'Build': build,
  'Branch': branch,
  'Commit': commit,
  'Test framework': 'Pytest + Playwright',
  'Python': process.env.PYTHON_VERSION || '3.12',
  'Node.js': process.env.NODE_VERSION || '20',
  'Browser': process.env.SSA_QA_BROWSER || 'chromium/firefox/webkit',
  'Report generated': new Date().toISOString(),
};

const executor = {
  name: process.env.GITHUB_ACTIONS ? 'GitHub Actions' : 'Local',
  type: process.env.GITHUB_ACTIONS ? 'github' : 'local',
  url: runUrl,
  buildName: `Build ${build}`,
  buildUrl: runUrl,
  buildOrder: build,
  reportUrl: runUrl,
};

for (const directory of resultDirectories) {
  mkdirSync(directory, { recursive: true });
  writeFileSync(
    resolve(directory, 'categories.json'),
    `${JSON.stringify(categories, null, 2)}\n`,
  );
  writeFileSync(
    resolve(directory, 'environment.properties'),
    `${Object.entries(environment)
      .map(([key, value]) => `${key}=${String(value).replace(/\n/g, ' ')}`)
      .join('\n')}\n`,
  );
  writeFileSync(
    resolve(directory, 'executor.json'),
    `${JSON.stringify(executor, null, 2)}\n`,
  );

  const history = resolve('artifacts/allure-report/history');
  if (existsSync(history)) {
    cpSync(history, resolve(directory, 'history'), { recursive: true });
  }
}
