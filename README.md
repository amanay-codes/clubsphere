# ClubSphere

Tkinter desktop app backed by PostgreSQL.

## Requirements

- Python with Tkinter
- PostgreSQL
- Python packages from `requirements.txt`

## Setup

Install Python dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Configure the PostgreSQL credentials for your local machine:

```powershell
$env:CLUBSPHERE_DB_HOST = "localhost"
$env:CLUBSPHERE_DB_NAME = "postgres"
$env:CLUBSPHERE_DB_USER = "postgres"
$env:CLUBSPHERE_DB_PASSWORD = "your_postgres_password"
```

Create the database tables:

```powershell
$env:PGPASSWORD = $env:CLUBSPHERE_DB_PASSWORD
psql -h $env:CLUBSPHERE_DB_HOST -U $env:CLUBSPHERE_DB_USER -d $env:CLUBSPHERE_DB_NAME -f .\sql\create_tables.sql
```

Run the app:

```powershell
.\run_local.ps1
```

The helper scripts ask for your PostgreSQL password if `CLUBSPHERE_DB_PASSWORD` is not already set.
