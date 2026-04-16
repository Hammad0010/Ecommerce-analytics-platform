import os
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text
from transform import transform_data

BASE_DIR = Path(__file__).resolve().parent.parent
SQL_DIR = BASE_DIR / "sql"
DATA_DIR = BASE_DIR / "data" / "raw"


def get_engine():
    db_user = os.getenv("DB_USER", "postgres")
    db_password = os.getenv("DB_PASSWORD", "test123")
    db_host = os.getenv("DB_HOST", "localhost")
    db_port = os.getenv("DB_PORT", "5432")
    db_name = os.getenv("DB_NAME", "ecommerce_analytics")

    connection_string = (
        f"postgresql+psycopg2://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}?sslmode=disable"
    )
    return create_engine(connection_string)


def test_connection(engine):
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        for row in result:
            print("Connected to PostgreSQL successfully.")
            print(row[0])


def run_sql_file(engine, file_path):
    sql_text = Path(file_path).read_text(encoding="utf-8")

    with engine.begin() as connection:
        for statement in sql_text.split(";"):
            statement = statement.strip()
            if statement:
                connection.execute(text(statement))


def create_staging_tables(engine):
    run_sql_file(engine, SQL_DIR / "create_staging_tables.sql")
    print("Staging tables created.")


def create_warehouse_tables(engine):
    run_sql_file(engine, SQL_DIR / "create_warehouse_tables.sql")
    print("Warehouse tables created.")


def extract_data():
    print("Extract step started...")

    customers = pd.read_csv(DATA_DIR / "olist_customers_dataset.csv")
    orders = pd.read_csv(DATA_DIR / "olist_orders_dataset.csv")
    order_items = pd.read_csv(DATA_DIR / "olist_order_items_dataset.csv")
    payments = pd.read_csv(DATA_DIR / "olist_order_payments_dataset.csv")
    products = pd.read_csv(DATA_DIR / "olist_products_dataset.csv")

    print("Extract step completed.")
    return {
        "customers": customers,
        "orders": orders,
        "order_items": order_items,
        "payments": payments,
        "products": products,
    }


def load_staging_data(dataframes, engine):
    print("Loading raw data into staging tables...")

    dataframes["customers"].to_sql("stg_customers", engine, if_exists="replace", index=False)
    dataframes["orders"].to_sql("stg_orders", engine, if_exists="replace", index=False)
    dataframes["order_items"].to_sql("stg_order_items", engine, if_exists="replace", index=False)
    dataframes["payments"].to_sql("stg_payments", engine, if_exists="replace", index=False)
    dataframes["products"].to_sql("stg_products", engine, if_exists="replace", index=False)

    print("Staging data loaded.")


def run_transformations(engine):
    print("Running warehouse transformations...")
    run_sql_file(engine, SQL_DIR / "transformations.sql")
    print("Warehouse transformations completed.")


def run_pipeline():
    engine = get_engine()

    print("Step 1: Testing DB connection...")
    test_connection(engine)

    print("Step 2: Creating tables...")
    create_staging_tables(engine)
    create_warehouse_tables(engine)

    print("Step 3: Extracting raw CSV data...")
    raw_data = extract_data()

    print("Step 4: Transforming data in Python...")
    transformed_data = transform_data(raw_data)

    print("Step 5: Loading staging data...")
    load_staging_data(transformed_data, engine)

    print("Step 6: Running SQL transformations...")
    run_transformations(engine)

    print("ETL pipeline completed successfully.")


if __name__ == "__main__":
    run_pipeline()