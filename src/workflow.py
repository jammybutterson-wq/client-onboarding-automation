import sqlite3
ALLOWED_TRANSITIONS = {
        ("employee", "awaiting-employee-review"): ["awaiting-manager-approval", "awaiting-customer-action","rejected"],
        ("manager", "awaiting-manager-approval"): ["awaiting-employee-review", "awaiting-customer-action","approved",
        "rejected"],
        ("customer", "awaiting-customer-action"): ["awaiting-employee-review"]
}

def change_status(application_id, new_status, role):
    connection = sqlite3.connect("onboarding.db")
    cursor = connection.cursor()

    cursor.execute("SELECT status FROM applications WHERE application_id = ?", (application_id,))
    row = cursor.fetchone()
    if row is None:
        print("Application not found.")
        connection.close()
        return
    current_status = row[0]
    if new_status in ALLOWED_TRANSITIONS.get((role, current_status), []):
        cursor.execute("""UPDATE applications SET status = ?,
        status_changed_at = datetime('now'),reminder_count = 0
        WHERE application_id = ?
        AND status = ?;""", (new_status, application_id, current_status))
        if cursor.rowcount == 1:
            connection.commit()
            print(f"Application {application_id}: {current_status} → {new_status}")
        else:
            print(f"Update failed for application {application_id}.")
    else:
        print("Not permitted.")

       
        
    connection.close()

if __name__ == "__main__":
    change_status(2, "approved", "employee")
    change_status(2, "awaiting-manager-approval", "employee") 
    change_status(2, "approved", "manager")
    change_status(99, "approved", "manager") 
