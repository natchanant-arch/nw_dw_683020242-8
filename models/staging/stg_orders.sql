select
    'current'       as source_system,
    id              as order_id,
    employee_id,
    customer_id,
    coalesce(
        try_strptime(nullif(trim(cast(order_date as varchar)), ''), '%m/%d/%Y %H:%M:%S')::date,
        try_cast(nullif(trim(cast(order_date as varchar)), '') as date)
    ) as order_date,
    coalesce(
        try_strptime(nullif(trim(cast(shipped_date as varchar)), ''), '%m/%d/%Y %H:%M:%S')::date,
        try_cast(nullif(trim(cast(shipped_date as varchar)), '') as date)
    ) as shipped_date,
    shipper_id,
    ship_name,
    ship_address,
    ship_city,
    ship_state_province,
    ship_zip_postal_code,
    ship_country_region,
    shipping_fee,
    taxes,
    payment_type,
    coalesce(
        try_strptime(nullif(trim(cast(paid_date as varchar)), ''), '%m/%d/%Y %H:%M:%S')::date,
        try_cast(nullif(trim(cast(paid_date as varchar)), '') as date)
    ) as paid_date,
    notes,
    tax_rate,
    tax_status_id,
    status_id       as order_status_id
from {{ source('raw', 'orders') }}
