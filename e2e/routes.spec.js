// @ts-check
import { test, expect } from '@playwright/test';

const routeCases = [
  {
    name: 'GET health',
    method: 'GET',
    path: '/route-api/health',
    status: 200,
    response: { status: 'ok' },
    contract: (value) => expect(value).toEqual({ status: 'ok' }),
  },
  {
    name: 'GET item collection',
    method: 'GET',
    path: '/route-api/items',
    status: 200,
    response: [{ id: 1, name: 'first', quantity: 1 }],
    contract: (value) => {
      expect(Array.isArray(value)).toBeTruthy();
      value.forEach(expectItemContract);
    },
  },
  {
    name: 'POST item',
    method: 'POST',
    path: '/route-api/items',
    status: 201,
    requestBody: { name: 'created', quantity: 3 },
    response: { id: 3, name: 'created', quantity: 3 },
    contract: expectItemContract,
  },
  {
    name: 'PUT item',
    method: 'PUT',
    path: '/route-api/items/1',
    status: 200,
    requestBody: { name: 'replaced', quantity: 10 },
    response: { id: 1, name: 'replaced', quantity: 10 },
    contract: expectItemContract,
  },
  {
    name: 'PATCH item',
    method: 'PATCH',
    path: '/route-api/items/1',
    status: 200,
    requestBody: { quantity: 20 },
    response: { id: 1, name: 'first', quantity: 20 },
    contract: expectItemContract,
  },
  {
    name: 'DELETE item',
    method: 'DELETE',
    path: '/route-api/items/1',
    status: 204,
    response: null,
    contract: (value) => expect(value).toBeNull(),
  },
];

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

test.describe('Parameterized route calls', () => {
  for (const scenario of routeCases) {
    test(`${scenario.name} validates method, body, status, and contract`, async ({
      page,
    }) => {
      let observedMethod;
      let observedBody;

      await page.route('**/route-api/**', async (route) => {
        observedMethod = route.request().method();
        observedBody = route.request().postDataJSON();
        await route.fulfill({
          status: scenario.status,
          contentType: 'application/json',
          body: scenario.response === null ? '' : JSON.stringify(scenario.response),
        });
      });

      await page.goto('/health');
      const result = await page.evaluate(
        async ({ path, method, requestBody }) => {
          const response = await fetch(path, {
            method,
            headers: requestBody
              ? { 'Content-Type': 'application/json' }
              : undefined,
            body: requestBody ? JSON.stringify(requestBody) : undefined,
          });
          const text = await response.text();
          return {
            status: response.status,
            value: text ? JSON.parse(text) : null,
          };
        },
        {
          path: scenario.path,
          method: scenario.method,
          requestBody: scenario.requestBody,
        },
      );

      expect(observedMethod).toBe(scenario.method);
      expect(observedBody).toEqual(scenario.requestBody ?? null);
      expect(result.status).toBe(scenario.status);
      scenario.contract(result.value);
    });
  }
});
