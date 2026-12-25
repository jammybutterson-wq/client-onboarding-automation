WITH application_delays AS(
SELECT application_id, status, ROUND(julianday('now') - julianday(status_changed_at),1) AS days_in_status,
CASE
    WHEN status IN ('awaiting-employee-review', 'awaiting-manager-approval') THEN 'STAFF'
    WHEN status IN ('draft', 'awaiting-customer-action') THEN 'CUSTOMER'
    ELSE 'CLOSED'
    END AS waiting_on
FROM applications
)
SELECT waiting_on, COUNT(application_id) AS application_count, ROUND(AVG(days_in_status),1) AS avg_days
FROM application_delays
GROUP BY waiting_on;
