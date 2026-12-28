// @ts-check
import { test, expect } from '@playwright/test';

const baseUrl = process.env.SSA_QA_BASE_URL ?? 'https://www.ssa.gov';

async function open(page, path = '/') {
  await page.goto(`${baseUrl}${path}`, { waitUntil: 'domcontentloaded' });
}

test.describe('Ten critical SSA.gov UI journeys', () => {
  test('SSA-HOME-001: homepage availability and rendering', async ({ page }) => {
    await open(page);
    await expect(
      page.getByRole('heading', {
        name: 'Your most-needed services, online',
        level: 2,
      }),
    ).toBeVisible();
    await expect(page.getByRole('searchbox', { name: 'Search' })).toBeVisible();
    await expect(page).toHaveTitle(
      'The United States Social Security Administration',
    );
  });

  test('SSA-NAV-001: main navigation and online services', async ({ page }) => {
    await open(page);
    await expect(page.getByRole('button', { name: 'Benefits' })).toBeVisible();
    await expect(page.getByRole('button', { name: 'Medicare' })).toBeVisible();
    await expect(
      page.getByRole('button', { name: 'Card & record' }),
    ).toBeVisible();
    await expect(
      page.getByRole('link', { name: 'Check eligibility' }),
    ).toBeVisible();
  });

  test('SSA-RET-001: retirement benefits information', async ({ page }) => {
    await open(page, '/retirement');
    await expect(
      page.getByRole('heading', { name: 'Retirement benefits', level: 1 }),
    ).toBeVisible();
    await expect(
      page.getByRole('link', { name: 'Plan for Retirement' }),
    ).toBeVisible();
    await expect(
      page.getByRole('link', { name: 'Learn how to apply' }),
    ).toBeVisible();
  });

  test('SSA-DIS-001: disability benefits information', async ({ page }) => {
    await open(page, '/disability');
    await expect(
      page.getByRole('heading', { name: 'Disability', level: 1 }),
    ).toBeVisible();
    await expect(
      page.getByRole('link', { name: 'Who can get Disability' }),
    ).toBeVisible();
    await expect(
      page.getByRole('link', { name: 'Learn how to apply' }),
    ).toBeVisible();
  });

  test('SSA-MED-001: medicare information', async ({ page }) => {
    await open(page, '/medicare');
    await expect(
      page.getByRole('heading', { name: 'Medicare', level: 1 }),
    ).toBeVisible();
    await expect(page.getByRole('main')).toBeVisible();
  });

  test('SSA-CARD-001: card and record services', async ({ page }) => {
    await open(page, '/number-card');
    await expect(
      page.getByRole('heading', {
        name: 'Social Security number & card',
        level: 1,
      }),
    ).toBeVisible();
    await expect(page.getByRole('main')).toBeVisible();
  });

  test('SSA-FAQ-001: FAQ navigation', async ({ page }) => {
    await open(page, '/faqs/en');
    await expect(
      page.getByRole('heading', {
        name: 'Frequently Asked Questions',
        level: 1,
      }),
    ).toBeVisible();
    await expect(page.getByRole('textbox', { name: 'Search' })).toBeVisible();
  });

  test('SSA-OFFICE-001: find Social Security office', async ({ page }) => {
    await open(page, '/locator');
    await expect(
      page.getByRole('heading', { name: 'Find an office', level: 1 }),
    ).toBeVisible();
    await expect(page.getByRole('main')).toBeVisible();
  });

  test('SSA-PUB-001: publications navigation', async ({ page }) => {
    await open(page, '/pubs');
    await expect(
      page.getByRole('heading', { name: 'Publications', level: 1 }),
    ).toBeVisible();
    await expect(page.getByRole('main')).toBeVisible();
  });

  test('SSA-RESP-001: responsive navigation and accessibility', async ({
    page,
  }) => {
    await page.setViewportSize({ width: 390, height: 844 });
    await open(page);
    await expect(
      page.getByRole('heading', {
        name: 'Your most-needed services, online',
        level: 2,
      }),
    ).toBeVisible();
    await expect(page.getByRole('button', { name: 'Menu' })).toBeVisible();
    await expect(
      page.getByRole('link', { name: 'Skip to main content' }),
    ).toBeVisible();
  });
});
