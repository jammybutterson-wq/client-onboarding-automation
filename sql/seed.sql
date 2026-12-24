INSERT INTO customers (customer_id, first_name, last_name)
VALUES (1, 'James', 'Wilson');

INSERT INTO applications (application_id, customer_id, application_type)
VALUES (1, 1, 'Current Account');

INSERT INTO application_requirements (requirement_id, application_id, requirement, status)
VALUES (1, 1, 'Photo ID', 'Missing'),
       (2, 1, 'Proof of Income', 'Missing'),
       (3, 1, 'Proof of Address', 'Missing'),
       (4, 1, 'Application Form', 'Missing');

INSERT INTO applications (application_id, customer_id, application_type)
VALUES (2, 1, 'Savings Account');

INSERT INTO application_requirements (requirement_id, application_id, requirement, status)
VALUES (5, 2, 'Photo ID', 'Awaiting-Review'),
       (6, 2, 'Proof of Income', 'Awaiting-Review'),
       (7, 2, 'Proof of Address', 'Awaiting-Review'),
       (8, 2, 'Application Form', 'Awaiting-Review');

INSERT INTO applications (application_id, customer_id, application_type)
VALUES (3, 1, 'Credit Card');

INSERT INTO application_requirements (requirement_id, application_id, requirement, status, reason)
VALUES (9, 3, 'Photo ID', 'Valid', NULL),
       (10, 3, 'Proof of Income', 'Invalid', 'the document is expired'),
       (11, 3, 'Proof of Address', 'Valid', NULL),
       (12, 3, 'Application Form', 'Valid', NULL);


INSERT INTO applications (application_id, customer_id, application_type, status_changed_at)
VALUES (4, 1, 'Current Account', datetime('now', '-4 days'));


INSERT INTO applications (application_id, customer_id, application_type, reminder_count, last_reminder_at)
VALUES (5, 1, 'Savings Account', 1, datetime('now', '-6 days'));

INSERT INTO applications (application_id, customer_id, application_type, reminder_count, last_reminder_at)
VALUES (6, 1, 'Savings Account', 2, datetime('now', '-8 days'));

INSERT INTO applications (application_id, customer_id, application_type, reminder_count, last_reminder_at)
VALUES (7, 1, 'Savings Account', 3, datetime('now', '-8 days'));

