import psycopg2
import pandas as pd
from datetime import datetime

# Connection details — replace with your Render credentials
conn = psycopg2.connect(
    host="your-render-db-host",
    dbname="your_database",
    user="your_user",
    password="your_password",
    port="5432"
)

# Create a cursor
cur = conn.cursor()

# Step 1: Pull the data
query = "SELECT * FROM your_table;"
df = pd.read_sql(query, conn)

# Step 2: Save locally
filename = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
df.to_csv(filename, index=False)
print(f"✅ Data saved to {filename}")

# Step 3: Delete from remote table
delete_query = "DELETE FROM your_table;"
cur.execute(delete_query)
conn.commit()
print("🧹 Data deleted from remote PostgreSQL table")

# Close connection
cur.close()
conn.close()
