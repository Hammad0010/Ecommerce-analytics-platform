from pathlib import Path
from sqlalchemy import create_engine, text

DB_USER = "postgres"
DB_PASSWORD = "test123"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "ecommerce_analytics"


def get_engine():
    connection_string = (
        f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?sslmode=disable"
    )
    return create_engine(connection_string)


def execute_sql_file(engine, file_path: str, success_message: str):
    sql_file = Path(file_path)
    sql_text = sql_file.read_text(encoding="utf-8")

    with engine.connect() as connection:
        for statement in sql_text.split(";"):
            statement = statement.strip()
            if statement:
                connection.execute(text(statement))
        connection.commit()

    print(success_message)


if __name__ == "__main__":
    engine = get_engine()

    execute_sql_file(
        engine,
        "sql/create_warehouse_tables.sql",
        "Warehouse tables created successfully."
    )

    execute_sql_file(
        engine,
        "sql/transformations.sql",
        "Warehouse tables populated successfully."
    )