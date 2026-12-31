// @ts-check
import { defineConfig, devices } from '@playwright/test';

const reportPortalValues = [
  process.env.RP_ENDPOINT,
  process.env.RP_PROJECT,
  process.env.RP_API_KEY,
];
const configuredReportPortalValues = reportPortalValues.filter(Boolean).length;

if (configuredReportPortalValues !== 0 && configuredReportPortalValues !== 3) {
  throw new Error(
    'ReportPortal reporting requires RP_ENDPOINT, RP_PROJECT, and RP_API_KEY.',
  );
}

const reporters = [
  ['html', { open: 'never' }],
  ['list'],
];

if (configuredReportPortalValues === 3) {
  reporters.push([
    '@reportportal/agent-js-playwright',
    {
      apiKey: process.env.RP_API_KEY,
      endpoint: `${process.env.RP_ENDPOINT.replace(/\/+$/, '')}/api/v2`,
      project: process.env.RP_PROJECT,
      launch:
        process.env.RP_LAUNCH ??
        `Enterprise QA Playwright ${process.env.GITHUB_RUN_ID ?? 'local'}`,
      attributes: [{ key: 'framework', value: 'playwright' }],
      includeTestSteps: true,
      uploadTrace: true,
      uploadVideo: false,
    },
  ]);
}

/**
 * Read environment variables from file.
 * https://github.com/motdotla/dotenv
 */
// import dotenv from 'dotenv';
// import path from 'path';
// dotenv.config({ path: path.resolve(__dirname, '.env') });

/**
 * @see https://playwright.dev/docs/test-configuration
 */
export default defineConfig({
  testDir: './e2e',
  testIgnore: '**/example.spec.js',
  /* Run tests in files in parallel */
  fullyParallel: true,
  /* Fail the build on CI if you accidentally left test.only in the source code. */
  forbidOnly: !!process.env.CI,
  /* Retry on CI only */
  retries: process.env.CI ? 2 : 0,
  /* Opt out of parallel tests on CI. */
  workers: process.env.CI ? 1 : undefined,
  /* Reporter to use. See https://playwright.dev/docs/test-reporters */
  reporter: reporters,
  /* Shared settings for all the projects below. See https://playwright.dev/docs/api/class-testoptions. */
  use: {
    headless: true,
    /* Base URL to use in actions like `await page.goto('')`. */
    baseURL: process.env.MOCK_API_BASE_URL ?? 'http://127.0.0.1:8765',

    /* Collect trace when retrying the failed test. See https://playwright.dev/docs/trace-viewer */
    screenshot: 'only-on-failure',
    trace: 'retain-on-failure',
  },

  /* Configure projects for major browsers */
  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
      testIgnore: '**/example.spec.js',
    },

    {
      name: 'firefox',
      use: { ...devices['Desktop Firefox'] },
      testIgnore: [
        '**/example.spec.js',
        '**/api.spec.js',
        '**/contracts/**',
        '**/routes.spec.js',
      ],
    },

    {
      name: 'webkit',
      use: { ...devices['Desktop Safari'] },
      testIgnore: [
        '**/example.spec.js',
        '**/api.spec.js',
        '**/contracts/**',
        '**/routes.spec.js',
      ],
    },

    /* Test against mobile viewports. */
    // {
    //   name: 'Mobile Chrome',
    //   use: { ...devices['Pixel 5'] },
    // },
    // {
    //   name: 'Mobile Safari',
    //   use: { ...devices['iPhone 12'] },
    // },

    /* Test against branded browsers. */
    // {
    //   name: 'Microsoft Edge',
    //   use: { ...devices['Desktop Edge'], channel: 'msedge' },
    // },
    // {
    //   name: 'Google Chrome',
    //   use: { ...devices['Desktop Chrome'], channel: 'chrome' },
    // },
  ],

  webServer: {
    command: 'node mock-api/server.js',
    url: 'http://127.0.0.1:8765/health',
    timeout: 10_000,
    reuseExistingServer: !process.env.CI,
  },
});

