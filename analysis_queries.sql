
-- ZIPPTO NIGHT OWL - SQL BUSINESS ANALYSIS
-- Analysis period: 28 September 2026 onwards

-- Q1. Total delivered orders since launch
-- Q1: Total delivered orders after cleaning (all 16 weeks)

SELECT COUNT(*) AS delivered_orders
FROM delivered_orders;


-- Q2. Net GMV by city
-- Q2: Net GMV by city since launch

SELECT
    d.city,
    ROUND(SUM(d.gmv) + COALESCE(SUM(r.gmv), 0), 2) AS net_gmv
FROM delivered_orders d
LEFT JOIN refund_orders r
    ON REPLACE(r.order_id, '-R', '') = d.order_id
    AND r.created_at_ist >= '2026-09-28'
WHERE d.created_at_ist >= '2026-09-28'
GROUP BY d.city
ORDER BY net_gmv DESC;

-- Q3. Night order share
-- Q3: Night order share since launch

SELECT
    ROUND(
        100.0 * SUM(CASE WHEN order_type = 'Night' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS night_order_share
FROM delivered_orders
WHERE created_at_ist >= '2026-09-28';


-- Q4. Average order value: Day vs Night
-- Q4: Average order value Day vs Night

SELECT
    order_type,
    ROUND(AVG(gmv), 2) AS average_order_value
FROM delivered_orders
WHERE created_at_ist >= '2026-09-28'
GROUP BY order_type;


-- Q5. On-time delivery percentage
-- Q5: On-time delivery percentage Day vs Night

SELECT
    order_type,
    ROUND(
        100.0 * SUM(
            CASE WHEN delivered_minutes <= promised_minutes
            THEN 1 ELSE 0 END
        ) / COUNT(*), 2
    ) AS on_time_percentage
FROM delivered_orders
WHERE created_at_ist >= '2026-09-28'
GROUP BY order_type;


-- Q6: Contribution margin per order Day vs Night

WITH order_costs AS (
    SELECT
        order_type,
        (gmv - discount) * 0.22 + delivery_fee
        - CASE
            WHEN CAST(strftime('%H', created_at_ist) AS INTEGER) IN (0,1,2,3) THEN 58
            WHEN CAST(strftime('%H', created_at_ist) AS INTEGER) IN (4,5,22,23) THEN 42
            ELSE 34
          END - 7 AS contribution
    FROM delivered_orders
    WHERE created_at_ist >= '2026-09-28'
)
SELECT
    order_type,
    ROUND(
        CASE
            WHEN order_type = 'Night'
            THEN (SUM(contribution) - 2060800.0) / COUNT(*)
            ELSE AVG(contribution)
        END, 2
    ) AS contribution_margin_per_order
FROM order_costs
GROUP BY order_type;


-- Q7: Night contribution margin per order by city

WITH city_cost AS (
    SELECT
        city,
        SUM(
            (gmv - discount) * 0.22 + delivery_fee - 58 - 7
        ) AS total_contribution,
        COUNT(*) AS night_orders
    FROM delivered_orders
    WHERE created_at_ist >= '2026-09-28'
      AND order_type = 'Night'
    GROUP BY city
)
SELECT
    city,
    ROUND(
        (total_contribution - 515200.0) / night_orders, 2
    ) AS contribution_margin_per_night_order
FROM city_cost
ORDER BY contribution_margin_per_night_order ASC;


-- Q8: Night repeat rate

WITH customer_night_orders AS (
    SELECT
        customer_id,
        COUNT(*) AS night_orders
    FROM delivered_orders
    WHERE created_at_ist >= '2026-09-28'
      AND order_type = 'Night'
    GROUP BY customer_id
)
SELECT
    COUNT(*) AS customers_with_night_orders,
    SUM(CASE WHEN night_orders >= 2 THEN 1 ELSE 0 END)
        AS repeat_customers,
    ROUND(
        100.0 * SUM(CASE WHEN night_orders >= 2 THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS repeat_rate
FROM customer_night_orders;


-- Q9: Refund rate Day vs Night

WITH refund_data AS (
    SELECT
        d.order_type,
        SUM(d.gmv) AS total_gmv,
        SUM(ABS(r.gmv)) AS refunded_gmv
    FROM delivered_orders d
    LEFT JOIN refund_orders r
        ON REPLACE(r.order_id, '-R', '') = d.order_id
        AND r.created_at_ist >= '2026-09-28'
    WHERE d.created_at_ist >= '2026-09-28'
    GROUP BY d.order_type
)
SELECT
    order_type,
    ROUND(
        100.0 * COALESCE(refunded_gmv, 0) / total_gmv, 2
    ) AS refund_rate
FROM refund_data;

-- Q10: Duplicate rows removed from raw data

SELECT
    COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_rows_removed
FROM raw_orders;


-- Q11: Raw rows with UTC timestamps

SELECT
    COUNT(*) AS utc_timestamp_rows
FROM raw_orders
WHERE source_system = 'legacy_pos';


-- Q12: Free delivery experiment and percentage lift

WITH customer_orders AS (
    SELECT
        customer_id,
        COUNT(*) AS night_orders
    FROM delivered_orders
    WHERE created_at_ist >= '2026-09-28'
      AND order_type = 'Night'
    GROUP BY customer_id
),
experiment_results AS (
    SELECT
        e.experiment_group,
        AVG(COALESCE(c.night_orders, 0)) AS avg_night_orders
    FROM experiment e
    LEFT JOIN customer_orders c
        ON e.customer_id = c.customer_id
    GROUP BY e.experiment_group
)
SELECT
    ROUND(MAX(CASE WHEN experiment_group = 'control'
        THEN avg_night_orders END), 4) AS control_avg,
    ROUND(MAX(CASE WHEN experiment_group = 'free_delivery'
        THEN avg_night_orders END), 4) AS free_delivery_avg,
    ROUND(
        100.0 * (
            MAX(CASE WHEN experiment_group = 'free_delivery'
                THEN avg_night_orders END)
            - MAX(CASE WHEN experiment_group = 'control'
                THEN avg_night_orders END)
        ) / MAX(CASE WHEN experiment_group = 'control'
            THEN avg_night_orders END), 2
    ) AS percentage_lift
FROM experiment_results;
