import pandas as pd
from scripts.transform import transform_data


def test_transform_data_returns_expected_keys():
    sample_data = {
        "customers": pd.DataFrame({"customer_id": ["c1"]}),
        "orders": pd.DataFrame({"order_id": ["o1"], "order_purchase_timestamp": ["2020-01-01"]}),
        "order_items": pd.DataFrame({"order_id": ["o1"], "product_id": ["p1"]}),
        "payments": pd.DataFrame({"order_id": ["o1"], "payment_type": [None]}),
        "products": pd.DataFrame({"product_id": ["p1"], "product_category_name": [None]}),
    }

    result = transform_data(sample_data)

    assert "customers" in result
    assert "orders" in result
    assert "order_items" in result
    assert "payments" in result
    assert "products" in result


def test_transform_data_fills_missing_values():
    sample_data = {
        "customers": pd.DataFrame({"customer_id": ["c1"]}),
        "orders": pd.DataFrame({"order_id": ["o1"], "order_purchase_timestamp": ["2020-01-01"]}),
        "order_items": pd.DataFrame({"order_id": ["o1"], "product_id": ["p1"]}),
        "payments": pd.DataFrame({"order_id": ["o1"], "payment_type": [None]}),
        "products": pd.DataFrame({"product_id": ["p1"], "product_category_name": [None]}),
    }

    result = transform_data(sample_data)

    assert result["payments"]["payment_type"].iloc[0] == "unknown"
    assert result["products"]["product_category_name"].iloc[0] == "unknown"