with date_types as (
    select 'stg_orders.order_date' as column_name, typeof(order_date) as actual_type
    from {{ ref('stg_orders') }}
    group by typeof(order_date)
    union all
    select 'stg_orders.shipped_date', typeof(shipped_date)
    from {{ ref('stg_orders') }}
    group by typeof(shipped_date)
    union all
    select 'stg_orders.paid_date', typeof(paid_date)
    from {{ ref('stg_orders') }}
    group by typeof(paid_date)
    union all
    select 'stg_order_details.date_allocated', typeof(date_allocated)
    from {{ ref('stg_order_details') }}
    group by typeof(date_allocated)
    union all
    select 'stg_legacy_orders.order_date', typeof(order_date)
    from {{ ref('stg_legacy_orders') }}
    group by typeof(order_date)
    union all
    select 'stg_legacy_orders.shipped_date', typeof(shipped_date)
    from {{ ref('stg_legacy_orders') }}
    group by typeof(shipped_date)
    union all
    select 'stg_legacy_orders.paid_date', typeof(paid_date)
    from {{ ref('stg_legacy_orders') }}
    group by typeof(paid_date)
    union all
    select 'stg_legacy_order_details.date_allocated', typeof(date_allocated)
    from {{ ref('stg_legacy_order_details') }}
    group by typeof(date_allocated)
)
select column_name, actual_type
from date_types
where actual_type <> 'DATE'
