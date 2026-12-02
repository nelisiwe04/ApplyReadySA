# Cloud deployment starter

The selected host is **Render**. The app is packaged as a Docker container so Render can serve it to other devices over HTTPS. It reads the platform's `PORT`, binds to `0.0.0.0` in the container, marks the session cookie `Secure`, and stores SQLite data under `/data`. The repository includes a Render Blueprint at `render.yaml`.

## Required cloud service settings

- Build from this repository using `Dockerfile`.
- Route public HTTPS traffic to the container's `PORT` (default 8000).
- Attach a persistent disk/volume at `/data`.
- Keep one running instance while using SQLite. Do not scale replicas against the same SQLite file.
- Health check path: `/healthz`.
- Environment variables:
  - `APPLYREADY_HOST=0.0.0.0`
  - `APPLYREADY_DB=/data/applyready.db`
  - `APPLYREADY_SECURE_COOKIE=1`
  - `PORT` is supplied by many hosts; otherwise it defaults to 8000.

Without a persistent volume, account and application data can disappear when the host replaces the container. The database contains password hashes and private student tracking data; keep it on a private volume and do not publish the database file as an asset.

## Current deployment boundary

This is a coursework deployment starter, not a hardened public service. The built-in Python HTTP server is intended for a small demonstration behind the cloud host's HTTPS proxy. Before real public use, replace or front it with a production-grade server, add login rate limits, backups, password reset, monitoring, privacy and retention controls, and have the implementation reviewed. SQLite is suitable only for a single instance with persistent local storage; use a managed database if the service needs multiple instances.

## Deploying to a specific provider

1. Open the **Deploy to Render** button in the project README, or connect `nelisiwe04/ApplyReadySA` as a new Blueprint in Render.
2. Sign in to Render. It reads `render.yaml` to configure the Docker service, Frankfurt region, health check, environment, and `/data` disk.
3. Review the paid service and disk charges in Render before creating the service.
4. After the deploy is healthy, use the public `onrender.com` URL Render assigns to share the app with other devices.

Render documents that a persistent disk is only available for a paid web service, while the service itself starts at US$7/month for 0.5 CPU and 512 MB RAM. Persistent disk storage is listed at US$0.25 per GB per month; this blueprint asks for 1 GB. Prices may change and tax or other usage charges may apply, so confirm the current total in the dashboard before creating it. A Render web service receives a public `onrender.com` subdomain and automatic TLS. Sources: [Render persistent disks](https://render.com/docs/disks), [Render web services](https://render.com/docs/web-services), [Render pricing](https://render.com/pricing).

The project files are in the public repository `nelisiwe04/ApplyReadySA`, but the Render service has not been created. Deployment requires connecting the repository to Render and creating a paid service with persistent storage. Review the displayed price before creating it.

