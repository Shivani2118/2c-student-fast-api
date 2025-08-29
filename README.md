# FastAPI Student REST API — PostgreSQL Only

This build is pre-configured to use **PostgreSQL** (no SQLite).

## Quickstart (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# OPTION A: Set DATABASE_URL (recommended)
setx DATABASE_URL "postgresql+psycopg2://myuser:mypassword@localhost:5432/studentdb"
# Close and reopen PowerShell to apply, then:
.\.venv\Scripts\Activate.ps1
uvicorn main:app --reload

# OPTION B: Hardcode in database.py (edit the placeholder and run)
uvicorn main:app --reload
```

## Quickstart (macOS/Linux)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# OPTION A: Set DATABASE_URL (recommended)
export DATABASE_URL="postgresql+psycopg2://myuser:mypassword@localhost:5432/studentdb"
uvicorn main:app --reload

# OPTION B: Hardcode in database.py and run
uvicorn main:app --reload
```

## Verify in Postgres
- After the app starts, tables will be created automatically.
- Use pgAdmin or psql to check:
  ```sql
  \c studentdb;
  \dt;
  ```

## Endpoints
- `POST /students/` — add student
- `GET /students/` — list students
- `GET /students/{student_id}` — get by id
- `DELETE /students/{student_id}` — delete
- `GET /students/search/?name=Alice` — search by name
- `POST /students/{student_id}/scores/` — add/update score
- `GET /students/{student_id}/average-score/` — student average
- `GET /students/top-scorer/{subject}` — top scorer for subject
- `GET /departments/{department}/average-score/` — department average

Open Swagger at: http://127.0.0.1:8000/docs
