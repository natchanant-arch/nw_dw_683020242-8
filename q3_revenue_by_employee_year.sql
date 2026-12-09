-- Q3: ยอดขายของพนักงานแต่ละคน รายปี
select
    e.first_name || ' ' || e.last_name as employee,
    d.year,
    round(sum(f.net_amount), 2) as revenue
from main_warehouse.fact_sales as f
join main_warehouse.dim_employee as e using (employee_key)
join main_warehouse.dim_date as d on d.date_key = f.order_date_key
group by 1, 2
order by 2, 1
