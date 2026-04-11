import pandas as pd
from extract import load_csv_files


# ---------------------------
# Clean Orders Table
# ---------------------------
def clean_orders(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Convert date columns
    date_columns = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for col in date_columns:
        df[col] = pd.to_datetime(df[col], errors='coerce')

    # Filter only delivered orders (business rule)
    df = df[df["order_status"] == "delivered"]

    # Validation checks
    print("Orders cleaning checks:")
    print("Missing purchase timestamp:", df["order_purchase_timestamp"].isnull().sum())
    print("Missing delivered date:", df["order_delivered_customer_date"].isnull().sum())
    print("-" * 50)

    return df


# ---------------------------
# Clean Order Items Table
# ---------------------------
def clean_order_items(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Remove duplicates
    df = df.drop_duplicates()

    # Ensure numeric types
    df["price"] = pd.to_numeric(df["price"], errors='coerce')
    df["freight_value"] = pd.to_numeric(df["freight_value"], errors='coerce')

    print("Order Items cleaned")
    print("-" * 50)

    return df


# ---------------------------
# Clean Payments Table
# ---------------------------
def clean_payments(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["payment_value"] = pd.to_numeric(df["payment_value"], errors='coerce')

    print("Payments cleaned")
    print("-" * 50)

    return df


# ---------------------------
# Clean Customers Table
# ---------------------------
def clean_customers(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df = df.drop_duplicates()

    print("Customers cleaned")
    print("-" * 50)

    return df


# ---------------------------
# Main Transform Pipeline
# ---------------------------
def transform_data():
    dfs = load_csv_files()

    orders = clean_orders(dfs["olist_orders_dataset"])
    order_items = clean_order_items(dfs["olist_order_items_dataset"])
    payments = clean_payments(dfs["olist_order_payments_dataset"])
    customers = clean_customers(dfs["olist_customers_dataset"])
    products = clean_products(dfs["olist_products_dataset"])

    return {
        "orders": orders,
        "order_items": order_items,
        "payments": payments,
        "customers": customers,
        "products": products
    }

def clean_products(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df = df.drop_duplicates()

    numeric_columns = [
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    print("Products cleaned")
    print("-" * 50)

    return df

# ---------------------------
# Run Script
# ---------------------------
if __name__ == "__main__":
    data = transform_data()

    print("\nFinal Transformed Datasets:")
    for name, df in data.items():
        print(f"{name}: {df.shape}")