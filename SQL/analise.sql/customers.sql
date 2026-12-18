use olist;

select payment_type, count(order_id) as total_vendas_por_payment_type , round(sum(payment_value), 4) as total_payment_value_MILHAO, round(avg(payment_value), 4) as avg_payment_value_mil  from order_payments
group by payment_type;    

select * from order_payments;
  
 




