with expected_counts as (
    select *
    from (
        values
            ('stg_customers', 30, 29),
            ('stg_employees', 9, 9),
            ('stg_suppliers', 10, 10),
            ('stg_shippers', 3, 3),
            ('stg_products', 45, 45),
            ('stg_orders', 48, 48),
            ('stg_order_details', 58, 58),
            ('stg_legacy_orders', 830, 830),
            ('stg_legacy_order_details', 2155, 2155)
    ) as counts(model_name, expected_source_rows, expected_staging_rows)
),
actual_counts as (
    select
        'stg_customers' as model_name,
        (select count(*) from {{ source('raw', 'customer') }}) as source_rows,
        (select count(*) from {{ ref('stg_customers') }}) as staging_rows
    union all
    select
        'stg_employees',
        (select count(*) from {{ source('raw', 'employees') }}),
        (select count(*) from {{ ref('stg_employees') }})
    union all
    select
        'stg_suppliers',
        (select count(*) from {{ source('raw', 'suppliers') }}),
        (select count(*) from {{ ref('stg_suppliers') }})
    union all
    select
        'stg_shippers',
        (select count(*) from {{ source('raw', 'shippers') }}),
        (select count(*) from {{ ref('stg_shippers') }})
    union all
    select
        'stg_products',
        (select count(*) from {{ source('raw', 'products') }}),
        (select count(*) from {{ ref('stg_products') }})
    union all
    select
        'stg_orders',
        (select count(*) from {{ source('raw', 'orders') }}),
        (select count(*) from {{ ref('stg_orders') }})
    union all
    select
        'stg_order_details',
        (select count(*) from {{ source('raw', 'order_details') }}),
        (select count(*) from {{ ref('stg_order_details') }})
    union all
    select
        'stg_legacy_orders',
        (select count(*) from {{ source('raw', 'legacy_orders') }}),
        (select count(*) from {{ ref('stg_legacy_orders') }})
    union all
    select
        'stg_legacy_order_details',
        (select count(*) from {{ source('raw', 'legacy_order_details') }}),
        (select count(*) from {{ ref('stg_legacy_order_details') }})
)
select
    expected_counts.model_name,
    expected_counts.expected_source_rows,
    actual_counts.source_rows,
    expected_counts.expected_staging_rows,
    actual_counts.staging_rows
from expected_counts
join actual_counts using (model_name)
where actual_counts.source_rows <> expected_counts.expected_source_rows
   or actual_counts.staging_rows <> expected_counts.expected_staging_rows
