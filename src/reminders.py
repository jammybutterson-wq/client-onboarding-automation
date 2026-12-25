import sqlite3
def send_reminders():
    connection = sqlite3.connect("onboarding.db")
    cursor = connection.cursor()

    # 1. Retrieve applications that are in 'draft' or 'awaiting-customer-action' status, 
    # have not received a reminder yet, and have been in that status for more than 3 days
    cursor.execute("""SELECT application_id FROM applications
    WHERE status IN ('draft', 'awaiting-customer-action') 
    AND reminder_count = 0
    AND status_changed_at < datetime('now', '-3 days');""")
    # Store the results in a variable
    applications_to_remind = cursor.fetchall() 

    # 2. For each application, send a reminder and update the reminder_count
    for application in applications_to_remind:
        application_id = application[0]
        # Send reminder (for now, just print a message)
        print (f"Reminder 1 sent to application {application_id}")
        # Update the reminder_count in the database
        cursor.execute("""UPDATE applications SET reminder_count = reminder_count + 1,
        last_reminder_at = datetime('now') WHERE application_id = ?""", (application_id,))

    # 3. Retrieve applications that have received one reminder, and have been in that status for more than 5 days
    cursor.execute("""SELECT application_id FROM applications
    WHERE status IN ('draft', 'awaiting-customer-action') 
    AND reminder_count = 1
    AND last_reminder_at < datetime('now', '-5 days');""")
    applications_to_remind = cursor.fetchall() 

    for application in applications_to_remind:
        application_id = application[0]
        print (f"Reminder 2 sent to application {application_id}")
        cursor.execute("""UPDATE applications SET reminder_count = reminder_count + 1,
        last_reminder_at = datetime('now') WHERE application_id = ?""", (application_id,))
   # 4. Retrieve applications that have received two reminders, and have been in that status for more than 7 days

    cursor.execute("""SELECT application_id FROM applications
    WHERE status IN ('draft', 'awaiting-customer-action') 
    AND reminder_count = 2
    AND last_reminder_at < datetime('now', '-7 days');""")
    applications_to_remind = cursor.fetchall() 

    for application in applications_to_remind:
        application_id = application[0]
        print (f"Reminder 3 sent to application {application_id}")
        cursor.execute("""UPDATE applications SET reminder_count = reminder_count + 1,
        last_reminder_at = datetime('now') WHERE application_id = ?""", (application_id,))

# 5. Retrieve applications that have received three reminders, and have been in that status for more than 7 days
    cursor.execute("""SELECT application_id FROM applications
    WHERE status IN ('draft', 'awaiting-customer-action') 
    AND reminder_count = 3
    AND last_reminder_at < datetime('now', '-7 days');""")
    applications_to_remind = cursor.fetchall() 
    
    for application in applications_to_remind:
        application_id = application[0]
        print (f"Application {application_id} has been marked inactive")
        cursor.execute("""UPDATE applications SET status = 'inactive', status_changed_at = datetime('now')
        WHERE application_id = ?""", (application_id,))
    connection.commit()
    connection.close()


if __name__ == "__main__":
    send_reminders()
