# ApplyReady SA

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/nelisiwe04/ApplyReadySA)

ApplyReady SA is a student-focused web app prototype for helping TUT students organize bursary and internship applications.

## Development preview

1. Install Python 3.10 or later.
2. From this folder, run `python server.py`.
3. Open `http://127.0.0.1:8000` in your browser.
4. Create an account. Passwords must be at least 10 characters.

The local server is for development only. It creates `applyready.db` in this folder on first run. A shared public URL requires cloud deployment; opening `index.html` directly will not work for account features.

## Make it available on other devices

The repository now includes a Docker deployment starter. See [DEPLOYMENT.md](DEPLOYMENT.md) for the cloud settings and persistent database volume required. A hosting provider must still be selected and connected before there is a public URL.

## What is included

- Responsive sign-in and account creation page.
- Server-side account sessions using an HTTP-only, SameSite=Lax cookie.
- Password hashing with PBKDF2-HMAC-SHA256 and per-account random salts.
- SQLite tables for users, sessions, opportunities, and student application state.
- Opportunity search, filters, sample eligibility self-check, saved list, checklist, and tracker.
- Explainable field-keyword matching suggestions on the Study profile page.
- CSRF token checks and same-origin checks for account state changes.

## Database

`schema.sql` documents the local database. `users` stores account identifiers and password hashes, `sessions` stores hashed session tokens and expiry, `opportunities` stores listing payload and verification fields, and `student_state` stores each account's shortlist, checklist progress, status, and optional study profile. Foreign keys delete sessions and student state when a user is removed.

## AI / matching note

The current match assistant uses a transparent keyword overlap score between the student's study area and a listing's field. It shows the reason for a match and is deliberately not presented as an official eligibility decision. It is a lightweight prototype feature, not a generative AI model. A production AI integration would need an agreed provider, secret management, cost limits, privacy review, and evaluation against the project requirements.

## Demo data and opportunity verification

Every supplied opportunity is fictional demonstration data. The sample records are not verified live bursaries or internships. Before real use, replace them with information from provider-owned official sources, store each official source URL and verification date, and maintain an expiry and review process. Do not apply to demo listings.

## Cookie and deployment configuration

For local HTTP development the cookie is issued without `Secure`, so localhost can use it. In HTTPS hosting, set `APPLYREADY_SECURE_COOKIE=1`. The built-in server is a learning prototype and should not be exposed directly to the public internet; a deployed system needs a production web server, HTTPS, rate limiting, backups, security review, and account recovery processes.

## Project documents

- [Project brief](PROJECT_BRIEF.md)
- [Project proposal](PROJECT_PROPOSAL.md)
- [Design notes](DESIGN.md)
- [Backend and collection design](BACKEND.md)
- [Cloud deployment starter](DEPLOYMENT.md)

