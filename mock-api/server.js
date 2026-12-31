import http from 'node:http';

const host = '127.0.0.1';
const port = Number.parseInt(process.env.MOCK_API_PORT ?? '8765', 10);

const initialItems = {
  1: { id: 1, name: 'first', quantity: 1 },
  2: { id: 2, name: 'second', quantity: 2 },
};

let items = structuredClone(initialItems);
let nextItemId = Math.max(...Object.keys(initialItems).map(Number)) + 1;

function sendJson(response, status, payload) {
  const body = JSON.stringify(payload);
  response.writeHead(status, {
    'Content-Type': 'application/json',
    'Content-Length': Buffer.byteLength(body),
  });
  response.end(body);
}

function readJson(request) {
  return new Promise((resolve, reject) => {
    let body = '';
    request.setEncoding('utf8');
    request.on('data', (chunk) => {
      body += chunk;
    });
    request.on('end', () => {
      try {
        resolve(body ? JSON.parse(body) : {});
      } catch {
        reject(new Error('invalid JSON'));
      }
    });
    request.on('error', reject);
  });
}

function validateItem(payload) {
  const validName =
    typeof payload.name === 'string' &&
    payload.name.length >= 1 &&
    payload.name.length <= 100;
  const validQuantity =
    Number.isInteger(payload.quantity) &&
    payload.quantity >= 0 &&
    payload.quantity <= 1000;

  return validName && validQuantity;
}

function itemIdFromPath(pathname) {
  const prefix = '/items/';
  if (!pathname.startsWith(prefix)) {
    return null;
  }
  const value = Number.parseInt(pathname.slice(prefix.length), 10);
  return Number.isInteger(value) ? value : null;
}

const server = http.createServer(async (request, response) => {
  const url = new URL(request.url ?? '/', `http://${host}:${port}`);
  const pathname = url.pathname;

  if (request.method === 'GET' && pathname === '/health') {
    sendJson(response, 200, { status: 'ok' });
    return;
  }

  if (request.method === 'GET' && pathname === '/items') {
    sendJson(response, 200, Object.values(items));
    return;
  }

  if (request.method === 'GET') {
    const id = itemIdFromPath(pathname);
    if (id !== null && items[id]) {
      sendJson(response, 200, items[id]);
      return;
    }
  }

  if (request.method === 'POST' && pathname === '/items') {
    try {
      const payload = await readJson(request);
      if (!validateItem(payload)) {
        sendJson(response, 422, { detail: 'invalid item' });
        return;
      }
      const id = nextItemId++;
      const item = { id, ...payload };
      items[id] = item;
      sendJson(response, 201, item);
    } catch {
      sendJson(response, 400, { detail: 'invalid JSON' });
    }
    return;
  }

  if (request.method === 'PUT') {
    const id = itemIdFromPath(pathname);
    if (id === null || !items[id]) {
      sendJson(response, 404, { detail: 'not found' });
      return;
    }
    try {
      const payload = await readJson(request);
      if (!validateItem(payload)) {
        sendJson(response, 422, { detail: 'invalid item' });
        return;
      }
      const item = { id, ...payload };
      items[id] = item;
      sendJson(response, 200, item);
    } catch {
      sendJson(response, 400, { detail: 'invalid JSON' });
    }
    return;
  }

  if (request.method === 'PATCH') {
    const id = itemIdFromPath(pathname);
    if (id === null || !items[id]) {
      sendJson(response, 404, { detail: 'not found' });
      return;
    }
    try {
      const payload = await readJson(request);
      const candidate = { ...items[id], ...payload };
      if (!validateItem(candidate)) {
        sendJson(response, 422, { detail: 'invalid item' });
        return;
      }
      items[id] = candidate;
      sendJson(response, 200, candidate);
    } catch {
      sendJson(response, 400, { detail: 'invalid JSON' });
    }
    return;
  }

  if (request.method === 'DELETE') {
    const id = itemIdFromPath(pathname);
    if (id === null || !items[id]) {
      sendJson(response, 404, { detail: 'not found' });
      return;
    }
    delete items[id];
    response.writeHead(204);
    response.end();
    return;
  }

  sendJson(response, 404, { detail: 'not found' });
});

server.listen(port, host, () => {
  console.log(`Mock API listening on http://${host}:${port}`);
});

function shutdown() {
  server.close(() => process.exit(0));
}

process.on('SIGTERM', shutdown);
process.on('SIGINT', shutdown);
