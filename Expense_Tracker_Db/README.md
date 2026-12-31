# 💰 Expense Tracker

A Python and PostgreSQL expense management application with a command-line interface, REST API, and HTML frontend. Track expenses, calculate total spending, and analyze spending by category using SQL aggregation.

## Features

- Add expenses with title, amount, category, and date
- View all expenses sorted by newest expense date
- Calculate total spending
- Summarize spending by category
- Retrieve spending for a specific category
- Persistent storage using PostgreSQL
- Interactive Python CLI
- REST API with automatic Swagger documentation
- HTML frontend served directly by FastAPI
- Parameterized SQL queries using Psycopg

## Tech Stack

| Technology | Purpose                           |
| ---------- | --------------------------------- |
| Python     | Application and business logic    |
| PostgreSQL | Relational database               |
| Psycopg 3  | Database connectivity             |
| SQL        | Data manipulation and aggregation |
| FastAPI    | REST API                          |
| Pydantic   | Request validation                |
| Uvicorn    | ASGI server                       |
| HTML       | Web frontend                      |

## Project Structure

```text
Expense_Tracker_Db/
├── database/
│   ├── append_db.py       # Database connections and operations
│   └── queries.py         # SQL queries
├── .gitignore
├── api.py                 # FastAPI application
├── expense_tracker.py     # Application logic
├── expense_db.sql         # Database schema and sample records
├── index.html             # Web frontend
├── main.py                # CLI entry point
└── README.md
```

## Architecture

```text
Web browser ──> FastAPI (api.py) ──┐
                                  │
CLI (main.py) ────────────────────┤
                                  ▼
                         expense_tracker.py
                                  │
                                  ▼
                          database/append_db.py
                                  │
                          database/queries.py
                                  │
                                  ▼
                            PostgreSQL
```

## Getting Started

### 1. Install prerequisites

- Python 3.10+
- PostgreSQL
- Git

Download PostgreSQL: https://www.postgresql.org/download/

During installation, set a password for the `postgres` user and retain the default port `5432` unless you want to change it. Make sure the PostgreSQL service is running.

### 2. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd Expense_Tracker_Db
```

### 3. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install "psycopg[binary]" fastapi uvicorn
```

Alternatively, create a `requirements.txt`:

```text
psycopg[binary]
fastapi
uvicorn
```

Then install using:

```bash
python -m pip install -r requirements.txt
```

### 5. Create the PostgreSQL database

Open SQL Shell (`psql`) and connect using the `postgres` administrator account, or use pgAdmin's Query Tool.

```sql
CREATE DATABASE expense_tracker;
```

If using psql, connect to the database:

```sql
\c expense_tracker
```

In pgAdmin, select `expense_tracker` and open its Query Tool.

### 6. Create the expenses table

Run the following SQL in the `expense_tracker` database:

```sql
CREATE TABLE expenses (
    id SERIAL PRIMARY KEY,
    title VARCHAR(50) NOT NULL,
    amount NUMERIC(10, 2) NOT NULL CHECK (amount > 0),
    category VARCHAR(50) NOT NULL,
    expense_date DATE NOT NULL
);
```

The `expense_db.sql` file contains this schema and eight optional sample records. The schema and inserts are enclosed in a block comment in the supplied file, so uncomment them before executing the script, or run the statements separately. Do not insert sample records twice.

Example data:

```sql
INSERT INTO expenses (title, amount, category, expense_date)
VALUES
    ('Vegetables', 350, 'Food', '2026-12-01'),
    ('Milk', 120, 'Food', '2026-12-01'),
    ('Bus Ticket', 50, 'Transport', '2026-12-02');
```

Verify:

```sql
SELECT * FROM expenses;
```

### 7. Configure the database connection

In the supplied `append_db.py`, the connection is configured as follows:

```python
def get_conn():
    return psycopg.connect(
        host="localhost",
        port=5432,
        dbname="expense_tracker",
        user="postgres",
        password="Your_Postgres_Password"
    )
```

Replace the password placeholder with your own PostgreSQL password.

> **Security:** This is the current local-development approach. Do not commit real passwords to GitHub. Before publishing, move credentials to environment variables and update `.gitignore`. A dedicated database user with limited permissions is preferable to using the administrator account.

Example `.gitignore`:

