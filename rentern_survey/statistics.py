import psycopg2
import csv
from urllib.parse import urlparse

# -----------------------------
# 1️⃣ Your Render database URL
# -----------------------------
db_url = 'postgresql://rentern_db_user:em7ejTvQAXaOwLGw086LNMor0GPaiMeb@dpg-d472406r433s738hp1k0-a.virginia-postgres.render.com/rentern_db'

# -----------------------------
# 2️⃣ Parse the URL
# -----------------------------
result = urlparse(db_url)
username = result.username
password = result.password
database = result.path[1:]  # remove leading '/'
hostname = result.hostname
port = result.port

# -----------------------------
# 3️⃣ Connect to the database
# -----------------------------
conn = psycopg2.connect(
    dbname=database,
    user=username,
    password=password,
    host=hostname,
    port=port
)

cur = conn.cursor()

# -----------------------------
# 4️⃣ Get all tables in 'public' schema
# -----------------------------
cur.execute("""
    SELECT table_name
    FROM information_schema.tables
    WHERE table_schema = 'public'
""")
tables = [row[0] for row in cur.fetchall()]

# -----------------------------
# 5️⃣ Export each table to CSV
# -----------------------------
for table_name in tables:
    cur.execute(f"SELECT * FROM {table_name};")
    rows = cur.fetchall()
    columns = [desc[0] for desc in cur.description]

    filename = f"{table_name}.csv"
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(columns)  # write header
        writer.writerows(rows)    # write data

    print(f"✅ Table '{table_name}' exported to {filename}")

# -----------------------------
# 6️⃣ Close the connection
# -----------------------------
cur.close()
conn.close()
print("All tables exported successfully!")
