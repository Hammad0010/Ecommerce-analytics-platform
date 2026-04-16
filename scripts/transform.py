import pandas as pd


def transform_data(data):
    customers = data["customers"].copy()
    orders = data["orders"].copy()
    order_items = data["order_items"].copy()
    payments = data["payments"].copy()
    products = data["products"].copy()

    customers.columns = customers.columns.str.lower()
    orders.columns = orders.columns.str.lower()
    order_items.columns = order_items.columns.str.lower()
    payments.columns = payments.columns.str.lower()
    products.columns = products.columns.str.lower()

    if "product_category_name" in products.columns:
        products["product_category_name"] = products["product_category_name"].fillna("unknown")

    if "payment_type" in payments.columns:
        payments["payment_type"] = payments["payment_type"].fillna("unknown")

    if "order_purchase_timestamp" in orders.columns:
        orders["order_purchase_timestamp"] = pd.to_datetime(
            orders["order_purchase_timestamp"], errors="coerce"
        )

    return {
        "customers": customers,
        "orders": orders,
        "order_items": order_items,
        "payments": payments,
        "products": products,
    }