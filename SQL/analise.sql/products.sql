use olist;

select product_category_name, round(avg(product_weight_kg), 2) as peso_medio_categoria_kg, round(avg(product_volumn), 2) as volume_medio_categoria, count(product_id) as quantidade_produto_categoria, SUM(product_weight_kg ) as peso_total_categoria_kg   from products
group by product_category_name
order by peso_total_categoria_kg desc;
