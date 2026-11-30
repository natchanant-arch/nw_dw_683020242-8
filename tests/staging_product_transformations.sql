select
    product.product_id,
    product.supplier_id as actual_supplier_id,
    try_cast(split_part(cast(source.supplier_ids as varchar), ';', 1) as integer) as expected_supplier_id
from {{ ref('stg_products') }} as product
join {{ source('raw', 'products') }} as source
    on product.product_id = source.id
where product.supplier_id is distinct from
          try_cast(split_part(cast(source.supplier_ids as varchar), ';', 1) as integer)
   or product.discontinued is distinct from cast(source.discontinued as boolean)
   or product.category is distinct from
          case
              when source.category = 'Dairy `dl_northwind`.`products`' then 'Dairy products'
              else source.category
          end
