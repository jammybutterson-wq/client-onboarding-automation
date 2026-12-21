CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL);

CREATE TABLE applications (
    application_id INTEGER PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(customer_id),
    status TEXT NOT NULL DEFAULT 'draft'
CHECK (status IN (
    'draft',
    'awaiting-employee-review',
    'awaiting-manager-approval',
    'awaiting-customer-action',
    'approved',
    'rejected',
    'inactive'
)),
    status_changed_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_reminder_at TIMESTAMP,
    reminder_count INT DEFAULT 0,
    application_type TEXT CHECK (application_type IN ('Current Account',
     'Savings Account', 'Credit Card'))
);


INSERT INTO customers (customer_id, first_name, last_name)
VALUES(1, 'James', 'Wilson');

CREATE TABLE application_requirements (
    requirement_id INTEGER PRIMARY KEY,
    application_id INTEGER NOT NULL REFERENCES applications(application_id),
    Requirement TEXT NOT NULL
    CHECK (Requirement IN (
        'Photo ID', 'Proof of Income', 'Proof of Address', 'Application Form'
    )),
    Status TEXT NOT NULL DEFAULT 'Missing'
    CHECK (Status IN ('Awaiting-Review', 'Valid', 'Invalid', 'Missing')),
    Reason TEXT 
);

INSERT INTO application_requirements (application_id, Requirement)
VALUES (1, 'Photo ID'),
(1, 'Proof of Income'),
(1, 'Proof of Address'),
(1, 'Application Form');

UPDATE application_requirements
SET status = 'Awaiting-Review'
WHERE requirement IN ('Photo ID','Proof of Income')
AND
application_id = 1;


SELECT
    applications.application_id,
SUM(
    CASE
        WHEN application_requirements.Status IN ('Missing', 'Invalid') THEN 1
        ELSE 0
    END
) AS outstanding_count,
COUNT(DISTINCT application_requirements.requirement) AS requirement_count
FROM applications
LEFT JOIN application_requirements
ON applications.application_id = application_requirements.application_id
GROUP BY applications.application_id;




WITH checklist_summary AS (SELECT
    applications.application_id,
SUM(
    CASE
        WHEN application_requirements.Status IN ('Missing', 'Invalid') THEN 1
        ELSE 0
    END
) AS outstanding_count,
COUNT(DISTINCT application_requirements.requirement) AS requirement_count
FROM applications
LEFT JOIN application_requirements
ON applications.application_id = application_requirements.application_id
WHERE applications.application_id = ?
GROUP BY applications.application_id)
SELECT
    checklist_summary.application_id,
    outstanding_count,
    requirement_count,
    CASE
        WHEN outstanding_count = 0 AND requirement_count = 4 THEN 'Ready'
        ELSE 'Not Ready'
    END AS submission_status
FROM checklist_summary;

UPDATE application_requirements
SET status = 'Awaiting-Review'
WHERE requirement IN ('Proof of Address','Application Form')
AND application_id = 1;

UPDATE applications
SET status = 'draft',
status_changed_at = CURRENT_TIMESTAMP
WHERE application_id = 1;

SELECT * FROM applications WHERE application_id = 1;




WHERE Status IN ('Missing', 'Invalid')
AND application_id = 1;

SELECT Requirement, Status, Reason
FROM application_requirements
WHERE Status IN ('Missing', 'Invalid')
AND application_id = 1;

issues = [
    ("Photo ID", "Invalid", "Expired Document"),
    ("Proof of Address", "Missing", None)
]

for issue in issues:
    if issue[1] == 'Missing':
        print (f"{issue[1]}: Please upload {issue[0]}")
    elif issue[1] == 'Invalid':
        print(f"{issue[1]}: {issue[0]} was rejected because of {issue[2]}. Please upload a valid {issue[0]}") 

   