

use olist;

select order_id, order_delivered_customer_year, order_status, DATEDIFF(order_estimated_delivery_date, order_delivered_customer_date) as dia_entrega, DATEDIFF(order_approved_at, order_purchase_timestamp) as tempo_aprovacao  from orders;