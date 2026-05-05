$env:CLUBSPHERE_DB_HOST = "localhost"
$env:CLUBSPHERE_DB_NAME = "postgres"
$env:CLUBSPHERE_DB_USER = "postgres"

if (-not $env:CLUBSPHERE_DB_PASSWORD) {
    $env:CLUBSPHERE_DB_PASSWORD = Read-Host "PostgreSQL password"
}

$env:PGPASSWORD = $env:CLUBSPHERE_DB_PASSWORD

psql -h $env:CLUBSPHERE_DB_HOST -U $env:CLUBSPHERE_DB_USER -d $env:CLUBSPHERE_DB_NAME -f .\sql\create_tables.sql
