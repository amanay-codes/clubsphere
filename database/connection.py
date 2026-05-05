import psycopg2
import os

def get_connection():
    return psycopg2.connect(
        host=os.getenv("CLUBSPHERE_DB_HOST", "localhost"),
        database=os.getenv("CLUBSPHERE_DB_NAME", "postgres"),
        user=os.getenv("CLUBSPHERE_DB_USER", "postgres"),
        password=os.getenv("CLUBSPHERE_DB_PASSWORD", "postgres")
    )
