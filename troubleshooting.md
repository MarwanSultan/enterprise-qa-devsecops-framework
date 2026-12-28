# Troubleshooting

## Playwright browser missing

```bash
.venv/bin/playwright install chromium
```

## SSA.gov returns `403`

Do not bypass the edge-control. Verify browser access, route availability,
and network policy. Record the failure as an environment limitation.

## Axe-core is missing

```bash
npm install
```

## Hook cannot find Gitleaks

Install Gitleaks and ensure it is on `PATH`, or temporarily set `HUSKY=0`
for a local-only diagnostic commit.

