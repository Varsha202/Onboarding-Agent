# NEXORA
New hire onboarding and provisioning • GWC Data.AI team project

This starter runs an example from a synthetic HRIS through a LangGraph planner,
three simulated providers and a manual HR approval. Select E001, run mock
provisioning and inspect the five references in the API response. At 100%,
the case waits for simulated approval. Refresh after approving to check persistence.

## Local setup
Use Python 3.11 or 3.12, Node 24 and Git. Run from the repository root.
On Windows PowerShell, open two terminals.

### 1. API
~~~powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --reload
~~~
Use -3.12 instead if needed. For macOS/Linux use python3.12 and .venv/bin/python.
Open http://127.0.0.1:8000/docs for the API explorer.

### 2. Dashboard
~~~powershell
cd frontend
npm ci
npm run dev
~~~
Open http://localhost:5173. Vite forwards /api to port 8000.
Use npm run build to check TypeScript and build the dashboard.

### Storage and limitations
SQLite is the zero-setup local fallback. For an existing empty PostgreSQL dev database,
set DATABASE_URL before starting the API, using postgresql+psycopg://USER:PASSWORD@HOST:5432/nexora.
Use your own environment variables. No API key is needed.
The initial cases table stores JSON. Each demo employee has one case.
Use a new local database to start fresh. Do not commit secrets or employee data.

Local demo only. Approval is a simulation without authentication. Never expose these
endpoints publicly. The workflow reads the matrix in dependency order and runs mock
actions sequentially. Inventory is checked without reserving stock. LLM calls, real
provider APIs, authorization, reminders, parallel jobs, retries and joining-day
activation are future work. Additional seed scenarios describe planned tests.

See [team assignments](docs/TEAM.md) and [contribution guide](CONTRIBUTING.md).
