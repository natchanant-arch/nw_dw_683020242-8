with column_types as (
    select 'stg_products.discontinued' as column_name, typeof(discontinued) as actual_type
    from {{ ref('stg_products') }}
    group by typeof(discontinued)
    union all
    select 'stg_order_details.discount', typeof(discount)
    from {{ ref('stg_order_details') }}
    group by typeof(discount)
    union all
    select 'stg_legacy_order_details.discount', typeof(discount)
    from {{ ref('stg_legacy_order_details') }}
    group by typeof(discount)
)
select column_name, actual_type
from column_types
where (column_name = 'stg_products.discontinued' and actual_type <> 'BOOLEAN')
   or (column_name <> 'stg_products.discontinued' and not starts_with(actual_type, 'DECIMAL'))
