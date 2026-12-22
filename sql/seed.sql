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