-- Q2: ลูกค้า 5 อันดับแรกตามยอดขายและเมือง
with order_totals as (
    select
        customer_key,
        source_system,
        order_id,
        sum(net_amount) as order_revenue
    from main_warehouse.fact_sales
    group by customer_key, source_system, order_id
)

select
    c.company,
    c.city,
    count(*) as orders,
    round(sum(o.order_revenue), 2) as revenue
from order_totals as o
join main_warehouse.dim_customer as c using (customer_key)
group by c.company, c.city
order by revenue desc
limit 5
