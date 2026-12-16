# YatraCompare — Full-stack MVP

**Frontend:** HTML5, CSS3, Vanilla JavaScript  
**Backend:** Python FastAPI  
**Database:** PostgreSQL (SQLite fallback for local quick start)  
**Deployment:** Render Blueprint (`render.yaml`)

## Included features
- Premium responsive navy / champagne gold / ivory design
- Light and dark theme toggle
- Search any origin and destination
- Bus, train, flight and hotel categories
- Backend search endpoint, sorting and demo comparison results
- Signup, login and JWT authentication
- Password hashing
- Save/list/delete trips for signed-in users
- Basic admin statistics endpoint (admin account promotion is manual)
- PostgreSQL models created automatically on first startup
- Render deployment blueprint

## Honest scope
The travel inventory is fictional sample data to demonstrate the comparison experience. It is **not live inventory, real-time pricing, guaranteed availability or bookable tickets**. No travel provider API is connected. Real data and booking/referral flows require authorised partner access, API terms compliance and testing.

## Run locally — Windows PowerShell
1. Install Python 3.10+ and PostgreSQL (or use the SQLite fallback).
2. Open this folder in VS Code.
3. In terminal:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
$env:PYTHONPATH = "$PWD/backend"
$env:SECRET_KEY = "use-a-long-random-secret-for-local-development"
uvicorn app.main:app --reload --app-dir backend
```

4. Open `http://127.0.0.1:8000`
5. API docs: `http://127.0.0.1:8000/docs`
6. Health check: `http://127.0.0.1:8000/api/health`

### PostgreSQL locally
Set the `DATABASE_URL` environment variable before starting the app:

```powershell
$env:DATABASE_URL = "postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/yatracompare"
```
Create the database `yatracompare` in PostgreSQL first. SQLAlchemy creates the MVP tables on startup.

If you do not set `DATABASE_URL`, the app uses a local SQLite file for easy first run.

## Deploy to Render
1. Push the project to a GitHub repository.
2. Sign in to Render and choose **New → Blueprint**.
3. Connect the repository and approve the services described in `render.yaml`.
4. Render provisions the web service and PostgreSQL database and wires `DATABASE_URL`.
5. Wait for the build, open the generated `onrender.com` URL, and test `/api/health`, signup, login and saved trips.
6. Check the database plan, free-tier availability, sleep/expiry policies and current pricing before confirming. A free service may sleep and is not an uptime guarantee.

## Security before a public production launch
- Replace wildcard CORS with your exact domain.
- Set a strong secret key; never commit `.env`.
- Add rate limiting, email verification, password reset and audit logging.
- Add migrations (Alembic) before schema changes.
- Configure admin promotion securely; do not expose admin registration.
- Add HTTPS/domain and privacy/terms pages.
- Review privacy, data retention and applicable legal obligations.

## API endpoints
- `GET /api/health`
- `GET /api/search?origin=Delhi&destination=Jaipur&mode=all&sort=price`
- `POST /api/auth/register`
- `POST /api/auth/login`
- `GET /api/auth/me` (Bearer token)
- `GET /api/trips` (Bearer token)
- `POST /api/trips` (Bearer token)
- `DELETE /api/trips/{id}` (Bearer token)
- `GET /api/admin/stats` (admin Bearer token)

## Admin note
For local development, create a user through signup, then promote that user's `is_admin` column to `TRUE` in the database manually. Do not expose this operation in a public endpoint.
