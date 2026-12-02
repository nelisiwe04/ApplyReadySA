# Backend, cookies, AI, and database design

## Backend overview

The prototype uses `server.py`, a small Python HTTP server with JSON API routes and SQLite persistence. This keeps setup simple and avoids a separate database server for the first demonstration. The browser must access the app through the server; opening `index.html` directly will not provide authentication or database features.

### API routes

| Method | Route | Purpose | Authentication |
|---|---|---|---|
| GET | `/api/me` | Return the signed-in account and CSRF token, or a null account | Optional |
| POST | `/api/signup` | Create account and session | Public |
| POST | `/api/login` | Verify password and create session | Public |
| POST | `/api/logout` | Revoke current session | Session + CSRF |
| GET | `/api/opportunities` | Return demo opportunity records | Public |
| GET | `/api/state` | Load account shortlist, applications, and profile | Session |
| POST | `/api/state` | Save account shortlist, checklist, status, and profile | Session + CSRF |
| GET | `/api/ai/matches` | Return explainable study-field matches | Session |

## Login and signup flow

1. Student opens the root URL and receives the sign-in page.
2. Sign-up validates the name, email, and minimum password length.
3. Backend generates a unique random salt and stores a PBKDF2 password hash. It never stores the plain password.
4. Backend creates a random session token, stores only its SHA-256 digest, and sends the raw token in an HTTP-only cookie.
5. Browser includes the cookie automatically on same-origin requests.
6. `/api/me` returns the account identity and a CSRF token for state-changing requests.
7. Sign-out deletes the server-side session and expires the cookie.

## Cookie settings

The `applyready_session` cookie has `HttpOnly`, `SameSite=Lax`, `Path=/`, and a seven-day maximum age. `HttpOnly` prevents page JavaScript from reading the session token. SameSite and request-origin checks reduce cross-site request risks. The app checks a per-session CSRF token for logout and state updates. The cookie is marked `Secure` when `APPLYREADY_SECURE_COOKIE=1`; use that setting only behind HTTPS. Localhost HTTP development leaves it off so the browser can send the cookie.

## Database schema (SQLite tables)

The request called these â€œcollections.â€ This implementation uses SQLite, where the equivalent data groups are tables:

### `users`

```text
id, name, email, password_hash, password_salt, created_at
```

Unique email is case-insensitive. Passwords use PBKDF2-HMAC-SHA256 with a per-user 16-byte salt.

### `sessions`

```text
id_hash, user_id, csrf_token, expires_at, created_at
```

Only a hash of the random cookie token is stored. Expired sessions are rejected and cleaned on server startup.

### `opportunities`

```text
id, payload, is_demo, source_url, verified_at, created_at
```

`payload` contains the display data (type, title, provider, field, deadline, criteria, and document list). `source_url` and `verified_at` are empty for fictional seed records. A real content workflow must populate them and re-verify listings.

### `student_state`

```text
user_id, payload, updated_at
```

The JSON payload stores that student's saved opportunity IDs, application status, checklist booleans, and optional study-area profile. The row is private to its account through the user foreign key.

## AI / matching behavior

The first version includes `/api/ai/matches`. It tokenizes the optional study-area text, compares it to the listing's stated field, and returns a score plus a plain-language reason. â€œAll facultiesâ€ is treated as broadly relevant. The score is a simple keyword heuristic; it is not a learned model, does not assess the student's full personal circumstances, and cannot confirm eligibility. The interface labels this limitation beside the results.

If the assignment specifically requires generative AI or machine learning, choose the required provider/model and define an evaluation plan before adding it. Keep API credentials on the server, send only the minimum necessary data, and let the student verify every result against the provider's official terms.

## Prototype limits and next security work

- This server is for local coursework demonstration, not public deployment.
- It does not yet include rate limiting, password reset, email verification, MFA, or automated backups.
- The local cookie uses HTTP only; public deployment must use HTTPS and `APPLYREADY_SECURE_COOKIE=1` behind a production server.
- Opportunity data is fictional. An authorized verification process and official source links are needed before showing real listings.
- A deployed service needs a privacy notice, retention/deletion process, security review, and a clear account recovery path.

