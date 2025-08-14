import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import os
from dotenv import load_dotenv

load_dotenv()

# Extract database info from DATABASE_URL
DATABASE_URL = os.getenv("DATABASE_URL")
url_parts = DATABASE_URL.replace("postgresql://", "").split("/")
db_name = url_parts[1]
user_host_port = url_parts[0].split("@")
user_pass = user_host_port[0].split(":")
username = user_pass[0]
password = user_pass[1]
host_port = user_host_port[1].split(":")
host = host_port[0]
port = host_port[1]

try:
    # Connect to PostgreSQL server (not to a specific database)
    conn = psycopg2.connect(
        host=host,
        port=port,
        user=username,
        password=password,
        database="postgres"  # Connect to default postgres database
    )
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    
    cursor = conn.cursor()
    
    # Create the database
    cursor.execute(f"CREATE DATABASE {db_name}")
    print(f"Database '{db_name}' created successfully!")
    
    cursor.close()
    conn.close()
    
except psycopg2.errors.DuplicateDatabase:
    print(f"Database '{db_name}' already exists!")
except Exception as e:
    print(f"Error creating database: {e}")