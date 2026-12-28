// @ts-check
import { test, expect } from '@playwright/test';

function expectItemContract(value) {
  expect(value).toEqual(
    expect.objectContaining({
      id: expect.any(Number),
      name: expect.any(String),
      quantity: expect.any(Number),
    }),
  );
  expect(Object.keys(value).sort()).toEqual(['id', 'name', 'quantity']);
  expect(value.id).toBeGreaterThanOrEqual(1);
  expect(value.name.length).toBeGreaterThanOrEqual(1);
  expect(value.name.length).toBeLessThanOrEqual(100);
  expect(value.quantity).toBeGreaterThanOrEqual(0);
  expect(value.quantity).toBeLessThanOrEqual(1000);
}

test.describe('Item response contract', () => {
  test('collection conforms to the item schema', async ({ request }) => {
    const response = await request.get('/items');
    expect(response.ok()).toBeTruthy();
    const items = await response.json();
    expect(Array.isArray(items)).toBeTruthy();
    expect(items.length).toBeGreaterThanOrEqual(2);
    expect(items.map((item) => item.id)).toEqual(
      expect.arrayContaining([1, 2]),
    );
    items.forEach(expectItemContract);
  });

  test('created item conforms to the item schema', async ({ request }) => {
    const response = await request.post('/items', {
      data: { name: 'contract', quantity: 0 },
    });
    expect(response.status()).toBe(201);
    expectItemContract(await response.json());
  });
});
