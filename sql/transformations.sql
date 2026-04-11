TRUNCATE TABLE fact_sales, dim_date, dim_products, dim_customers RESTART IDENTITY;

INSERT INTO dim_customers (
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix,
    customer_city,
    customer_state
)
SELECT DISTINCT
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix,
    customer_city,
    customer_state
FROM stg_customers;

INSERT INTO dim_products (
    product_id,
    product_category_name,
    product_name_length,
    product_description_length,
    product_photos_qty,
    product_weight_g,
    product_length_cm,
    product_height_cm,
    product_width_cm
)
SELECT DISTINCT
    product_id,
    product_category_name,
    product_name_lenght,
    product_description_lenght,
    product_photos_qty,
    product_weight_g,
    product_length_cm,
    product_height_cm,
    product_width_cm
FROM stg_products;

INSERT INTO dim_date (
    date_key,
    year,
    month,
    month_name,
    quarter,
    day,
    day_of_week,
    day_name
)
SELECT DISTINCT
    DATE(order_purchase_timestamp) AS date_key,
    EXTRACT(YEAR FROM order_purchase_timestamp)::INTEGER AS year,
    EXTRACT(MONTH FROM order_purchase_timestamp)::INTEGER AS month,
    TRIM(TO_CHAR(order_purchase_timestamp, 'Month')) AS month_name,
    EXTRACT(QUARTER FROM order_purchase_timestamp)::INTEGER AS quarter,
    EXTRACT(DAY FROM order_purchase_timestamp)::INTEGER AS day,
    EXTRACT(DOW FROM order_purchase_timestamp)::INTEGER AS day_of_week,
    TRIM(TO_CHAR(order_purchase_timestamp, 'Day')) AS day_name
FROM stg_orders
WHERE order_purchase_timestamp IS NOT NULL;

INSERT INTO fact_sales (
    order_id,
    order_item_id,
    customer_id,
    product_id,
    seller_id,
    order_purchase_date,
    price,
    freight_value
)
SELECT
    oi.order_id,
    oi.order_item_id,
    o.customer_id,
    oi.product_id,
    oi.seller_id,
    DATE(o.order_purchase_timestamp) AS order_purchase_date,
    oi.price,
    oi.freight_value
FROM stg_order_items oi
JOIN stg_orders o
    ON oi.order_id = o.order_id;