```gitignore
venv/
.venv/
__pycache__/
*.pyc
.env
```

### 8. Run the CLI

From the project root:

```bash
python main.py
```

Available options:

```text
1. Show Expenses
2. Get Total
3. Summarize by Category
4. Insert
5. Get by Category
6. Exit
```

Example insertion:

```text
Enter Title: Lunch
Enter Amount: 150
Enter Category: Food
Enter Date: 2026-12-31
Successfully Added
```

### 9. Run the API and frontend

```bash
python -m uvicorn api:app --reload
```

| URL                         | Description  |
| --------------------------- | ------------ |
| http://127.0.0.1:8000/      | Web frontend |
| http://127.0.0.1:8000/docs  | Swagger UI   |
| http://127.0.0.1:8000/redoc | ReDoc        |

Keep `index.html` in the project root and start the server from that directory because the root endpoint reads it using a relative path.

## API Endpoints

| Method | Endpoint                        | Description                    |
| ------ | ------------------------------- | ------------------------------ |
| GET    | `/`                             | Serve HTML frontend            |
| GET    | `/expenses`                     | List all expenses              |
| GET    | `/expenses/total`               | Calculate total expenses       |
| GET    | `/expenses/summary`             | Summarize spending by category |
| GET    | `/expenses/category/{category}` | Retrieve category total        |
| POST   | `/expenses`                     | Add an expense                 |

### POST `/expenses`

Request body:

```json
{
  "title": "Lunch",
  "category": "Food",
  "amount": 150,
  "expense_date": "2026-12-31"
}
```

Response:

```json
{
  "message": "Expense added successfully"
}
```

### GET `/expenses`

Example response:

```json
[
  {
    "id": 1,
    "title": "Lunch",
    "amount": 150.0,
    "category": "Food",
    "date": "2026-12-31"
  }
]
```

### GET `/expenses/total`

```json
{
  "total": 150.0
}
```

### GET `/expenses/summary`

```json
[
  {
    "category": "Food",
    "total": 150.0
  }
]
```

### GET `/expenses/category/Food`

```json
{
  "category": "Food",
  "total": 150.0
}
```

An unknown category returns HTTP `404`:

```json
{
  "detail": "Category not found"
}
```

All responses above are illustrative. Actual totals depend on stored records.

## SQL Queries and Concepts

### Retrieve expenses

```sql
SELECT *
FROM expenses
ORDER BY expense_date DESC;
```

### Calculate total spending

```sql
SELECT COALESCE(SUM(amount), 0)
FROM expenses;
```

`COALESCE` returns zero when the table contains no expenses.

### Category-wise analysis

```sql
SELECT category, SUM(amount) AS total
FROM expenses
GROUP BY category
ORDER BY total DESC;
```

### Filter by category

```sql
SELECT category, SUM(amount) AS total
FROM expenses
WHERE category = %s
GROUP BY category;
```

The `%s` placeholder is passed to Psycopg separately from user input, rather than constructing SQL through string concatenation.

## Troubleshooting

| Error                              | Solution                                                               |
| ---------------------------------- | ---------------------------------------------------------------------- |
| Connection refused                 | Check PostgreSQL service, host and port                                |
| Password authentication failed     | Check PostgreSQL credentials                                           |
| Database does not exist            | Create `expense_tracker`                                               |
| Relation `expenses` does not exist | Create the table in the correct database                               |
| Module `database` not found        | Run from the project root and verify the `database` folder and imports |
| Module `psycopg` not found         | Activate the virtual environment and install Psycopg                   |
| API root cannot find `index.html`  | Start Uvicorn from the project root                                    |
| Category not found                 | Use the exact stored category spelling                                 |

## Current Limitations and Improvements

- No update or delete endpoints in the supplied API
- No user authentication
- Database credentials are currently configured directly in Python
- No automated tests were supplied
- No monthly reports or budget alerts yet

Potential next steps:

- Environment-based configuration
- Update and delete operations
- Monthly reports using SQL
- Budget alerts
- Automated tests
- Docker Compose for PostgreSQL and the application
- Deployment

## What This Project Demonstrates

- Python–PostgreSQL integration
- Relational database schema design
- SQL aggregation, filtering and sorting
- Parameterized database queries
- Separation of SQL, database access and business logic
- REST API development
- CLI and web integration

## License

No license specified.
