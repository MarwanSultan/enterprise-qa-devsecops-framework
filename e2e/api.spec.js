// @ts-check
import { test, expect } from '@playwright/test';

test.describe('Controlled API', () => {
  test('health endpoint returns JSON', async ({ request }) => {
    const response = await request.get('/health');

    expect(response.ok()).toBeTruthy();
    expect(response.headers()['content-type']).toContain('application/json');
    await expect(response.json()).resolves.toEqual({ status: 'ok' });
  });

  test('CRUD lifecycle succeeds', async ({ request }) => {
    const created = await request.post('/items', {
      data: { name: 'created', quantity: 3 },
    });
    expect(created.status()).toBe(201);
    const item = await created.json();
    expect(item).toMatchObject({ name: 'created', quantity: 3 });

    const replaced = await request.put(`/items/${item.id}`, {
      data: { name: 'replaced', quantity: 10 },
    });
    expect(replaced.status()).toBe(200);
    await expect(replaced.json()).resolves.toMatchObject({
      id: item.id,
      name: 'replaced',
      quantity: 10,
    });

    const patched = await request.patch(`/items/${item.id}`, {
      data: { quantity: 20 },
    });
    expect(patched.status()).toBe(200);
    await expect(patched.json()).resolves.toMatchObject({
      id: item.id,
      quantity: 20,
    });

    const deleted = await request.delete(`/items/${item.id}`);
    expect(deleted.status()).toBe(204);
    expect((await request.get(`/items/${item.id}`)).status()).toBe(404);
  });

  test('concurrent item creation returns distinct IDs', async ({ request }) => {
    const responses = await Promise.all([
      request.post('/items', {
        data: { name: 'concurrent one', quantity: 1 },
      }),
      request.post('/items', {
        data: { name: 'concurrent two', quantity: 2 },
      }),
    ]);

    expect(responses.map((response) => response.status())).toEqual([201, 201]);
    const items = await Promise.all(responses.map((response) => response.json()));
    expect(new Set(items.map((item) => item.id)).size).toBe(2);
  });

  test('negative requests return safe errors', async ({ request }) => {
    const missing = await request.get('/items/999999');
    expect(missing.status()).toBe(404);
    await expect(missing.json()).resolves.toEqual({ detail: 'not found' });

    const invalid = await request.post('/items', {
      data: { name: '', quantity: -1 },
    });
    expect(invalid.status()).toBe(422);
    await expect(invalid.json()).resolves.toEqual({ detail: 'invalid item' });

    const malformed = await request.post('/items', {
      data: Buffer.from('{invalid'),
      headers: { 'Content-Type': 'application/json' },
    });
    expect(malformed.status()).toBe(400);
    await expect(malformed.json()).resolves.toEqual({
      detail: 'invalid JSON',
    });
  });

  test('boundary values are enforced', async ({ request }) => {
    const accepted = await request.post('/items', {
      data: { name: 'x'.repeat(100), quantity: 1000 },
    });
    expect(accepted.status()).toBe(201);

    const rejected = await request.post('/items', {
      data: { name: 'x'.repeat(101), quantity: 1 },
    });
    expect(rejected.status()).toBe(422);
  });
});
