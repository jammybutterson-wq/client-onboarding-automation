CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL
);

CREATE TABLE applications (
    application_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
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
    application_type TEXT NOT NULL
        CHECK (application_type IN (
            'Current Account', 'Savings Account', 'Credit Card'
        ))
);

CREATE TABLE application_requirements (
    requirement_id INTEGER PRIMARY KEY,
    application_id INTEGER NOT NULL REFERENCES applications(application_id),
    requirement TEXT NOT NULL
        CHECK (requirement IN (
            'Photo ID', 'Proof of Income', 'Proof of Address', 'Application Form'
        )),
    status TEXT NOT NULL DEFAULT 'Missing'
        CHECK (status IN ('Awaiting-Review', 'Valid', 'Invalid', 'Missing')),
    reason TEXT,
    UNIQUE (application_id, requirement)
);

SELECT * FROM