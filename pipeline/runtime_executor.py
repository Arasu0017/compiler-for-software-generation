import sqlite3
from models.contracts import RuntimeExecutionResult

SQLITE_TYPE_MAP = {
    "INTEGER": "INTEGER",
    "TEXT": "TEXT",
    "REAL": "REAL",
}

def execute_runtime(schema):
    logs = []

    try:
        conn = sqlite3.connect(":memory:")
        cursor = conn.cursor()

        for table_name, fields in schema.db_schema.items():
            cols = []

            for field_name, field_type in fields.items():
                cols.append(
                    f"{field_name} {SQLITE_TYPE_MAP.get(field_type, 'TEXT')}"
                )

            query = f"CREATE TABLE {table_name} ({', '.join(cols)})"
            cursor.execute(query)
            logs.append(query)

        conn.commit()

        return RuntimeExecutionResult(success=True, logs=logs)

    except Exception as e:
        return RuntimeExecutionResult(success=False, logs=[str(e)])
