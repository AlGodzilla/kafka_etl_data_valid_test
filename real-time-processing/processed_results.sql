-- Query to inspect aggregated view counts written by the Kafka consumer.
-- The table `product_views` is maintained by `consumer_script.py`.
SELECT
    product_id,
    view_count
FROM product_views
ORDER BY view_count DESC;