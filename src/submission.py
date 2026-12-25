import sqlite3
def submit_application(application_id):
    print (f"--- Application {application_id}---")
    # 1. Connect to the database
    connection = sqlite3.connect("onboarding.db")
    cursor = connection.cursor()

    # 2. Retrieve missing or invalid requirements
    cursor.execute("""
    SELECT Requirement, Status, Reason
    FROM application_requirements
    WHERE Status IN ('Missing', 'Invalid')
    AND application_id = ?;
    """, (application_id,))

    # 3. Store the results
    issues = cursor.fetchall()

    # 4. Generate messages for the customer
    for issue in issues:
        if issue[1] == 'Missing':
            print(f"{issue[1]}: Please upload {issue[0]}")

        elif issue[1] == 'Invalid':
            print(f"{issue[1]}: {issue[0]} was rejected because of {issue[2]}. Please upload a valid {issue[0]}")


    cursor.execute("""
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
    """, (application_id,))

    summary = cursor.fetchone()


    cursor.execute("""
    SELECT status
    FROM applications
    WHERE application_id = ?
    """, (application_id,))

    application_status = cursor.fetchone()

    if application_status is None:
        print("Application not found.")

    elif application_status[0] == 'draft' and summary[3] == 'Ready':
        cursor.execute("""
        UPDATE applications
        SET status = 'awaiting-employee-review',
        status_changed_at = CURRENT_TIMESTAMP
        WHERE application_id = ? AND
        status = 'draft'
        """, (application_id,))
        if cursor.rowcount == 1:
            connection.commit()
            print("Success!")
        else:
            print("Failed")

    else:
        print("Blocked")

    # 5. Close the database connection
    connection.close()


if __name__ == "__main__":
    submit_application(1)
    submit_application(2)
    submit_application(3)
    submit_application(99)