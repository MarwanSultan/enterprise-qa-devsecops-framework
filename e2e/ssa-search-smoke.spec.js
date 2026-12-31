// @ts-check
import { test, expect } from '@playwright/test';

const baseUrl = process.env.SSA_QA_BASE_URL ?? 'https://www.ssa.gov';

const searchQueries = [
  { label: 'a single word', value: 'Medicare' },
  { label: 'multiple words', value: 'retirement benefits' },
  { label: 'punctuation', value: 'SSI & benefits' },
  { label: 'Unicode text', value: 'benefits café' },
];

/**
 * @param {import("playwright-core").Page} page
 */
async function openHome(page) {
  await test.step(
    'Open SSA.gov homepage',
    async () => {
      await page.goto(baseUrl, { waitUntil: 'domcontentloaded' });
    },
    { box: true },
  );
}

test.describe('SSA homepage search input', () => {
  for (const { label, value } of searchQueries) {
    test(`SSA-SEARCH-001: accepts ${label}`, async ({ page }) => {
      await openHome(page);

      const search = page.getByRole('searchbox', { name: 'Search' });
      await test.step(
        'Confirm the search field is visible',
        async () => {
          await expect(search).toBeVisible();
        },
        { box: true },
      );
      await test.step(
        `Enter ${label} query and verify it is retained`,
        async () => {
          await search.fill(value);
          await expect(search).toHaveValue(value);
        },
        { box: true },
      );
    });
  }

  test('SSA-SEARCH-BOUND-001: limits input to 128 characters', async ({
    page,
  }) => {
    await openHome(page);

    const search = page.getByRole('searchbox', { name: 'Search' });
    await test.step(
      'Confirm the search field limit',
      async () => {
        await expect(search).toHaveAttribute('maxlength', '128');
      },
      { box: true },
    );
    await test.step(
      'Verify an over-limit query is truncated',
      async () => {
        await search.fill('x'.repeat(129));
        await expect(search).toHaveValue('x'.repeat(128));
      },
      { box: true },
    );
  });

  test('SSA-SEARCH-NEG-001: clearing the query leaves it empty', async ({
    page,
  }) => {
    await openHome(page);

    const search = page.getByRole('searchbox', { name: 'Search' });
    const homeUrl = page.url();
    await test.step(
      'Enter and clear the query',
      async () => {
        await search.fill('retirement benefits');
        await search.clear();
      },
      { box: true },
    );
    await test.step(
      'Verify the field is empty without navigating',
      async () => {
        await expect(search).toHaveValue('');
        await expect(page).toHaveURL(homeUrl);
      },
      { box: true },
    );
  });
});
