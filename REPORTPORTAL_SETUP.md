# ReportPortal Docker Setup

## Scope

This deployment uses the official ReportPortal Docker Compose configuration,
with pinned ReportPortal 6.0.0 service images and a local-only port override.
The deployment is for local development or an approved private CI/CD network;
it is not public internet exposure.

## Prerequisites

- Docker Engine/Desktop with Compose v2
- At least 8 GB of available memory
- Ports 8080, 8081, and 443 available on loopback
- Docker's build context may require outbound access for official images

## Configure

```bash
cp .env.reportportal.example .env.reportportal
```

Replace every `replace-with-a-long-random-password` value. Keep
`.env.reportportal` private and do not commit it.

The test-agent variables are optional and commented out in the example. To
publish tests, set `RP_ENDPOINT` to the server root URL, `RP_PROJECT` to the
ReportPortal project, and `RP_API_KEY` to an API key from the ReportPortal
profile. Keep the key in an environment variable or secret store. Python
requires `PYTEST_ADDOPTS=--reportportal`; Playwright enables its reporter when
all three `RP_*` values are set. The Playwright reporter uses the `/api/v2`
endpoint derived from the server root.

Generate strong passwords, for example:

```bash
openssl rand -base64 32
```

## Start

```bash
docker compose \
  --env-file .env.reportportal \
  -f compose.reportportal.yml \
  -f compose.reportportal.override.yml \
  up -d
```

Wait for services to become healthy:

```bash
docker compose \
  --env-file .env.reportportal \
  -f compose.reportportal.yml \
  -f compose.reportportal.override.yml \
  ps
```

Open `http://127.0.0.1:8080`. The default administrator username is `superadmin`;
change the initial password immediately after first login.

## Stop

```bash
docker compose \
  --env-file .env.reportportal \
  -f compose.reportportal.yml \
  -f compose.reportportal.override.yml \
  down
```

This preserves named volumes. To remove all stored launches and infrastructure
data:

```bash
docker compose \
  --env-file .env.reportportal \
  -f compose.reportportal.yml \
  -f compose.reportportal.override.yml \
  down -v
```

## Upgrade

1. Back up volumes and record the current image tags.
2. Review the official ReportPortal release and migration notes.
3. Update the pinned image variables in `.env.reportportal`.
4. Pull and recreate:

```bash
docker compose \
  --env-file .env.reportportal \
  -f compose.reportportal.yml \
  -f compose.reportportal.override.yml \
  pull
docker compose \
  --env-file .env.reportportal \
  -f compose.reportportal.yml \
  -f compose.reportportal.override.yml \
  up -d --remove-orphans
```

Never upgrade components independently. ReportPortal components must use a
compatible tested version set.

## Security

- The override binds ReportPortal ports to loopback only.
- Do not commit `.env.reportportal`.
- Do not expose the Traefik dashboard or Docker socket publicly.
- Put TLS and approved network authentication in front of ReportPortal before
  deployment outside a trusted local machine.
- Restrict access to the Docker socket and named volumes.
- Scan the pinned images before promotion.

## Troubleshooting

```bash
docker compose \
  --env-file .env.reportportal \
  -f compose.reportportal.yml \
  -f compose.reportportal.override.yml \
  ps

docker compose \
  --env-file .env.reportportal \
  -f compose.reportportal.yml \
  -f compose.reportportal.override.yml \
  logs --tail=200
```

If startup is unhealthy, verify memory, ports, credentials, and Docker storage.
Do not replace passwords in the Compose file; update `.env.reportportal`.
