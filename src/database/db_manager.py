import sqlite3
import re
from pathlib import Path
from configs.settings import settings
from src.database.seed_db import create_database

class DatabaseManager:
    def __init__(self):
        self.db_path = settings.DB_PATH
        if not Path(self.db_path).exists():
            create_database()

    def get_schema(self) -> str:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT sql FROM sqlite_master WHERE type='table';")
        schemas = [row[0] for row in cursor.fetchall() if row[0]]
        conn.close()
        return "\n\n".join(schemas)

    def run_safe_select(self, sql: str) -> str:
        clean_sql = sql.strip().rstrip(";")
        if not re.match(r"^SELECT\b", clean_sql, re.IGNORECASE):
            return "SECURITY BLOCK: Only SELECT queries are allowed."
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute(clean_sql)
            cols = [d[0] for d in cursor.description]
            rows = cursor.fetchall()
            conn.close()
            if not rows:
                return "No records found."
            return str([dict(zip(cols, r)) for r in rows])
        except Exception as e:
            return f"SQL Error: {str(e)}"
