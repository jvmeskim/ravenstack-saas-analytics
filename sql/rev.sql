-- REVENUE ANALYSIS
-- James Kim



-- MRR by plan plan_tier
-- Conclusion: The Enterprise Plan drove over 10x more MRR per customer than the Basic Plan. 

SELECT 
    plan_tier, 
    SUM(mrr_amount) AS total_mrr, 
    COUNT(DISTINCT account_id) AS customer_ct
FROM Subscriptions
WHERE churn_flag = FALSE
GROUP BY plan_tier
ORDER BY total_mrr DESC;



-- MRR trend month to month (this is new subs only, not running total)
-- Conclusion: Strong, exponential growth from Jan 2023 at around $4.6K to Dec 2024 $2.27M. A couple minor dips
--             but nothing that did not bounce back after one month. 

SELECT
	DATE_TRUNC('month', start_date) AS month,
	SUM(mrr_amount) as total_mrr
FROM subscriptions
GROUP BY DATE_TRUNC('month', start_date)
ORDER BY month ASC;



-- MRR growth rate month over month
-- Conclusion: Early months start off growing fast, peak of 136.5% first month (jan-feb 2023). Months of decline worth diving into: Jun& Sep 2023,
--             and Jun & Aug of 2024.


WITH monthly_mrr AS(
SELECT
	DATE_TRUNC('month', start_date) AS month,
	SUM(mrr_amount) as total_mrr
FROM subscriptions
GROUP BY DATE_TRUNC('month', start_date)
)
SELECT
    month,
    total_mrr,
    LAG(total_mrr) OVER(ORDER BY month) AS prev_mrr,
    ROUND(
        (total_mrr - LAG(total_mrr) OVER(ORDER BY month)) / LAG(total_mrr) OVER(ORDER BY month) *100, 1) AS growth_percent
FROM monthly_mrr
ORDER BY month;





