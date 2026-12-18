use olist;

select * from order_items;

# CODIGO 1

select product_id, count(order_item_id) as quant_produto_vendido, sum(price) as Total  from order_items
group by product_id
order by count(order_item_id) desc;

# codigo 2


select product_id, avg(price) as media_por_produto, avg(freight_value) from order_items
group by product_id
order by avg(price) desc;















