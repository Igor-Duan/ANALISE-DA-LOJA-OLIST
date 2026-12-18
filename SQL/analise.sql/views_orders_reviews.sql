use olist;



select review_creation_year, count(review_score) as total_avaliacao_year, review_creation_year, avg(review_score) as media_review_year from order_reviews
group by review_creation_year;


select review_creation_month, count(review_score) as total_avaliacao_month, review_creation_month, avg(review_score) as media_review_month from order_reviews
group by review_creation_month;