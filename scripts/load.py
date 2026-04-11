from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text
from transform import transform_data


# 🔑 UPDATE THIS PASSWORD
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


def test_connection(engine):
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        for row in result:
            print("Connected to PostgreSQL successfully.")
            print(row[0])


def create_staging_tables(engine):
    sql_file = Path("sql/create_staging_tables.sql")
    sql_text = sql_file.read_text(encoding="utf-8")

    with engine.connect() as connection:
        for statement in sql_text.split(";"):
            statement = statement.strip()
            if statement:
                connection.execute(text(statement))
        connection.commit()

    print("Staging tables created.")


def truncate_staging_tables(engine):
    with engine.connect() as connection:
        connection.execute(text("""
            TRUNCATE TABLE 
            stg_orders, 
            stg_order_items, 
            stg_payments, 
            stg_customers,
            stg_products;
        """))
        connection.commit()

    print("Staging tables truncated.")  


def load_to_staging(engine, data: dict[str, pd.DataFrame]):
    table_mapping = {
        "orders": "stg_orders",
        "order_items": "stg_order_items",
        "payments": "stg_payments",
        "customers": "stg_customers",
        "products": "stg_products"
    }

    for data_name, table_name in table_mapping.items():
        df = data[data_name]

        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="append",
            index=False,
            method="multi"
        )

        print(f"Loaded {data_name} → {table_name}: {df.shape[0]} rows")


if __name__ == "__main__":
    engine = get_engine()

    test_connection(engine)

    create_staging_tables(engine)

    data = transform_data()

    truncate_staging_tables(engine)
    load_to_staging(engine, data)

    print("\nAll data loaded into PostgreSQL successfully.")