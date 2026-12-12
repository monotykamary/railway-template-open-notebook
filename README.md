# Open Notebook Caddy Proxy

[![Deploy on Railway](https://railway.com/button.svg)](https://railway.com/deploy/open-notebook?referralCode=ZqgrJ0)

Caddy edge proxy used by the [Open Notebook Railway template](https://railway.com/deploy/open-notebook). It presents one public origin while routing the web interface and API to their private Railway services. `GET /health` provides a dependency-free Railway health check.

## Configuration

The container reads these environment variables:

- `PORT`
- `WEB_ENDPOINT`
- `API_ENDPOINT`

Use this proxy with Open Notebook 1.16.0. The image pins Caddy 2.11.4 by digest. Keep the database and app private. Set a unique `OPEN_NOTEBOOK_PASSWORD` before exposing the proxy. The Railway template generates one for new installations.

## Validation

Run `python3 scripts/smoke.py` with `BASE_URL` set to the public HTTPS origin. The check verifies proxy health and rejection of an anonymous notebook request without writing data.

## Attribution

Adapted from [the original Caddy proxy](https://github.com/monotykamary/railway-open-notebook-caddy-proxy/tree/053432aaf07bbc9fbfbf237497c1c7497de78478). The original MIT license is included.
