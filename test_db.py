import pyodbc
from config import DB_CONNECTION

conn = pyodbc.connect(DB_CONNECTION)
print("Database connected successfully")
conn.close()
