$env:CLUBSPHERE_DB_HOST = "localhost"
$env:CLUBSPHERE_DB_NAME = "postgres"
$env:CLUBSPHERE_DB_USER = "postgres"

if (-not $env:CLUBSPHERE_DB_PASSWORD) {
    $env:CLUBSPHERE_DB_PASSWORD = Read-Host "PostgreSQL password"
}

.\.venv\Scripts\python.exe .\main.py
