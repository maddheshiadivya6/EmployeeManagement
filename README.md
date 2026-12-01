# Employee Management API (FastAPI + MySQL)

Layered architecture:

```
app/
  core/          config.py (settings from .env), database.py (engine/session), exceptions.py (custom errors + handlers)
  models/        SQLAlchemy ORM model  -> table `employees`
  schemas/       Pydantic request/response models + validations
  repositories/  data-access layer (DB queries only)
  services/      business logic (duplicate/not-found checks)
  routers/       HTTP endpoints
  main.py        app factory, registers routers & exception handlers
tests/           pytest API tests
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env        # set your MySQL credentials
uvicorn app.main:app --reload
```

The `employees` table is created automatically on startup. Swagger UI: http://127.0.0.1:8000/docs

## Endpoints

| Operation  | Method | URL               |
|------------|--------|-------------------|
| getallemp  | GET    | /employees        |
| addemp     | POST   | /employees        |
| getempid   | GET    | /employees/{eid}  |
| updateemp  | PUT    | /employees/{eid}  |
| deleteall  | DELETE | /employees        |
| deletebyid | DELETE | /employees/{eid}  |

## Validations

- `eid` > 0 and unique (409 on duplicate)
- `name`, `design`: 2–100 chars, letters/spaces/`.-'` only, not blank
- `age`: 18–65
- `salary`: > 0 and ≤ 10,000,000
- Update: partial; at least one field required

## Error format

```json
{"success": false, "error": "EmployeeNotFoundException", "message": "Employee with eid 5 not found"}
```

404 not found · 409 duplicate · 422 validation (with `details` per field) · 500 database error

## Tests

```bash
pytest -q
```
